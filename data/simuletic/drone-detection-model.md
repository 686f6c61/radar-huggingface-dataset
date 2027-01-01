# Simuletic/drone-detection-model

## Resumen

El modelo `Simuletic/drone-detection-model` es un detector de objetos especializado en la identificacion de drones (UAV) de pequeno tamano en video diurno captado desde camaras fijas en tierra, como camaras CCTV situadas en azoteas, pistas de aterrizaje o perimetros industriales. Lo desarrolla Simuletic y se distribuye a traves de Hugging Face con la libreria `transformers`. Su proposito es resolver la deteccion temprana de drones en entornos de vigilancia, un problema dificil por el reducido tamano angular de los UAV a distancia y el ruido de fondo del cielo (aves, nubes, aeronaves).

El modelo se construye mediante fine-tuning sobre la familia RF-DETR de Roboflow (`Roboflow/rf-detr-nano` y `Roboflow/rf-detr-small`), con `tue-mps/coco_panoptic_eomt_small_640_2x` tambien como modelo base, y se entrena con datos sinteticos y reales procedentes de los datasets `Simuletic/Airport_Drone_Threat_And_Safety_Dataset` y `aegean-ai/dut-anti-uav`. El repositorio ocupa 1,1 GB y los pesos se almacenan en formato `safetensors` junto con codigo PyTorch.

La relevancia actual reside en su evaluacion sobre metraje real: en 13 vistas de camara en tierra de cuatro vuelos, el modelo con posprocesado de buffer localizo correctamente el dron en 16.747 de 17.296 fotogramas de cielo abierto (96,83 % de recall estricto de localizacion). La licencia `simuletic-drone-community-1.0` restringe el uso a investigacion y pruebas no comerciales, por lo que cualquier despliegue operativo requiere una licencia escrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos RF-DETR (base: Roboflow/rf-detr-nano y rf-detr-small; tambien tue-mps/coco_panoptic_eomt_small_640_2x) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion; procesa fotogramas individuales) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; se menciona ejecucion en CPU y CUDA) |
| Idiomas soportados | en (la model card declara unicamente ingles; la tarea es de vision) |
| Licencia | simuletic-drone-community-1.0 (uso no comercial, investigacion y pruebas) |
| Formato de pesos | safetensors (tambien incluye codigo PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RF-DETR (Real-Time DEtection TRansformer) de Roboflow, un detector de objetos basado en transformer con backbone DINOv2, disponible en variantes nano y small. El punto de partida es un fine-tuning sobre estos checkpoints preentrenados, complementado con el modelo `tue-mps/coco_panoptic_eomt_small_640_2x` como base adicional. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que se trata de un modelo de vision y no de lenguaje.

El entrenamiento combina datos sinteticos (el dataset `Simuletic/Airport_Drone_Threat_And_Safety_Dataset`, con imagenes de aeropuerto generadas sinteticamente) y datos reales del dataset `aegean-ai/dut-anti-uav`. El pipeline de inferencia sobre video incluye una mascara de cielo (`sky-mask`) que restringe los centros de las cajas candidatas a la region del cielo, un mecanismo de lookahead y un sistema de flags de revision. El procesamiento de video muestrea fotogramas a 5 Hz y redimensiona proporcionalmente los videos de mas de 1920 pixeles de ancho. La model card indica que los fotogramas de evaluacion fueron excluidos del entrenamiento y provienen de camaras de consumo instaladas en campo.

## Capacidades

- Deteccion de objetos en imagen fija: devuelve cajas delimitadoras (izquierda, arriba, derecha, abajo en coordenadas de pixel) con una puntuacion de ranking (`rank`).
- Deteccion de drones y UAV de pequeno tamano en video diurno desde camaras fijas en tierra.
- Deteccion de objetos pequenos en imagenes de alta resolucion (hasta 1920 pixeles de ancho tras redimensionado proporcional).
- Procesamiento de video con muestreo a 5 Hz, generacion de preview en video, mascara de cielo y ficheros de predicciones en JSONL, resumen y plantilla de etiquetas.
- Ejecucion en CPU o CUDA mediante PyTorch (flags `--device cpu` y `--device cuda`).
- Ejecucion completamente offline desde disco con `--weights` y `--offline`.
- Capacidad de reconocer aves, aeronaves, nubes y objetos fijos como posibles falsos positivos (la model card advierte explicitamente de esta confusion).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Vigilancia perimetral en instalaciones criticas: el modelo detecta drones en el cielo sobre un perimetro industrial o una azotea usando una camara fija diurna. La mascara de cielo reduce falsos positivos en la region terrestre y el flag de revision permite al operador confirmar cada candidato antes de actuar.
- Proteccion de espacios aeroportuarios: con el dataset sintetico de amenaza y seguridad aeroportuaria como base, el modelo puede marcar drones que sobrevuelan pistas o aproximaciones. Su recall estricto del 96,83 % sobre fotogramas de cielo abierto lo hace apto como primera capa de filtrado, siempre con revision humana.
- Investigacion academica sobre deteccion de UAV: los investigadores pueden usar el modelo y el protocolo de evaluacion documentado (`BENCHMARKS.md`) como linea base reproducible en el dataset DUT Anti-UAV y comparar sus resultados con nuevos metodos.
- Pruebas de integracion con camaras CCTV existentes: el comando `python -m simuletic_drone camera.mp4 --full-frame` permite evaluar un despliegue antes de comprometer recursos, comparando el rendimiento en cielo abierto frente al fotograma completo.
- Analisis forense de grabaciones: el modelo procesa grabaciones continuas a tasa constante (5-240 fps) y genera `predictions.jsonl` con marcas de tiempo y cajas, util para reconstruir la trayectoria de un incidente con dron a partir de video de camaras fijas.
- Pipelines de monitorizacion automatizada con revision humana: el sistema emite `summary.json` con recuento de flags y cajas; en un escenario de seguridad se usaria para priorizar la atencion del operador sobre decenas de camaras, gestionando los falsos positivos (13,59 % de falsos positivos en fotogramas sin dron etiquetado) mediante colas de revision.
- Prototipos y validacion de concepto de sistemas anti-dron: dado que la licencia permite investigacion y pruebas no comerciales, el modelo sirve para validar la viabilidad de un sistema de alerta antes de invertir en una licencia comercial o en hardware de captura.

## Benchmarks y rendimiento

| Metrica (replay de cielo abierto) | Resultado |
|---|---|
| Recall estricto de localizacion | 16.747 / 17.296 (96,83 %) |
| Recall de presencia | 17.161 / 17.296 (99,22 %) |
| Precision de presencia | 17.161 / 18.611 (92,21 %) |
| Exactitud de presencia | 26.383 / 27.968 (94,33 %) |
| Falsos positivos en fotogramas sin dron etiquetado | 1.450 / 10.672 (13,59 %) |
| Rachas falsas | 110 en 35 min 34,4 s de muestras negativas |
| Recall estricto de localizacion a fotograma completo | 95,29 % |
| Recall estricto en ocho vistas anteriores (cielo abierto) | 4.647 / 5.417 (85,79 %) |

Notas de contexto: las 13 vistas de camara comparten vuelos y ubicaciones; el replay retrospectivo aplica una mascara de cielo a predicciones y etiquetas y excluye 507 fotogramas positivos fuera de la mascara. Las grabaciones provienen de camaras de consumo instaladas en campo y quedaron fuera del entrenamiento. En la libreta de evaluacion sobre 14 imagenes sinteticas de aeropuerto con 15 drones etiquetados, una ejecucion en CPU acerto los 15 a IoU >= 0,50 y devolvio cinco cajas extra (escenas relacionadas usadas en entrenamiento, por lo que es una comprobacion de instalacion).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio ocupa 1,1 GB y la descarga de pesos es de aproximadamente 679 MB, lo que sugiere un modelo de tamano medio compatible con GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; se documenta soporte para CPU y CUDA.
- Compatibilidad con GPU de consumo: no se confirma en la informacion disponible; el modelo base RF-DETR nano/small y el peso de descarga (~679 MB) hacen plausible su ejecucion en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ejecucion mediante Python 3.12 con el paquete `simuletic_drone` (clonado desde GitHub o release v1.0.0), con seleccion de dispositivo (`--device cpu`, `--device cuda`), ejecucion offline (`--weights`, `--offline`) y modo sin preview para clips largos (`--no-preview`). No se documenta integracion con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El muestreo de video se realiza a 5 Hz y el procesamiento de video redimensiona por encima de 1920 pixeles; la model card remite a `BENCHMARKS.md` para timings de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simuletic/drone-detection-model | no disponible | no aplica (vision) | Recall estricto 96,83 % en cielo abierto sobre 13 vistas; 95,29 % a fotograma completo | simuletic-drone-community-1.0 (no comercial) | Hugging Face, GitHub, Kaggle; descarga ~679 MB |
| Roboflow/rf-detr-nano (base) | no disponible | no aplica (vision) | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| Roboflow/rf-detr-small (base) | no disponible | no aplica (vision) | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| tue-mps/coco_panoptic_eomt_small_640_2x (base) | no disponible | no aplica (vision) | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| aegean-ai/dut-anti-uav | no aplica (dataset) | no aplica | no disponible | no disponible | Hugging Face (dataset) |

Los modelos comparables en la informacion disponible son los propios checkpoints base sobre los que se ha hecho el fine-tuning; no se han encontrado en la documentacion proporcionada modelos de deteccion de drones alternativos con datos de rendimiento comparables.

## Limitaciones y advertencias

- Licencia no comercial: la licencia `simuletic-drone-community-1.0` cubre codigo original, pesos ajustados y cuaderno incluido solo para investigacion y pruebas no comerciales. Cualquier piloto con cliente, producto o despliegue operativo exige una licencia escrita (contacto en simuletic.com/contact o contact@simuletic.com).
- Falsos positivos: el detector puede confundir aves, aeronaves, nubes u objetos fijos con drones; en fotogramas sin dron etiquetado la tasa de falsos positivos fue del 13,59 %, con 110 rachas falsas en 35 min 34,4 s de muestras negativas. Los flags son solicitudes de revision, no detecciones confirmadas.
- Condiciones de captura restringidas: disenado para video diurno, con vista fija y tasa de fotogramas constante conocida (5-240 fps). Debe dividirse en cada edicion, paneo, zoom o cambio de resolucion; las grabaciones de tasa variable deben convertirse a tasa constante alineada.
- Redimensionado: los videos de mas de 1920 pixeles de ancho se redimensionan proporcionalmente, lo que puede afectar a objetos muy pequenos.
- La mascara de cielo por defecto excluye centros fuera de la region aceptada; si un vuelo cruza la region excluida hay que comparar con el modo de fotograma completo.
- Sesgos: no se documentan sesgos demograficos; al ser un modelo de vision sobre datos sinteticos y de un conjunto limitado de vuelos, la generalizacion a otras camaras, condiciones de iluminacion, climas o modelos de dron no esta garantizada.
- Riesgo de alucinacion: aplicable en el sentido de detecciones espurias (cajas sobre aves o nubes), ya mitigado parcialmente por la mascara de cielo y la revision humana.
- Validacion en campo obligatoria: la model card insiste en medir el rendimiento de nuevo en la instalacion CCTV prevista, ya que las camaras de evaluacion compartian vuelos y ubicaciones.
- Cobertura de idiomas: la model card declara solo ingles; no hay interfaz multilingue documentada.
- `inference: false` en los metadatos: la inferencia no esta habilitada en el endpoint de Hugging Face; debe ejecutarse localmente con el paquete `simuletic_drone`.

## Enlaces

- Hugging Face: https://huggingface.co/Simuletic/drone-detection-model
- Licencia: https://huggingface.co/Simuletic/drone-detection-model/blob/main/LICENSE
- Contacto de licencias: https://simuletic.com/contact?topic=Model%20access&model=drone-detection-model
- Pagina del modelo y benchmarks: https://simuletic.com/models/drone-detection-model
- Ficha tecnica PDF: assets/Drone-Detection-Model.pdf (en el repositorio)
- Guia para probar con camara propia: https://simuletic.com/guides/test-drone-detection-on-cctv
- GitHub: https://github.com/Simuletic/drone-detection-model
- Release v1.0.0: https://github.com/Simuletic/drone-detection-model/releases/tag/v1.0.0
- Kaggle: https://www.kaggle.com/models/simuletic/drone-detection-model
- Dataset aeroportuario: https://simuletic.com/datasets/airport-drone-threat-safety-dataset
- Dataset DUT Anti-UAV: https://huggingface.co/datasets/aegean-ai/dut-anti-uav
- Datos del estudio original de Albl y colaboradores: https://github.com/CenekAlbl/drone-tracking-datasets
- Modelo base RF-DETR nano: https://huggingface.co/Roboflow/rf-detr-nano
- Modelo base RF-DETR small: https://huggingface.co/Roboflow/rf-detr-small
- Modelo base COCO Panoptic EoMT: https://huggingface.co/tue-mps/coco_panoptic_eomt_small_640_2x
