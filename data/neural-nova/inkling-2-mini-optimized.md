# neural-nova/Inkling-2-Mini-Optimized

## Resumen

Inkling-2-Mini-Optimized es un paquete de despliegue e inferencia optimizada publicado por Neural Nova sobre el modelo base Inkling-2-Mini de Thinking Machines Lab. No es un checkpoint nuevo ni un fine-tune: el repositorio documenta una receta de serving en contenedor Docker que combina decodificación especulativa DSpark con kernels compilados específicos para NVIDIA H100, aplicados sobre los pesos publicados por el modelo original. El objetivo es reducir latencia y aumentar el throughput de generación de texto sin alterar la arquitectura ni cuantizar de nuevo los pesos.

El modelo subyacente es un transformer multimodal de tipo Mixture-of-Experts con capas intermedias "looped" que se ejecutan tres veces compartiendo pesos, con 26.400 millones de parámetros totales y aproximadamente 5.400 millones de parámetros activos efectivos por token. Los pesos se publican en precisión mixta NVFP4/MXFP8 con activaciones BF16 en la configuración probada, y la ventana de contexto nativa alcanza 1.048.576 tokens (1.025.024 con DSpark activado en H100 80 GB según el ajuste automático).

La relevancia de esta ficha radica en que documenta una mejora de throughput de hasta 5,26× frente a los kernels nativos con DSpark desactivado en la carga 1K entrada / 1K salida con concurrencia 1, y un 4,32–6,61 % adicional cuando DSpark ya estaba activo. Los datos de licencia, idiomas y benchmarks de calidad del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal con capas intermedias looped (ejecución triple con pesos compartidos) |
| Parametros totales | 26,4 B |
| Parametros activos | Aproximadamente 5,4 B efectivos por token |
| Longitud de contexto | 1.048.576 tokens nativos; 1.025.024 seleccionados automáticamente en H100 80 GB con DSpark |
| Tipos de cuantizacion | Pesos NVFP4/MXFP8 publicados; activaciones BF16 en la configuración probada |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos servidos desde el repositorio upstream (thinkingmachines/Inkling-2-Mini); formato exacto no disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo Mixture-of-Experts con una innovación estructural: las capas centrales se ejecutan tres veces reutilizando los mismos pesos, lo que da lugar a 26,4 B de parámetros totales pero aproximadamente 5,4 B activos efectivos por token. Esta combinación de looped layers y MoE reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Los pesos publicados emplean precisión mixta NVFP4/MXFP8 y las activaciones se mantienen en BF16 en la configuración de serving evaluada.

El repositorio de Neural Nova no entrena ni afina el modelo: su aportación es de inferencia. Incorpora DSpark, un mecanismo de decodificación especulativa que propone siete tokens por paso para que el modelo objetivo los verifique en conjunto. Además, sustituye operaciones críticas por kernels especializados para H100: proyecciones gate/up y down del MoE en NVFP4 con tamaños de tile, planificación y profundidad de pipeline ajustados a SM90 y acumulación FP32; GEMMs BF16 para proyecciones de atención y query con cargas mediante Tensor Memory Accelerator; rutas DeepGEMM BF16 para proyecciones key/value del objetivo y de DSpark; Split-K bidireccional en la proyección de salida de atención; y GEMMs sin split para las proyecciones de vocabulario y Markov. Las rutas optimizadas se instalan antes de la captura de CUDA graphs y disponen de comprobaciones de forma, dtype, layout y dispositivo con fallback nativo. No se ha publicado información sobre el dataset de entrenamiento, número de tokens, composición ni métodos de alineación como RLHF o DPO.

## Capacidades

- Generación de texto con pipeline `text-generation` y ventana de contexto nativa de hasta 1.048.576 tokens (entrada más salida).
- Modelo multimodal según la descripción del autor, aunque las capacidades concretas de visión no se detallan en la información disponible.
- Razonamiento multi-paso y ejecución de tareas largas favorecidas por la ventana de contexto extensa.
- Decodificación especulativa DSpark con siete tokens propuestos por paso para acelerar la generación.
- Serving compatible con la API de vLLM en el puerto 8000, con endpoints `/health` y `/v1/models`.
- Ajuste automático de longitud de contexto (`--max-model-len auto`) según la memoria GPU disponible tras el warmup.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con historial largo: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con documentos adjuntos extensos sin truncar, y el throughput mejorado reduce el coste por interacción en despliegues con concurrencia moderada.
- Procesamiento de documentos legales o técnicos extensos: la ventana de contexto permite ingerir contratos, informes o manuales completos y generar resúmenes o respuestas sobre ellos en una única pasada, con la validación de una entrada de 131.104 tokens ya realizada por el autor.
- Generación de código en pipelines internos: el modelo puede integrarse en flujos de revisión o generación asistida de código dentro de un entorno con GPU H100, aprovechando la API compatible con vLLM y el throughput elevado en cargas 1K/1K y 4K/4K.
- Asistentes de investigación con contexto masivo: la combinación de ventana de un millón de tokens y decodificación especulativa permite mantener en memoria artículos, notas y transcripciones y responder preguntas con latencia reducida.
- Serving de alto rendimiento en producción: con 5,26× de throughput frente a kernels nativos sin DSpark y un 4,32–6,61 % adicional con DSpark activo, es adecuado para servicios con SLA estrictos que ya dispongan de H100 80 GB.
- Evaluación comparativa de optimizaciones de inferencia: el repositorio documenta la configuración exacta (vLLM 0.34.0rc1, CUDA 13.0, driver 580.196.07, revisión del modelo `c9d02830...`), lo que permite reproducir benchmarks y medir el impacto de cada kernel en un entorno controlado.
- Despliegue reproducible en contenedor: la imagen `registry.neural-nova.io/public/inkling2-mini:v1.0.2` con digest fijado permite desplegar el serving con un solo comando `docker run` en hosts Linux con NVIDIA Container Toolkit.

## Benchmarks y rendimiento

Los datos publicados por Neural Nova corresponden a throughput de serving en una única H100 80 GB HBM3 (SM90), con tensor parallelism 1, vLLM `0.34.0rc1.dev1235+gf2f9edcac`, CUDA 13.0 y driver 580.196.07. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Escenario | Configuración | Resultado |
|---|---|---|
| 1K entrada / 1K salida, concurrencia 1 | Kerns optimizados + DSpark vs. kernels nativos sin DSpark | Hasta 5,26× de throughput de salida |
| 1K/1K y 4K/4K, con DSpark activo | Kerns optimizados vs. kernels nativos | 4,32–6,61 % adicional de throughput |
| 64K entrada / 4K salida | Suite separada en H100 | Comparación extendida a prompts largos, valores concretos no disponibles |
| Validación funcional v1.0.2 | Seis peticiones de generación normal en H100 | Cinco respuestas puntuadas correctas y una explicativa completada |
| Validación de contexto largo | Entrada de 131.104 tokens | Completada con un token generado |

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 26,4 B de parámetros en NVFP4/MXFP8; la configuración de referencia ocupa una H100 80 GB con contexto automático de 1.025.024 tokens. No se han publicado estimaciones para cuantizaciones adicionales.
- GPU recomendadas: NVIDIA H100 80 GB HBM3 (SM90) es el hardware de referencia y el único validado en la información disponible. Los kernels optimizados están específicamente ajustados a H100.
- Cabe en GPU consumer: no disponible. El paquete está orientado a H100 y no se documenta soporte para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: imagen Docker `registry.neural-nova.io/public/inkling2-mini:v1.0.2` (digest `sha256:95b5dfa8ea7a81f253c976cbfb704a42cadc548db7ab238205a1892ea3076cf6`) sobre vLLM, con API en el puerto 8000. No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo ni latencia; solo los factores relativos de mejora frente a kernels nativos.
- Requisitos del host: Linux con Docker y NVIDIA Container Toolkit, `--ipc=host`, acceso a la GPU mediante `--gpus 'device=0'` y volumen de caché de Hugging Face para los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Optimized (Neural Nova) | 26,4 B totales, ~5,4 B activos | 1.048.576 tokens nativos | Hasta 5,26× throughput frente a kernels nativos sin DSpark en H100 | No disponible | Imagen Docker pública con digest fijado |
| Inkling-2-Mini (Thinking Machines Lab) | 26,4 B totales, ~5,4 B activos | 1.048.576 tokens | Base de referencia; sin las optimizaciones de Neural Nova | No disponible | Repositorio Hugging Face upstream |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables de otros proveedores con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El repositorio es una receta de serving, no un checkpoint nuevo: no introduce mejoras de calidad del modelo, solo de velocidad de inferencia.
- Las optimizaciones están validadas exclusivamente en NVIDIA H100 80 GB (SM90); su comportamiento en otras GPU, incluido Hopper con menos memoria o arquitecturas Ampere/Ada, no está documentado.
- La ventana de contexto seleccionada automáticamente (1.025.024 tokens con DSpark) no se ha ejercitado completa; las pruebas funcionales solo cubrieron una entrada de 131.104 tokens y seis peticiones normales.
- La licencia del modelo base y del paquete de serving no figura en la información disponible, por lo que el uso comercial requiere verificación directa con el autor antes de producción.
- Los idiomas soportados no están documentados.
- El riesgo de alucinación y los sesgos conocidos no se detallan en la información proporcionada; deben consultarse en la model card del modelo base.
- La imagen Docker y los kernels optimizados dependen de versiones concretas de vLLM, CUDA y driver; cambios de versión pueden invalidar las rutas optimizadas y provocar fallback a kernels nativos con la consiguiente pérdida de rendimiento.
- Los benchmarks publicados miden throughput relativo, no calidad de las respuestas ni latencia absoluta, y se realizaron con concurrencia 1 y 4 en una única GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neural-nova/Inkling-2-Mini-Optimized
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Imagen Docker: `registry.neural-nova.io/public/inkling2-mini:v1.0.2` (digest `sha256:95b5dfa8ea7a81f253c976cbfb704a42cadc548db7ab238205a1892ea3076cf6`)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
