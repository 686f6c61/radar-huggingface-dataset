# Staryo40/itbcatproject-identifier

## Resumen

CampusMews identifier es un paquete de artefactos ONNX publicado por el usuario Staryo40 para la aplicación CampusMews, un sistema de reconocimiento de los gatos del campus del Institut Teknologi Bandung (ITB Ganesha, Bandung, Indonesia). El paquete combina dos modelos: un detector de objetos D-FINE-N entrenado sobre COCO y un extractor de características DINOv2-large, ambos exportados a ONNX en precisión fp32 sin ajuste fino adicional.

El problema que resuelve es la reidentificación de gatos individuales en fotografías: el detector localiza los gatos en la imagen, cada detección se recorta y se pasa por el extractor para obtener un embedding L2-normalizado de 1024 dimensiones, que después se compara contra una galería de gatos conocidos almacenada en pgvector. Lo específico del proyecto no son los pesos, sino los ajustes de filtrado de detecciones, recorte y umbrales de decisión incluidos en el directorio `settings`.

Es relevante como ejemplo de pipeline de reidentificación de animales de extremo a extremo con modelos abiertos y licencia Apache 2.0, y porque documenta una evaluación real sobre 1.928 fotos de 152 gatos tomadas durante 6 días, con métricas de Top-1, Top-3 y Top-5 tanto con embedding solo como con información de localización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector D-FINE-N (COCO) + extractor de características DINOv2-large (transformer ViT) |
| Parámetros totales | No disponible (D-FINE-N nano y DINOv2-large; el tamaño del repo ONNX es de 1,2 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión) |
| Tipos de cuantización | ONNX fp32 (sin cuantización incluida en el repo) |
| Idiomas soportados | No disponible (modelos de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El paquete contiene dos modelos exportados a ONNX sin fine-tuning: un detector D-FINE-N (`ustc-community/dfine-nano-coco`, Apache 2.0, entrenado sobre COCO) con entrada de 640×640 y 15 MB de tamaño, y un extractor DINOv2-large (`facebook/dinov2-large`, Apache 2.0) con entrada de 224×224 y salida de un embedding L2-normalizado de 1024 dimensiones, de 1,2 GB. Cada `model.json` registra el repositorio y commit upstream, las versiones de exportación, el preprocesado de entrada y la decodificación de salidas.

El pipeline de inferencia tiene cuatro etapas: detección con D-FINE-N aplicando un umbral de score de 0,25 para la clase gato de COCO y para clases con las que los gatos se confunden habitualmente (perro, caballo, oveja, vaca, oso, entre otras, listadas en `settings.json`); recorte de cada detección y redimensionado a 224×224; generación del embedding con DINOv2; y comparación contra la galería de gatos conocidos en pgvector (top 5), ponderando los candidatos según la distancia entre la foto y los lugares donde se ha visto cada gato. La decisión final usa dos umbrales: por encima del umbral de nombrado la app afirma "It's <cat>!"; entre el umbral de consulta y el de nombrado pregunta "looks like <cat>?"; por debajo, trata al gato como nuevo. El umbral de nombrado se fijó para que al menos el 95% de las afirmaciones sean correctas.

## Capacidades

- Detección de gatos en fotografías mediante D-FINE-N con filtrado por clase y umbral de score configurable.
- Extracción de embeddings de imagen de 1024 dimensiones L2-normalizados mediante DINOv2-large.
- Reidentificación de individuos comparando embeddings contra una galería (top 5 en pgvector).
- Reordenación de candidatos combinando similitud de embedding con información de localización.
- Decisión en tres niveles (nombrado, consulta, gato nuevo) controlada por umbrales.
- Ejecución en servidor con ONNX Runtime y también en Android en la cámara en directo con las mismas reglas de detección.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reidentificación de gatos de campus: el pipeline detecta cada gato en la foto, genera su embedding con DINOv2 y lo compara con la galería de gatos conocidos; con localización alcanza un 89,2% de Top-1 y un 99,2% de Top-5 en la evaluación del proyecto.
- Aplicación móvil de censo de colonias felinas: el detector D-FINE-N corre en directo en la cámara de Android con las mismas reglas de filtrado, lo que permite capturar y etiquetar gatos sobre el terreno sin conexión al servidor.
- Sistema de avistamientos con confirmación humana: los dos umbrales (nombrado y consulta) permiten que la app pida confirmación al usuario cuando la confianza es intermedia, reduciendo falsos positivos en producción.
- Gestión de colonias con trazabilidad geográfica: al ponderar los candidatos por la distancia entre la foto y los lugares donde se ha visto cada gato, el sistema mejora la identificación en entornos con gatos de aspecto similar.
- Integración en backend con búsqueda vectorial: los embeddings de 1024 dimensiones se almacenan en pgvector y se consultan con top 5, un patrón reutilizable para cualquier sistema de reidentificación de animales o personas.
- Detección y recorte automático de gatos en lotes de fotos: el detector de 15 MB y entrada 640×640 permite procesar colecciones grandes de imágenes para construir la galería inicial de referencia.
- Base para fine-tuning específico de dominio: al ser pesos upstream en ONNX con manifiesto y versiones documentadas, el paquete sirve como punto de partida reproducible para ajustar un extractor a una especie o raza concreta.

## Benchmarks y rendimiento

Evaluación sobre la colección de fotos de CampusMews: 1.928 fotos de 152 gatos durante 6 días en el campus. Las fotos de cada día se emparejaron contra los gatos de todos los demás días.

| Métrica | Top 1 | Top 3 | Top 5 |
|---|---:|---:|---:|
| Gato correcto en los resultados, solo embedding | 73,2% | 88,6% | 93,7% |
| Gato correcto en los resultados, con localización | 89,2% | 97,9% | 99,2% |

En el umbral de nombrado, el 95,1% de las revelaciones "It's <cat>!" fueron correctas. Los números completos están en `settings/2026-11-01-2/eval.json`.

## Requisitos de hardware

- Memoria: el README indica que el servidor necesita aproximadamente 4 GB de memoria libre para ejecutar el paquete ONNX.
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,2 GB (DINOv2-large fp32) más 15 MB del detector, por lo que la inferencia en GPU requiere espacio para los pesos y las activaciones.
- GPU recomendadas: no disponible. Al ser modelos ONNX de tamaño moderado, son compatibles con GPU de consumo, pero el autor no publica recomendaciones concretas.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de los pesos en fp32; no hay datos publicados de latencia por GPU.
- Opciones de despliegue: ONNX Runtime en servidor (con `IDENTIFIER=ONNX` en el repositorio CampusMews) y ONNX Runtime en Android para la detección en directo en cámara.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CampusMews identifier | Detector D-FINE-N + embedder DINOv2-large (ONNX) | No disponible (repo de 1,2 GB) | No aplica | Top-1 73,2% solo embedding; 89,2% con localización | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| facebook/dinov2-large | Extractor de características ViT | No disponible en la información | No aplica | No disponible en la información | Apache 2.0 | Hugging Face (upstream) |
| ustc-community/dfine-nano-coco | Detector de objetos D-FINE-N | No disponible en la información | No aplica | No disponible en la información | Apache 2.0 | Hugging Face (upstream) |

El paquete de CampusMews no aporta pesos nuevos: es una exportación ONNX de los dos modelos upstream más un conjunto de ajustes y una evaluación de dominio. Frente a usar los modelos upstream por separado, la ventaja es la reproducibilidad del pipeline (manifiesto con sha256, versiones de exportación, preprocesado y umbrales documentados).

## Limitaciones y advertencias

- La galería de gatos conocidos no se incluye: los modelos por sí solos no conocen ningún gato del campus. CampusMews construye la galería con fotos propias no públicas, así que estos archivos solo reconocen un gato después de haberlo capturado con ellos.
- Los modelos son de propósito general y no se entrenaron específicamente con gatos; los gatos de aspecto similar (varios naranjas lisos, por ejemplo) son la principal fuente de errores.
- Ajustado para un campus concreto, fotos de móvil a plena luz del día y un gato enfocado por imagen.
- Sin fine-tuning: el rendimiento depende por completo de la calidad de la galería y de los umbrales configurados.
- El umbral de nombrado es estricto a propósito (95,1% de acierto en las revelaciones), lo que implica que en muchos casos la app preguntará o tratará al gato como nuevo en lugar de nombrarlo.
- Licencia Apache 2.0, igual que los modelos base, sin restricciones adicionales conocidas para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y no hay resultados de benchmarks publicados fuera de la evaluación interna del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Staryo40/itbcatproject-identifier
- Repositorio CampusMews: https://github.com/Staryo40/CampusMews
- Sección de uso del modelo real en CampusMews: https://github.com/Staryo40/CampusMews#using-the-real-model-optional
- Modelo base D-FINE-N: https://huggingface.co/ustc-community/dfine-nano-coco
- Modelo base DINOv2-large: https://huggingface.co/facebook/dinov2-large
- Dataset COCO: https://cocodataset.org/
