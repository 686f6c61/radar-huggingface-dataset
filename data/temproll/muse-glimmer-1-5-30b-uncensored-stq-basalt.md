# Temproll/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt

## Resumen

Muse Glimmer 1.5 30B Uncensored STQ — Basalt es un empaquetado cuantizado en formato `.basalt` del modelo multimodal Muse Glimmer 1.5 30B, publicado por el usuario Temproll bajo licencia Apache 2.0. Parte de los pesos abliterados de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, derivados a su vez del modelo base meta-models/Muse-Glimmer-1.5-30B. Es un modelo de 30B de parametros con capacidad de vision (pipeline image-text-to-text), soporte de contexto largo (hasta 196.608 tokens segun la configuracion recomendada) y decodificacion especulativa DFlash-2.

La aportacion tecnica del paquete es la cuantizacion STQ-Trellis (pair1) en dos niveles: 3,00 bits por peso con atencion a 3,50 bpw y 2,50 bpw con atencion a 3,00 bpw. Ambas variantes se disenaron para caber en una GPU Blackwell consumer de 16 GB de VRAM (probado en RTX 5070 Ti), algo que los empaquetados NVFP4 existentes de 17,98 GiB no permitian. La version v3 de la cuantizacion aplica calibracion Hessian-LDLQ de rango completo sobre 65.408 tokens de WikiText-2 y codificacion `beam256 + pre/post svh`, reduciendo la perplejidad frente a versiones anteriores.

El modelo resulta relevante para desarrolladores que quieran desplegar localmente un modelo multimodal de 30B sin censura, con contexto de 131K a 192K y cache KV en NVFP4, en hardware de consumo. La ficha se publica con 12.846 descargas y 2 likes registrados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con capacidad de vision (pipeline image-text-to-text); arquitectura interna no detallada, no disponible |
| Parametros totales | 30B (nominal) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 196.608 tokens con cache KV NVFP4; configuracion de referencia con max-context 131.072 a 196.608 |
| Tipos de cuantizacion | STQ-Trellis (formato `stq dense pair1 v1`, codebook `pair1-w16-v1`), tiers de 3,00 bpw (atencion 3,50) y 2,50 bpw (atencion 3,00); KV cache NVFP4; opcion de prefill con `nvfp4_mlp` |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`), con 260 tensores STQ y 1.153 tensores no-STQ |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de meta-models, sobre el que OpenUncensored produjo una variante abliterada (sin la capa de rechazo aprendida durante el alineamiento). Temproll cuantiza esa variante con una tuberia propia: modifica 104 proyecciones (`attn_output` y `ffn_down`) a lo largo de 52 capas mediante Hessian-LDLQ de rango completo, usando 128 fragmentos disjuntos de WikiText-2 (65.408 tokens, sin solapamiento con los 32 fragmentos de test), con `damp=0.10`, y las codifica con muestra de haces CUDA `beam256` mas `pre/post svh`, identico bit a bit a la implementacion AVX2. La validacion confirma 260 tensores STQ y 1.153 tensores no-STQ identicos bit a bit respecto al STQ base de su mismo nivel. El NMSE de pesos resultante es 0,00895 / 0,01762 / 0,06420 (min/med/max) en el tier de 3,00 bpw y 0,01873 / 0,03520 / 0,12603 en el de 2,50 bpw; el error mayor de pesos es esperado en LDLQ porque desplaza el error fuera de las direcciones de mayor importancia.

No se publican datos sobre composicion del dataset de entrenamiento original, numero de tokens de entrenamiento ni uso de RLHF o DPO en el modelo base. La innovacion tecnica del empaquetado se centra en la cuantizacion con enfoque de Hessian, la decodificacion especulativa DFlash-2 con factor `spec 16`, el cache KV en NVFP4 para sostener contexto de 131K a 192K en 16 GB, y la vision en modo dinamico.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventanas de hasta 196.608 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text, vision dinamica).
- Generacion de codigo; la model card cita 24/24 aciertos iniciales tanto en modo `low` como `xhigh` con el tier de 3,00 bpw.
- Razonamiento en modos de esfuerzo variables etiquetados como `low` y `xhigh`.
- Decodificacion especulativa DFlash-2 (`spec 16`) para acelerar la generacion.
- Capacidad multilingue limitada a ingles y japones.
- Variante abliterated: ausencia deliberada de capa de rechazo; el autor no documenta filtros de seguridad.
- Compatibilidad ecosistema Basalt v2 (servidor HTTP local con configuracion JSON, cache de prompt y reserva de VRAM configurable).

## Casos de uso

- Asistente tecnico local en estaciones de trabajo: con 131K a 196K de contexto y cache NVFP4, el modelo puede mantener conversaciones extensas con documentacion tecnica pegada, y cabe en una GPU de 16 GB.
- Analisis de imagenes en entornos aislados: por su pipeline image-text-to-text y su despliegue via servidor Basalt local, es adecuado para catalogar capturas, diagramas o documentacion escaneada sin enviar datos a la nube.
- Generacion de codigo en flujos locales: la model card reporta 24/24 en pruebas iniciales de codigo; puede integrarse en un servidor Basalt local detras de un editor y reescribir funcionse a partir de contexto largo del repositorio.
- Resumen y extraccion de informacion en documentos largos en ingles o japones: con 131K a 192K de contexto, cubre contratos, informes o manuales extensos sin trocear; el soporte de japones amplia su aplicacion a documentacion nipona.
- Investigacion en seguridad y abliteracion: al ser una variante sin capa de rechazo, sirve para estudiar comportamientos de modelos cuantizados y comparar perplejidad frente a la version base no censurada.
- Prototipado rapido en hardware consumer: su tamano de archivo (13,86 GiB o 12,40 GiB) y su encaje en RTX 5070 Ti permiten montar demos de modelos multimodales de 30B en un equipo personal sin servidores A100.
- Evaluacion de cuantizacion: util como caso de referencia para comparar tecnicas de cuantizacion (LDLQ frente a beam256 simple) usando la tabla de perplejidad publicada.

## Benchmarks y rendimiento

Evaluacion en RTX 5070 Ti 16 GB, Basalt v0.11.0 A+B+C, WikiText-2 (`wikitext-2-raw-v1`, split `test`, 32 fragmentos de 512 tokens, 8.160 tokens puntuados, `--kv nvfp4 --spec 0`):

| Modelo | PPL `mxfp8` | Delta vs base del mismo tier | PPL `nvfp4_mlp` | Top-1 vs base |
|---|---:|---:|---:|---:|
| STQ base 3,00 bpw | 6,26500 | — | — | — |
| v1 Uncensored 3,00 bpw (`beam64`) | 6,350 | +1,36% | — | 90,56% |
| v2 Uncensored 3,00 bpw (`beam256 + svh`) | 6,32089 | +0,89% | 6,29795 | 90,96% |
| v3 Uncensored 3,00 bpw (`ldlq64k + beam256`) | 6,27316 | +0,130% | 6,27132 | 92,17% |
| STQ base 2,50 bpw | 6,48940 | — | — | — |
| v2 Uncensored 2,50 bpw (`beam256 + svh`) | 6,61258 | +1,90% | 6,58872 | 88,42% |
| v3 Uncensored 2,50 bpw (`ldlq64k + beam256`) | 6,49808 | +0,134% | 6,44248 | 90,11% |

La model card cita tambien un resultado de la suite de calidad y velocidad (`spec: 16`, `BASALT_MUSE_STQ_PROMPT=nvfp4_mlp`, `LOOKUP=1`, `WS64=1`) con 24/24 en codigo inicial en ambos modos (`low` y `xhigh`) para el tier de 3,00 bpw, pero la tabla completa esta truncada en el material disponible.

## Requisitos de hardware

- VRAM: los dos tiers suman 13,86 GiB (3,00 bpw) y 12,40 GiB (2,50 bpw) en disco; con 16 GB de VRAM la variante 2,50 bpw deja 2,5 a 2,7 GiB libres a 192K de contexto.
- GPU recomendadas: RTX 5070 Ti 16 GB es el hardware de referencia citado; se requiere compatibilidad Blackwell para el formato y la cache NVFP4. No se documentan pruebas en A100, H100 ni en GPU AMD.
- GPU consumer: si cabe en GPUs de 16 GB (RTX 5070 Ti probado). Con 12,40 GiB el tier de 2,50 bpw es el mas holgado; el tier de 3,00 bpw ajusta con 131.072 de contexto y reserva de VRAM.
- Despliegue: servidor Basalt v2 (JSON de configuracion con alias, `kv: nvfp4`, `spec: 16`, `vision: dynamic`, `prompt-cache` y `vram-reserve-mib`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo se menciona decodificacion especulativa con factor 16 y ejecucion sin cache (`cache_prompt=false`) en las pruebas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Uncensored STQ 3,00 bpw (este) | 30B | 196.608 | 6,27316 (`mxfp8`) / 6,27132 (`nvfp4_mlp`) | Apache 2.0 | Hugging Face `.basalt` 13,86 GiB |
| Muse Glimmer 1.5 30B Uncensored STQ 2,50 bpw (este) | 30B | 196.608 | 6,49808 (`mxfp8`) / 6,44248 (`nvfp4_mlp`) | Apache 2.0 | Hugging Face `.basalt` 12,40 GiB |
| STQ base 3,00 bpw (sin calibrar con LDLQ) | 30B | No disponible | 6,26500 | No disponible | Ecosistema STQ |
| Empaquetado NVFP4 uncensored `.basalt` previo | 30B | No disponible | No disponible | No disponible | 17,98 GiB, no cabe en 16 GB |

Otras alternativas de la misma categoria (modelos multimodales abliterated de ~30B con cuantizacion para hardware consumer) no estan recogidas en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la capa de rechazo implica que no aplica filtros de seguridad estandar; no es apto para produccion publica sin supervision o moderacion adicional.
- Solo soporta ingles y japones; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion publicada se limita a perplejidad y al conjunto inicial de codigo.
- La evaluacion de perplejidad usa solo 8.160 tokens de WikiText-2 y una GPU concreta (RTX 5070 Ti), lo que limita la generalizacion; los resultados en otras GPU no se documentan.
- Restriccion de hardware: el formato depende de GPU Blackwell (cache NVFP4 y decodificacion especulativa DFlash-2); no hay informacion de despliegue en CUDA no-Blackwell ni ROCm.
- Licencia Apache 2.0 permite uso comercial, pero hereda las responsabilidades de un modelo sin alineamiento de seguridad.
- La model card esta truncada en la seccion de resultados de calidad y velocidad, y no se publican datos sobre sesgos, composicion de entrenamiento ni evaluaciones multilingues.
- La cuantizacion STQ a 2,50 bpw degrada la perplejidad en un 0,13% frente al STQ base y hasta un 1,73% frente a la version anterior de la misma serie; el impacto en capacidades complejas (razonamiento largo, vision) no esta medido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Temproll/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Peso sin censurar: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (revision `c3dfca9ffb812d77a89ea5976565de8da79242dc`)
- README en japones: README_ja.md en el repositorio de Hugging Face
- Herramienta de verificacion citada: `tools/convert/verify_museglimmer_stq.py` (dentro del repositorio)
