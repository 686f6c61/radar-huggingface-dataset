# WaterDropjack/ZAYA1.5-8B-Diffusion

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Zyphra, publicado en el repositorio de Hugging Face bajo el identificador WaterDropjack/ZAYA1.5-8B-Diffusion. Se trata de un modelo de generacion de texto que combina una arquitectura transformer con atencion convolucional comprimida (CCA) y una innovadora tecnica de decodificacion especulativa basada en difusion en una sola pasada forward. El modelo resuelve el problema de la latencia en inferencia autoregresiva, ofreciendo hasta 2,1 veces mas velocidad de decodificacion sin alterar la distribucion de salida.

Con 8,8 mil millones de parametros totales y 1,3 mil millones activos por token (0,75 mil millones excluyendo la tabla de embeddings), el checkpoint completo alcanza los 9,5 mil millones de parametros al incluir las cabezas de difusion (0,67 mil millones adicionales). Dispone de una ventana de contexto de 131.072 tokens, un vocabulario de 262.272 entradas y 40 capas con 16 expertos por capa (top-1). Esta disenado especificamente para tareas de agente, codigo y razonamiento, con soporte nativo de tool calling y modo de pensamiento hibrido.

La relevancia actual del modelo radica en su enfoque de decodificacion sin perdida mediante difusion especulativa auto-contenida: un unico conjunto de pesos genera borradores de tokens mediante difusion enmascarada de un paso y los verifica de forma autoregresiva en la misma pasada forward, eliminando la necesidad de un modelo borrador separado. El modelo se distribuye bajo licencia Apache 2.0 y cuenta con soporte en vLLM desde el dia de lanzamiento para hardware NVIDIA Blackwell, H200, DGX Spark y AMD Instinct MI355X.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion convolucional comprimida (CCA) y Mixture of Experts top-1 |
| Parametros totales | 8,8 mil millones (9,5 mil millones en el checkpoint incluyendo cabezas de difusion) |
| Parametros activos | 1,3 mil millones por token (0,75 mil millones excluyendo embeddings) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 para expertos (seleccion automatica en vLLM); no se detallan otros formatos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de 40 capas, cada una compuesta por atencion convolucional comprimida (CCA) seguida de una capa de mezcla de expertos con 16 expertos y activacion top-1. El tamano oculto es de 2.048 y el vocabulario de 262.272 tokens con embeddings atados a la cabeza del modelo de lenguaje. La innovacion principal reside en el mecanismo de decodificacion: cada pasada forward verifica 7 tokens borrador y genera los siguientes 7, con 8 posiciones de verificacion causal y 16 posiciones de mascara por pasada. Un cabezal Markov de rango 256 gestiona la transicion entre tokens. La cache KV consume 40 KiB por token en BF16.

El entrenamiento se realizo integramente sobre datos de codigo abierto, filtrados y aumentados internamente, junto con datos sinteticos generados por el propio equipo. La model card no especifica el numero total de tokens de entrenamiento ni detalla si se aplicaron tecnicas de RLHF o DPO. La arquitectura y el checkpoint base preentrenado corresponden a ZAYA1-8B; ZAYA1.5 modifica el entrenamiento posterior. El modelo sigue la misma distribucion de salida que la decodificacion autoregresiva a cualquier temperatura, lo que garantiza que la decodificacion especulativa por difusion es sin perdida (lossless).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento hibrido (thinking mode) activable o desactivable mediante `enable_thinking`.
- Generacion de codigo y resolucion de tareas de ingenieria de software, con un 61,1% en SWE-bench Verified.
- Soporte nativo de tool calling y function calling con parser `zaya` que devuelve llamadas en formato OpenAI.
- Razonamiento agentico multi-turno con preservacion del campo `reasoning_content` entre mensajes para mantener el contexto de razonamiento.
- Decodificacion especulativa auto-contenida con difusion en una sola pasada forward, sin modelo borrador separado.
- Capacidades multilingues limitadas al ingles.
- Soporte de contexto largo de hasta 131.072 tokens para conversaciones y documentos extensos.

## Casos de uso

- **Generacion de codigo en produccion**: el modelo puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo gracias a su 61,1% en SWE-bench Verified y su soporte de tool calling, permitiendo invocar herramientas de compilacion, testing y despliegue de forma autonoma.
- **Atencion al cliente automatizada**: con 131.072 tokens de contexto, el modelo gestiona conversaciones multi-turno extensas y mantiene el historial completo de la interaccion sin truncamiento, adecuado para soporte tecnico especializado.
- **Agentes autonomos de resolucion de incidencias**: el modo de pensamiento hibrido y el razonamiento multi-paso permiten al modelo planificar y ejecutar secuencias de acciones con llamadas a herramientas, util para automatizar tareas de diagnostico y reparacion en entornos de desarrollo.
- **Asistente de programacion en IDE**: la decodificacion especulativa acelera la generacion de sugerencias de codigo en tiempo real (hasta 1.200 tokens por segundo en una B200), lo que reduce la latencia percibida en autocompletado y refactorizacion.
- **Procesamiento de documentacion tecnica extensa**: la ventana de contexto de 131.072 tokens permite analizar repositorios completos, documentacion de API o manuales tecnicos en una sola pasada, extrayendo respuestas y generando resumenes estructurados.
- **Automatizacion de tareas de razonamiento con herramientas externas**: el soporte de function calling en formato OpenAI facilita la integracion con APIs de terceros, bases de datos y servicios web para construir flujos de trabajo agenticos en produccion.
- **Despliegue de alto rendimiento en servidores**: con mas de 25.000 tokens por segundo en 128 peticiones concurrentes en una B200, el modelo es adecuado para servicios de inferencia con alta demanda que requieran baja latencia y alto throughput.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 61,1% |
| Promedio en 16 evaluaciones de codigo, agentes y razonamiento | 49,5% |
| Throughput en una NVIDIA B200 (una peticion) | ~1.200 tokens de decodificacion por segundo |
| Throughput en una NVIDIA B200 (128 peticiones concurrentes) | >25.000 tokens por segundo |
| Aceleracion de decodificacion | Hasta 2,1x frente a decodificacion autoregresiva |
| Borradores aceptados por pasada (prompt packet) | 2,2 (3,2 tokens confirmados por pasada) |

La model card indica que el promedio del 49,5% en 16 evaluaciones esta a la par de Nemotron 3.5 Lightning con menos de un tercio del tamano. No se proporcionan resultados detallados por benchmark individual (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint completo en BF16 ocupa aproximadamente 19,1 GB (tamano del repositorio). Con cuantizacion FP8 de expertos, el consumo se reduce, aunque no se especifica la cifra exacta.
- **GPU recomendadas**: NVIDIA Blackwell (GB200, GB300, B200, B300), NVIDIA H200, NVIDIA DGX Spark y AMD Instinct MI355X. El modelo esta optimizado para estas plataformas con soporte en vLLM.
- **Compatibilidad con GPU de consumo**: no se indica soporte para GPU de consumo (RTX 4090, etc.) en la informacion disponible. El modelo requiere hardware de centro de datos para su despliegue optimizado.
- **Opciones de despliegue**: vLLM mediante las imagenes `vllm/vllm-openai:zaya` (NVIDIA) y `vllm/vllm-openai-rocm:zaya` (AMD). Se activa la decodificacion especulativa con `--speculative-config '{"method": "single_forward"}'`.
- **Latencia y throughput**: aproximadamente 1.200 tokens por segundo por peticion individual y mas de 25.000 tokens por segundo con 128 peticiones concurrentes en una B200. En AMD MI355X se limita a 256 peticiones concurrentes como maximo. En DGX Spark se recomienda limitar la utilizacion de memoria al 50% y mantener menos de 32 peticiones en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion | 8,8B (9,5B checkpoint) | 1,3B | 131.072 | Apache 2.0 | 61,1% SWE-bench Verified; 49,5% promedio en 16 evals |
| Nemotron 3.5 Lightning | No disponible | No disponible | No disponible | No disponible | Nivel comparable segun la model card, con mas de 3x el tamano |
| ZAYA1-8B | 8B (aproximado) | No disponible | No disponible | Apache 2.0 | Checkpoint base preentrenado del que deriva ZAYA1.5 |

La informacion disponible solo permite comparar directamente con Nemotron 3.5 Lightning (referencia cualitativa de la model card) y con ZAYA1-8B (modelo base). No se dispone de datos detallados de benchmarks de los modelos comparables para establecer una comparacion cuantitativa completa.

## Limitaciones y advertencias

- **Idioma**: el modelo solo soporta ingles de forma oficial, lo que limita su uso en aplicaciones en castellano u otros idiomas sin degradacion del rendimiento.
- **Sesgos**: no se documentan los sesgos conocidos del modelo en la informacion disponible; al entrenarse con datos de codigo abierto y sinteticos, puede heredar sesgos presentes en dichos corpus.
- **Alucinacion**: no se proporcionan datos especificos sobre tasas de alucinacion; como todo modelo generativo, existe riesgo de generar contenido factualmente incorrecto, especialmente en tareas de razonamiento abierto.
- **Restricciones de licencia**: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo se distribuye tal cual, sin garantias.
- **Hardware**: el despliegue optimizado requiere hardware de centro de datos (Blackwell, H200, MI355X); no se confirma soporte para GPU de consumo, lo que limita su adopcion en entornos con recursos limitados.
- **Contexto**: aunque la ventana es de 131.072 tokens, no se especifica el rendimiento en tareas de recuperacion en contexto largo (needle-in-a-haystack) ni la degradacion potencial en los extremos de la ventana.
- **Modo de pensamiento**: en uso multi-turno con tool calling, es necesario preservar el campo `reasoning_content` de cada mensaje del asistente; omitirlo altera el contexto de razonamiento que el modelo espera continuar.
- **Cuantizacion**: solo se documenta FP8 para expertos en vLLM; no se detallan otros formatos (GGUF, AWQ, GPTQ) ni su disponibilidad.

## Enlaces

- [Hugging Face - WaterDropjack/ZAYA1.5-8B-Diffusion](https://huggingface.co/WaterDropjack/ZAYA1.5-8B-Diffusion)
- [Blog de Zyphra](https://zyphra.com/our-work/zaya1.5-8b-diffusion)
- [Prompt packet (dataset)](https://huggingface.co/datasets/Zyphra/prompt-packet)
- [ZAYA1-8B (modelo base)](https://huggingface.co/Zyphra/ZAYA1-8B)
