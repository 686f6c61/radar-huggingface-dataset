# zhouzqthu/Qwen4-35B-A3B-Uncensored-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6h-mtp es una cuantizacion de 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario zhouzqthu. Se trata de una version "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B original de Qwen, un modelo de mezcla de expertos (MoE) multimodal con vision, razonamiento activado por defecto y una ventana de contexto de 1M tokens.

El checkpoint ha sido producido con el cuantizador oQ de oMLX para Apple Silicon, empleando una rotacion de Hadamard (layout oQh) en las matrices de expertos y preservando la cabeza de prediccion multi-token (MTP) para decodificacion especulativa. El resultado pesa 48,5 GB (frente a los 113,6 GB del base en BF16), con una media de 6,76 bits por peso en los tensores del modelo de lenguaje y la torre de vision intacta en BF16.

Su relevancia radica en que permite ejecutar un MoE de 35B parametros (3B activos) con vision y contexto de 1M en hardware Apple Silicon con un consumo de memoria razonable, manteniendo la decodificacion especulativa y sin las restricciones de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con vision y capas DeltaNet |
| Parametros totales | 35B |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 6 bits (afin, grupo 64) con rotacion Walsh-Hadamard en expertos; 8 bits en embeddings, LM head, proyecciones de atencion/DeltaNet, mixers de hiperconexion, puertas e indexadores; torre de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en layout oQ/oQh de oMLX (MLX para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE de 35B parametros totales con aproximadamente 3B activos por token, que incorpora capas DeltaNet junto con atencion estandar, vision y razonamiento por defecto. La version "uncensored" se obtiene mediante ablacion direccional ("abliteration") sobre los pesos del modelo original, eliminando los mecanismos de rechazo sin reentrenamiento adicional. La model card del base reporta una tasa de rechazos de 2/100 con el modo de razonamiento desactivado y un MMLU del 71,3%.

Este checkpoint concreto es exclusivamente una cuantizacion: no incluye fine-tuning. Los expertos enrutados y compartidos se cuantizan a 6 bits con rotacion de Hadamard (una escala por fila), mientras que las matrices sensibles se mantienen a 8 bits segun las estadisticas de importancia del imatrix, calibrado sobre un corpus de codigo y multilingue de hasta 512 muestras x 512 tokens. La cabeza MTP se preserva cuantizada igual que el backbone para permitir decodificacion especulativa. El tokenizador y el procesador no se modifican respecto al base, y requieren `trust_remote_code=True` y `tiktoken` porque Qwen4 usa un protocolo de codificacion de chat propio en lugar de una plantilla Jinja estandar.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento activado por defecto, con modo de pensamiento desactivable mediante `chat_template_kwargs` con `reasoning_effort: off` (etiquetas think internas).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Generacion de codigo y matematicas, segun las capacidades del modelo base Qwen4.
- Decodificacion especulativa mediante cabeza MTP preservada en la cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el modelo cabe en 48,5 GB y puede servirse con oMLX exponiendo una API compatible con OpenAI, adecuado para entornos donde no se quiere depender de la nube.
- Analisis de documentos extensos: gracias a la ventana de 1M tokens, permite cargar libros, informes o bases de codigo completas en una sola pasada sin fragmentacion.
- Procesamiento de imagenes con descripcion o extraccion de informacion: la torre de vision en BF16 permite tareas image-text-to-text como transcripcion de diagramas, capturas o documentos escaneados.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o pipelines de desarrollo que consuman la API de oMLX, con decodificacion especulativa MTP para reducir la latencia.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el base.
- Prototipado de agentes conversacionales sin restricciones de contenido: util en entornos de investigacion donde se requiere explorar respuestas sin filtros de rechazo.
- Razonamiento multi-paso en local: con el modo de pensamiento activado y contexto largo, es aplicable a tareas de analisis complejo que requieran encadenar inferencias sobre documentos grandes.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del modelo base (medidos en BF16, no en esta cuantizacion):

| Metrica | Valor |
|---|---|
| Tasa de rechazos (thinking off) | 2/100 |
| MMLU | 71,3% |

No se han publicado resultados de benchmarks especificos para este checkpoint cuantizado en la informacion disponible. La model card advierte que los rechazos no se han vuelto a medir tras la cuantizacion y que la tasa de aceptacion de la cabeza MTP en estos pesos no se ha medido.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48,5 GB (45,2 GiB) para los pesos; se necesita memoria adicional para el contexto KV, que crece con la longitud de secuencia.
- Hardware objetivo: Apple Silicon con macOS 26 o superior (el modelo usa el runtime oMLX). No es compatible con CUDA ni con llama.cpp en su formato actual.
- Cabe en Mac con 64 GB o mas de memoria unificada; en equipos de 48 GB el margen es muy ajustado.
- Despliegue: oMLX (aplicacion o servidor headless con API compatible con OpenAI). No se mencionan vLLM, TGI ni Ollama como opciones compatibles con este layout.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede activarse en los ajustes de oMLX para acelerar la generacion, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp (este) | 35B MoE (~3B activos) | 1M | Apache-2.0 | MLX oQ/oQh, 6 bits | Vision, MTP preservado, solo Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE (~3B activos) | 1M | Apache-2.0 | BF16 safetensors (113,6 GB) | Modelo base sin cuantizar, mismo comportamiento |
| Qwen/Qwen4-35B-A3B | 35B MoE (~3B activos) | 1M | Apache-2.0 | BF16 safetensors | Modelo original con rechazos activos |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La abliteration edita los expertos enrutados; la model card del base advierte que una cuantizacion agresiva de esos expertos puede debilitar el efecto. Este checkpoint mantiene los expertos a 6 bits con rotacion de Hadamard, pero los rechazos no se han re-medido en estos pesos.
- Los numeros de evaluacion del base (MMLU 71,3%, rechazos 2/100) se midieron en BF16, no en esta cuantizacion.
- La tasa de aceptacion de la cabeza MTP no se ha medido en estos pesos.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0 heredada del base, pero los pesos originales de Qwen4 pertenecen a Qwen; conviene verificar los terminos aplicables al uso comercial.
- Compatibilidad limitada: el formato oQ/oQh solo funciona en oMLX sobre Apple Silicon con macOS 26 o superior; no es portable a otros runtimes sin reconversion.
- Requiere `trust_remote_code=True` y `tiktoken` para el tokenizador; el protocolo de chat de Qwen4 no es una plantilla Jinja estandar, aunque se incluye una plantilla compatible en `tokenizer-compat/`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhouzqthu/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oQ: https://github.com/jundot/omlx
- Runtime oMLX: https://github.com/jundot/omlx
- README del tokenizador del base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/blob/main/README-tokenizer.md
- Informe de calibracion imatrix: https://huggingface.co/zhouzqthu/Qwen4-35B-A3B-Uncensored-oQ6h-mtp/blob/main/oq_imatrix_report.json
