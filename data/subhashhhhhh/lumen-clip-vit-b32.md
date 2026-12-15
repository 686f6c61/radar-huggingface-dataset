# subhashhhhhh/lumen-clip-vit-b32

## Resumen

Lumen CLIP ViT-B/32 es una exportación a ONNX con cuantización int8 del modelo OpenCLIP ViT-B/32 entrenado sobre LAION-2B, publicada por el usuario subhashhhhhh para su uso en Lumen, una aplicación de galería fotográfica local para Android. El modelo resuelve búsqueda de imágenes por texto en el dispositivo: convierte fotos y consultas en vectores de 512 dimensiones y las ordena por similitud coseno, sin enviar datos a servidores externos.

Se trata de un modelo de visión-lenguaje de tipo dual-encoder (arquitectura CLIP), con un codificador visual y otro textual que comparten espacio de embeddings. La versión publicada incluye dos grafos ONNX cuantizados dinámicamente a int8 (MatMul y Gemm) para reducir tamaño y latencia en móvil, además de un vocabulario precalculado de 4.227 etiquetas con sus vectores de texto en fp16.

Su relevancia radica en que demuestra un flujo completo de despliegue on-device de CLIP: exportación ONNX, cuantización int8, verificación de integridad mediante SHA256 y precomputación de vectores de vocabulario para evitar ejecutar el codificador textual en cada búsqueda. Está pensado como opción "Fast" de búsqueda en inglés, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder (ViT-B/32 visual + transformer textual) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (fijo, con padding) |
| Tipos de cuantizacion | int8 dinamica (MatMul, Gemm) via ONNX Runtime; vectores de vocabulario en fp16 |
| Idiomas soportados | ingles (consultas en ingles segun la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (`visual_int8.onnx`, `textual_int8.onnx`), tokenizer en `vocab.json` y `merges.txt`, vocabulario en `vocabulary.bin` |

## Arquitectura y entrenamiento

El modelo es una copia convertida de OpenCLIP ViT-B/32 entrenado sobre LAION-2B (checkpoint `laion2B-s34B-b79K`), con licencia MIT. La arquitectura es la estándar de CLIP: un codificador visual ViT-B/32 que recibe imágenes de 224×224 RGB en formato CHW y produce un embedding de 512 dimensiones, y un codificador textual basado en transformer que procesa hasta 77 tokens BPE y produce otro embedding de 512 dimensiones en el mismo espacio.

El proceso de conversión parte de la exportación ONNX realizada por Immich (`immich-app/ViT-B-32__laion2b-s34b-b79k`, commit `19a057a0fb927cf239541300e74237cd56c7ffe2`). Sobre esa exportación se aplicó cuantización dinámica int8 en las operaciones MatMul y Gemm con ONNX Runtime. No se detallan datos de entrenamiento propios, número de tokens, ni procesos de RLHF o DPO: el modelo hereda íntegramente el entrenamiento original de LAION-2B.

Como innovación práctica, el repositorio incluye `vocabulary.bin`, un fichero binario en big-endian con cabecera `"LUMV"` versión 1 que contiene 4.227 palabras cotidianas (lista de etiquetas de Recognize Anything, Apache 2.0) junto con sus vectores de texto en fp16, generados con el tokenizer y el codificador textual del propio repositorio. Esto permite a Lumen describir el contenido de una foto sin ejecutar el modelo textual repetidamente en el teléfono.

## Capacidades

- Búsqueda de imágenes por texto en inglés mediante similitud coseno entre embeddings normalizados L2.
- Codificación de imágenes a vectores de 512 dimensiones con preprocesado estándar CLIP (redimensionado de lado corto a 224 bicúbico, recorte central 224×224, normalización con media y desviación específicas de CLIP).
- Codificación de texto con tokenizer BPE byte-level de CLIP, en minúsculas, con tokens de inicio y fin y padding a 77 tokens.
- Etiquetado automático de fotos a partir del vocabulario precalculado de 4.227 conceptos.
- Ejecución completamente local en Android mediante ONNX Runtime, sin conexión a red.
- Verificación de integridad de los ficheros descargados mediante `SHA256SUMS`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa ni otros idiomas distintos del inglés.

## Casos de uso

- Búsqueda de fotos en galería Android: el usuario escribe una consulta en inglés ("tennis player", "cat") y la app codifica el texto y compara contra los embeddings de las fotos ya indexadas, ordenando por similitud coseno. Es el caso principal para el que se publica el modelo.
- Indexación incremental en dispositivo: al añadirse fotos nuevas, solo se ejecuta `visual_int8.onnx` sobre cada imagen para obtener su vector, sin necesidad de reprocesar el resto de la galería.
- Etiquetado automático de fotos: usando `vocabulary.bin`, la app compara el vector de cada foto contra los 4.227 vectores precalculados y asigna las etiquetas más cercanas sin ejecutar el codificador textual.
- Clasificación zero-shot ligera: para categorías cerradas y en inglés, el modelo permite construir clasificadores sin entrenamiento adicional comparando el embedding de la imagen con descripciones textuales.
- Filtrado y agrupación de colecciones: agrupar fotos por similitud visual (clustering sobre embeddings) para organizar álbumes o detectar duplicados aproximados.
- Aplicaciones de privacidad estricta: escenarios donde no se permite enviar imágenes a la nube, como galerías personales o dispositivos corporativos, ya que todo el pipeline se ejecuta localmente.
- Prototipado de recuperación multimodal en móvil: sirve como referencia para otros desarrolladores que quieran integrar CLIP cuantizado en Android con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (Recall@K, mAP) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,2 GB en total; los dos grafos ONNX int8 y el vocabulario caben holgadamente en memoria de un teléfono Android moderno (del orden de cientos de MB de RAM en ejecución, aunque no se publica una cifra exacta).
- GPU recomendadas: no aplica para el caso de uso principal (ejecución en CPU de Android con ONNX Runtime); en escritorio puede ejecutarse en CPU o en GPU con los proveedores de ejecución de ONNX Runtime.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (Android y escritorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lumen CLIP ViT-B/32 (este) | no disponible | 77 tokens | MIT | ONNX int8 | Cuantizado para Android, vocabulario precalculado de 4.227 etiquetas |
| laion/CLIP-ViT-B-32-laion2B-s34B-b79K | no disponible | 77 tokens | MIT | safetensors/PyTorch | Modelo base original de OpenCLIP, sin cuantizar |
| immich-app/ViT-B-32__laion2b-s34b-b79k | no disponible | 77 tokens | MIT | ONNX | Exportación ONNX de referencia sin la cuantización int8 ni el vocabulario de Lumen |

Los tres comparten arquitectura y entrenamiento; las diferencias están en el formato, la cuantización y los artefactos auxiliares añadidos por Lumen. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo admite consultas en inglés; la model card indica explícitamente "English queries".
- La longitud de texto está fija en 77 tokens, lo que limita consultas largas o descripciones complejas.
- La cuantización int8 dinámica introduce una pérdida de precisión no cuantificada en la documentación; conviene validar la calidad de recuperación en el caso de uso concreto.
- Es un modelo de recuperación y etiquetado, no generativo: no produce texto ni descripciones libres, solo similitudes entre embeddings.
- El vocabulario de 4.227 etiquetas está limitado a la lista de Recognize Anything y a palabras cotidianas; conceptos fuera de esa lista no se etiquetarán.
- Riesgo de sesgo heredado de LAION-2B y del entrenamiento original de CLIP, no evaluado en esta publicación.
- La licencia MIT cubre los pesos y el tokenizer; el vocabulario deriva de Recognize Anything (Apache 2.0), cuyos términos deben respetarse según el fichero `NOTICE`.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se publican métricas de rendimiento ni pruebas de robustez; para producción conviene evaluar Recall@K sobre un conjunto propio.

## Enlaces

- Hugging Face: https://huggingface.co/subhashhhhhh/lumen-clip-vit-b32
- Modelo base: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
- Exportación ONNX de Immich: https://huggingface.co/immich-app/ViT-B-32__laion2b-s34b-b79k (commit `19a057a0fb927cf239541300e74237cd56c7ffe2`)
- Recognize Anything (origen de la lista de etiquetas, Apache 2.0): no disponible en la informacion proporcionada
