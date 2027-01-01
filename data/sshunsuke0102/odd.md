# sshunsuke0102/ODD

## Resumen

ODD (One-step Diffusion Detector) es un metodo de deteccion de anomalias no supervisada desarrollado por sshunsuke0102 que reformula los modelos de difusion como detectores de anomalias en un solo paso. En lugar de ejecutar la cadena completa de difusion, el metodo anade ruido controlado a las caracteristicas de entrada, reconstruye con un unico paso de Euler y puntua el error de reconstruccion. Esta coleccion publicada en Hugging Face contiene checkpoints de inferencia en PyTorch para los experimentos de las Tablas 1, 2 y 12 del articulo asociado.

El repositorio cubre multiples modalidades y tipos de dato: imagenes industriales (MVTec AD, VisA, MPDD, Real-IAD, BTAD), series temporales (SMD, UCR), nubes de puntos (Real3D-AD, AnomalyShape), video (HR-STC, HR-UBN) y datos medicos o de imagenes de gran resolucion (VIADUCT, RSNA, RESC, BraTS). La coleccion completa ocupa aproximadamente 206 GB, aunque la descarga es modular: un DiT-B de Real-IAD pesa unos 526 MB y un DiT-G unos 4,91 GB.

Su relevancia radica en que propone un esquema de deteccion de anomalias rapido (un paso frente a los 20 habituales de muestreo) y sin necesidad de reentrenar el backbone generativo, aplicable a dominios muy distintos. No obstante, se trata de un repositorio de investigacion con documentacion minima: no se declara pipeline, licencia ni tamanos de modelo de forma estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion con flow matching (DiT-B, DiT-G, PoseDiT, TokenDiT); deteccion mediante ruido + paso unico de Euler y error de reconstruccion |
| Parametros totales | No disponible de forma agregada; DiT-G de Real-IAD pesa ~4,91 GB en disco y DiT-B ~526 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en punto flotante; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | en (solo etiqueta de idioma; la tarea es de vision/series, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pth`), con ficheros auxiliares `scaler.npz` y verificacion SHA-256 |

## Arquitectura y entrenamiento

ODD emplea modelos de difusion basados en Transformer (DiT) y variantes especializadas: PoseDiT para video y TokenDiT para nubes de puntos. La idea central es que un modelo de difusion entrenado con flow matching puede actuar como detector de anomalias en inferencia: se perturban las caracteristicas de la entrada con ruido, se aplica un unico paso de Euler para reconstruirlas y se mide el error de reconstruccion como puntuacion de anomalia. El articulo compara este esquema de un paso frente a 20 pasos en los mapas de anomalia.

El repositorio incluye configuraciones especificas, como el preset personalizado de 32 x 32 con patch-size 1 para VIADUCT, RSNA, RESC y BraTS, y un preset de tres extracciones de ruido y cinco transformaciones de pose para video (promediado en HR-STC y minimo de error en HR-UBN). Para nubes de puntos se emplea el backbone Point-MAE, con cache de caracteristicas y estadisticas de normalizacion obtenidas aparte. Los entrenamientos usan semillas y epocas seleccionadas a posteriori: por ejemplo, Real3D-AD usa la epoca 1.500 de un calendario largo y AnomalyShape la epoca 300 con aumento por registro. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplico RLHF o DPO (no aplica a este tipo de modelo).

## Capacidades

- Deteccion de anomalias no supervisada en imagenes industriales (MVTec AD, VisA, MPDD, Real-IAD con 30 categorias y dos escalas, BTAD).
- Deteccion de anomalias en series temporales (SMD con cinco semillas y 250 series de UCR).
- Deteccion de anomalias en video con estimacion de pose (HR-STC, HR-UBN).
- Deteccion de anomalias en nubes de puntos 3D (Real3D-AD, AnomalyShape).
- Aplicacion a imagenes medicas y de gran resolucion (VIADUCT, RSNA, RESC, BraTS).
- Generacion de mapas de anomalia interpretables y comparacion entre inferencia de un paso y de 20 pasos mediante `explore.html`.
- Reconstruccion del conjunto de resultados sin reentrenamiento mediante un kit offline (`results/quickstart.zip`) y `tools/replay.py`.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue ni modo thinking.

## Casos de uso

- Inspeccion visual en linea de piezas manufacturadas: con los checkpoints de MVTec AD, VisA o MPDD, el modelo puntua cada imagen en un unico paso de Euler y genera un mapa de anomalia que se puede umbralar para descartar piezas defectuosas en la cadena de produccion.
- Control de calidad multi-categoria en Real-IAD: al existir un checkpoint por categoria y escala, se puede desplegar un modelo DiT-B ligero (526 MB) por linea de producto y reservar DiT-G (4,91 GB) para categorias con defectos sutiles.
- Monitorizacion de series temporales industriales o de infraestructura: los modelos de SMD y las 250 series de UCR permiten detectar desviaciones en metricas continuas sin etiquetas de fallo, usando el error de reconstruccion como senal de alerta.
- Inspeccion de piezas 3D en fabricacion aditiva o metrologia: con Real3D-AD y AnomalyShape sobre caracteristicas de Point-MAE, se detectan deformaciones en nubes de puntos registradas contra una referencia.
- Analisis de video de procesos: con PoseDiT y los presets de HR-STC y HR-UBN, se detectan anomalias en secuencias de video a partir de transformaciones de pose y multiples extracciones de ruido.
- Apoyo al diagnostico en imagen medica: los pesos de VIADUCT, RSNA, RESC y BraTS con el preset 32 x 32 y patch-size 1 permiten generar mapas de anomalia sobre imagenes de gran resolucion como paso previo a revision clinica.
- Reproduccion y auditoria de resultados de investigacion: el kit offline y `tools/replay.py` reconstruyen las 19 filas de comparacion con Python estandar, lo que facilita validar las cifras del articulo antes de adoptar el metodo.

## Benchmarks y rendimiento

Los datos disponibles son puntuaciones en porcentaje procedentes de los registros del repositorio y de evaluaciones propias de ODD, no de una tabla comparativa completa publicada en la model card.

| Metrica | Valor | Contexto |
|---|---|---|
| Real-IAD mAD (DiT-B) | 74,00 % | Promedio por categoria, replay con codigo original |
| Real-IAD mAD (DiT-G) | 74,19 % | Promedio por categoria, replay con codigo original |
| HR-STC frame AUROC | 79,06 % | Epoca 50 |
| HR-UBN frame AUROC | 69,71 % | Epoca 100 |
| Real3D-AD object AUROC | 84,05 % | Epoca 1.500, tau = 0,4 |
| AnomalyShape AUROC | 91,71 % | Epoca 300 con aumento por registro, tau = 0,8 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es de lenguaje. La model card advierte de que las semillas se seleccionaron retrospectivamente y las epocas por mAD de test, por lo que las cifras representan ejecuciones individuales y no medias agregadas como las del articulo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de peso en disco, un DiT-B de Real-IAD ocupa unos 526 MB y un DiT-G unos 4,91 GB, por lo que la inferencia en precision completa cabe en GPUs de consumo para la escala B y requiere GPUs de mayor memoria para la escala G.
- GPU recomendadas: no disponibles en la documentacion. Por tamano de checkpoint, la escala B es apta para RTX 4090 o inferiores; la escala G encaja en A100, H100 o GPUs con 16-24 GB o mas.
- Cabe en GPU de consumo: si para la escala DiT-B; la escala DiT-G depende del presupuesto de memoria del pipeline de caracteristicas y del backbone (Point-MAE en nubes de puntos).
- Opciones de despliegue: el repositorio proporciona inferencia en PyTorch mediante `main.py eval` y un helper de descarga `odd_hub.py` con verificacion SHA-256. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La ventaja declarada es de un paso de Euler frente a 20 pasos de muestreo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODD (este repositorio) | DiT-B ~526 MB en disco; DiT-G ~4,91 GB | No disponible | Real-IAD 74,00-74,19 % mAD; HR-STC 79,06 % AUROC; Real3D-AD 84,05 % AUROC | No disponible | Hugging Face y GitHub (codigo) |
| Alternativas de deteccion de anomalias con difusion | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria para construir una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial, por lo que debe consultarse con el autor antes de cualquier despliegue en produccion.
- Sesgos conocidos: no disponibles; el metodo se evalua sobre datasets de inspeccion industrial y medicos, con posibles sesgos de dominio derivados de esos conjuntos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la puntuacion de anomalias, agravado por la sensibilidad a la semilla, a las extracciones de ruido y al umbral tau.
- Limitaciones de contexto o idioma: el repositorio solo etiqueta el idioma en; no es un modelo linguistico y no procesa texto.
- Caveats de produccion: las semillas se eligieron retrospectivamente y las epocas por mAD de test, lo que puede inflar las cifras frente a una evaluacion limpia; los resultados dependen de la agregacion por clase, del registro y de diferencias en el codigo de evaluacion; Real-IAD requiere usar la bandera `--category` correcta porque cada checkpoint cubre una sola categoria.
- Dependencias externas: los datasets, las caches de caracteristicas y los backbones de terceros (Point-MAE) no se incluyen en el repositorio y deben obtenerse por separado.
- El helper `odd_hub.py` ejecuta descargas y evaluaciones; la propia model card recomienda revisarlo antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sshunsuke0102/ODD
- Articulo (OpenReview): https://openreview.net/forum?id=KA5Msh8ETw
- Codigo: https://github.com/SkyShunsuke/odd
- Implementacion ODD (commit fijado): https://github.com/SkyShunsuke/odd/tree/aa7b5f272ce5601adf9297d0426c795394781248
- Entorno de ejecucion: https://github.com/SkyShunsuke/odd/blob/aa7b5f272ce5601adf9297d0426c795394781248/ENVIRONMENT.md
- Instrucciones de datasets: https://github.com/SkyShunsuke/odd/blob/aa7b5f272ce5601adf9297d0426c795394781248/DATASETS.md
- Instrucciones de modalidades (nubes de puntos): https://github.com/SkyShunsuke/odd/blob/aa7b5f272ce5601adf9297d0426c795394781248/MODALITIES.md
- Indice de checkpoints: https://huggingface.co/sshunsuke0102/ODD/blob/main/checkpoints.csv
- Sumas de verificacion SHA-256: https://huggingface.co/sshunsuke0102/ODD/blob/main/checksums.txt
- Kit offline de resultados: https://huggingface.co/sshunsuke0102/ODD/resolve/main/results/quickstart.zip
- Guia de resultados: https://huggingface.co/sshunsuke0102/ODD/blob/main/results/README.md
- Tablas de comparacion: https://huggingface.co/sshunsuke0102/ODD/blob/main/results/summary.csv
- Figuras: https://huggingface.co/sshunsuke0102/ODD/resolve/main/results/figures/figures.pdf
- Preset 32 x 32 patch-size 1: https://huggingface.co/sshunsuke0102/ODD/blob/main/flowad_g32_p1.yaml
