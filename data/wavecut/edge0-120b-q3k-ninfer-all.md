# WaveCut/Edge0-120B-q3k-NInfer-all

## Resumen

Edge0-120B-q3k-NInfer-all es la conversión al formato NInfer v4, realizada por WaveCut, del modelo Edge0-120B-q3k, una mezcla de expertos (MoE) de 120.000 millones de parámetros construida por Edge0 sobre Qwen3.8-Flash-Next. El modelo es multimodal (texto, imagen y vídeo) y soporta llamadas a herramientas, con 48 capas y 512 expertos enrutados por capa, organizados en 8 grupos cuyos encoders y decoders proyectan entre los 2.560 valores del modelo y los 1.280 en los que computan los expertos.

La relevancia de esta ficha concreta reside en el empaquetado: un único archivo de 34,59 GiB que reúne los pesos cuantizados en q3k, el bloque de borrador MTP para decodificación especulativa y la torre de visión. El motor NInfer-all permite ejecutarlo en una sola GPU de 24 GB manteniendo los expertos enrutados en memoria host o en disco, o en una GPU de 48 GB con todos los expertos residentes en VRAM. Incluye además una tabla de n-gramas FP8 de 48,38 GiB que el motor lee desde disco para acelerar la decodificación.

El modelo base fue actualizado el 16 de noviembre de 2026 tras detectarse un defecto en los encoders y decoders anteriores que se manifestaba en tareas de agente y conversaciones largas con llamadas a herramientas; esta conversión incorpora los encoders y decoders corregidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE latente (48 capas, 512 expertos enrutados por capa en 8 grupos) |
| Parámetros totales | 120.000 millones (denominación del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens en los ejemplos de lanzamiento; se menciona una configuración de 65.536 en la sección de velocidad |
| Tipos de cuantización | q3k (formato nativo NInfer v4); tabla de n-gramas en FP8; alternativa IQ4_NL para la tabla |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiqueta `other`) |
| Formato de pesos | `.ninfer` (NInfer v4); el modelo base usa GGUF |
| Biblioteca | ninfer |
| Tamaño del repositorio | 74,3 GB |
| Pipeline | image-text-to-text |
| Modelo base | Edge0/Edge0-120B-q3k (revisión `fc07184a793e`) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de tipo latente: cada una de las 48 capas contiene 512 expertos enrutados distribuidos en 8 grupos. El encoder y el decoder de cada grupo proyectan entre el espacio de 2.560 dimensiones del modelo y el espacio de 1.280 dimensiones en el que operan los expertos, lo que reduce el coste computacional y de memoria de la parte experta. El modelo deriva de Qwen3.8-Flash-Next, según indica la model card.

El paquete NInfer v4 integra en un solo archivo los pesos q3k, un bloque de borrador MTP (multi-token prediction) para decodificación especulativa y la torre de visión, que ocupa 0,9 GB de memoria de GPU cuando se activa con `--vision`. El motor lee 16 filas de la tabla de n-gramas por token directamente desde el archivo, de modo que la tabla consume espacio en disco y no en VRAM. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno.
- Comprensión de imágenes y vídeo mediante la torre de visión integrada (se activa con `--vision`, 0,9 GB de VRAM adicionales).
- Llamadas a herramientas (tool calling / function calling), según la model card.
- Ejecución de tareas de agente con múltiples pasos; la model card menciona explícitamente el uso en "agent work" con conversaciones largas y llamadas a herramientas.
- Decodificación especulativa mediante el bloque MTP incluido en el archivo, con parámetros `--spec mtp`, `--draft-tokens` y `--draft-min-p`.
- Aceleración por tabla de n-gramas FP8 leída desde disco.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes con llamadas a herramientas en producción: el modelo soporta tool calling y razonamiento multi-paso, y la corrección de los encoders y decoders de noviembre de 2026 está orientada precisamente a fiabilidad en tareas de agente y conversaciones largas con herramientas.
- Atención al cliente multimodal: puede procesar texto e imágenes en una misma conversación con hasta 32.768 tokens de contexto, lo que permite adjuntar capturas o documentos y mantener el hilo durante múltiples turnos.
- Análisis de vídeo e imagen en pipelines de inspección: la torre de visión integrada permite describir o clasificar contenido visual dentro de un flujo automatizado, con un coste de 0,9 GB de VRAM adicional.
- Generación asistida de código con herramientas: el soporte de function calling permite integrar el modelo en flujos donde deba invocar ejecutores, linters o APIs de repositorio.
- Despliegue en estación de trabajo con una sola GPU de 24 GB: con `--expert-residency host` o `disk`, el modelo cabe en tarjetas consumer o de gama profesional de 24 GB, lo que lo hace viable para prototipado local sin clúster.
- Servicio de inferencia con GPU de 48 GB: con todos los expertos en VRAM (unos 36 GB antes del contexto), se obtiene la configuración de menor latencia para servir peticiones concurrentes con `ninfer-serve`.
- Evaluación comparativa de cuantizaciones: la alternativa IQ4_NL de la tabla de n-gramas (26,92 GiB frente a 48,38 GiB) permite medir el impacto en perplejidad (0,26 % superior según la model card) cuando el espacio en disco es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comparación de perplejidad entre tablas de n-gramas: la tabla IQ4_NL de Qwen3.8-Flash-Next obtiene un 0,26 % más de perplejidad que la tabla FP8 recomendada.

## Requisitos de hardware

- VRAM en una GPU de 48 GB: todos los expertos residentes en GPU, aproximadamente 36 GB antes de contar el contexto.
- VRAM en una GPU de 24 GB: es posible manteniendo los expertos enrutados en memoria host (`--expert-residency host`) o en disco (`--expert-residency disk`), con los más usados en caché en la GPU.
- Memoria host: 28,6 GB para la modalidad `--expert-residency host`.
- Torre de visión: 0,9 GB adicionales de VRAM al activar `--vision`.
- Almacenamiento: archivo de pesos de 34,59 GiB más la tabla de n-gramas FP8 de 48,38 GiB (o 26,92 GiB con la tabla IQ4_NL).
- GPUs recomendadas: no se especifican modelos concretos; la model card cita "una tarjeta NVIDIA de 24 GB" y "una tarjeta de 48 GB".
- Opciones de despliegue: exclusivamente NInfer-all (versión 2026-12-17.1 o posterior para leer archivos v4; 2026-12-24.3 usada en las comprobaciones). Hay builds para Linux y Windows y una imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card remite a una sección de velocidad con una configuración de 65.536 tokens de contexto, pero los datos concretos no están incluidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Edge0-120B-q3k-NInfer-all | 120.000 M (MoE) | 32.768 (hasta 65.536 según configuración) | Texto, imagen, vídeo | edge0-community-model-license-1.0 | `.ninfer` / NInfer-all |
| Edge0-120B-q3k (base) | 120.000 M (MoE) | no disponible | Texto, imagen, vídeo | edge0-community-model-license-1.0 | GGUF |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Edge0-120B-q3k es la referencia directa: comparte arquitectura y licencia, pero la conversión NInfer v4 añade el empaquetado único con MTP y torre de visión, además de los encoders y decoders corregidos. Qwen3.8-Flash-Next aparece como origen arquitectónico y como fuente de la tabla de n-gramas alternativa, pero no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo se ejecuta en NInfer-all; no hay soporte documentado para otros runtimes, lo que limita la portabilidad y crea dependencia de un proyecto mantenido por un único autor que solicita patrocinio para cubrir el coste de sus alquileres de GPU.
- Los encoders y decoders publicados antes del 16 de noviembre de 2026 tenían un defecto que se manifestaba en tareas de agente y conversaciones largas con llamadas a herramientas; cualquier descarga anterior de `Edge0-120B-q3k-ninfer-v3.ninfer` debe sustituirse.
- La licencia `edge0-community-model-license-1.0` está etiquetada como `other`; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que es necesario revisar el archivo LICENSE antes de desplegar en producción.
- La modalidad de expertos en disco (`--expert-residency disk`) implica lecturas desde almacenamiento en cada token y, presumiblemente, una latencia mayor; no se han publicado cifras de rendimiento para comparar las tres modalidades.
- La tabla de n-gramas FP8 ocupa 48,38 GiB en disco; la alternativa IQ4_NL reduce el espacio a 26,92 GiB pero empeora la perplejidad un 0,26 %.
- No se han publicado datos sobre sesgos, tasas de alucinación, idiomas soportados ni evaluaciones de seguridad.
- El contexto de 32.768 tokens en los ejemplos de lanzamiento es inferior al de muchos modelos de su categoría; la model card menciona una configuración de 65.536 sin detallar sus requisitos de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-all
- Pesos NInfer v4: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-all/blob/main/Edge0-120B-q3k-ninferall-v4.ninfer
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL alternativa: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Revisión del modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k/tree/fc07184a793ecf07a250ad2531f7bfa14dab9179
- Discusión sobre el defecto de los encoders y decoders: https://huggingface.co/Edge0/Edge0-120B-q3k/discussions/2
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-24.3: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.3
- Release 2026-12-28.8: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-28.8
- Guía de configuración de Edge0: https://iamwavecut.github.io/ninfer-all/docs/edge0.html
- Contacto del autor para patrocinio: https://selit.ski/#contact
