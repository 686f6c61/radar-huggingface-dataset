# sensenova/SenseNova-Decision-4B-GGUF-Q8

## Resumen

SenseNova-Decision-4B-GGUF-Q8 es la versión cuantizada a 8 bits en formato GGUF del modelo SenseNova-Decision-4B, desarrollado por SenseNova (OpenSenseNova). Se trata de un modelo multimodal ligero de 4.000 millones de parámetros disenado no para generar texto libre, sino para producir decisiones estructuradas: clasificación de opciones múltiples, verificación de afirmaciones (verdadero/falso), puntuación ordinal, localización de objetos en imágenes (bounding boxes) y grounding temporal en vídeo.

El modelo acepta texto, imágenes y vídeo como entrada, y devuelve salidas JSON con probabilidades, puntuaciones esperadas, cajas normalizadas o intervalos temporales. Su ventana de contexto alcanza los 256K tokens, lo que permite procesar documentos o vídeos largos. La relevancia de esta variante Q8 reside en que reduce el peso a algo más de 6 GB de VRAM, haciendo viable la inferencia local en GPUs de consumo como una RTX 3060 de 8 GB.

La ficha se centra en la variante GGUF-Q8, publicada bajo licencia Apache 2.0 y orientada a despliegue local por línea de comandos o mediante API HTTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de 4B parámetros; no se detalla en la información proporcionada) |
| Parámetros totales | 4B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | Q8 (8-bit GGUF); existe también variante Q4 |
| Idiomas soportados | Chino (zh) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta variante); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de transformer, mecanismo de atención, etc.) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se especifica es que el modelo es multimodal, con soporte para entradas de texto, imagen y un vídeo, y que su función principal es la predicción estructurada en lugar de la generación abierta de texto.

El modelo unifica tres tipos de tareas: predicción estructurada (clasificación, verdadero/falso, puntuación ordinal), grounding espacial (cajas delimitadoras normalizadas en formato xyxy) y grounding temporal en vídeo (tiempos de inicio y fin en segundos y puntos normalizados). La salida es siempre un JSON con resultados indexados por ID de pregunta bajo la clave `answers`, incluyendo probabilidades por opción, probabilidad de veracidad, puntuación esperada, caja normalizada o intervalo temporal.

## Capacidades

- Clasificación de opciones múltiples con texto, imagen o vídeo: devuelve la opción seleccionada y una distribución de probabilidad sobre entre 1 y 255 candidatos.
- Verificación de afirmaciones (tarea `noul`): devuelve la probabilidad de que una afirmación sea verdadera en el rango [0,1].
- Puntuación ordinal (tarea `score`): probabilidades para entre 1 y 10 niveles ordenados y puntuación esperada.
- Localización de objetos (tarea `bbox`): coordenadas normalizadas x1, y1, x2, y2.
- Grounding temporal en vídeo (tarea `temporal_grounding`): tiempos de inicio y fin en segundos, puntos normalizados y estimación de calidad de localización.
- Enrutamiento de peticiones a herramientas y selección de evidencia.
- Comprensión de vídeo y grounding temporal de eventos.
- Capacidad multilingüe limitada a chino e inglés.
- No genera texto abierto: la interfaz devuelve predicciones estructuradas.

## Casos de uso

- Clasificación de correo y detección de phishing: el modelo asigna probabilidades a categorías (por ejemplo, phishing frente a legítimo) sobre el texto del correo, como muestra el ejemplo de la model card con un aviso de cuenta sospechosa.
- Enrutamiento de intenciones en asistentes: dado un texto de usuario y una lista de posibles intenciones o herramientas, el modelo devuelve la opción más probable con su distribución, útil para decidir a qué función o flujo derivar la petición.
- Localización de objetos en imágenes: con una descripción espacial ("la botella vertical" frente a "la botella tumbada"), el modelo devuelve cajas normalizadas, útil en inventario visual, robótica o control de calidad.
- Grounding temporal en vídeo: localizar el inicio y fin de un evento descrito en un prompt dentro de un vídeo, aplicable a indexación de contenido audiovisual o generación de clips automáticos.
- Verificación de contenido: comprobar la probabilidad de que una afirmación sea verdadera, útil en moderación o control de hechos.
- Puntuación ordinal en encuestas o evaluación: asignar una puntuación esperada en una escala de 1 a 10 a partir de texto o imagen.
- Selección de evidencia en pipelines RAG: elegir entre candidatos cuál es la evidencia relevante para una consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: algo más de 6 GB para la variante Q8.
- GPU de consumo: la model card indica que puede ejecutarse localmente en una NVIDIA GeForce RTX 3060 de 8 GB.
- GPU de datacenter: no se especifican recomendaciones (A100, H100, etc.).
- Despliegue: inferencia local por línea de comandos (`run.sh` o `run.cmd`) y despliegue mediante API HTTP según la guía del repositorio SenseNova-Decision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos de la misma categoría en la información proporcionada. La única comparación interna disponible es entre formatos y cuantizaciones del propio modelo:

| Variante | Formato | Uso previsto |
|---|---|---|
| SenseNova-Decision-4B | Safetensors | Carga y extensión en PyTorch |
| SenseNova-Decision-4B-GGUF-Q8 | GGUF 8-bit | Inferencia local y despliegue HTTP |
| SenseNova-Decision-4B-GGUF-Q4 | GGUF 4-bit | Inferencia local con menor huella de memoria |

## Limitaciones y advertencias

- El modelo no genera texto abierto; solo devuelve predicciones estructuradas, por lo que no sirve para tareas generativas.
- En preguntas de tipo `choice`, el modelo siempre selecciona una de las opciones proporcionadas; si la respuesta correcta puede faltar, debe incluirse "unknown" o "none of the above" como opción.
- Idiomas soportados limitados a chino e inglés.
- No se han publicado benchmarks que permitan evaluar su precisión frente a alternativas.
- Riesgo de alucinación en las probabilidades y localizaciones: no se documentan calibraciones ni tasas de error.
- La información sobre arquitectura y entrenamiento es escasa, lo que dificulta evaluar sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- La variante Q8 consume algo más de 6 GB de VRAM; en GPUs de 8 GB hay que considerar el margen para el contexto y los datos de entrada.

## Enlaces

- Hugging Face (GGUF-Q8): https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Modelo base (Safetensors): https://huggingface.co/sensenova/SenseNova-Decision-4B
- Repositorio GGUF: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF
- Variante Q4: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- GitHub: https://github.com/OpenSenseNova/SenseNova-Decision
- Guía de API HTTP: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/docs/en/api.md
- README en chino: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/blob/main/README_CN.md
- Licencia: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/blob/main/LICENSE
