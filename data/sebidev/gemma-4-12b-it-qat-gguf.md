# sebidev/gemma-4-12B-it-qat-GGUF

## Resumen

Gemma 4 12B IT QAT GGUF es una cuantización en formato GGUF del checkpoint instruction-tuned Gemma 4 12B de Google DeepMind, publicada por el usuario sebidev. El modelo base (`google/gemma-4-12B-it-qat-q4_0-unquantized`) es un checkpoint QAT (Quantization-Aware Training) del que se extrajeron pesos de media precisión para su posterior conversión a GGUF, lo que permite conservar una calidad cercana a bfloat16 con una huella de memoria notablemente menor.

Gemma 4 es una familia multimodal de Google DeepMind que procesa texto, imagen, vídeo y audio (audio nativo en E2B, E4B y 12B) y genera texto. Esta variante de 12B es densa, con aproximadamente 11.900 millones de parámetros, ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. La licencia declarada es Apache 2.0.

La relevancia de esta publicación radica en que empaqueta el modelo en GGUF (con soporte de decodificación especulativa mediante un drafter MTP incluido), lo que facilita su despliegue en llama.cpp y en entornos de consumo, además de servir como punto de partida para ajuste fino en Unsloth.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con modo de razonamiento configurable |
| Parámetros totales | 11.907.350.576 (≈11,9B) |
| Parámetros activos | No aplica (modelo denso; la variante MoE de la familia es 26B A4B) |
| Longitud de contexto | Hasta 256K tokens (la model card indica 128K para los modelos pequeños; el 12B figura en el rango de 256K) |
| Tipos de cuantización | GGUF Q4_0 (base QAT); drafter MTP en Q4_0 "smart"; otras precisiones en la carpeta `MTP/` |
| Idiomas soportados | Más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,7 GB); checkpoint base en formato unquantized Q4_0 |
| Pipeline | any-to-any (entrada texto/imagen/audio/vídeo, salida texto) |
| Librería | transformers |
| Tamaño del repo | 9,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 en su variante densa de 12B: un transformer multimodal que acepta texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio (audio nativo en las variantes E2B, E4B y 12B), y produce texto. Incluye modos de razonamiento ("thinking") configurables, pensados para tareas de razonamiento multi-paso, código y matemáticas.

El checkpoint del que deriva esta publicación es un QAT (Quantization-Aware Training): Google entrenó el modelo simulando la cuantización para que, al reducir la precisión, la degradación de calidad respecto a bfloat16 sea mínima. De ese pipeline se extrajeron pesos de media precisión en formato Q4_0 "unquantized", que sebidev convirtió a GGUF. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni confirma si hubo RLHF o DPO; sí indica que existen variantes preentrenadas e instruction-tuned. La innovación destacable es el drafter MTP (Multi-Token Prediction) incluido en el repo (`mtp-gemma-4-12B-it.gguf`), que habilita decodificación especulativa: comparte la caché KV del modelo objetivo y no altera la salida, ya que el modelo principal verifica cada token propuesto.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables.
- Codificación y matemáticas, orientado a tareas de razonamiento multi-paso.
- Multimodalidad de entrada: texto, imagen (resolución y relación de aspecto variables), vídeo y audio (audio nativo en el 12B).
- Soporte multilingüe en más de 140 idiomas.
- Tool calling / function calling (la model card muestra ejemplos de tool-calling en Unsloth Studio).
- Flujos de agente y razonamiento multi-paso gracias al modo thinking y al contexto largo.
- Decodificación especulativa mediante drafter MTP para acelerar la inferencia.
- Ajuste fino posible en Unsloth (incluido Unsloth Studio).

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial extenso aprovechando la ventana de hasta 256K tokens, con salida de texto y entrada opcional de imágenes enviadas por el usuario.
- Generación de código en producción: integración en pipelines de CI/CD mediante tool calling para consultar repositorios, ejecutar tests o proponer parches, con modo thinking para tareas de depuración complejas.
- Análisis de documentos con imágenes: extracción de información de capturas, gráficos o páginas escaneadas combinando entrada visual y razonamiento textual.
- Transcripción y análisis de audio: al soportar audio nativo, permite resumir reuniones o extraer acciones a partir de grabaciones sin pipeline externo de ASR.
- Asistente local en portátil: el GGUF Q4_0 (repo de 9,7 GB) permite ejecución en llama.cpp en equipos de gama alta de consumo, útil para prototipos y demos sin GPU de servidor.
- Razonamiento y resolución de problemas matemáticos: el modo thinking permite cadenas de razonamiento largas para problemas de varios pasos.
- Base para ajuste fino: al estar en Unsloth y en GGUF, sirve como punto de partida para especializar el modelo en dominios concretos con recursos limitados.
- Búsqueda y agentes con contexto largo: indexación y respuesta sobre corpus extensos usando la ventana de contexto ampliada y tool calling para recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 9,7 GB; en Q4_0 la carga del modelo requiere del orden de 10-12 GB de VRAM, a lo que hay que sumar la caché KV (que crece con el contexto y puede ser muy grande con 256K tokens).
- GPU recomendadas: para contexto largo, A100 40/80 GB o H100; para uso estándar con contexto moderado, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en GPUs con 12-24 GB de VRAM usando cuantización Q4_0 y limitando la longitud de contexto.
- Opciones de despliegue: llama.cpp (`llama-server` con `-hf`), Ollama (a partir del GGUF), Unsloth Studio; el checkpoint base unquantized Q4_0 es para compilación y research; la variante compressed-tensors w4a16 del modelo base permite inferencia con vLLM, aunque esta publicación concreta es GGUF.
- Latencia y throughput: no disponibles. Se puede acelerar con decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 4`), que la model card presenta como prácticamente sin pérdida de calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B IT QAT GGUF (esta ficha) | ≈11,9B denso | Hasta 256K | Texto, imagen, vídeo, audio | Apache 2.0 | GGUF en HF |
| Gemma 4 26B A4B | 26B totales (MoE) | Hasta 256K | Texto, imagen, vídeo | Apache 2.0 | HF (QAT y GGUF) |
| Gemma 4 31B | 31B denso | Hasta 256K | Texto, imagen, vídeo | Apache 2.0 | HF (QAT y GGUF) |
| Gemma 4 E4B | ≈4B | 128K | Texto, imagen, audio | Apache 2.0 | HF, optimizado para móvil |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de error en la información disponible.
- Sesgos: la model card no documenta sesgos conocidos; conviene evaluar el modelo en el dominio de uso antes de producción.
- La cuantización Q4_0 puede introducir una degradación menor respecto a bfloat16, aunque el QAT está diseñado para minimizarla.
- El contexto de 256K exige mucha memoria para la caché KV; en GPUs de consumo habrá que limitar la longitud efectiva.
- Aunque la licencia declarada es Apache 2.0, la model card enlaza a la licencia específica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar los términos de uso comercial antes de desplegar.
- El repositorio es una conversión de terceros (sebidev) del checkpoint de Google; no es una publicación oficial de Google DeepMind.
- Sin descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- Los idiomas soportados se indican a nivel de familia (>140); no hay evaluación por idioma en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebidev/gemma-4-12B-it-qat-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Guía de ejecución de Gemma 4 QAT (Unsloth): https://unsloth.ai/docs/models/gemma-4/qat
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía de Gemma 4 en Unsloth: https://unsloth.ai/docs/models/gemma-4
- Guía MTP (decodificación especulativa): https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Colección Gemma 4 QAT: https://huggingface.co/collections/unsloth/gemma-4-qat
- Colección Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
