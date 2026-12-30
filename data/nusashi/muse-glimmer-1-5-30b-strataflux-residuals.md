# nusashi/Muse-Glimmer-1.5-30B-StrataFlux-Residuals

## Resumen

Muse-Glimmer-1.5-30B-StrataFlux-Residuals es un repositorio de parches residuales en formato GGUF y perfiles dinamicos `.sfp` para el modelo base Muse-Glimmer-1.5-30B de Meta Superintelligence Labs. No contiene pesos completos del modelo, sino sidecars cuantizados de forma variable que se aplican sobre un GGUF base concreto (`Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf`) mediante el runtime `llama.cpp-StrataFlux`, un fork de llama.cpp con soporte CUDA para parches residuales y decodificacion especulativa DFlash-2.

El objetivo es recuperar calidad de inferencia perdida por la cuantizacion agresiva IQ2_XS sin cargar el modelo completo en precision superior: el parche `rco8g` (8.191,40 MiB, 312 tensores) recupera el 79,0 % del gap de NLL entre el base IQ2_XS y un `UD-Q4_K_XL`, mientras que `rco4g` (4.093,19 MiB, 154 tensores) recupera el 50,1 %. Ambos se aplican con alineacion de 4096 bytes y seleccion dinamica de capas en VRAM (Tier 0) controlada por perfiles `.sfp`.

Es relevante porque permite ejecutar un modelo de ~10.640 millones de parametros efectivos en GPUs consumer de 16 GB (RTX 5060 Ti) con velocidades de 56-93 tok/s en generacion de codigo, un compromiso inusual entre huella de memoria y fidelidad al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun el ecosistema llama.cpp; no se detalla en la informacion) |
| Parametros totales | 10.642.784.256 (metadatos del Hub para el checkpoint base referenciado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens verificados en las mediciones del autor (no se declara maximo oficial) |
| Tipos de cuantizacion | Base IQ2_XS; parches residuales con qtypes variables entre BF16 e IQ2_XS; drafter DFlash-2 en INT4-Q4_K; KV cache q8_0 |
| Idiomas soportados | no disponible (las pruebas del autor incluyen generacion en japones, `jp_essay`) |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | GGUF (parches residuales y perfiles `.sfp`, `strataflux.profile.v1`) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: distribuye parches residuales cuantizados de forma variable y alineados a 4096 bytes, calculados sobre los pesos exactos de `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf`. Cada parche contiene 312 tensores (`rco8g`) o 154 tensores (`rco4g`) que se aplican en tiempo de inferencia a traves de `llama.cpp-StrataFlux`, un fork con soporte CUDA que gestiona un presupuesto de VRAM para el Tier 0 (512 MiB en la configuracion recomendada), seleccion dinamica de capas y un mecanismo de "Disagreement Gate" con umbrales configurables (`--residual-gate-threshold 0.065`, `--residual-gate-disagree-margin 0.50`, `--residual-gate-draft-prob`).

El sistema se apoya en decodificacion especulativa mediante el drafter DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`) con `--spec-type draft-dflash2,ngram-cache` y hasta 15 tokens de borrador. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base empleo RLHF o DPO. Los perfiles `.sfp` (56,96 KiB para `rco8g` multi-dominio; 28,39 KiB para `rco4g`) codifican la politica de seleccion de Tier 0 por dominio.

## Capacidades

- Generacion de texto y codigo: las mediciones del autor cubren tareas de generacion de codigo (`code`) y redaccion en japones (`jp_essay`).
- Decodificacion especulativa con drafter DFlash-2 y cache de n-gramas, con velocidad configurable segun el umbral `--residual-gate-draft-prob` (0,50 frente a 0,70 para priorizar velocidad).
- Aplicacion de parches residuales con presupuesto de VRAM acotado y seleccion dinamica de capas (Tier 0 always-on).
- Soporte de cuantizacion de KV cache (`-ctk q8_0 -ctv q8_0`) para contexto extendido.
- Capacidades multilingues: no disponibles como lista oficial; hay evidencia de generacion en japones en las pruebas.
- Tool calling, function calling, modo agente, vision, audio y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en GPU consumer de 16 GB: con `rco8g` y `dp=0.70` el sistema alcanza 93,24 tok/s en la tarea `code` sobre una RTX 5060 Ti, lo que permite usar un modelo de ~10,6 mil millones de parametros en equipos de escritorio sin GPU de datacenter.
- Redaccion de textos largos en japones: la configuracion con `rco8g` mantiene 16,33 tok/s en `jp_essay` a 2048 tokens de contexto y 12,21 tok/s a 8192, adecuado para asistentes de escritura interactivos.
- Despliegue con restriccion severa de RAM del sistema: la variante `rco4g` reduce el consumo de RAM del sistema de ~8 GiB a ~4 GiB con una recuperacion del 50,1 % del gap de NLL, util en portatiles o contenedores con memoria limitada.
- Servidor local de inferencia via `llama-server`: el repositorio incluye la linea de comandos completa con flags de parche residual, perfil `.sfp` y gate, lista para integrarse en un endpoint HTTP compatible con la API de llama.cpp.
- Evaluacion comparativa de cuantizaciones: los datos de NLL sobre `panel_eval.txt` (2040 tokens) permiten medir el compromiso calidad/velocidad entre IQ2_XS con parche, IQ3_S y UD-Q4_K_XL.
- Pipelines de generacion asistida en entornos Windows WDDM: el autor reporta un delta de memoria compartida de 4,18 MiB a 8192 tokens de contexto con 52/52 capas en VRAM, lo que valida el despliegue en estaciones de trabajo con escritorio activo.
- Prototipado de tecnicas de cuantizacion residual: los perfiles `.sfp` y el formato de parche documentado sirven como referencia para investigadores que quieran reproducir o extender el esquema `strataflux.profile.v1`.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5060 Ti 16 GB (fase 6B), `n_ctx=2048`, `-ctk q8_0 -ctv q8_0`, `n_predict=128`, `temperature=0.0`:

| Configuracion | `code` (tok/s) | `jp_essay` (tok/s) | NLL en `panel_eval` (2040 tok) |
|---|---|---|---|
| Base (`IQ2_XS`) | no disponible | no disponible | 1,328929 |
| StrataFlux Phase 6 (`rco8g`, `dp=0.50`) | 56,38 | 16,33 | 1,194961 (79,0 % de recuperacion) |
| StrataFlux Phase 6 (`rco8g`, `dp=0.70`) | 93,24 | 13,61 | 1,194961 (79,0 % de recuperacion) |
| `GSQ-RCO IQ3_S` + DFlash-2 (40/52) | 26,82 | 6,35 | 1,198422 (76,9 % de recuperacion) |
| `UD-Q4_K_XL` + DFlash-2 (32/52) | 17,27 | 3,95 | 1,159319 (100,0 % de recuperacion) |
| `UD-Q4_K_XL` standalone (38/52) | 4,67 | 4,65 | 1,159319 (100,0 % de recuperacion) |

A `n_ctx=8192` con `-ctk q8_0 -ctv q8_0`, StrataFlux Phase 6 (`dp=0.50`) mantuvo 52/52 capas en VRAM a 55,98 tok/s (`code`) y 12,21 tok/s (`jp_essay`), con un delta de memoria compartida WDDM de 4,18 MiB (resultado `PASS`).

## Requisitos de hardware

- VRAM pico medida: 13.763-13.910 MiB con base IQ2_XS + DFlash-2 + Tier 0 de 512 MiB, para `n_ctx` entre 2048 y 8192. Cabe en GPUs de 16 GB con margen moderado.
- GPU recomendada segun las mediciones: RTX 5060 Ti 16 GB. No se han publicado mediciones para A100, H100 ni otras GPUs; el runtime requiere CUDA y compilacion con `-DGGML_CUDA=ON`.
- RAM del sistema: ~8 GiB con `rco8g`; ~4 GiB con `rco4g`.
- Despliegue: exclusivamente mediante `llama-server` de `llama.cpp-StrataFlux` (fork MIT). No hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp upstream.
- Componentes obligatorios que el usuario debe descargar por separado: GGUF base IQ2_XS (SHA-256 `06ad2611...`), drafter DFlash-2 INT4-Q4_K (SHA-256 `f60ab6de...`) y CUDA Toolkit.
- Throughput medido: 56,38-93,24 tok/s en `code` y 13,61-16,33 tok/s en `jp_essay` a 2048 tokens de contexto; 55,98 y 12,21 tok/s respectivamente a 8192.
- Latencia: no disponible.

## Comparativa con modelos similares

| Configuracion | Cuantizacion | NLL `panel_eval` | `code` (tok/s) | Recuperacion del gap |
|---|---|---|---|---|
| Base IQ2_XS | IQ2_XS | 1,328929 | no disponible | 0 % |
| Base + parche `rco4g` | IQ2_XS + residual | no disponible | no disponible | 50,1 % |
| Base + parche `rco8g` | IQ2_XS + residual | 1,194961 | 56,38-93,24 | 79,0 % |
| GSQ-RCO IQ3_S + DFlash-2 | IQ3_S | 1,198422 | 26,82 | 76,9 % |
| UD-Q4_K_XL + DFlash-2 | Q4_K_XL | 1,159319 | 17,27 | 100,0 % |
| UD-Q4_K_XL standalone | Q4_K_XL | 1,159319 | 4,67 | 100,0 % |

La comparativa se limita a variantes de cuantizacion del mismo modelo base; no se dispone de datos frente a modelos de otros autores con parametros o contexto comparables.

## Limitaciones y advertencias

- El repositorio contiene solo sidecars: sin el GGUF base exacto, el drafter DFlash-2 y el runtime `llama.cpp-StrataFlux` compilado con CUDA, los archivos no son utilizables.
- Los parches residuales estan ligados a los pesos exactos del base `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf`; emparejarlos con otra cuantizacion o checkpoint invalida los resultados.
- El margen de VRAM en GPUs de 16 GB es ajustado (13,8-13,9 GiB pico); en Windows con WDDM y cargas de escritorio pesadas puede haber presion de memoria compartida.
- El runtime es un fork mantenido por el autor, con licencia MIT distinta a la del modelo; no forma parte de llama.cpp upstream y su soporte a largo plazo no esta garantizado.
- No hay informacion sobre sesgos, tasas de alucinacion, idiomas oficialmente soportados ni evaluaciones de seguridad del modelo base.
- Uso comercial permitido por Apache 2.0, pero sujeto al `USAGE_POLICY.md` del modelo base de Meta Superintelligence Labs.
- Los benchmarks proceden de una unica GPU y un unico conjunto de evaluacion (`panel_eval.txt`, 2040 tokens); no hay validacion independiente.
- El repositorio tiene 197 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nusashi/Muse-Glimmer-1.5-30B-StrataFlux-Residuals
- Runtime llama.cpp-StrataFlux: https://github.com/nusashi/llama.cpp-StrataFlux
- GGUF base IQ2_XS: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
- Modelo base referenciado: meta-models/Muse-Glimmer-1.5-30B (sin URL directa en la informacion proporcionada)
