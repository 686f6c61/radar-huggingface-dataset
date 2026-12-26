# sensenova/SenseNova-Decision-4B-GGUF-Q4

## Resumen

SenseNova-Decision-4B-GGUF-Q4 es la variante cuantizada en Q4_K_M de SenseNova-Decision-4B, un modelo multimodal ligero de 4.213.637.124 parámetros desarrollado por SenseNova (SenseTime). A diferencia de un modelo generativo al uso, funciona como cabecera de decisión estructurada: recibe contexto, preguntas y respuestas candidatas —con texto, imagen o un vídeo— y devuelve un JSON con probabilidades por opción, probabilidad de veracidad, puntuación esperada, cajas delimitadoras normalizadas o marcas temporales de eventos.

El modelo cubre tres familias de tareas (predicción estructurada, grounding espacial y grounding temporal) con una ventana de contexto de hasta 256K tokens y soporte de chino e inglés. La relevancia de esta variante está en su huella reducida: el archivo Q4_K_M ocupa 2,763 GB y, junto al proyector de visión F16 (0,672 GB), suma 3,435 GB, lo que permite inferencia local con cuantización de 4 bits sin renunciar a las cabeceras de decisión a precisión original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal de tipo transformer (etiqueta qwen3_5 en los metadatos; detalles internos no disponibles) |
| Parámetros totales | 4.213.637.124 (≈4B) |
| Parámetros activos | No disponible (no se declara MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantización | Q4_K_M (esta variante); Q8 disponible en otro repositorio; BF16 en el modelo base |
| Idiomas soportados | Chino y inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos: modelo Q4_K_M + proyector de visión F16); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se presenta como un modelo multimodal ligero que unifica predicción estructurada, grounding espacial y grounding temporal, con entrada de texto, imagen y vídeo y una ventana de hasta 256K tokens. Los metadatos lo etiquetan con la cadena qwen3_5, lo que sugiere una base de la familia Qwen 3.5, aunque la model card no detalla la composición interna, el número de capas ni el mecanismo de atención. La variante GGUF separa los pesos de visión del modelo de lenguaje original y cuantiza el modelo de lenguaje BF16 a Q4_K_M, manteniendo las cabeceras de decisión a su precisión original.

No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Como innovación destacable, el modelo no genera texto libre sino salidas tipadas: distribuciones de probabilidad sobre 1–255 candidatos, probabilidad de verdad en [0,1], probabilidades sobre 1–10 niveles ordinales y puntuación esperada, cajas normalizadas (x1, y1, x2, y2) e intervalos de inicio y fin de evento. Según la model card, esta variante superó los 16 ejemplos (en inglés y chino) de texto, imagen y vídeo sobre una NVIDIA H100.

## Capacidades

- Clasificación de intención y enrutado de peticiones a herramientas mediante elección entre candidatos (`choice`).
- Verificación de contenido y verdadero/falso (`noul`) con probabilidad de que una afirmación sea cierta.
- Puntuación ordinal (`score`) con 1–10 niveles y puntuación esperada.
- Localización de objetos en imagen (`bbox`) con coordenadas normalizadas.
- Grounding temporal en vídeo: marcas de inicio y fin de eventos.
- Comprensión de vídeo y respuesta a preguntas sobre vídeo, con soporte de `ffmpeg`/`ffprobe` para el ejemplo de vídeo.
- Entrada multimodal texto, imagen y un vídeo junto al contexto y las preguntas.
- Soporte multilingüe limitado a chino e inglés.
- Salida JSON estructurada indexada por ID de pregunta bajo la clave `answers`; no genera texto abierto.

## Casos de uso

- Enrutado de peticiones a herramientas: el modelo clasifica la intención del usuario y devuelve la opción seleccionada con su distribución de probabilidad, integrándose como primer paso en un pipeline de agentes.
- Moderación y verificación de contenido: mediante la tarea `noul`, obtiene la probabilidad de que una afirmación sea verdadera en [0,1], útil para filtros automáticos con umbral configurable.
- Grounding de objetos en imágenes: devuelve cajas normalizadas `x1, y1, x2, y2` para localizar elementos en capturas o fotografías dentro de flujos de anotación.
- Análisis de vídeo con marcas temporales: identifica el inicio y el fin de eventos en un vídeo, aplicable a indexación de archivos audiovisuales y detección de segmentos relevantes.
- Evaluación con escalas ordinales: la tarea `score` devuelve probabilidades sobre 1–10 niveles y la puntuación esperada, adecuada para encuestas automatizadas o evaluación de calidad.
- Selección de evidencia en recuperación: el modo `choice` permite elegir entre 1 y 255 candidatos, por ejemplo para reranking de pasajes recuperados.
- Despliegue local en entornos con recursos limitados: los 3,435 GB totales de los dos GGUF permiten ejecutar el modelo en una estación de trabajo con GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que esta variante superó los 16 ejemplos en inglés y chino (texto, imagen y vídeo) sobre una NVIDIA H100.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M (2,763 GB) más el proyector F16 (0,672 GB) suman 3,435 GB; con overhead de contexto y activaciones, el consumo real será superior.
- GPU recomendadas: NVIDIA H100, empleada por el autor para validar los ejemplos; no se especifican otras.
- GPU de consumo: el tamaño de 3,435 GB permite plantearlo en GPUs de consumo con al menos 8 GB de VRAM, aunque el autor no lo confirma.
- Opciones de despliegue: CLI de dos archivos del repositorio SenseNova-Decision (compilada con CUDA, Ninja y CMake); los lanzadores `run.sh` y HTTP de esa revisión esperan un único archivo y no sirven para estos pesos divididos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de la misma categoría (decisión estructurada multimodal de 4B). La comparativa entre variantes del propio modelo es la siguiente:

| Variante | Formato | Uso previsto | Tamaño |
|---|---|---|---|
| SenseNova-Decision-4B-GGUF-Q4 (esta) | GGUF Q4_K_M + proyector F16 | Inferencia cuantizada | 3,435 GB (2,763 + 0,672) |
| SenseNova-Decision-4B-GGUF-Q8 | GGUF Q8 | Inferencia local de mayor precisión | No disponible |
| SenseNova-Decision-4B-GGUF | GGUF original | CLI local y despliegue HTTP (`run.sh`/`run.cmd`) | No disponible |
| SenseNova-Decision-4B | Safetensors | Carga y extensión en PyTorch | No disponible |

## Limitaciones y advertencias

- El modelo no genera texto abierto: solo devuelve predicciones estructuradas, por lo que no sirve para tareas generativas.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano.
- No hay datos publicados de sesgos, tasas de alucinación ni precisión por tarea en benchmarks estándar.
- La cuantización Q4_K_M puede degradar la precisión respecto al modelo BF16; no se publica una comparación numérica.
- Los lanzadores `run.sh` y HTTP de la revisión indicada esperan un único archivo y son incompatibles con estos pesos divididos; es necesario usar la CLI de dos archivos.
- El ejemplo de vídeo requiere `ffmpeg` y `ffprobe` instalados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio para condiciones adicionales.
- La validación declarada se limita a 16 ejemplos; no hay evidencia publicada de rendimiento en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- Modelo base (safetensors): https://huggingface.co/sensenova/SenseNova-Decision-4B
- Variante GGUF original: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF
- Variante GGUF Q8: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Repositorio GitHub: https://github.com/OpenSenseNova/SenseNova-Decision
- Guía de compilación: https://github.com/OpenSenseNova/SenseNova-Decision/blob/6320962c3725325120cf174a84d2b77f2eb7ddbe/docs/en/build.md
- Organización en Hugging Face: https://huggingface.co/sensenova
- Plataforma SenseNova: https://www.sensenova.ai/
- Plataforma SenseNova (China): https://www.sensenova.cn/
- Repositorio SenseNova-U1: https://github.com/OpenSenseNova/SenseNova-U1
- SenseNova-Realita: https://www.sensenova.cn/realita
