# RzRz-Dev/vggface2-arcface-resnet34

## Resumen

vggface2-arcface-resnet34 es un codificador de reconocimiento facial basado en ResNet-34 entrenado desde cero sobre el conjunto de datos VGGFace2 con la funcion de perdida ArcFace. Lo desarrolla el equipo Equipo Rocket (Sofia Ropero Rodriguez, Brandon Losada Socha y Fabian Rozo Rodriguez) y se publica bajo el identificador RzRz-Dev/vggface2-arcface-resnet34 en Hugging Face. El modelo transforma una cara alineada de 112x112 pixeles en un vector unitario de 512 dimensiones, de modo que las imagenes de una misma persona quedan proximas en el espacio de embeddings y las de personas distintas, alejadas.

El checkpoint publicado corresponde al entrenamiento con 8.531 identidades (426.000 recortes, 50 por identidad) y alcanza un AUC de 0,9758 y un TAR del 86,4% con FAR del 1% sobre 40.000 pares de prueba de 500 identidades no vistas durante el entrenamiento. Su relevancia radica en que demuestra que un modelo de verificacion facial competitivo puede entrenarse en una unica GPU de consumo (RTX 3060 de 12 GB) en aproximadamente 4,3 horas, con un peso de solo 0,1 GB y 34,13 millones de parametros en el codificador.

Es un modelo de vision por computador orientado a la investigacion, no un sistema biometrico de produccion. La licencia heredada de VGGFace2 restringe su uso a fines de investigacion, docencia y demostracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 con cabeza de embedding de 512 dimensiones y dropout 0,4 |
| Parametros totales | 34.131.776 en el codificador publicado; 38.499.648 en entrenamiento (incluye cabeza ArcFace de 4,37 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada fija de 112x112) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | other (derivada de VGGFace2, uso exclusivo en investigacion) |
| Formato de pesos | PyTorch (`encoder.pt`, state_dict con metadatos) |

## Arquitectura y entrenamiento

El codificador es una ResNet-34 estandar con una cabeza de embedding lineal que proyecta a 512 dimensiones. El desglose de parametros por bloque es: stem 1.920, stage 1 226.368, stage 2 1.116.800, stage 3 6.823.680, stage 4 13.115.392 y cabeza de embedding 12.847.616. Se anaden 18.343 buffers de BatchNorm con estadisticas en ejecucion. La cabeza ArcFace (8.531 x 512 = 4.367.872 parametros) solo existe durante el entrenamiento y no se distribuye en el checkpoint.

El entrenamiento se realizo desde cero con SGD (lr 0,03, momentum 0,9, weight decay 5e-4), warm-up de 2 epocas seguido de cosine decay, AMP, batch de 128, 18 epocas con early stopping (paciencia 5 sobre AUC de validacion) y semilla 42. La perdida ArcFace usa m=0,5 y s=64,0 con warm-up del margen durante 3 epocas. El preprocesado normaliza a (x - 127,5) / 128,0 con volteo horizontal como unica aumentacion. El pico de VRAM fue de 3,0 GiB con batch 128.

## Capacidades

- Generacion de embeddings faciales de 512 dimensiones L2-normalizados para verificacion (mismo individuo o distinto) e identificacion en conjunto cerrado.
- Verificacion 1:1 mediante similitud coseno con umbral calibrado de 0,2517 para un FAR del 1%.
- Identificacion 1:N en conjunto cerrado: rank-1 del 98,5% con 200 identidades y una galeria de 4 fotos por identidad.
- Entrada estricta de 112x112 RGB alineada con la plantilla ArcFace de 5 puntos de referencia: ojo izquierdo (38,29; 51,70), ojo derecho (73,53; 51,50), nariz (56,03; 71,74), comisura izquierda (41,55; 92,37) y comisura derecha (70,73; 92,20).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un extractor de caracteristicas visuales.
- No incluye deteccion de rostro ni alineacion: el pipeline debe aportar ambos pasos antes de la inferencia.

## Casos de uso

- Verificacion de identidad en proyectos academicos: comparar el embedding de una cara capturada con el de una foto de referencia usando similitud coseno y el umbral 0,2517 para obtener una decision binaria con FAR controlado.
- Control de acceso en demostraciones de laboratorio: enrolar a un conjunto pequeno de personas y aceptar o rechazar accesos comparando el embedding contra la galeria, siempre con consentimiento y sin uso en entornos reales de seguridad.
- Agrupacion de fotos por persona (clustering): extraer embeddings de un archivo fotografico y agrupar por similitud coseno para organizar colecciones personales o datasets de investigacion.
- Deteccion de duplicados en conjuntos de datos de caras: identificar imagenes repetidas o casi identicas de la misma persona para limpiar datasets de entrenamiento.
- Evaluacion comparativa de pipelines de alineacion: usar el modelo como referencia fija para medir cuanto degrada el rendimiento una alineacion distinta de la plantilla ArcFace.
- Prototipado de sistemas de reconocimiento en docencia: servir de base para explicar metric learning, perdidas con margen y calibracion de umbrales en asignaturas de vision por computador.
- Analisis de sesgo demografico: reproducir la comparativa por genero del autor (TAR masculino 87,8% / FAR 1,20% frente a TAR femenino 84,4% / FAR 2,02%) para estudiar disparidades en modelos biometricos.

## Benchmarks y rendimiento

Protocolo de evaluacion: 40.000 pares de las 500 identidades de prueba retenidas de VGGFace2 (20.000 del mismo individuo y 20.000 de individuos distintos), nunca vistas en entrenamiento.

| Identidades de entrenamiento | AUC | TAR @ FAR 1% | FRR @ FAR 1% | TAR @ FAR 0,1% | Max accuracy |
|---|---|---|---|---|---|
| 900 | 0,9462 | 63,7% | 36,3% | 40,7% | 87,8% |
| 5.900 | 0,9718 | 83,1% | 16,9% | 72,1% | 92,6% |
| 8.531 (checkpoint publicado) | 0,9758 | 86,4% | 13,6% | 77,2% | 93,6% |

Resultados adicionales del checkpoint publicado:

| Metrica | Valor |
|---|---|
| Umbral para FAR 1% | 0,2517 |
| Identificacion conjunto cerrado (200 identidades, galeria de 4 fotos) | rank-1 98,5%, rank-5 98,5% |
| TAR masculino @ umbral global | 87,8% (FAR 1,20%) |
| TAR femenino @ umbral global | 84,4% (FAR 2,02%) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el codificador de 34,13 M de parametros (unos 136 MB de pesos mas activaciones de una imagen de 112x112).
- Entrenamiento: cabe en una RTX 3060 de 12 GB con batch 128 y un pico de 3,0 GiB de VRAM; el entrenamiento completo llevo unas 4,3 horas.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento, una RTX 3060 de 12 GB o superior.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el checkpoint es un state_dict de PyTorch que requiere el archivo `model.py` del repositorio para reconstruir la red; no se distribuyen pesos en GGUF, ONNX ni formatos de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | AUC / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vggface2-arcface-resnet34 | 34,13 M (codificador) | 112x112 | 512 | AUC 0,9758; TAR 86,4% @ FAR 1% | other (investigacion) | Hugging Face, 0 descargas |
| ArcFace ResNet-100 (referencia original) | No disponible en la informacion | 112x112 | 512 | No disponible en la informacion | No disponible | No disponible |
| Modelos face recognition de InsightFace | No disponible en la informacion | 112x112 | 512 | No disponible en la informacion | No disponible | No disponible |

No se dispone de datos verificados en la informacion proporcionada para establecer una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Sin deteccion de vida (liveness): una foto impresa o la reproduccion en pantalla de una persona enrolada seria aceptada.
- Sesgo demografico medido solo por genero: a igual umbral global, el TAR masculino es 87,8% con FAR 1,20% y el femenino 84,4% con FAR 2,02%. La edad, la pose y el tono de piel no estan etiquetados en VGGFace2 y su comportamiento no esta medido.
- Escala limitada: 8.531 identidades con solo 50 imagenes cada una (426.000 de los 3,14 millones disponibles).
- Umbral global unico evaluado sobre pares muestreados aleatoriamente, que son mas faciles que las consultas reales.
- VGGFace2 contiene ruido en las etiquetas, lo que infla ligeramente las tasas de error.
- La alineacion es parte del contrato del modelo: usar una plantilla distinta degrada la precision sin aviso.
- Licencia derivada de VGGFace2, restringida a investigacion: prohibido su uso en vigilancia, seguimiento de identidades o cualquier aplicacion que decida derechos de las personas.
- No es un sistema biometrico de produccion; uso previsto exclusivamente en investigacion, docencia y demostracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RzRz-Dev/vggface2-arcface-resnet34
- Codigo de entrenamiento: https://github.com/RzRz-dev/ai_project_face_recognition
- Dataset VGGFace2: no se proporciona enlace directo en la informacion disponible.
