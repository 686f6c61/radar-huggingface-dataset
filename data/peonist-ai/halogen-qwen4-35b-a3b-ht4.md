# peonist-ai/halogen-qwen4-35b-a3b-ht4

## Resumen

halogen-qwen4-35b-a3b-ht4 es una cuantización de 4 bits del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) publicada por peonist-ai en formato propietario `.hgn`, diseñada específicamente para ejecutarse en hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). No es un checkpoint utilizable en transformers, vLLM o llama.cpp: requiere el motor de inferencia halogen-flash-server, un servidor con API compatible con OpenAI que carga el checkpoint, una tabla de búsqueda n-gram, una cabeza de drafting entrenada para decodificación especulativa y una torre de visión opcional para entrada de imágenes.

La relevancia del modelo radica en su enfoque en inferencia local de alta concurrencia sobre una APU con memoria unificada: el servidor pinnea aproximadamente 17 GiB de pesos y reserva unos 25 GiB para el pool de KV, con una longitud de contexto configurada por defecto de 262.144 tokens. Con el modo de concurrencia activado, el motor reporta hasta 436 tok/s agregados en 64 flujos simultáneos, lo que lo posiciona como una alternativa orientada a despliegues multi-sesión en un único equipo de escritorio.

El repositorio, de 41,0 GB, incluye el checkpoint de 18,4 GB, la tabla n-gram de 20,5 GB, dos versiones de la cabeza drafter (510 MB y 56 MB), la torre de visión de 893 MB y dos bloqueadores opcionales de 305 MB cada uno. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura A3B del modelo base; desglose exacto no disponible) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (configuracion por defecto del servidor halogen) |
| Tipos de cuantizacion | 4 bits por peso en formato HT (trellis-coded); existe variante de 5 bits en halogen-qwen4-35b-a3b-ht5 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` (formato propietario de halogen; no compatible con safetensors, GGUF, transformers, vLLM ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 4 bits del Qwen4-35B-A3B de Qwen. La arquitectura subyacente es un transformer Mixture-of-Experts, con 35B parámetros totales y 3B activos por token segun la nomenclatura del modelo base. Los pesos del tronco y de los expertos enrutados se almacenan en el formato HT de halogen, con codificación de trellis a 4 bits por peso. El checkpoint ocupa 18,4 GB en disco, frente a los 41,0 GB totales del repositorio, que incluyen artefactos auxiliares.

El sistema incorpora dos componentes adicionales que modifican el comportamiento de inferencia: una tabla de búsqueda n-gram de 20,5 GB que el modelo lee en la capa 1 (se accede desde disco mediante caché de ficheros, nunca residente en memoria) y una cabeza de drafting entrenada (drafter-v2, 510 MB, para halogen 0.22.4 en adelante) utilizada para decodificación especulativa. Existen además dos bloqueadores opcionales de 305 MB (dflash2 y dflash2-ht5-mixed) activables con `HALOGEN_DRAFTER=block`, y una torre de visión de 893 MB para entrada de imágenes desde halogen 0.22.2. Los datos de entrenamiento originales del modelo base no se detallan en la información disponible.

## Capacidades

- Generación de texto con modalidad de razonamiento (thinking) y sin razonamiento; el nivel de esfuerzo se controla mediante `reasoning_effort` según la plantilla del modelo.
- Soporte de tool calling y function calling, confirmado como funcional en la API compatible con OpenAI.
- Capacidad multilingüe: no detallada; los idiomas soportados figuran como no disponibles.
- Procesamiento de imágenes mediante la torre de visión opcional (`HALOGEN_VISION_TOWER=1`), disponible desde halogen 0.22.2.
- Decodificación especulativa con cabeza drafter entrenada, operativa hasta 8 flujos concurrentes.
- Prompt lookup bajo muestreo que conserva exactamente la distribución de salida.
- Modo de concurrencia activado por defecto: entre 17 y 64 flujos ejecutan decode en una sola pasada.
- Servicio mediante API compatible con OpenAI en el puerto 8731, con id de modelo `halogen-qwen4-35b-a3b`.

## Casos de uso

- Asistente de programación local: el modelo puede gestionar conversaciones multi-turno con contexto de 262.144 tokens, suficiente para sesiones largas de edición de código con historiales extensos, y funciona con tool calling para integrarse en flujos de edición automática.
- Servidor de atención a múltiples sesiones simultáneas: con el modo de concurrencia por defecto (hasta 64 flujos en decode) y 436 tok/s agregados en 64 streams, un único equipo Strix Halo puede atender varios usuarios en paralelo sin degradar drásticamente el rendimiento.
- Análisis de imágenes dentro de pipelines de razonamiento: con la torre de visión activada, el modelo puede recibir capturas de pantalla, diagramas o documentos escaneados y combinarlos con razonamiento textual, útil en automatización de revisión de interfaces o extracción de información.
- Agentes multi-paso en local: la combinación de tool calling, modo thinking con `reasoning_effort` y contexto largo permite ejecutar agentes que llaman a APIs internas y mantienen estado durante decenas de turnos, sin depender de servicios externos.
- Evaluación de modelos en memoria unificada: el repo permite a investigadores probar un MoE de 35B en una APU con 128 GB, usando el modo de concurrencia y la tabla n-gram para medir el impacto de la cuantización de 4 bits frente a la versión de 5 bits disponible en halogen-qwen4-35b-a3b-ht5.
- Generación asistida por bloques en lotes: los drafter block opcionales (`HALOGEN_DRAFTER=block`) permiten acelerar la generación de respuestas en tareas batch donde la latencia por token importa menos que el throughput agregado.
- Prototipado de aplicaciones con API OpenAI-compatible: al exponer el mismo formato que la API de OpenAI en el puerto 8731, se puede apuntar código existente al servidor local cambiando solo la URL base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento medido es de velocidad de inferencia en hardware Strix Halo (Ryzen AI Max+ 395, 128 GB, imagen 0.22.0, drafter activado, 4 slots por defecto, sin front-end HTTP en la medida):

| Escenario | tok/s |
|---|---|
| 1 flujo, decode | 161 greedy / 134 sampled |
| 8 flujos, decode (total) | 238 greedy / 219 sampled |
| 64 flujos, decode (total) | 436 greedy / 408 sampled |
| Prefill con 32k tokens | 3.300 |

Las medidas de decode se obtuvieron con prompts de 3.840 tokens procedentes de conversaciones de código y agentes, cada flujo con un prompt distinto.

## Requisitos de hardware

- Memoria unificada: planificar 18,4 GB para el checkpoint, hasta 20,5 GB de caché de ficheros para la tabla n-gram y 510 MB para la cabeza drafter. En la configuración por defecto (4 slots, 262.144 tokens de contexto), el servidor pinnea unos 17 GiB de pesos y reserva unos 25 GiB para el pool de KV y memoria de trabajo; la caché de la tabla n-gram va aparte.
- Hardware objetivo: APU AMD Strix Halo (gfx1151), específicamente Ryzen AI Max+ 395 con 128 GB. Los benchmarks reportados se midieron en una unidad de este tipo.
- GPU dedicadas (A100, H100, RTX 4090, etc.): no disponible. El motor halogen es específico para gfx1151; no hay constancia de soporte en otras GPU.
- Cabe en GPU de consumo: no disponible para GPU convencionales; para Strix Halo, los cálculos anteriores indican que requiere una configuración de 128 GB de memoria unificada para ejecutar la configuración por defecto.
- Opciones de despliegue: exclusivamente halogen-flash-server (imagen de contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.27.1` o posterior), en Podman o Docker con acceso a `/dev/kfd` y `/dev/dri`. No es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el prefill a 32k es de 3.300 tok/s y el decode agregado llega a 436 tok/s en 64 flujos.

## Comparativa con modelos similares

Los modelos comparables en la misma categoría (MoE de 35B con 3B activos, cuantizados y orientados a hardware específico) no aparecen en la información proporcionada. Se incluye como referencia la versión de 5 bits del mismo proyecto:

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos (base) | 262.144 tokens | `.hgn` (4 bits) | Apache 2.0 | Strix Halo (gfx1151) |
| halogen-qwen4-35b-a3b-ht5 | 35B totales / 3B activos (base) | no disponible (probablemente el mismo) | `.hgn` (5 bits), ~5 GB mayor | Apache 2.0 | Strix Halo (gfx1151) |

No se dispone de datos de rendimiento de la variante de 5 bits ni de modelos comparables equivalentes en la información disponible.

## Limitaciones y advertencias

- Los pesos están en formato `.hgn` propietario y no cargan en transformers, vLLM ni llama.cpp; el único motor compatible es halogen-flash-server 0.22.0 o posterior. Esto limita la portabilidad a infraestructura AMD Strix Halo.
- La tabla n-gram se accede desde disco mediante caché de ficheros: el rendimiento puede verse afectado por la velocidad del almacenamiento y por la presión de memoria del sistema.
- La licencia Apache 2.0 proviene del modelo base; conviene revisar si los componentes adicionales (tabla n-gram, drafter, vision tower) tienen términos propios; existe un archivo LICENSE-DFlash2 para el bloqueador con licencia distinta.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del modelo base Qwen4.
- No hay benchmarks de evaluación publicados, por lo que la calidad frente a alternativas no está cuantificada.
- El modelo base es un MoE de 35B, por lo que el sesgo de alucinación y el comportamiento en dominios especializados no están caracterizados en esta cuantización.
- La decodificación especulativa con drafter está limitada a 8 flujos; por encima de eso, el modo de concurrencia sigue operando pero sin el beneficio del drafter.
- El servidor reserva ~25 GiB para KV y memoria de trabajo con la configuración por defecto; configuraciones de más de 4 slots (como 64 flujos con `HALOGEN_KV_POOL_POSITIONS=393216`) requieren ajustar los parámetros manualmente.
- No se han encontrado datos de evaluación de vision tower en la documentación disponible; la funcionalidad de imágenes está disponible pero su calidad no está documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Variante de 5 bits: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Motor de inferencia halogen: https://github.com/peonist-ai/halogen-flash-server
- Configuración del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentación de imágenes: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
