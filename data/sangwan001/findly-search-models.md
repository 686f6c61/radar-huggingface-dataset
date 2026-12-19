# sangwan001/findly-search-models

## Resumen

`sangwan001/findly-search-models` es un espejo de artefactos ONNX Runtime para clasificación de imágenes zero-shot, publicado por el usuario `sangwan001` bajo licencia MIT. El contenido corresponde a un pack de modelos de búsqueda visual por texto ("smart search") extraído del proyecto Aves (Android), en concreto una exportación de OpenCLIP ViT-B/32 entrenado sobre LAION-2B (`laion2b_s34b_b79k`), con cuantización dinámica y formato `.ort`. El repositorio ocupa 0,2 GB y contiene únicamente los archivos convertidos del modelo y del tokenizador, sin código de aplicación.

El modelo resuelve la tarea de alinear representaciones de imagen y texto en un espacio común de 512 dimensiones, lo que permite clasificar imágenes contra etiquetas textuales arbitrarias sin entrenamiento adicional (zero-shot image classification). Su relevancia práctica es que ofrece un pipeline de búsqueda visual ligero y portable para dispositivos Android y entornos con ONNX Runtime, sin necesidad de GPU dedicada ni de infraestructura de servidor.

No se dispone de información sobre idiomas soportados, datos de entrenamiento detallados más allá de LAION-2B, ni resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (CLIP): ViT-B/32 para imagen y transformer de texto BPE |
| Parametros totales | no disponible (no declarado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (ventana del encoder de texto CLIP) |
| Tipos de cuantizacion | Cuantizacion dinamica (exportacion ONNX Runtime); no se detallan esquemas concretos |
| Idiomas soportados | no disponible |
| Licencia | MIT (artefactos del modelo); BSD-3-Clause para el script de conversion upstream de Aves |
| Formato de pesos | ONNX Runtime (`.ort`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP de dos torres con codificadores independientes: un Vision Transformer ViT-B/32 que procesa imágenes RGB de 224×224 tras redimensionar el lado corto y aplicar un recorte central, y un encoder de texto basado en BPE con vocabulario de OpenAI CLIP y longitud máxima de 77 tokens. Ambos codificadores proyectan a un embedding de 512 dimensiones que se normaliza con L2, de modo que la similitud coseno entre imagen y texto actúa como puntuación de clasificación.

El entrenamiento upstream corresponde a OpenCLIP ViT-B/32 sobre el dataset LAION-2B, con la variante `laion2b_s34b_b79k`. Los artefactos incluidos en este repositorio son copias byte a byte de la exportación a ONNX, cuantización dinámica y conversión a formato ONNX Runtime realizada por el proyecto Aves (revisión `505b7504cf51b7d2cb641febb019955b04878df9`). La model card incluye hashes SHA-256 fijados para los tres archivos (`image.ort`, `text.ort` y el vocabulario BPE comprimido), lo que permite verificar la integridad de la descarga. No se documentan detalles adicionales de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas textuales arbitrarias.
- Búsqueda visual por texto (texto-a-imagen) usando similitud coseno en el espacio de embeddings de 512 dimensiones.
- Extracción de embeddings de imagen y de texto normalizados L2, reutilizables para indexación y recuperación.
- Procesamiento de imágenes RGB con preprocesado fijo (redimensionado del lado corto y recorte central a 224×224).
- Tokenización de texto con BPE de OpenAI CLIP y ventana de 77 tokens.
- Ejecución portable en ONNX Runtime, orientada a dispositivos Android y entornos sin GPU.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión generativa.

## Casos de uso

- Búsqueda visual en aplicaciones móviles Android: el pack `.ort` está pensado para ejecutarse en ONNX Runtime en dispositivo, permitiendo buscar fotos por descripción textual sin enviar imágenes a un servidor.
- Clasificación zero-shot de imágenes en pipelines de datos: etiquetar un conjunto de imágenes contra categorías definidas en tiempo de inferencia sin reentrenar, usando las puntuaciones de similitud texto-imagen.
- Moderación y filtrado de contenido: comparar imágenes contra listas de etiquetas textuales para detectar categorías no deseadas en flujos de subida de contenido.
- Organización automática de bibliotecas de imágenes: generar embeddings de 512 dimensiones para indexar y agrupar fotografías por similitud o por consultas en lenguaje natural.
- Recuperación multimodal en catálogos de producto: indexar imágenes de inventario y recuperarlas mediante consultas textuales, aprovechando la normalización L2 de los embeddings.
- Verificación de integridad en despliegues: los hashes SHA-256 fijados en la model card permiten validar que los artefactos `.ort` desplegados coinciden con la revisión upstream.
- Prototipado de sistemas de búsqueda visual en entornos con recursos limitados: al estar cuantizado dinámicamente y en formato ONNX Runtime, puede ejecutarse en CPU sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los artefactos pesan aproximadamente 96 MB (`image.ort`) y 68 MB (`text.ort`), lo que sugiere un consumo de memoria del orden de cientos de MB en CPU o GPU.
- GPU recomendadas: no se especifican; el formato ONNX Runtime y el origen Android indican ejecución principal en CPU.
- Cabe en GPU consumer: sí, por tamaño de los artefactos, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime (formato nativo `.ort`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sangwan001/findly-search-models (OpenCLIP ViT-B/32 LAION-2B, ONNX) | no disponible | 77 tokens de texto | no disponible | MIT | Hugging Face, formato `.ort` |
| laion/CLIP-ViT-B-32-laion2B-s34B-b79K | no disponible | 77 tokens de texto | no disponible | MIT (según model card del espejo) | Hugging Face, pesos originales |
| sliderforthewin/aves-smart-search | no disponible | 77 tokens de texto | no disponible | BSD-3-Clause (proyecto Aves) | Hugging Face, incluye código de conversión |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de benchmarks para establecer diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de LAION-2B, hereda las características del dataset upstream, no descritas aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede producir puntuaciones poco fiables ante etiquetas ambiguas o imágenes fuera de distribución.
- Limitaciones de contexto o idioma: la ventana de texto es de 77 tokens y no se declaran idiomas soportados; el vocabulario BPE es el de OpenAI CLIP.
- Restricciones de licencia: los artefactos del modelo son MIT; el script de conversión upstream es BSD-3-Clause y no se incluye en este repositorio. Deben respetarse ambas licencias en caso de redistribución.
- Caveat de producción: el repositorio es un espejo sin código de aplicación; no incluye pipeline de preprocesado ni servidor de inferencia, por lo que el integrador debe implementar el preprocesado (redimensionado, recorte central 224×224, normalización) y la tokenización BPE.
- El repositorio registra 0 descargas y 0 likes, y no cuenta con documentación de benchmarks ni de rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sangwan001/findly-search-models
- Proyecto Aves Smart Search (upstream): https://huggingface.co/sliderforthewin/aves-smart-search
- Revisión upstream concreta: https://huggingface.co/sliderforthewin/aves-smart-search/tree/505b7504cf51b7d2cb641febb019955b04878df9/openclip-vitb32-laion2b-v1
- Modelo OpenCLIP LAION-2B original: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
