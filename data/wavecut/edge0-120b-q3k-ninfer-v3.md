# WaveCut/Edge0-120B-q3k-NInfer-v3

## Resumen

Edge0-120B-q3k-NInfer-v3 es la conversión al runtime NInfer (v3/v4) del modelo Edge0-120B-q3k, un mixture of experts multimodal de 120 000 millones de parámetros construido por Edge0 sobre Qwen3.8-Flash-Next. WaveCut publica esta variante empaquetada en un único archivo `.ninfer` (34,59 GiB) que incluye el bloque MTP de decodificación especulativa y la torre de visión, pensada para ejecutarse con el motor propietario NInfer-all sobre una sola GPU NVIDIA.

El modelo resuelve el cuello de botella de memoria de un MoE de este tamaño: sus 48 capas contienen 512 expertos enrutados en 8 grupos, pero solo una fracción se activa por token. NInfer-all permite residir los expertos en GPU (sobre una tarjeta de 48 GB), en memoria host (28,6 GB de RAM) o en disco, con caché en GPU de los expertos más usados. Es relevante ahora porque, con decodificación especulativa MTP y la tabla de n-gramas FP8, ofrece inferencia multimodal (texto, imagen y vídeo) con tool calling en hardware de consumo o single-GPU, algo poco habitual en modelos de escala 120B.

La versión v3 corrige un defecto de los encoders y decoders anteriores publicado por Edge0 el 16 de noviembre de 2026, que se manifestaba en tareas de agente y conversaciones largas con llamadas a herramientas; el archivo antiguo permanece en el repositorio para launchers de versiones previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (latent MoE) sobre Qwen3.8-Flash-Next: 48 capas, 512 expertos enrutados en 8 grupos, con encoder y decoder por grupo que proyectan entre 2.560 y 1.280 dimensiones |
| Parametros totales | 120B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | Configurable en `ninfer-serve`; en los ejemplos de la model card se lanza con `--max-context 32768` (el fragmento de la sección de velocidad menciona 65.536 como entrada de un benchmark) |
| Tipos de cuantizacion | q3k (hereda de Edge0-120B-q3k), tabla de n-gramas en FP8; alternativa IQ4_NL de tabla |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | archivo `.ninfer` propio de NInfer (34,59 GiB); el modelo base está en GGUF |

## Arquitectura y entrenamiento

El modelo es un MoE de 48 capas con 512 expertos enrutados organizados en 8 grupos. Cada grupo dispone de un encoder y un decoder que realizan una proyección latente: transforman el vector de 2.560 valores del modelo a 1.280 dimensiones, donde computan los expertos del grupo. Esta factorización reduce el coste de enrutado y de memoria frente a un MoE clásico. El modelo base, Edge0-120B-q3k, fue entrenado por Edge0 sobre Qwen3.8-Flash-Next; no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La conversión de WaveCut añade dos piezas al artefacto: el bloque MTP (multi-token prediction) para decodificación especulativa y la torre de visión, que ocupa 0,9 GB de VRAM adicionales y se activa con el flag `--vision`. El motor NInfer-all combina esto con una tabla de n-gramas FP8 (48,38 GiB en disco) que aporta draft tokens para speculative decoding; NInfer lee 16 filas de la tabla por token desde el fichero, por lo que ocupa disco y no VRAM. Si falta espacio, la tabla IQ4_NL de Qwen3.8-Flash-Next (26,92 GiB) tiene un coste de +0,26 % de perplejidad.

## Capacidades

- Generación de texto y razonamiento multirramo en una ventana de contexto lanzable hasta 32 768 tokens en los ejemplos oficiales.
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`), con la torre de visión habilitada mediante `--vision`.
- Tool calling y function calling nativos, orientados a flujos de agente.
- Razonamiento multi-paso en conversaciones largas; la versión v3 corrige específicamente los fallos en este escenario.
- Decodificación especulativa mediante bloque MTP y tabla de n-gramas, con parámetros `--spec mtp --draft-tokens 3 --draft-min-p 0.5`.
- Hospitalidad de residencia híbrida: expertos en GPU, en memoria host o en disco, manteniendo una caché en VRAM de los expertos más usados.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con tool calling para consultar pedidos y bases de datos, con 32 768 tokens de contexto y la corrección de la versión v3 en diálogos largos con herramientas.
- Agentes de navegación y automatización: gracias a la comprensión de imagen y vídeo, puede interpretar capturas de pantalla o grabaciones de interfaz y emitir llamadas a herramientas, ejecutándose en una única GPU de 48 GB.
- Análisis multimodal de documentos: combinar texto e imágenes (figuras, tablas escaneadas) en tareas de extracción y resumen, con la torre de visión añadiendo solo 0,9 GB de VRAM.
- Asistencia sobre código con herramientas: el soporte de function calling permite integrar ejecución de código y consulta de ficheros en un flujo de agente, beneficioso para tareas de depuración iterativa.
- Despliegue en servidor con presupuesto de GPU limitado: con expertos en memoria host (28,6 GB) o en disco, el modelo cabe en una tarjeta de 24 GB, útil para prototipos y equipos de investigación.
- Experimentación con decodificación especulativa: sirve para evaluar el impacto de MTP y tablas de n-gramas FP8 frente a IQ4_NL en latencia y perplejidad dentro de pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona la variante IQ4_NL de la tabla de n-gramas con un 0,26 % de perplejidad superior, sin valores absolutos ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM con todos los expertos en GPU: alrededor de 36 GB antes de contar el contexto, sobre una tarjeta de 48 GB.
- VRAM en modo host: una tarjeta de 24 GB, reservando además 28,6 GB de memoria host para fijar los expertos.
- VRAM en modo disco: tarjeta de 24 GB con menor uso de RAM, a costa de latencia por lecturas del fichero.
- Torre de visión: 0,9 GB adicionales de VRAM cuando se usa `--vision`.
- Tabla de n-gramas: 48,38 GiB de espacio en disco (FP8) o 26,92 GiB (IQ4_NL); no consume VRAM.
- GPU recomendadas: NVIDIA de 48 GB (por ejemplo A6000, L40S o A100 40/80 GB según disponibilidad) para residencia completa; cualquier NVIDIA de 24 GB (RTX 4090, RTX 3090, L4) para modos host o disco.
- Opciones de despliegue: exclusivamente el runtime NInfer-all 2026-12-17.1 o posterior (la primera versión que lee ficheros v4); builds para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el fragmento de la sección de velocidad está cortado y no incluye cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Edge0-120B-q3k-NInfer-v3 (este) | 120B (MoE, 512 expertos, 8 grupos) | configurable, 32K en los ejemplos | edge0-community-model-license-1.0 | NInfer-all | Conversión de WaveCut con MTP y visión; corrige el defecto de encoders/decoders |
| Edge0-120B-q3k (base) | 120B | no disponible | Edge0 (no especificada) | GGUF | Modelo base de Edge0; no incluye el artefacto `.ninfer` ni la corrección v3 |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | multiplataforma | Arquitectura de referencia sobre la que Edge0 construye el MoE; su tabla de n-gramas IQ4_NL es la alternativa de bajo peso |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí. Tampoco se ofrecen alternativas de la misma categoría fuera del ecosistema Edge0/Qwen.

## Limitaciones y advertencias

- Dependencia exclusiva del runtime NInfer-all: el formato `.ninfer` no es portable a ecosistemas estándar de inferencia.
- Requiere la tabla de n-gramas como recurso obligatorio, con un consumo de disco de hasta 48,38 GiB.
- La licencia edge0-community-model-license-1.0 no es una licencia de código abierto estándar; deben revisarse sus términos antes de uso comercial.
- El modelo base está sentenciado por repetición de tokens y alucinaciones? No hay datos publicados al respecto en la información disponible.
- La versión v3 corrige un defecto de los encoders y decoders que afectaba a tareas de agente y conversaciones largas con tool calls; conviene verificar la versión de los ficheros descargados.
- Idiomas soportados no documentados; no hay garantía de comportamientos multilingües.
- El autor solicita patrocinio para mantener la infraestructura de GPU del proyecto; no hay garantía de soporte continuo.
- La ventana de contexto efectiva requiere VRAM adicional según la longitud configurada con `--max-context`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Revisión concreta del base: https://huggingface.co/Edge0/Edge0-120B-q3k/tree/fc07184a793ecf07a250ad2531f7bfa14dab9179
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-24.3: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.3
- Release 2026-12-28.8: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-28.8
- Guía de Edge0: https://iamwavecut.github.io/ninfer-all/docs/edge0.html
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Anterior NInfer-all v4: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-all/blob/main/Edge0-120B-q3k-ninferall-v4.ninfer
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Discusión del defecto: https://huggingface.co/Edge0/Edge0-120B-q3k/discussions/2
- Contacto del autor: https://selit.ski/#contact
