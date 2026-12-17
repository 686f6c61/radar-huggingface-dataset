# rkcth/Qwen4-35B-A3B-Radiance-IQ8R

## Resumen

Qwen4-35B-A3B-Radiance-IQ8R es una cuantizacion INT8 W8A8 del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario rkcth bajo licencia Apache 2.0. El modelo original es un transformer hibrido de 40 capas que combina Gated DeltaNet y QSA (atención lineal y cuadrática) con 256 expertos enrutados y top-8 activos, diseno pensado para mantener un rendimiento alto con un coste de activacion reducido.

La cuantizacion emplea la receta Hadamard-rotated W8A8 INT8 de Radiance (`codes=i8 group=128 scale=bf16 transform=fwht128 clamp=sym rule=search`) aplicada directamente sobre el checkpoint BF16, preservando en BF16 las proyecciones sensibles (HyperConn mixers, claves/valores de la tabla PLE n-gram y la torre de vision). El resultado se distribuye en contenedores nativos `.rad` para el runtime Radiance v2.5.0+, con dos variantes: una con DFlash2 (decodificacion especulativa) y otra con MTP nativo.

Su relevancia practica radica en que reduce el peso en GPU a aproximadamente 36,2-36,6 GiB (unos 18,1-18,3 GiB por tarjeta con `tp: 2`), permitiendo ejecutar un MoE de 35B con contexto nativo de 1M en dos GPU AMD Radeon AI PRO R9700 con un impacto medido en calidad muy bajo (KL medio de 0,01554 frente a BF16, con un 95,38% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 40 capas 3:1 Gated DeltaNet + QSA, 256 expertos enrutados top-8, HyperConn (`hc_count=4`), PLE n-gram table, torre de vision BF16 |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B, segun nombre del modelo base) |
| Longitud de contexto | 1M nativo (configuracion recomendada en el ejemplo: `max-model-len: 131072`) |
| Tipos de cuantizacion | W8A8 INT8 con rotacion Hadamard (`fwht128`), grupo 128, escala BF16, clamp simetrico; PLE n-gram en E4M3 con escala exacta `5.126953125e-3`; HyperConn mixers, proyecciones PLE y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores nativos Radiance `.rad` (`qwen4-35b-a3b-iq8r-df2.rad` y `qwen4-35b-a3b-iq8r.rad`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida de 40 capas con una proporcion 3:1 entre Gated DeltaNet (atencion lineal) y QSA (atencion cuadratica), 256 expertos enrutados con top-8 activos, HyperConn con `hc_count=4`, una tabla PLE n-gram y una torre de vision en BF16. Esta combinacion busca escalar el contexto hasta 1M tokens manteniendo un coste de computo por token moderado gracias a la activacion dispersa de expertos.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La version publicada en este repositorio es una cuantizacion directa desde el checkpoint BF16 de Qwen/Qwen4-35B-A3B usando la receta Radiance IQ8R, con evaluacion de divergencia KL frente al modelo sin cuantizar sobre 77 documentos multi-dominio y 64.761 posiciones de tokens. Se preservan en BF16 las proyecciones sensibles (mixers HyperConn, `ple_key`/`ple_value` y torre de vision) y se aplica una escala exacta mas ajustada a la tabla PLE n-gram. El contenedor recomendado integra el draft model RadixArk/Qwen4-35B-A3B-Dflash2 (`block_size=8`, `max_spec=7`) para decodificacion especulativa; la variante alternativa usa el bloque MTP nativo con cabeza draft `u2`.

## Capacidades

- Generacion de texto en modo instructivo y modo pensamiento (thinking on/off verificado en las pruebas del autor).
- Razonamiento multi-paso y matematicas (evaluado sobre AIME en la comparativa KL).
- Generacion de codigo Python y SQL (evaluado en el conjunto de evaluacion KL).
- Tool calling / function calling nativo (verificado con llamada `get_weather({"city":"Tokyo"})`).
- Salida estructurada en JSON (evaluado en el conjunto de evaluacion KL y en benchmark de decodificacion).
- Capacidades de agente y razonamiento multi-paso, con soporte de decodificacion especulativa via DFlash2 o MTP.
- Capacidad de vision gracias a la torre de vision BF16 incluida en el contenedor.
- Contexto largo nativo de hasta 1M tokens (se han verificado pruebas de needle recall a 2,5K y evaluacion KL sobre 27.076 tokens de contexto largo QSA >2K).
- Multilingue: no disponible (no se especifican idiomas en la model card).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens nativos, 128K en la configuracion recomendada) gracias a la combinacion de Gated DeltaNet y QSA, manteniendo coherencia en historiales extensos.
- Generacion de codigo en produccion: soporta tool calling nativo y salida JSON estructurada, por lo que puede integrarse en pipelines de CI/CD para generar parches, tests o documentacion con llamadas a herramientas verificadas.
- Agentes autonomos multi-paso: la decodificacion especulativa (DFlash2 con `num-speculative-tokens: 3` o MTP nativo con `num-speculative-tokens: 2`) acelera bucles de agente donde el modelo emite muchas llamadas cortas a herramientas.
- Analisis de documentos largos con vision: la torre de vision BF16 permite procesar imagenes junto a textos extensos, adecuado para extraccion de informacion de informes, contratos o PDFs escaneados con contexto de hasta 128K tokens.
- Razonamiento matematico y analisis cuantitativo: el rendimiento medido en AIME (KL medio 0,02858, top-1 95,26%) lo hace util para asistencia en problemas matematicos y verificacion de calculos.
- Despliegue on-premise en hardware AMD de gama profesional: con dos Radeon AI PRO R9700 (`tp: 2`) se obtienen 232,7 tok/s en decodificacion de prosa y 781,6 tok/s agregados con 8 peticiones concurrentes, adecuado para entornos con requisitos de privacidad y sin GPU NVIDIA.
- Generacion de JSON estructurado a alta velocidad: 306,9 tok/s en decodificacion de JSON estructurado con `c=1`, util para pipelines de extraccion de datos y rellenado de formularios.

## Benchmarks y rendimiento

Calidad de cuantizacion (divergencia KL frente a BF16 sin cuantizar, 77 documentos / 64.761 posiciones):

| Cuantizacion | Repo | Pesos GPU | Tamano total | KL medio | KL mediana | KL p99 | Acuerdo top-1 | PPL candidato / BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| IQ8R (este repo) | rkcth/Qwen4-35B-A3B-Radiance-IQ8R | ~36,2-36,6 GiB | 54,53 / 54,88 GiB | 0,01554 | 0,00150 | 0,1906 | 95,38% | 2,9958 / 2,9936 (+0,07%) |
| IQ4R-v4 | rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4 | ~21,5 GiB | 40,50 GiB | 0,02611 | 0,00266 | 0,3239 | 94,03% | 3,0051 / 2,9936 (+0,38%) |
| IQ3R-v4 | rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4 | ~17,5 GiB | 36,66 GiB | 0,04924 | 0,00529 | 0,6126 | 92,41% | 3,0246 / 2,9936 (+1,03%) |

Desglose por dominio para IQ8R frente a BF16:
- Codigo Python (12.199 posiciones): KL medio 0,00345, top-1 98,25%, PPL 1,8443 vs 1,8469.
- Tool-calling JSON (7.715 posiciones): KL medio 0,00793, top-1 98,26%, PPL 1,9309 vs 1,9282.
- Contexto largo QSA (>2K, 27.076 posiciones): KL medio 0,01478, top-1 93,83%, PPL 3,8767 vs 3,8719.
- AIME Math (9.492 posiciones): KL medio 0,02858, top-1 95,26%, PPL 2,1753 vs 2,1753.

Rendimiento en silicio (2x AMD Radeon AI PRO R9700, `gfx1201`, `tp: 2`, KV cache i8, lanzamientos AQL encadenados, con MTP):

| Carga | Metrica | Resultado verificado |
|---|---|---:|
| Decodificacion de prosa `c=1` (256 tok) | Throughput de decodificacion | 232,7 tok/s (TTFT 22,2 ms) |
| Decodificacion JSON estructurado `c=1` (256 tok) | Throughput de decodificacion | 306,9 tok/s (TTFT 27,5 ms) |
| Prefill `c=1` con contexto 2,5K | Throughput de prefill | 13.052,5 tok/s (TTFT 191,7 ms) |
| Agregado concurrente `c=8` (2.048 tok) | Throughput agregado | 781,6 tok/s |

Datos adicionales: tiempo de arranque 17,54 s; disposicion de memoria 18,28 GiB/tarjeta de pesos, 11,44 GiB/tarjeta de KV cache (1.763.492 tokens KV, 13,5 sesiones completas de 128K) y 19,07 GiB de tabla PLE n-gram en RAM del host. Verificaciones funcionales superadas: thinking on/off, determinismo greedy x3 bit-identico, tool calling nativo y needle recall a 2,5K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36,2-36,6 GiB de pesos en GPU en total (unos 18,1-18,3 GiB por tarjeta con `tp: 2`), mas KV cache (11,44 GiB/tarjeta con KV i8 en el ejemplo con 128K de contexto y 8 secuencias). La tabla PLE n-gram (19,07 GiB) se mapea en RAM del host por defecto.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (`gfx1201`) con `tp: 2`, configuracion verificada por el autor. No se proporcionan datos para NVIDIA A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: no disponible (no se documenta en la model card).
- Opciones de despliegue: runtime Radiance v2.5.0+ (codeberg.org/StillDeadcode/radiance, tag `v2.5.0`), con servidor HTTP configurable via `radiance.yaml` (`tp: 2`, `kv-cache-dtype: i8`, `max-model-len: 131072`, `max-num-seqs: 8`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput estimados: TTFT 22,2 ms en prosa `c=1`, 27,5 ms en JSON `c=1`, 191,7 ms en prefill de 2,5K; throughput de decodificacion 232,7 tok/s (prosa) y 306,9 tok/s (JSON); agregado 781,6 tok/s con `c=8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ8R | 35B totales / ~3B activos | 1M nativo (128K configurado) | W8A8 INT8 Radiance `.rad` | Apache 2.0 | Hugging Face (rkcth) |
| Qwen4-35B-A3B-Radiance-IQ4R-v4 | 35B totales / ~3B activos | 1M nativo | W8A4 (Radiance) | Apache 2.0 | Hugging Face (rkcth) |
| Qwen4-35B-A3B-Radiance-IQ3R-v4 | 35B totales / ~3B activos | 1M nativo | W8A3 (Radiance) | Apache 2.0 | Hugging Face (rkcth) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 1M nativo | BF16 sin cuantizar | Apache 2.0 | Hugging Face (Qwen) |

En la comparativa entre cuantizaciones, IQ8R ofrece el menor KL medio (0,01554) y mayor acuerdo top-1 (95,38%) a cambio de aproximadamente 36,2-36,6 GiB de pesos GPU, frente a los ~21,5 GiB de IQ4R-v4 y los ~17,5 GiB de IQ3R-v4. No se dispone de datos comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el modelo hereda los sesgos del checkpoint base Qwen/Qwen4-35B-A3B, no evaluados en esta cuantizacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de hallucination rate; la cuantizacion INT8 introduce una divergencia KL media de 0,01554 frente a BF16, con un p99 de 0,1906, lo que implica que en algunos tokens la distribucion de salida se aleja notablemente del modelo original.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M, pero la configuracion de ejemplo limita `max-model-len` a 131.072; no se especifican idiomas soportados y la evaluacion KL se realizo sobre dominios en ingles (Python, SQL, JSON, AIME).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado; el runtime Radiance se distribuye desde Codeberg y sus terminos no se detallan en la model card.
- Caveats para produccion: requiere obligatoriamente Radiance v2.5.0+ y contenedores `.rad`, formato no compatible con ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI). La tabla PLE n-gram (19,07 GiB) se mapea en RAM del host, por lo que hay que dimensionar la memoria del sistema. Los benchmarks de rendimiento se han verificado unicamente en 2x AMD Radeon AI PRO R9700 (`gfx1201`); no hay datos de latencia en otras GPU. El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ8R
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance (tag `v2.5.0`)
- Cuantizacion IQ4R-v4: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4
- Cuantizacion IQ3R-v4: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4
