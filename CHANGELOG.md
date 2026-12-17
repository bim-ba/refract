# Changelog

## [0.3.0](https://github.com/bim-ba/refract/compare/v0.2.0...v0.3.0) (2026-12-17)


### Features

* **agents:** add project instructions and a neutral skills root ([de293d2](https://github.com/bim-ba/refract/commit/de293d218c5326cb9010c6915e20e4220a8ec8b5))
* **spec:** a machine-readable CLI surface contract ([#52](https://github.com/bim-ba/refract/issues/52)) ([c8aedd1](https://github.com/bim-ba/refract/commit/c8aedd111ab5606c3725579a8527303fe3fc905f))


### Chores

* **ai:** migrate project config to a rulesync canon ([f8487a7](https://github.com/bim-ba/refract/commit/f8487a79c600cad99df5234b437ffb9fa0e69e99))
* **ai:** перенос конфигурации проекта в rulesync-канон ([10154bb](https://github.com/bim-ba/refract/commit/10154bbc5f6767ec39c5ad58bbb21a3863b4c17f))
* **claude:** drop retired bim-ba marketplace settings ([f352b23](https://github.com/bim-ba/refract/commit/f352b237862f27a0e520b519b44f4a4c9d330d10))
* **claude:** удалить настройки выведенного из эксплуатации маркетплейса bim-ba ([0d27a30](https://github.com/bim-ba/refract/commit/0d27a30d285af87fe7895d693334b5089dd49930))
* **gitignore:** ignore agent browser scratch ([c80eebc](https://github.com/bim-ba/refract/commit/c80eebcd6cca670f9730a73e0ef3b98ae77e54af))
* **rulesync:** drop the retired bim-ba plugins from the canon ([ed520d5](https://github.com/bim-ba/refract/commit/ed520d5aa4bd3c898c2530ec999e2e951dd9a32d))
* **rulesync:** drop the retired bim-ba plugins from the canon ([545f2aa](https://github.com/bim-ba/refract/commit/545f2aa4295cd84f62ee07ce4e1b904bee03b28d))
* **settings:** disable the clickhouse plugin in this project ([0e53013](https://github.com/bim-ba/refract/commit/0e5301397f923ccb63a4411e6a6c1b63dd5e892a))
* **settings:** stop re-enabling plugins that are off globally ([c4a6220](https://github.com/bim-ba/refract/commit/c4a62203b3926944ab9a3dc2796c4b5a21646944))
* **settings:** stop re-enabling plugins that are off globally ([dd724c5](https://github.com/bim-ba/refract/commit/dd724c57898361866d3bbaac9cc62e9d2435360a))

## [0.2.0](https://github.com/bim-ba/refract/compare/v0.1.0...v0.2.0) (2026-09-03)


### ⚠ BREAKING CHANGES

* regenerate example output as D (+ root-client glue); drop uplink goldens (L2 deferred)
* clear old procedural pipeline for the D rebuild

### Features

* add the frozen IR dataclasses (the language-neutral product) ([96cea76](https://github.com/bim-ba/refract/commit/96cea76772c51b59d8ec46703ed199b513223f40))
* add the pydantic spec loader (neutral YAML → typed IR) ([57224e3](https://github.com/bim-ba/refract/commit/57224e350d4406a9c5d99b177b51b68b1e749a9e))
* architecture redesign — form D public generator (neutral IR + generated glue) ([749dc27](https://github.com/bim-ba/refract/commit/749dc27768f6852109e4f26ba071b5c042692762))
* backend-driven Generator (plan/render/write/check + root-client glue) ([69570ff](https://github.com/bim-ba/refract/commit/69570ff7fe1a04c01c3d65355e05792867a23d3c))
* client emitter renders TypedModel body split (priorities create/edit) ([04b2319](https://github.com/bim-ba/refract/commit/04b2319b3704f4ee3c09f95d9e0930740b4fcb69))
* **emit:** Assembled-CLI option builder (flatten scalar + one-level ref body) ([e15725b](https://github.com/bim-ba/refract/commit/e15725b637b6dbcafe30cfdece7dd3320a41d254))
* **emit:** cli surface emits assembled write commands (body from flat options) ([1798734](https://github.com/bim-ba/refract/commit/1798734e42a04f2c84f09cb7eeb066a647985d9a))
* **emit:** discriminated-union field emits one Annotated[..., Field(discriminator=...)] ([1854368](https://github.com/bim-ba/refract/commit/1854368ad5bba99fcc4152e0ea998e3047fe28b4))
* **emit:** lower undiscriminated unions to PEP-604 A | B ([fe1fd64](https://github.com/bim-ba/refract/commit/fe1fd6486544812cc98216f5f20c914ca82bf2a4))
* **emit:** per-domain shared-models emission tier (ObjectMeta emitted once, imported cross-file) ([d09387b](https://github.com/bim-ba/refract/commit/d09387bedefbe2623c4d142bb2f1f60d24f42c5b))
* **emit:** resolvers emit -&gt; None for a bodyless (response_model=None) op ([5c47be4](https://github.com/bim-ba/refract/commit/5c47be40d45b6a1b5086f615fac25d9337b902f2))
* **emit:** scalar-format coercion via Annotated[..., BeforeValidator(...)] (int64, rfc2822) ([72becf3](https://github.com/bim-ba/refract/commit/72becf33210c3dfcb5443b5835de0e27ea6d955d))
* **emitters:** lazy [@backend](https://github.com/backend) registry ([8230ac7](https://github.com/bim-ba/refract/commit/8230ac75aa761dd80f68e59c3f0fcee158c0ca84))
* **emitters:** plugin contract - value objects + strategy ABCs + surface/domain emitters + backend ([3ff3052](https://github.com/bim-ba/refract/commit/3ff3052234d44bb8f12942e4dd51469a7b2c12e5))
* **emit:** tests emitter iterates all tests-bearing ops (multi-op, per-op constants) ([c93ec26](https://github.com/bim-ba/refract/commit/c93ec2687ed311ba91f70c94c419c9cf59b289fc))
* **example:** priorities create/edit gain real CLI facets (D5 proof) ([d842e65](https://github.com/bim-ba/refract/commit/d842e65e9f23ee3101f5b1081696389b4082258f))
* **examples:** add a GitHub API corpus example ([#29](https://github.com/bim-ba/refract/issues/29)) ([966377d](https://github.com/bim-ba/refract/commit/966377d450cb01cc1ef74b88cb29185d896bc9e8))
* gate generated surfaces on data presence; graduate priorities into examples/ ([6b05e3d](https://github.com/bim-ba/refract/commit/6b05e3de5448bd86345d8dc5b072cb53083fd14d))
* IR+loader — body registry (TypedModel), params, model-ref types ([6f9e315](https://github.com/bim-ba/refract/commit/6f9e3157f2e0c1ad10a1b269a5d0454bdb480e62))
* **ir:** add neutral discriminated type sum (NeutralType) ([27a3307](https://github.com/bim-ba/refract/commit/27a3307d6ba985eb66bb21492f08a49717a288f3))
* **ir:** AuthScheme union (header + multi_header) ([27874dc](https://github.com/bim-ba/refract/commit/27874dc41a87fb172d0687aa80c4cba8e5f317bd))
* **ir:** ClientConfig + Server ([b20866e](https://github.com/bim-ba/refract/commit/b20866e8485d8ef11f426f6e5f3e1cebb640c8a0))
* **ir:** re-export IR (types + model + auth + client) from refract.ir ([e6f3532](https://github.com/bim-ba/refract/commit/e6f3532c64a2bf9b579f6e4e8cf711bb0f6e1323))
* **ir:** ScalarType.format slot + loader wiring (format only on scalars) ([2e6539d](https://github.com/bim-ba/refract/commit/2e6539d66a7f4b4946014c0247aa9e79bc1c390a))
* **ir:** UnionType neutral-type node (discriminated + undiscriminated) ([9426b45](https://github.com/bim-ba/refract/commit/9426b4543347924697049373221c7afdb5541192))
* mcp emitter renders multi-op writes, typed bodies, unguarded tools ([b00132d](https://github.com/bim-ba/refract/commit/b00132dda9c3b8ea4c61b8a1839487c5cdf87f99))
* models emitter — Field metadata, model-ref fields, RootModel-no-root ([0a3d5ea](https://github.com/bim-ba/refract/commit/0a3d5ea22cabeec83ad4947d9a9eb5b1fe61f0a0))
* python cli+mcp emitters (byte-identical to ycli tracker/me) ([be90e0f](https://github.com/bim-ba/refract/commit/be90e0f7939a7d701ef28265627ff096e487087c))
* python models+client emitters (byte-identical to ycli tracker/me) ([e6f1018](https://github.com/bim-ba/refract/commit/e6f1018b5a7d86b623cfb3f1494504d595cd2375))
* python tests emitter (strategy-driven auto-suite, byte-identical test_me.py) ([1afe577](https://github.com/bim-ba/refract/commit/1afe5779c3233b6156220fd1aceecb47ea3714f1))
* **python:** _requests surface (D request builders) ([7456ce4](https://github.com/bim-ba/refract/commit/7456ce4d1930bc8e5f121f926e10ec383749ee7e))
* **python:** [@backend](https://github.com/backend)('python') composition (+ root_client domain surface) ([76846f3](https://github.com/bim-ba/refract/commit/76846f3ce7de5bee68be57844e3ec7ca81ce5742))
* **python:** base _module.jinja skeleton template ([99210fc](https://github.com/bim-ba/refract/commit/99210fce90cba783cfa26618984441270fc6d290))
* **python:** cli surface ([a50c01b](https://github.com/bim-ba/refract/commit/a50c01b099588ce1ec87383e5a66d071977e5da5))
* **python:** client surface (D thin sugar) ([c9c7b85](https://github.com/bim-ba/refract/commit/c9c7b85b49c8a23f68349c8b0484086558a3e253))
* **python:** Jinja Environment (StrictUndefined, trim_blocks, PackageLoader) ([54b731a](https://github.com/bim-ba/refract/commit/54b731ac86b7fc043ec2047a622ce58c494ab8d1))
* **python:** mcp surface ([c085414](https://github.com/bim-ba/refract/commit/c085414e7bd8be832ee28353bd0bd6a7562289ca))
* **python:** models surface ([051f508](https://github.com/bim-ba/refract/commit/051f5084e8ad7fdc1b87f943df265c30a94760d1))
* **python:** package __init__ surface ([434e16d](https://github.com/bim-ba/refract/commit/434e16d24e6927b273308a562a0510b17d6d37fb))
* **python:** PythonDocstrings (ports render_doc to a strategy) ([e24508e](https://github.com/bim-ba/refract/commit/e24508e1eb5599ae4149c3bab518c8198e5a6e68))
* **python:** PythonLayout (surface-&gt;path) ([f4b5bb3](https://github.com/bim-ba/refract/commit/f4b5bb3dd0ff9be84b36d34415c0b8cfcec58596))
* **python:** PythonNaming (kills _SHADOWED_NAMES global + merges 3 *_class helpers) ([ed5918e](https://github.com/bim-ba/refract/commit/ed5918e9ae84cb962b21f6faab21f53f3023fe25))
* **python:** PythonTypeMapper (lowering leaves the loader, gains list/map + assert_never) ([127a7b2](https://github.com/bim-ba/refract/commit/127a7b271b362bf07420564477a0389b9e1fc6b3))
* **python:** RuffFormatter (import-sort + format, two stdin passes) ([bbfeac1](https://github.com/bim-ba/refract/commit/bbfeac136662a60c1a650325c664cbe586d568a9))
* **python:** shared view base + resolve helpers (imports, signature, indent) ([8004912](https://github.com/bim-ba/refract/commit/80049123dcc2e9232f469ca2f43a7e6ce530c1ca))
* **python:** tests surface ([e1b5210](https://github.com/bim-ba/refract/commit/e1b52103704910f0489767a9e99c9947009672d3))
* read __version__ from installed package metadata ([c5001b4](https://github.com/bim-ba/refract/commit/c5001b4d04726c6893e6e9aa68270ac7010f57d1))
* refract generate CLI + --check drift gate; me renders byte-identical end-to-end ([a24a895](https://github.com/bim-ba/refract/commit/a24a895549cdd65b9ffa994267114ad14e499c08))
* regenerate example output as D (+ root-client glue); drop uplink goldens (L2 deferred) ([74648c7](https://github.com/bim-ba/refract/commit/74648c7d9d58bf58320256a0b1d4d21c5901c1d8))
* **resolve:** shadow-guard param identifiers while preserving wire names ([af09f3e](https://github.com/bim-ba/refract/commit/af09f3e2c753e6a9b00e0d3b9a9f9b40c4f0ae2a))
* **runtime:** D reference runtime - Request[T] + Session.send + Resource base ([397d0e9](https://github.com/bim-ba/refract/commit/397d0e91c928163a03c89aec124531c6cce3e327))
* **runtime:** httpx.Auth mechanisms - HeaderAuth + MultiHeaderAuth ([b39435b](https://github.com/bim-ba/refract/commit/b39435b2b801d3fe657cd9f500dc7b31c223c91b))
* **runtime:** Session.send returns None for a bodyless (response_model=None) request ([2e01b70](https://github.com/bim-ba/refract/commit/2e01b7071ca2bd4a2d869534e0b7ea8e5e7921b2))
* **spec:** first-2xx response selection + optional bodyless response model ([ed00c56](https://github.com/bim-ba/refract/commit/ed00c5620ef76c508f35ae4cab7af4e9d8a138d4))
* **spec:** input schema nodes (resource.yaml + client.yaml) decomposed from loader god-file ([2188c78](https://github.com/bim-ba/refract/commit/2188c78ec5f4aceade770131aa26425da8f82d42))
* **spec:** neutral-type string parser (replaces _lower_type) ([8fc9333](https://github.com/bim-ba/refract/commit/8fc9333814bda7044d3fdcfa90d7ef6caccfd09b))
* **spec:** re-export SpecLoader; add client_config fixture ([604bbcb](https://github.com/bim-ba/refract/commit/604bbcbc55cc0f0d55d0b35fc8e2a3d46a08c1d1))
* **spec:** shared _models.yaml + cross-file ref resolution (local-first, fail-loud on collision) ([a977262](https://github.com/bim-ba/refract/commit/a9772620f78ca914d6958ad3fc1ea461d0dca55f))
* **spec:** single structured oneof node for discriminated + undiscriminated unions (Variant 2) ([7b77cc9](https://github.com/bim-ba/refract/commit/7b77cc94c8c755f7144454c42c565ae650929567))
* **spec:** SpecLoader loads neutral IR + client config (base_url -&gt; client.yaml) ([aff7837](https://github.com/bim-ba/refract/commit/aff783730c3d147cd8cba5a457807009d9e58af1))
* **spec:** synthesize Literal[tag] discriminator fields on union variants (no hand-authoring) ([0419075](https://github.com/bim-ba/refract/commit/04190753978d5cc3811b43bc826d3487631082f9))
* **surfaces:** root_client glue (DomainEmitter) ([734991b](https://github.com/bim-ba/refract/commit/734991bab32ee06313fa4884fbeab7c91197a39f))
* Typer CLI wired to Generator; locates client.yaml; entry point refract.cli:app ([c57c138](https://github.com/bim-ba/refract/commit/c57c138de721a0abf484d2f6739825df3a151d6e))


### Bug Fixes

* **cli:** partition write-command params so required precedes defaulted ([ce2dd94](https://github.com/bim-ba/refract/commit/ce2dd94f1a1908d62425dc80a53036222aca406f))
* **emit:** _assembled_options rejects unsupported shape before resolving nested refs ([219fa6e](https://github.com/bim-ba/refract/commit/219fa6ee0a7501d43b496825979ddc702fffe40b))
* **emit:** body-model ref-walk fails loud with SpecError, not KeyError (C4) ([8dd008a](https://github.com/bim-ba/refract/commit/8dd008ac477a3a645266082ffb41f5ccb4228411))
* **emit:** coerced field respects optional (no forced `= None`) ([f6754f4](https://github.com/bim-ba/refract/commit/f6754f4fd6a4feef1174578e4daf5947e856f485))
* **emit:** optional discriminated-union field is omittable (C3) ([b1f659b](https://github.com/bim-ba/refract/commit/b1f659bd53311f0473931fc94f4ea9d51174201c))
* **emit:** recursive body-model ref-walk for test imports (list/map/union at any depth) ([38ba873](https://github.com/bim-ba/refract/commit/38ba8737223e9f25b7d2f6141a74d43486f35695))
* **emit:** required description-less field omits `= None` default ([00a5530](https://github.com/bim-ba/refract/commit/00a5530b54a87d68c8ace0564fe0812ec3d1458c))
* **emit:** route shared-model imports; reject shared as body/response (C2) ([aeb503e](https://github.com/bim-ba/refract/commit/aeb503e9fa6fc9b938e716602b3e78f6fea43b25))
* **emit:** shared ref nested in list/map/union is imported (C1) ([27ca8ba](https://github.com/bim-ba/refract/commit/27ca8baf5417d1bb53355a03274541f95c39589b))
* **emitters:** EmitContext.config default; precise frozen-test assertion; UnknownBackend-&gt;UnknownBackendError ([61f1d54](https://github.com/bim-ba/refract/commit/61f1d54fdbe8275feaf163698895a8bc25aacbf2))
* **emitters:** подставлять значения пути в mock-URL сгенерированных тестов ([#34](https://github.com/bim-ba/refract/issues/34)) ([9e446e4](https://github.com/bim-ba/refract/commit/9e446e4935acfdd999a94e105819c81a33085f9f))
* **emit:** uniform fail-loud model resolution; absolutize cli shared import (final-review Minors) ([6b2ca4c](https://github.com/bim-ba/refract/commit/6b2ca4ccaea6966b432c749e67b3099f18eafbb5))
* **ir:** re-export UnionType/LiteralType from refract.ir public surface ([5cccf28](https://github.com/bim-ba/refract/commit/5cccf283b8e737d1c12bf4c9bc244bf970fd358d))
* **loader:** reject optional/defaulted path param at the boundary (I2) ([de2d706](https://github.com/bim-ba/refract/commit/de2d70690f336368c0f860c3c21839089038deb8))
* **plan:** _read_mapping catches OSError -&gt; SpecError (missing/unreadable spec file) ([7a9a6b6](https://github.com/bim-ba/refract/commit/7a9a6b605a7c221bb97c20e1d497bd4fc6dd4a4c))
* **plan:** _requests resolver fails loud (raise) on missing response_model, not assert ([6360ac2](https://github.com/bim-ba/refract/commit/6360ac284aa8903629d32f031788ef3161fba831))
* **plan:** 9.2 L3 HeaderAuth template placeholder matches input name (token) ([052f837](https://github.com/bim-ba/refract/commit/052f8375330c085a747891859bd6bef4be05fe3e))
* **plan:** align auth-input name to oauth_token in Phase 2 tests (matches client.yaml + root-client) ([1033294](https://github.com/bim-ba/refract/commit/1033294aa302c0ca4682f85320f6b9f1378d0ca6))
* **plan:** EmitContext.config default in Task 3.1 body (§C desync); FrozenInstanceError test; UnknownBackend-&gt;UnknownBackendError ([7306e4d](https://github.com/bim-ba/refract/commit/7306e4def7e0408d391c841aff922fd5b2c12a8d))
* **plan:** models resolver guards field iteration against RootListModel (no .fields) ([9daed22](https://github.com/bim-ba/refract/commit/9daed226672ec9d0f2b999ab35b9616f1a5dba3c))
* **plan:** RootClientEmitter -&gt; RootClientSurface (match the class Task 7.8 built) ([94ebf0c](https://github.com/bim-ba/refract/commit/94ebf0cd2dff20ea8c42b2393c473c3bfb2aa7c1))
* **resolve:** emit _PAYLOAD_&lt;op&gt; for any non-guard test case (C1) ([3c469b9](https://github.com/bim-ba/refract/commit/3c469b9e9316d2124d3877b27a38e53c0dff6a9a))
* **resolve:** exhaustive assembled-options match, dup-name guard, fail-loud narrowing ([120b229](https://github.com/bim-ba/refract/commit/120b2292892bd5c3a3cf36b73aa9e26f38bfa149))
* **resolve:** fail loud on body-option vs path/query param collision (I1) ([43203a5](https://github.com/bim-ba/refract/commit/43203a5ac7857800d41f6cdf2b034d07bf97cb4d))
* **resolve:** stop advertising the unwired handler: escape in errors (A1) ([0be2a2c](https://github.com/bim-ba/refract/commit/0be2a2cdc3a31577ca11945c4562bc615427342e))
* **runtime:** bound Session TypeVar + Generator auth_flow (drop ty:ignores) ([d136600](https://github.com/bim-ba/refract/commit/d1366003e2af8ecdf7dc96742c725e6e84f3314b))
* **spec:** _read_mapping maps OSError to SpecError (bad --client path exits 2) ([b084088](https://github.com/bim-ba/refract/commit/b084088cf44ab229b1c18eeebaf0101b59fdd179))
* **spec:** deduplicate synthesized discriminator tags across shared variant sets ([#10](https://github.com/bim-ba/refract/issues/10)) ([1710179](https://github.com/bim-ba/refract/commit/1710179c96d0ea5c8314c203d27e7777868b8727))
* **spec:** reject dump, enum and deprecated instead of silently ignoring them ([#28](https://github.com/bim-ba/refract/issues/28)) ([6c22c52](https://github.com/bim-ba/refract/commit/6c22c52d6650f761b32c066e03cc7596f4cdb6ba))
* **spec:** validate path placeholders against declared path parameters ([#11](https://github.com/bim-ba/refract/issues/11)) ([79e499b](https://github.com/bim-ba/refract/commit/79e499b0b545a5092a648b4858b21a4d8e1f6f47))
* **ty:** exclude scripts/ from ty check (standalone PEP-723 tooling) ([27b9596](https://github.com/bim-ba/refract/commit/27b9596fb8a402135a026589e432fbec0bca7ef6))


### Refactoring

* clear old procedural pipeline for the D rebuild ([544c4f9](https://github.com/bim-ba/refract/commit/544c4f97703f14e65e5e9c1cab7abba7d86554d3))
* collapse emitter boilerplate and loader transcription (no output change) ([#37](https://github.com/bim-ba/refract/issues/37)) ([7342f41](https://github.com/bim-ba/refract/commit/7342f4174c7c8bf7f74cb81af3ff2d3739a83ced))
* **emit:** split resolve.py into a per-surface resolve/ package (A3) ([06bbf47](https://github.com/bim-ba/refract/commit/06bbf4797e3be0ff0f690d562903ad18206cac28))
* **ir:** frozen pydantic IR carrying NeutralType (Model union, Safety/TestKind) ([f6fc0b0](https://github.com/bim-ba/refract/commit/f6fc0b03cff6d005692f444f74f3e0e9549fafe8))
* locate SpecError on cross-file spec errors; exhaustive test dispatch; fail-loud guards; comment sweep ([9a59f73](https://github.com/bim-ba/refract/commit/9a59f734d37319e6c057f90ffcfa7b5436f9e5e2))
* move package to src/ layout ([0bd6842](https://github.com/bim-ba/refract/commit/0bd684232eb0b4dafbf0e0ebe55b35a538165a11))
* **naming:** batch A - remove Python-isms and false friends from neutral names ([917be54](https://github.com/bim-ba/refract/commit/917be540f915e427509e43287a3b9d9eba97dc2a))
* **naming:** партия A — убрать Python-измы и false friends из нейтральных имён ([84b240e](https://github.com/bim-ba/refract/commit/84b240e6e8ad18dd16c7c24649dcdfb5468c5116))
* **plan:** bound Session TypeVar to BaseModel; auth_flow returns Generator (remove ty:ignores) ([ab30588](https://github.com/bim-ba/refract/commit/ab30588924e11ce96f01c54561fb9e0e5cd00f9f))
* **plan:** rename TypeMapper param type-&gt;neutral_type (avoid builtin shadow / A002) ([d424c1d](https://github.com/bim-ba/refract/commit/d424c1ddc7f01f2581d00c27067fc28168c0463e))
* **resolve:** extract signature_and_call collector (rule-of-three: requests/client/mcp) ([961d654](https://github.com/bim-ba/refract/commit/961d654eea7ebed3968e78d05e32b29c219887d9))
* stage in-development priorities spec in tests/fixtures (not globbed) until its emitters land ([353a027](https://github.com/bim-ba/refract/commit/353a0272627e1635ed7412ac1035c7ce8c0aab40))


### Documentation

* add CLAUDE.md onboarding + roadmap + transfer design research ([6d911f5](https://github.com/bim-ba/refract/commit/6d911f5df3458e26e166efc4dc8fa20c8270f360))
* add the fork logo and a VHS demo ([#26](https://github.com/bim-ba/refract/issues/26)) ([6f83c80](https://github.com/bim-ba/refract/commit/6f83c803606223155e334d9d6ccd7e27637851cf))
* adding-a-language checklist (DX) ([b31fb17](https://github.com/bim-ba/refract/commit/b31fb17708999e4dc6b4cc7a019b216d7457bb92))
* architecture redesign spec + implementation plan ([582b848](https://github.com/bim-ba/refract/commit/582b84831fe73c5c728f8053dd3eccc56fb76a11))
* **design:** codify the SDK-core layering and the curated-MCP stance ([#27](https://github.com/bim-ba/refract/issues/27)) ([f7b8961](https://github.com/bim-ba/refract/commit/f7b89612c2d9d2143555767b6685bfe27f9a2029))
* **plan:** clarify verbatim=semantic equality (UP007); anglicize Server docstring ([7cd016f](https://github.com/bim-ba/refract/commit/7cd016f6615e26bf9247cce46404203df3124f7e))
* **plan:** forbid Russian + plan-section refs in emitted/test code comments ([dc6b5f0](https://github.com/bim-ba/refract/commit/dc6b5f057d4b9a851227f19a932098f390066ae5))
* **plan:** P0 debt-zero implementation plan (D1-D5, TDD, 10 tasks) ([07acfa0](https://github.com/bim-ba/refract/commit/07acfa0d9ad25ff1744eb07418c77e4e989c38f5))
* rewrite the README with structure, quick start and a spec tour ([#13](https://github.com/bim-ba/refract/issues/13)) ([c26c424](https://github.com/bim-ba/refract/commit/c26c424f0d6a29d906cbec15702f365c2ee339f1))
* **roadmap:** retire the stale F2 row and the dead research/ reference ([#25](https://github.com/bim-ba/refract/issues/25)) ([6b8bb7f](https://github.com/bim-ba/refract/commit/6b8bb7f4aeef2acd1e2626dce52bebde6baca2ca))
* **spec:** diversity-axes + debt-zero milestone design (14-API-anchored) ([e232fac](https://github.com/bim-ba/refract/commit/e232fac69b22d837647f34ed40c5ca1792fdc284))
* **status:** add stream context and group the waiting list by stream ([#42](https://github.com/bim-ba/refract/issues/42)) ([3498220](https://github.com/bim-ba/refract/commit/349822054ced20d878b7d019b73164bf48a121e4))
* **status:** add the dossier-page spec beside the status one ([#40](https://github.com/bim-ba/refract/issues/40)) ([c48303e](https://github.com/bim-ba/refract/commit/c48303e6f80e55c7182b9cac27eb19e694219c8e))
* **status:** add the status-page spec and point the roadmap at it ([#39](https://github.com/bim-ba/refract/issues/39)) ([4673089](https://github.com/bim-ba/refract/commit/4673089f0978956944fdf57f5231d4321bfff78b))
* **status:** refresh the dossier spec with code sections ([#41](https://github.com/bim-ba/refract/issues/41)) ([8b08827](https://github.com/bim-ba/refract/commit/8b08827546b8c9ec0783ee435158e90843332ca1))


### Chores

* add .mcp.example.json (secrets moved to ~/.secrets/mcp.env) ([1f54cba](https://github.com/bim-ba/refract/commit/1f54cba6ea3c681b4dd61ae9feeda1e8e2eeb84d))
* **ai:** changed output styile to learning ([21dc0d0](https://github.com/bim-ba/refract/commit/21dc0d0aee3ce684e2324014d4cfb848a3438dfa))
* **ai:** updated AI env ([9289dc5](https://github.com/bim-ba/refract/commit/9289dc56ca193d0ac9cd98ef09b17e6cd349e392))
* **ci:** add release-please for versioning, changelog and GitHub Releases ([#14](https://github.com/bim-ba/refract/issues/14)) ([b1623a2](https://github.com/bim-ba/refract/commit/b1623a21fa544af9c70551ca882dc0a76ec4d056))
* **claude:** autoUpdate on every marketplace, fix inert declarations ([6604123](https://github.com/bim-ba/refract/commit/660412398b61a67ba49e12bad092f0696610d695))
* **claude:** единое состояние конфигурации плагинов ([21d73e6](https://github.com/bim-ba/refract/commit/21d73e6abf612a014adce06424ed78a994a05e04))
* **docs:** milestone plans drafted ([b4ac1cf](https://github.com/bim-ba/refract/commit/b4ac1cfb94c4d97c148a046d004498e6b8afa610))
* drop the retired parallel plugin from settings ([b7553f3](https://github.com/bim-ba/refract/commit/b7553f32acffdcaa518b23aa8228eea2c44bc7eb))
* guard the Codex config with a tracked ignore rule ([8e42155](https://github.com/bim-ba/refract/commit/8e421552f50fca2a8d69de3275be8e47a1b1335f))
* **marketplace:** follow the ai marketplace to bim-ba-ai/marketplace ([9b94df3](https://github.com/bim-ba/refract/commit/9b94df32094b56638fa4779180a15aa6dba1d706))
* move research notes to gitignored artifacts/ ([5be4e43](https://github.com/bim-ba/refract/commit/5be4e4382a271ff5de931bc455d40ca9506bb034))
* **plugins:** enable the five bim-ba plugins after the split ([e517968](https://github.com/bim-ba/refract/commit/e5179682eda1bd3ec3b74ac59e34d33cb377e6e8))
* **plugins:** follow the ai marketplace to bim-ba/ai as core@bim-ba ([f5bd918](https://github.com/bim-ba/refract/commit/f5bd91836db9d5688b8038cfcdce1d8c048ec0e8))
* refresh roadmap, scaffold drift-log ([#12](https://github.com/bim-ba/refract/issues/12)) ([6edd827](https://github.com/bim-ba/refract/commit/6edd827067fc503db696d36dd15b966f4338a7e8))
* remove the empty CLAUDE.md template ([#9](https://github.com/bim-ba/refract/issues/9)) ([3abe517](https://github.com/bim-ba/refract/commit/3abe5172995ea34683284efb01e48b1629f255bf))
* **research:** vendor external-API doc store (references/) + reproducible fetcher ([c3bf3d7](https://github.com/bim-ba/refract/commit/c3bf3d73ff1c4ce231f194e0d89704e19f800bba))
* scaffold refract (MIT, uv, ruff≡ycli, CI matrix, design.md) ([dddd13d](https://github.com/bim-ba/refract/commit/dddd13d67f7e493a3d846ece7eabbb173d941fd9))
* **spec:** English-only comments; cover root_list item guard ([8e1365d](https://github.com/bim-ba/refract/commit/8e1365dec0ae781e46d59965188a3a96ede92f62))


### Reverts

* drop .mcp.example.json (secrets stay hardcoded in gitignored .mcp.json) ([53e7c42](https://github.com/bim-ba/refract/commit/53e7c42656cd97d803215d5efde201a483c18e6f))
