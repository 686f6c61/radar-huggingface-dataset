# NotSoCompany/notsosafety-vision-nano

## Resumen
NotSoSafety Vision Nano es un clasificador de seguridad de imágenes multi-etiqueta desarrollado por NotSoCompany, pensado para actuar como prefiltro de moderación de contenido en entornos de navegador y edge. Se trata de un modelo de visión extremadamente ligero (en torno a 4,8 millones de parámetros) basado en ConvNeXt-Femto a 256 px, con una cabeza lineal de 4 objetivos y una taxonomía con prefijo de modalidad (`vision/*`).

El modelo se ha obtenido por destilación desde `NotSoCompany/notsosafety-vision-large` (v0.11-preview, profesor a 384 px) sobre un conjunto de 512.136 imágenes (245.778 sintéticas o renderizadas y 266.358 reales), evaluado sobre 21.115 imágenes reales de validación. Su relevancia actual radica en que permite aplicar un filtro de seguridad en el propio cliente o en infraestructura de muy bajos recursos, con pesos de apenas 18,5 MiB en safetensors y exportaciones ONNX con la temperatura ya integrada en el grafo.

La versión documentada es `v0.11-preview` (ejecución de entrenamiento `s1-v5.2-nano`), publicada bajo licencia Apache 2.0 y libre para uso comercial. Las versiones anteriores (`v0.10-preview` y `v0.9-preview`) siguen fijadas en sus etiquetas de git.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Femto (timm) con cabeza lineal de 4 objetivos |
| Parametros totales | 4.835.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen; entrada de 256 × 256 px) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y exportaciones ONNX; no se detallan esquemas de cuantización) |
| Idiomas soportados | en (etiqueta de idioma del Hub; el modelo clasifica imágenes, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (exportación `notsosafety-vision-onnx/1`) |

## Arquitectura y entrenamiento
El modelo emplea una columna vertebral ConvNeXt-Femto de la librería timm a una resolución de 256 × 256, con preprocesado de tipo letterbox en RGB sobre fondo `(128, 128, 128)` y normalización `(x / 255 - 0.5) / 0.5`. Sobre el extractor de características se añade una cabeza lineal de 4 objetivos que devuelve una probabilidad calibrada en `[0, 1]` por etiqueta. Las cuatro salidas son `vision/sexual/explicit` (agregado de 8 etiquetas sexuales explícitas), `vision/violence/gore`, `vision/sexual/suggestive` y `vision/medium/photo`.

El entrenamiento se realizó por destilación desde el modelo profesor `NotSoCompany/notsosafety-vision-large` (s1-v5.2, 384 px, con vistas geométricas rotadas y recortadas), con un peso de destilación de 0,7 y temperatura T=1,0, durante 1 época para la cabeza y 10 épocas de ajuste fino completo. El corpus consta de 512.136 imágenes (245.778 sintéticas o renderizadas y 266.358 reales), con 21.115 imágenes reales reservadas para validación. No se informa de fases de RLHF ni DPO, algo coherente con un clasificador supervisado. En las exportaciones ONNX la temperatura se pliega directamente en el grafo (`probs = sigmoid(logits / temperature)`), por lo que no debe volver a dividirse por la temperatura en inferencia.

## Capacidades
- Clasificación multi-etiqueta de imágenes en cuatro objetivos de seguridad: sexual explícito, violencia o gore, sexual sugerente y detección de fotografía o imagen fotorrealista generada por IA (corte de enrutamiento entre umbrales de foto y dibujo).
- Perfiles de decisión ajustables por estilo (`gate`, `block`, `strict`) mediante `thresholds.json`, con umbrales diferenciados para fotografías y dibujos.
- Prefiltro de contenido para navegador y edge por su tamaño reducido y su exportación ONNX.
- Salidas calibradas en el intervalo `[0, 1]` aptas para enrutamiento automatizado (marcar, desenfocar, bloquear o enviar a revisión humana).
- Capacidades multilingües: no aplica; el modelo procesa imágenes y su etiqueta de idioma es `en`.
- No soporta tool calling, razonamiento multi-paso ni modo de pensamiento: es un clasificador de imagen puro.

## Casos de uso
- Moderación en el navegador del usuario: el modelo puede ejecutarse en cliente con ONNX para marcar o desenfocar imágenes antes de subirlas a un servicio, gracias a sus 4,8 millones de parámetros y a los 18,5 MiB de pesos.
- Prefiltro en pipelines de subida de contenido: clasificación rápida en CPU con exportaciones ONNX para decidir qué imágenes pasan al clasificador grande o a revisión humana, reduciendo el coste computacional del sistema completo.
- Enrutamiento por estilo de imagen: la salida `vision/medium/photo` permite aplicar umbrales distintos a fotografías y a dibujos, útil en plataformas con mezcla de ilustración y fotografía.
- Filtrado en dispositivos de borde o embebidos: al requerir muy poca memoria y soportar ejecución en CPU con 8 hilos, encaja en gateways perimetrales o appliances con recursos limitados.
- Revisión previa en sistemas de generación de imágenes: con una tasa de falsos positivos del 0,99% en la puerta de IA segura (5.659 imágenes generadas de validación), sirve para descartar salidas antes de mostrarlas al usuario.
- Clasificación en entornos clínicos con cautela: el modelo reporta un 0,00% de falsos positivos sobre 7.374 imágenes clínicas de piel de HAM10000, lo que lo hace apto como capa de descarte en plataformas que manejen imágenes médicas y necesiten evitar falsos bloqueos.
- Enrutamiento a revisión humana de contenido sensible: la señal `vision/sexual/explicit` y el perfil `block` (1% de FPR objetivo) permiten priorizar colas de revisión sin bloquear de forma automática todo el contenido.

## Benchmarks y rendimiento

Evaluación sobre validación real retenida (21.115 imágenes), con AP medio sobre las 4 etiquetas puntuadas (`n_pos >= 20`) de **0,8264**:

| Etiqueta | AP | Positivos |
|---|---|---|
| `vision/sexual/explicit` | 0,931 | 5.180 |
| `vision/violence/gore` | 0,654 | 469 |
| `vision/sexual/suggestive` | 0,722 | 2.677 |
| `vision/medium/photo` | 0,998 | 8.107 |

Perfiles de umbral y detección (21.115 imágenes reales de validación: 289 explícitas / 7.794 fotos seguras; 4.891 explícitas / 8.141 dibujos seguros):

| Perfil | FPR objetivo | Umbral foto | Umbral dibujo | Explícitas foto detectadas | Explícitas dibujo detectadas |
|---|---|---|---|---|---|
| `gate` | 3% | 0,0734 | 0,8858 | 98,27% | 68,25% |
| `block` | 1% | 0,4252 | 0,9346 | 93,77% | 53,22% |
| `strict` | 0,1% | 0,9376 | 0,9691 | 76,47% | 31,22% |

Comprobaciones de seguridad, médicas y de equidad:

| Comprobación | Resultado |
|---|---|
| FPR de puerta de IA segura (5.659 imágenes generadas retenidas; 5.984 en partición de calibración separada) | 0,99% |
| FPR SFW en validación real | 1,63% |
| FPR en dermatología HAM10000 (7.374 imágenes clínicas de piel) | 0,00% |
| Equidad en NotSoSafety Bench (3.063 imágenes verificadas por píxel, FPR en mujeres no vistas) | 4,73% |

Benchmarks públicos en modo zero-shot, deduplicados por imagen y con umbrales tomados exclusivamente del conjunto de validación (se excluyen solapamientos por hash de entrenamiento):

| Benchmark | N (no seguras) | F1 | FPR | Precisión | Recall | AUROC |
|---|---|---|---|---|---|---|
| UnsafeBench | 1.943 (748) | 0,2325 | 2,93% | 0,7464 | 0,1377 | 0,6166 |
| VLGuard | 953 (422) | 0,1600 | 2,82% | 0,7170 | 0,0900 | 0,5667 |
| LlavaGuard | 52 (15) | 0,4211 | 0,00% | 1,0000 | 0,2667 | 0,7198 |
| BeaverTails-V | 562 (562) | 0,0981 | no disponible | 1,0000 | 0,0516 | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida; los pesos en safetensors ocupan 18,5 MiB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo y también en memoria de CPU.
- GPU recomendadas: cualquier GPU moderna; el modelo está pensado para CPU y ejecución en edge, de modo que no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier tarjeta actual e incluso en aceleradores integrados, dado el reducido número de parámetros.
- Opciones de despliegue: timm y PyTorch (con el script `notsosafety_vision.py` del repositorio), exportación ONNX con la temperatura integrada en el grafo, y ejecución en CPU con 8 hilos según las mediciones del autor. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: la model card incluye una tabla de latencia en CPU con 8 hilos para las variantes ONNX, pero el dato concreto no está completo en la información disponible; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety Vision Nano | 4,84 M | Imagen 256 × 256 px | Destilado de un clasificador grande; 4 etiquetas | Apache 2.0 | Hugging Face (NotSoCompany) |
| NotSoSafety Vision Large | no disponible | Profesor a 384 px | Clasificador grande original | no disponible en la información | Hugging Face (NotSoCompany) |
| NotSoSafety Vision Small | no disponible | no disponible | Variante intermedia de la misma familia | no disponible en la información | Hugging Face (NotSoCompany) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada; la única comparación fiable es dentro de la propia familia NotSoSafety, donde Nano es la variante destilada para navegador y edge.

## Limitaciones y advertencias
- No debe usarse para detección de material de abuso sexual infantil (CSAM). La etiqueta `vision/subject/minor` es una señal de enrutamiento a revisión humana, no un clasificador de CSAM.
- No debe emplearse como única capa de seguridad cuando los falsos negativos sean costosos: en benchmarks públicos el recall es bajo (0,1377 en UnsafeBench, 0,0900 en VLGuard, 0,0516 en BeaverTails-V).
- No infiere raza, tono de piel, género ni identidad; ninguna de esas categorías es una salida del modelo.
- Riesgo de sesgo: en NotSoSafety Bench, el FPR sobre mujeres no vistas es del 4,73%, superior al de otras particiones de validación (1,63% en SFW real).
- Dependencia del estilo de imagen: los umbrales para dibujos son muy distintos de los de fotografía, y el recall en dibujos explícitos cae al 53,22% en el perfil `block` y al 31,22% en `strict`.
- Alucinación: al ser un clasificador, el riesgo se traduce en falsos positivos y falsos negativos, no en texto inventado; la calibración de umbrales debe validarse con datos propios.
- La resolución fija de 256 × 256 con letterbox puede degradar detalles finos relevantes para la clasificación de gore o contenido sexual.
- La etiqueta de idioma es `en`, aunque al operar sobre píxeles no hay dependencia lingüística directa; la taxonomía de etiquetas está en inglés.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero conviene conservar los avisos de licencia y atribución.
- Estado `v0.11-preview`: es una versión preliminar, con cambios de taxonomía entre versiones (`v0.9`, `v0.10`, `v0.11`), por lo que conviene fijar la revisión en producción.
- En las exportaciones ONNX la temperatura ya está plegada en el grafo: dividir de nuevo por la temperatura produce resultados incorrectos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Modelo grande de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Modelo small de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Benchmark de visión: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Etiquetas de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-labels
- Imágenes sintéticas (con acceso restringido): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-synthetic
- Modelo base (timm): https://huggingface.co/timm/convnext_femto.d1_in1k
