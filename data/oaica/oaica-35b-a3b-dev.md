# oaica/oaica-35b-a3b-dev

## Resumen

Oaica 35B A3B (`oaica-35b-a3b-dev`) es un empaquetado del modelo de codigo y tool calling `Kwaipilot/KAT-Coder-V2.5-Dev`, una arquitectura MoE de Qwen3.6 con 35.000 millones de parametros totales y 3.000 millones activos por token. El autor, oaica, no realiza ningun ajuste fino ni fusion: redistribuye los pesos originales en un contenedor propietario `.oqm` (variante k4h) para su propio motor de inferencia `oaica`, escrito en Rust y CUDA, con arranque independiente y sin dependencia de GGUF.

El interes practico del artefacto es el empaquetado `--cpu-moe-passthrough`: los expertos enrutados se almacenan tambien en una region mapeable por CPU, de modo que el bloque MoE puede permanecer en el host y el modelo se ejecuta con cualquier cantidad de VRAM, incluida 0, a cambio de trafico host-dispositivo. El repositorio ocupa 39,9 GB e incluye el contenedor `oaica-35b-a3b-260827-k4h.oqm`, un alias byte a byte identico (`kat_v25.pqm`) y el tokenizador `apexneu_unified_48k_v5` (8,9 MB).

Es relevante ahora porque propone una via alternativa a GGUF para servir modelos MoE grandes en hardware modesto, pero con una capa propietaria (formato y motor) que condiciona por completo su uso comercial y su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen3.6 / Qwen3.5-MoE con Gated DeltaNet (segun tags: `moe`, `gated-deltanet`, `qwen3.5-moe`) |
| Parametros totales | 35B (denominacion del modelo) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible en la model card (el ejemplo de servicio usa `--max-seq 8192`) |
| Tipos de cuantizacion | Variante unica k4h dentro del contenedor `.oqm`; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles y codigo (`en`, `code`) |
| Licencia | Pesos base Apache-2.0; contenedor `.oqm` y motor `oaica` propietarios (`biztransit-proprietary`, titular BizTransit Sdn Bhd) |
| Formato de pesos | Contenedor propietario `.oqm` (k4h); sin GGUF; tokenizador `.tok` |
| Modelo base | `Kwaipilot/KAT-Coder-V2.5-Dev` |
| Tamano del repositorio | 39,9 GB (contenedor de 39.870.623.744 bytes) |
| Tokenizador | `apexneu_unified_48k_v5` (vocabulario de 48k) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen3.6, con 35B de parametros totales y 3B activos por token, y con atencion hibrida que incluye Gated DeltaNet segun las etiquetas del repositorio. El autor declara explicitamente "unmodified lineage": no hay ajuste fino, no hay fusion de pesos y el artefacto es un reempaquetado directo de `Kwaipilot/KAT-Coder-V2.5-Dev`, orientado a generacion de codigo y tool calling.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion destacable del repositorio no esta en el entrenamiento sino en el empaquetado: el formato k4h con `--cpu-moe-passthrough` duplica los expertos enrutados en una region mapeable por CPU, permitiendo que el bloque MoE se ejecute en el host y que el modelo arranque con cualquier VRAM, incluso 0, con el coste de trafico de expertos entre host y dispositivo. El motor admite parametros como `--n-cpu-moe`, `--moe-cache-experts`, `--max-batch` y `--max-seq`.

## Capacidades

- Generacion de codigo en ingles y en lenguajes de programacion (el modelo base esta especializado en codigo).
- Tool calling / function calling, segun las etiquetas del modelo base y del repositorio.
- Razonamiento multi-paso orientado a tareas de programacion y agentes, por la naturaleza del modelo base KAT-Coder.
- Ejecucion de bloques MoE en CPU mediante `--cpu-moe-passthrough`, lo que habilita despliegue en equipos sin GPU.
- Servicio HTTP mediante `oaica_server` con configuracion de puerto, batch y longitud de secuencia.
- No se documentan capacidades de vision en este repositorio (existe un hermano separado, `oaica-35b-a3b-vision`).
- No se documentan modos de pensamiento ni etiquetas think en la informacion disponible.
- Capacidades multilingues limitadas a ingles y codigo; no se declara soporte de castellano.

## Casos de uso

- Asistente de codigo en IDE o CLI: el modelo puede completar y explicar codigo en ingles y en distintos lenguajes, y su naturaleza MoE con 3B activos reduce el coste por token frente a un modelo denso de 35B.
- Agentes de programacion con tool calling: al estar entrenado para invocar funciones, puede integrarse en bucles de agente que editan ficheros, ejecutan tests o consultan APIs.
- Servicio de inferencia en estacion de trabajo sin GPU: con `--cpu-moe-passthrough` y `--n-cpu-moe` ajustado, el modelo arranca con 0 VRAM, util para entornos de desarrollo o pruebas donde no hay acelerador.
- Despliegue hibrido GPU/CPU: colocando parte de los expertos en GPU y el resto en host, se puede servir el modelo en una unica GPU consumer con `--moe-cache-experts` para cachear expertos frecuentes.
- Evaluacion comparativa de motores de inferencia: el contenedor `.oqm` permite medir el rendimiento de `oaica_server` frente a vLLM o llama.cpp sobre el mismo modelo base, aunque el formato no es portable a esos motores.
- Generacion de codigo en pipelines internos: el servidor HTTP expuesto por `oaica_server` puede recibir peticiones desde CI/CD para revisiones o generacion de parches, siempre que la licencia propietaria del contenedor lo permita en el entorno de la organizacion.
- Reproduccion de artefactos: al ser un reempaquetado sin modificaciones, sirve para verificar que los pesos servidos coinciden con el modelo base Apache-2.0 de Kwaipilot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el contenedor k4h puede ejecutarse con cualquier cantidad de VRAM, incluida 0, gracias al empaquetado `--cpu-moe-passthrough`; el rendimiento dependera del reparto de expertos entre host y dispositivo.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El motor es Rust/CUDA, por lo que requiere GPU NVIDIA para la parte acelerada.
- GPU consumer: el modelo puede caber en GPU consumer solo de forma parcial, manteniendo expertos en CPU mediante `--n-cpu-moe`; no hay datos de VRAM exacta por configuracion.
- Opciones de despliegue: exclusivamente `oaica_server` con el contenedor `.oqm` y el tokenizador `.tok`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es propietario y no GGUF.
- Variables de entorno canonicas: `OAICA_OQM`, `OAICA_OQM_STANDALONE` y `OAICA_TOKENIZER`; los nombres antiguos `PRISMX_PQM*`, `PRISM_PQM*` y `PRISMX_TOKENIZER` siguen funcionando con aviso de deprecacion.
- Parametros de servicio de ejemplo: `--n-cpu-moe 28 --moe-cache-experts 2048 --max-batch 1 --max-seq 8192`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oaica-35b-a3b-dev (k4h) | 35B totales / 3B activos | no disponible (ejemplo con 8192) | `.oqm` propietario | Pesos Apache-2.0; contenedor y motor propietarios | Hugging Face, requiere motor `oaica` |
| Kwaipilot/KAT-Coder-V2.5-Dev | 35B totales / 3B activos | no disponible | Pesos originales del modelo base | Apache-2.0 | Hugging Face, formato estandar |
| oaica-35b-a3b (lane bf16) | 35B totales / 3B activos | no disponible | bf16 en contenedor oaica | Pesos Apache-2.0; contenedor propietario | Hugging Face, mismo autor |
| oaica-35b-a3b-vision | 35B totales / 3B activos | no disponible | contenedor oaica con torre de vision | Pesos Apache-2.0; contenedor propietario | Hugging Face, mismo autor |

La comparativa mas directa es con el propio modelo base: funcionalmente son los mismos pesos, y la diferencia esta en el formato de empaquetado, el motor de ejecucion y la licencia del contenedor. Frente a alternativas MoE de codigo de otros autores no hay datos de rendimiento en la informacion disponible para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva en la practica: aunque los pesos base son Apache-2.0, el contenedor `.oqm` y el motor `oaica` son propiedad de BizTransit Sdn Bhd y no estan cubiertos por Apache-2.0; el uso comercial del artefacto completo requiere revisar `NOTICE`.
- Dependencia total del motor `oaica`: al no ser GGUF ni safetensors estandar, no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en infraestructura existente.
- Idiomas: solo ingles y codigo; no hay soporte declarado de castellano ni de otros idiomas naturales.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad ni tasas de alucinacion para el modelo base en esta ficha.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Contexto: la longitud de contexto del modelo no se indica en la model card; el valor 8192 aparece solo como parametro de ejemplo del servidor, no como limite del modelo.
- Rendimiento en CPU: el modo `--cpu-moe-passthrough` evita la necesidad de VRAM pero introduce trafico host-dispositivo cuyo impacto en latencia no se cuantifica.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y sufijo `-dev` congelado historicamente: conviene verificar la vigencia del artefacto antes de adoptarlo en produccion.
- El nombre del repositorio (`-dev`) no implica un modelo en desarrollo activo; segun la model card es un identificador historico congelado que corresponde a la variante k4h del conjunto `oaica-35b-a3b`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-dev
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Repositorio hermano (lane bf16): https://huggingface.co/oaica/oaica-35b-a3b
- Repositorio hermano con vision: https://huggingface.co/oaica/oaica-35b-a3b-vision
- Familia malaya: https://huggingface.co/oaica/oaica-35b-a3b-malay
- Variante coder malaya: https://huggingface.co/oaica/oaica-35b-a3b-malay-coder
- Variante agents malaya: https://huggingface.co/oaica/oaica-35b-a3b-malay-agents
- Variante vision malaya: https://huggingface.co/oaica/oaica-35b-a3b-malay-vision
- Aviso de licencia y atribucion: https://huggingface.co/oaica/oaica-35b-a3b-dev/blob/main/NOTICE
