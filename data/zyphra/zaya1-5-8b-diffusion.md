# Zyphra/ZAYA1.5-8B-Diffusion

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por Zyphra, que incorpora un esquema de decodificacion difusiva autoespeculativa en un unico forward pass. Con 8,8 mil millones de parametros totales y 1,3 mil millones activos por token, el modelo reutiliza la arquitectura y el checkpoint base de ZAYA1-8B, pero modifica el entrenamiento posterior para anadir cabezas de borrador difusivas que permiten generar y verificar varios tokens en una sola pasada. El checkpoint completo alberga 9,5 mil millones de parametros al contabilizar por separado las cabezas de difusion (0,67 mil millones).

La propuesta central es acelerar la decodificacion sin alterar la distribucion de salida del decodificado autorregresivo a cualquier temperatura. Cada pasada verifica 7 tokens borrador y genera los siguientes 7, con una media de 2,2 borradores aceptados por pasada en su conjunto de prompts de referencia, lo que supone confirmar 3,2 tokens por pasada. Segun el autor, esto se traduce en una decodificacion hasta 2,1 veces mas rapida y en un rendimiento de unos 1.200 tokens por segundo en una unica NVIDIA B200 para una sola peticion.

El modelo esta orientado a tareas de agente y codigo: obtiene un 61,1% en SWE-bench Verified y una media del 49,5% en 16 evaluaciones de codigo, agenticas y de razonamiento. Se distribuye bajo licencia Apache 2.0, se entreno con datos de codigo abierto y sinteticos generados por el propio autor, y cuenta con soporte en vLLM desde el dia de lanzamiento en NVIDIA Blackwell, H200, DGX Spark y AMD Instinct MI355X. Su ventana de contexto alcanza los 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion convolucional comprimida (CCA) y mezcla de expertos top-1 por capa |
| Parametros totales | 8,8 B (9,5 B en el checkpoint incluyendo las cabezas de difusion de 0,67 B) |
| Parametros activos | 1,3 B por token (0,75 B excluyendo la tabla de embeddings) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 para expertos en vLLM; no se detallan otras cuantizaciones en la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 40 (cada una con CCA seguida de MoE top-1) |
| Tamano oculto | 2.048 |
| Expertos | 16 por capa, uno activo por token |
| Vocabulario | 262.272, embeddings atados a la cabeza LM |
| Decodificacion | Autoespeculativa en un unico forward: 8 posiciones causales de verificacion y 16 de mascara por pasada, 7 borradores por pasada, cabeza Markov de rango 256 |
| Cache KV | 40 KiB por token en BF16 |
| Tamano del repositorio | 19,1 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura y el checkpoint preentrenado de ZAYA1-8B. Cada una de las 40 capas combina una atencion convolucional comprimida (CCA) con una mezcla de expertos de tipo top-1 con 16 expertos por capa, sobre un tamano oculto de 2.048. La innovacion principal de ZAYA1.5 reside en el entrenamiento posterior: se anaden cabezas de borrador difusivas (una capa de salida propia y una cabeza Markov de rango 256) que permiten redactar un bloque de tokens mediante difusion enmascarada de un paso y verificarlo autorregresivamente en la misma pasada. El esquema es autoespeculativo, sin modelo borrador separado ni segunda pasada.

El entrenamiento se realizo integramente con datos de codigo abierto filtrados y aumentados internamente, mas datos sinteticos generados por el propio autor. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo admite un modo de razonamiento hibrido por defecto, con la posibilidad de forzar o desactivar el pensamiento mediante el parametro `enable_thinking`. La decodificacion autoespeculativa no altera la distribucion de salida, por lo que los ajustes de muestreo (temperatura 0,6 y top-p 0,95) se comportan igual que en decodificacion autorregresiva.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento de varios pasos con modo de pensamiento hibrido (activable o desactivable).
- Generacion y comprension de codigo, con un 61,1% en SWE-bench Verified.
- Razonamiento matematico y resolucion de problemas evaluados en 16 benchmarks.
- Tool calling / function calling con parser `zaya` que devuelve llamadas en formato OpenAI.
- Parser de razonamiento `zaya` que separa el razonamiento de la respuesta final.
- Uso en agentes con conservacion del campo `reasoning_content` entre turnos para mantener el contexto de razonamiento.
- Capacidades multilingues limitadas al ingles.
- Decodificacion acelerada autoespeculativa sin perdida de distribucion.
- Soporte de contexto largo de hasta 131.072 tokens.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede resolver tareas de ingenieria de software de extremo a extremo (61,1% en SWE-bench Verified) integrandose en pipelines que requieren edicion de repositorios y ejecucion de pruebas, con tool calling nativo para invocar herramientas de compilacion y test.
- Asistencia en atencion al cliente tecnica: con 131.072 tokens de contexto puede mantener conversaciones multi-turno largas conservando el historial de razonamiento entre turnos, lo que resulta adecuado para soporte de incidencias complejas.
- Generacion de codigo en produccion: el soporte de tool calling y el parser de razonamiento permiten integrarlo en flujos de CI/CD para revision automatica de parches, generacion de tests y explicacion de errores de compilacion.
- Servicio de inferencia de alta concurrencia: con decodificacion autoespeculativa y hasta 25.000 tokens por segundo en 128 peticiones concurrentes en una B200, es adecuado para backends de API que necesitan alto throughput con baja latencia.
- Razonamiento de varios pasos con trazabilidad: el modo de pensamiento hibrido y la separacion entre razonamiento y respuesta permiten auditar el proceso de decision en tareas de analisis y planificacion.
- Despliegue en hardware de borde o estaciones compactas: el modelo cabe en DGX Spark con memoria compartida de 128 GB y en GPUs con suficiente VRAM en FP8, lo que facilita prototipos locales de agentes.
- Evaluacion e investigacion en decodificacion difusiva: al ser Apache 2.0 y estar soportado en vLLM, sirve como base para estudiar decodificacion especulativa sin modelo borrador separado.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 61,1% |
| Media en 16 evaluaciones (codigo, agenticas, razonamiento) | 49,5% |
| Throughput en una NVIDIA B200 (1 peticion) | ~1.200 tokens/s de decodificacion |
| Throughput en una NVIDIA B200 (128 peticiones concurrentes) | >25.000 tokens/s |
| Borradores aceptados por pasada (prompt packet) | 2,2 (3,2 tokens confirmados por pasada) |
| Aceleracion frente a decodificacion autorregresiva | Hasta 2,1x |

El autor indica que la media del 49,5% en 16 evaluaciones esta a la altura de Nemotron 3.5 Lightning con menos de un tercio de su tamano. No se detallan los resultados individuales de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint en safetensors ocupa 19,1 GB y la cache KV consume 40 KiB por token en BF16.
- GPU recomendadas por el autor: NVIDIA Blackwell (GB200, GB300, B200, B300), NVIDIA H200, NVIDIA DGX Spark y AMD Instinct MI355X.
- Cabe en consumer GPU: no se confirma en la informacion disponible; el despliegue documentado se limita a GPUs de centro de datos y DGX Spark.
- Opciones de despliegue: vLLM con las imagenes `vllm/vllm-openai:zaya` (NVIDIA) y `vllm/vllm-openai-rocm:zaya` (AMD), con `--speculative-config '{"method": "single_forward"}'`. No se mencionan llama.cpp, Ollama ni TGI.
- vLLM selecciona automaticamente expertos en FP8, backend de atencion y tamanos de CUDA graph.
- En AMD MI355X, la decodificacion single-forward admite como maximo 256 peticiones concurrentes (`--max-num-seqs 256` o menos).
- En DGX Spark se recomienda `--gpu-memory-utilization 0.5` y `--max-num-seqs 24`.
- Latencia y throughput: aproximadamente 1.200 tokens/s por peticion y mas de 25.000 tokens/s con 128 peticiones concurrentes en una B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion | 8,8 B totales / 1,3 B activos | 131.072 | 61,1% SWE-bench Verified; 49,5% media en 16 evals | Apache 2.0 | Hugging Face, vLLM |
| Nemotron 3.5 Lightning | No disponible | No disponible | Media similar segun el autor en las 16 evals | No disponible | No disponible |
| ZAYA1-8B | 8 B (arquitectura base) | No disponible | No disponible | No disponible | Hugging Face |

La model card solo compara explicitamente con Nemotron 3.5 Lightning, indicando que ZAYA1.5-8B-Diffusion alcanza una media equiparable con menos de un tercio de su tamano. No se aportan datos de parametros, contexto ni licencia de ese modelo en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: la model card no documenta sesgos conocidos ni evaluaciones de sesgo; al entrenarse con datos de codigo abierto y sinteticos, puede heredar sesgos de esas fuentes.
- Alucinacion: no se publican evaluaciones especificas de tasa de alucinacion; como modelo generativo, existe riesgo en tareas factuales.
- Contexto: aunque soporta 131.072 tokens, no se detalla el rendimiento en el extremo de la ventana ni posibles degradaciones.
- Licencia: Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- Produccion: el esquema de decodificacion autoespeculativa requiere vLLM con soporte `single_forward`; en AMD MI355X limita la concurrencia a 256 peticiones y en DGX Spark a menos de 32.
- En uso multi-turno con herramientas, es necesario conservar el campo `reasoning_content` sin cambios; eliminarlo altera el contexto que el modelo continua.
- No se especifican los datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que dificulta evaluar la procedencia y reproducibilidad del ajuste.
- El informe tecnico esta pendiente de publicacion segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Blog del autor: https://zyphra.com/our-work/zaya1.5-8b-diffusion
- Prompt packet: https://huggingface.co/datasets/Zyphra/prompt-packet
- Modelo base ZAYA1-8B: https://huggingface.co/Zyphra/ZAYA1-8B
