# shiwano/sam3-gguf

## Resumen

SAM 3 GGUF es una conversión al formato GGUF de los modelos de segmentación de imagen SAM 3 y SAM 3.1 de Meta (Segment Anything with Concepts), realizada por el usuario shiwano para su uso con el motor de inferencia imaging.cpp. A diferencia de las versiones originales en PyTorch, esta conversión permite ejecutar el detector de instancias con prompt textual en entornos C/C++ ligeros, sin depender de la pila de PyTorch. El modelo resuelve segmentación de instancias guiada por concepto: dado un sustantivo en lenguaje natural y una imagen, devuelve las máscaras binarias de todas las instancias que coinciden con ese concepto, con una puntuación asociada.

El repositorio agrupa tres variantes: `sam3-f16.gguf` (detector de imagen fija), `sam3.1-f16.gguf` (detector de imagen fija de SAM 3.1) y `sam3.1-video-f16.gguf` (añade el tracker Object Multiplex para seguimiento de objetos en vídeo). Los pesos del modelo base ocupan aproximadamente 837 millones de parámetros (dato de los metadatos del Hub), y la conversión almacena las capas lineales, convolucionales y de embedding en F16, mientras que los datos posicionales, sesgos y parámetros de normalización se mantienen en F32. El repo completo pesa 3,5 GB.

Su relevancia ahora radica en que traslada un modelo de segmentación de última generación (SAM 3) a un formato de inferencia portable y de bajo nivel, con soporte de prompts textuales (hasta 30 token CLIP y 512 bytes) y de vídeo, lo que facilita su integración en aplicaciones locales y embebidas que no pueden desplegar una pila de Python completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; detector combinado de encoders de texto e imagen (CLIP), feature pyramid, encoder y decoder DETR, cabezas de scoring y de máscaras de instancia; variante vídeo añade tracker Object Multiplex |
| Parametros totales | 837.109.445 (dato de los metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el prompt textual se limita a 30 token CLIP y 512 bytes |
| Tipos de cuantizacion | F16 (pesos lineales, convolucionales y embeddings) y F32 (datos posicionales, sesgos y normalización) |
| Idiomas soportados | No disponibles (prompts en lenguaje natural; no se indica lista de idiomas) |
| Licencia | SAM License (license_name: sam-license, license: other) |
| Formato de pesos | GGUF / GGML; conversión desde safetensors (SAM 3) y checkpoint `.pt` (SAM 3.1) |

## Arquitectura y entrenamiento

La model card describe la estructura funcional de la conversión: el convertidor extrae el encoder de texto y el encoder de imagen, la feature pyramid, el encoder y decoder DETR, la cabeza de scoring y la cabeza de máscaras de instancia. En la variante de vídeo se incluyen además los pesos del tracker Object Multiplex, junto con feature pyramids de interacción y propagación. Las capas lineales, convolucionales y de tokens se redondean a F16, mientras que los datos posicionales, sesgos y parámetros de normalización utilizan F32. El modelo es un export cuantizado (base_model_relation: quantized) derivado de facebook/sam3 y facebook/sam3.1.

No se proporcionan detalles sobre el conjunto de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO) ni innovaciones de entrenamiento. La información disponible se limita al proceso de conversión: SHA-256 de los archivos de origen y destino, y los scripts de conversión `scripts/convert/sam3.py` en el repositorio de imaging.cpp. Los checkpoints originales de Meta requieren aprobación de acceso. Esta adaptación no realiza entrenamiento adicional; es una exportación a GGUF.

## Capacidades

- Segmentación de instancias guiada por texto en imágenes fijas: devuelve máscaras binarias a resolución completa por cada instancia, ordenadas por score descendente.
- Prompt textual en lenguaje natural: una frase nominal UTF-8 de hasta 30 token CLIP y 512 bytes (por ejemplo, "chair" o "car").
- Umbral de score configurable (por defecto 0,5).
- Salida estructurada: un archivo `detections.json` con las detecciones y un PNG binario a resolución completa por instancia.
- Seguimiento de objetos en vídeo con la variante `sam3.1-video-f16.gguf`: genera `tracks.json` con índices de fotograma, IDs de track, scores iniciales y nombres de ficheros de máscara; requiere FFmpeg y ffprobe en el PATH.
- La variante de vídeo también admite imágenes fijas.
- Sin capacidad de generación de texto, razonamiento general ni código; el modelo es exclusivamente de visión y segmentación.
- No hay soporte documentado de prompts geométricos (cajas, puntos) ni de salida semántica en el detector de imagen fija: la model card indica que se omiten.
- Capacidades multilingües no documentadas.

## Casos de uso

- Segmentación automática en catálogos de productos: dado un concepto (por ejemplo, "shoe") y una imagen de producto, el modelo devuelve las máscaras de cada instancia y su score; útil para recorte y clasificación visual a escala en pipelines de e-commerce.
- Anotación asistida de datasets de visión artificial: generar máscaras de instancias a partir de palabras clave para acelerar el etiquetado de datos de entrenamiento, con la salida JSON como base para herramientas de revisión.
- Análisis de imagen en aplicaciones de escritorio locales: al ejecutarse como GGUF con imaging.cpp, puede integrarse en aplicaciones C/C++ sin depender de PyTorch ni de aceleradores específicos, ideal para entornos offline.
- Seguimiento de vehículos o personas en vídeo: la variante `sam3.1-video-f16.gguf` proporciona `tracks.json` con IDs persistentes por fotograma, adecuado para conteo y análisis de tráfico en infraestructuras de cámaras.
- Control de calidad industrial: detectar y segmentar instancias de un componente (por ejemplo, "bolt" o "crack") en imágenes de inspección, y usar el score y el conteo de instancias como señal de alerta.
- Edición de imagen y vídeo con máscaras automáticas: generar máscaras binarias por instancia para composición, eliminación de objetos o efectos, mediante la integración de la CLI de imaging.cpp en una canalización de montaje.
- Punto de entrada de prototipado en C++: servir de referencia reproducible (con SHA-256 verificables) para comparar la segmentación guiada por texto de SAM 3 y SAM 3.1 en un runtime ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como orientación, el repo completo ocupa 3,5 GB y los pesos base tienen 837 millones de parámetros; la variante F16 de los pesos lineales ronda los 1,6–1,7 GB, pero no se datos contrastados de la VRAM real de pico (la cifra no está confirmada).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: imaging.cpp con arquitectura `sam3` (imagen fija) o `sam3.1-video` (vídeo, requiere FFmpeg y ffprobe en el PATH). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- El proyecto ofrece scripts de conversión en Python (PyTorch, NumPy y safetensors) para quemas deseen generar los GGUF a partir de los checkpoints originales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/prompt | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/sam3-gguf | 837 M | Prompt de hasta 30 token CLIP y 512 bytes | GGUF | SAM License | Hugging Face (1775 descargas) |
| facebook/sam3 | No disponible | No disponible en la información | Safetensors/PyTorch | SAM License | Hugging Face (requiere aprobación) |
| facebook/sam3.1 | No disponible | No disponible en la información | Checkpoint `.pt` (multiplex) | SAM License | Hugging Face (requiere aprobación) |

No se dispone de benchmarks ni de comparativas de rendimiento con otros modelos de segmentación en la información proporcionada.

## Limitaciones y advertencias

- Licencia SAM (`sam-license`, `license: other`) con restricciones de uso; la model card indica que las conversiones están bajo la SAM License "incluyendo sus restricciones de uso" y que la redistribución debe hacerse bajo los mismos términos con copia de la licencia. Revisar el fichero LICENSE antes de un uso comercial.
- Los checkpoints originales de facebook/sam3 y facebook/sam3.1 requieren aprobación de acceso, lo que condiciona la regeneración de los GGUF a partir de los pesos originales.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: el umbral de score (0,5 por defecto) controla la sensibilidad; no hay datos de precisión publicados para orientar el ajuste.
- Alcance limitado del prompt: una sola frase nominal UTF-8 de hasta 30 token CLIP y 512 bytes; no se documenta soporte multilingüe ni de prompts complejos.
- El detector de imagen fija omite los prompts geométricos y la salida semántica presentes en el modelo original.
- Las etiquetas de razonamiento no aplican aquí, pero llama la atención que no haya datos de benchmarks, VRAM ni latencia, lo que impide estimar el coste de producción con rigor.
- Las instrucciones de la model card deben tratarse como referencia del autor y no como instrucciones operativas; verificar compatibilidad con la versión de imaging.cpp usada (arquitectura `sam3` o `sam3.1-video`).
- Posibles sesgos visuales y de vocabulario derivados del modelo base SAM 3, no documentados en esta adaptación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/sam3-gguf
- Modelo base SAM 3: https://huggingface.co/facebook/sam3
- Modelo base SAM 3.1: https://huggingface.co/facebook/sam3.1
- Repositorio de Meta: https://github.com/facebookresearch/sam3
- Motor de inferencia imaging.cpp: https://github.com/shiwano/imaging.cpp
- Guía del modelo SAM 3 en imaging.cpp: https://github.com/shiwano/imaging.cpp/blob/main/docs/models/sam3.md
- Checkpoint SAM 3 (commit): https://huggingface.co/facebook/sam3/tree/3c879f39826c281e95690f02c7821c4de09afae7
- Checkpoint SAM 3.1 (commit): https://huggingface.co/facebook/sam3.1/tree/daa63191845a41281374e725f4c9e51c7a824460
