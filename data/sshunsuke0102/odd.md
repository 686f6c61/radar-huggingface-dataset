# sshunsuke0102/ODD

## Resumen

ODD ("Diffusion Models are Secretly One-step Anomaly Detectors") es una coleccion de checkpoints de deteccion de anomalias desarrollada por sshunsuke0102, asociada a un articulo publicado en OpenReview. El metodo anade ruido a las caracteristicas extraidas de la entrada, las reconstruye con un unico paso de Euler de un modelo de flow matching y puntua el error de reconstruccion resultante, en lugar de ejecutar el proceso de difusion completo.

El repositorio agrupa los pesos de inferencia en PyTorch para los experimentos de las Tablas 1, 2 y 12 del articulo, cubriendo deteccion de anomalias en imagenes industriales (MVTec AD, VisA, MPDD, Real-IAD, BTAD), video (HR-STC, HR-UBN), nubes de puntos (Real3D-AD, AnomalyShape), series temporales (SMD, UCR) y datos medicos (RSNA, RESC, BraTS). No es un modelo generativo de texto: es un conjunto de detectores especializados por dataset y, en Real-IAD, por categoria.

Su relevancia practica reside en el coste de inferencia: al reducir la deteccion a un paso de Euler, el metodo evita las decenas de pasos de denoising tipicas de los detectores basados en difusion. El repositorio pesa 205,8 GB en total, pero los checkpoints son independientes y seleccionables, con un DiT-B de aproximadamente 526 MB y un DiT-G de aproximadamente 4,91 GB en Real-IAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching / difusion en un paso (DiT-B, DiT-G, PoseDiT, TokenDiT) |
| Parametros totales | No disponible (el repositorio indica ~526 MB por DiT-B y ~4,91 GB por DiT-G en Real-IAD, sin recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en PyTorch `.pth` sin cuantizacion) |
| Idiomas soportados | Ingles (etiqueta `en`); el modelo no procesa texto generativo |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pth`), mas ficheros auxiliares `scaler.npz` para modelos de video |

## Arquitectura y entrenamiento

ODD emplea un modelo de flow matching basado en Diffusion Transformer (DiT) en sus variantes B y G, con arquitecturas especificas segun modalidad: PoseDiT para video, TokenDiT para nubes de puntos y pesos DiT-G para imagenes medicas y de inspeccion industrial. El procedimiento de inferencia es compartido: se inyecta ruido en las caracteristicas de entrada, se reconstruyen con un unico paso de Euler y se mide el error de reconstruccion como puntuacion de anomalia. En video se aplican tres muestras de ruido y cinco transformaciones de pose, agregando por media en HR-STC y por minimo en HR-UBN.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, datos que no resultan aplicables a un detector de anomalias. El repositorio documenta que los checkpoints superaron comprobaciones estrictas de parametros y formas de ODD, y que los modelos convertidos coincidieron con las implementaciones originales sobre entradas sinteticas fijas. Las caracteristicas de entrada no se incluyen en el repo: para nubes de puntos se requiere preparar Point-MAE y generar la cache de caracteristicas y las estadisticas de normalizacion; para el resto de datasets se remite al repositorio de codigo.

## Capacidades

- Deteccion de anomalias en imagenes industriales: MVTec AD, VisA, MPDD, Real-IAD (30 categorias), BTAD, VIADUCT, RSNA, RESC y BraTS.
- Deteccion de anomalias en video: HR-STC y HR-UBN con agregacion por multiples muestras de ruido y transformaciones de pose.
- Deteccion de anomalias en nubes de puntos: Real3D-AD y AnomalyShape mediante TokenDiT.
- Deteccion de anomalias en series temporales: 250 series de UCR y cinco semillas de SMD.
- Puntuacion one-step mediante reconstruccion con un unico paso de Euler, sin proceso de difusion iterativo.
- Seleccion de checkpoint por dataset, categoria, escala (B/G) y semilla.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni procesamiento de lenguaje natural.

## Casos de uso

- Inspeccion visual en linea de fabricacion: desplegar los checkpoints DiT-B de Real-IAD por categoria (por ejemplo `audiojack`) para puntuar cada imagen con un paso de Euler y activar alarmas cuando el error de reconstruccion supere el umbral. El coste de un solo paso lo hace compatible con cadencias de produccion.
- Control de calidad en lineas con categorias multiples: usar los 30 checkpoints single-category de Real-IAD (escala B o G) y enrutar cada imagen a su detector correspondiente mediante el campo `--category` de ODD.
- Monitorizacion de series temporales de sensores: aplicar los modelos de SMD y UCR para detectar desviaciones en telemetria industrial o de infraestructura, con evaluacion agregada de las 250 series en una sola pasada.
- Inspeccion de piezas 3D: emplear los TokenDiT de Real3D-AD y AnomalyShape sobre nubes de puntos y caches de caracteristicas Point-MAE para detectar defectos geometricos en fabricacion aditiva o mecanizado.
- Vigilancia de procesos en video: usar PoseDiT con las tres muestras de ruido y cinco transformaciones de pose para detectar anomalias en secuencias grabadas de cadenas de montaje (HR-STC) o en escenas con mayor variabilidad (HR-UBN).
- Apoyo al diagnostico medico: aplicar los pesos DiT-G de RSNA, RESC y BraTS para cribado de anomalias en imagenes medicas, teniendo en cuenta que las evaluaciones almacenadas quedan por debajo de las cifras del articulo.
- Evaluacion comparativa de metodos de deteccion: utilizar el indice `checkpoints.csv`, los checksums SHA-256 y el helper `odd_hub.py` para reproducir las Tablas 1, 2 y 12 frente a otros detectores one-class.

## Benchmarks y rendimiento

Las puntuaciones que figuran en el repositorio son porcentajes y provienen de replicas registradas y evaluaciones ODD, no necesariamente de los valores agregados del articulo.

| Tarea / dataset | Metrica | Resultado ODD | Valor del articulo |
|---|---|---|---|
| Real-IAD (media de categorias, DiT-B) | mAD | 74,00% | No disponible en el repo |
| Real-IAD (media de categorias, DiT-G) | mAD | 74,19% | No disponible en el repo |
| HR-STC (epoca 50) | Frame AUROC | 79,06% | No disponible en el repo |
| HR-UBN (epoca 100) | Frame AUROC | 69,71% | No disponible en el repo |
| Real3D-AD (epoca 1500, tau = 0,4) | Object AUROC | 84,05% | 83,8% (epoca 1000) |
| AnomalyShape (epoca 300, tau = 0,8) | AUROC | 91,71% | 90,5% (epoca 200) |
| UCR (250 series) | VUS-AUROC | 79,35% | 79,3% |
| SMD (5 semillas) | VUS-AUROC | 88,62% | 89,4% |
| BTAD | mAD | 82,02% | No disponible en el repo |
| VIADUCT | mAD | 72,31% | No disponible en el repo |
| RSNA | mAD | 92,33% | Superior (no cuantificado) |
| RESC | mAD | 83,57% | Superior (no cuantificado) |
| BraTS | mAD | 83,66% | Superior (no cuantificado) |

Las tres evaluaciones medicas (RSNA, RESC, BraTS) quedan por debajo de las cifras del articulo y sus embeddings de etiqueta almacenados se pusieron a cero para reproducir el condicionamiento desactivado original. La discrepancia en SMD (88,62% frente a 89,4%) permanece sin resolver segun el autor. Las puntuaciones pueden variar entre ejecuciones por semillas, muestras de ruido, agregacion de clases, registro y diferencias en el codigo de evaluacion.

## Requisitos de hardware

- VRAM para DiT-B: aproximadamente 526 MB de pesos en fp32; con activaciones y caches de caracteristicas, el uso real es superior y no esta cuantificado en la informacion disponible.
- VRAM para DiT-G: aproximadamente 4,91 GB de pesos, mas overhead de inferencia no cuantificado.
- GPU recomendadas: no disponible en la documentacion; por tamano de checkpoint, los DiT-B caben en GPU de consumo (RTX 4090 y similares) con margen amplio, y los DiT-G requieren al menos 8 GB de VRAM para los pesos en precision completa.
- Cabe en GPU de consumo: si para los modelos DiT-B; para DiT-G, previsiblemente en RTX 4090, RTX 3090 y superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: el codigo de referencia es PyTorch (`main.py eval`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el articulo destaca el coste de un unico paso de Euler, pero el repositorio no publica mediciones.
- Almacenamiento: el repositorio completo ocupa 205,8 GB; se recomienda descargar solo los checkpoints necesarios mediante `odd_hub.py` o `hf download` con rutas concretas.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODD (esta ficha) | ~526 MB (DiT-B) y ~4,91 GB (DiT-G) por checkpoint | No aplica | Ver tabla de benchmarks | No disponible | Hugging Face: sshunsuke0102/ODD |
| Otros detectores de difusion one-class | No disponible | No aplica | No disponible | No disponible | No disponible |
| Alternativas de deteccion one-class (no difusivas) | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos verificables en la informacion proporcionada para construir una comparativa con alternativas concretas; los datos de parametros, licencia y rendimiento de los modelos competidores no estan documentados en esta ficha.

## Limitaciones y advertencias

- Licencia no disponible: la ausencia de licencia explicita impide asumir permiso de uso comercial; hay que contactar con el autor antes de cualquier despliegue en produccion.
- El repositorio no es un modelo autonomo: requiere el codigo de ODD para carga, preprocesado y evaluacion, y no incluye los datasets, caches de caracteristicas ni backbones de terceros como Point-MAE.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si existe riesgo de falsos positivos y negativos: la puntuacion depende del umbral tau (los experimentos usan tau = 0,4 en Real3D-AD y tau = 0,8 en AnomalyShape) y de la seleccion de epoca.
- Los checkpoints de Real-IAD tienen una tabla de etiquetas con una sola categoria: usar un `--category` distinto al del modelo produce resultados invalidos.
- Las semillas de entrenamiento de la Tabla 1 se seleccionaron retrospectivamente y las epocas por mAD de test, lo que representa ejecuciones individuales y no resultados agregados.
- Las cifras de RSNA, RESC y BraTS estan por debajo de las publicadas en el articulo, con embeddings de etiqueta puestos a cero.
- La discrepancia en SMD (88,62% frente a 89,4%) no esta resuelta.
- Idioma: solo etiqueta `en`; el modelo no procesa instrucciones en lenguaje natural.
- El repo completo ocupa 205,8 GB; descargarlo entero sin seleccion es costoso en ancho de banda y almacenamiento.
- El helper `odd_hub.py` es codigo ejecutable de terceros: el propio autor recomienda revisarlo antes de ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sshunsuke0102/ODD
- Articulo (OpenReview): https://openreview.net/forum?id=KA5Msh8ETw
- Codigo: https://github.com/SkyShunsuke/odd
- Codigo (commit referenciado): https://github.com/SkyShunsuke/odd/tree/aa7b5f272ce5601adf9297d0426c795394781248
- Entorno de evaluacion: https://github.com/SkyShunsuke/odd/blob/aa7b5f272ce5601adf9297d0426c795394781248/ENVIRONMENT.md
- Datasets: https://github.com/SkyShunsuke/odd/blob/aa7b5f272ce5601adf9297d0426c795394781248/DATASETS.md
- Preparacion de modalidades: https://github.com/SkyShunsuke/odd/blob/aa7b5f272ce5601adf9297d0426c795394781248/MODALITIES.md
- Indice de checkpoints: `checkpoints.csv` (dentro del repo de Hugging Face)
- Checksums SHA-256: `checksums.txt` (dentro del repo de Hugging Face)
- Helper de descarga: `odd_hub.py` (dentro del repo de Hugging Face)
- Preset de video 32x32 patch-size 1: `flowad_g32_p1.yaml` (dentro del repo de Hugging Face)
