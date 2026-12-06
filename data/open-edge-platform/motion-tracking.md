# open-edge-platform/motion-tracking

## Resumen

Motion Tracking es un caso de uso de analitica para entornos metro (estaciones, andenes e intercambiadores) publicado por open-edge-platform en Hugging Face. No es un modelo fundacional entrenado desde cero, sino una solucion empaquetada que combina un detector de objetos en tiempo real (YOLO26 de Ultralytics, por defecto, o DETR de Facebook como alternativa) con un rastreador multiobjeto de DLStreamer (`gvatrack`), exportada a OpenVINO IR y optimizada para inferencia en CPU, GPU y NPU. El objetivo es asignar un `track_id` persistente a cada objeto detectado a lo largo de los fotogramas de un video, lo que habilita analisis de trayectorias, calculo de tiempos de permanencia y disparadores de eventos por zona.

El repositorio tiene un caracter eminentemente practico: incluye un script (`export_and_quantize.sh`) que descarga los pesos, los convierte a OpenVINO IR y aplica cuantizacion post-entrenamiento con NNCF (FP32, FP16 o INT8). El detector por defecto es `yolo26n` en FP16, pensado para despliegues de alto FPS en el borde. La variante DETR se ofrece cuando se prefiere un detector transformer con licencia permisiva (Apache-2.0) frente a la AGPL-3.0 de YOLO26.

La relevancia actual del paquete radica en su enfoque de despliegue: cuantizacion INT8 con hardware heterogeneo, integracion con DLStreamer y compatibilidad con las variantes `yolo26n/s/m/l`. Es un componente de infraestructura para pipelines de vision por computador en produccion, no un modelo de lenguaje, y su licencia MIT aplica al empaquetado, mientras que los pesos subyacentes conservan sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (CNN, Ultralytics) o DETR (transformer, ResNet-50) + rastreador `gvatrack` de DLStreamer (filtro de Kalman, `short-term-imageless`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision, NNCF post-training quantization) |
| Idiomas soportados | en (etiquetas de clase en ingles; el modelo no procesa lenguaje) |
| Licencia | MIT (empaquetado); YOLO26 AGPL-3.0; DETR Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); pesos origen PyTorch (Ultralytics / Transformers) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: orquesta dos componentes. El detector es YOLO26 en sus variantes `n`, `s`, `m` y `l`, con entrada de 640 x 640 y salida `[1, 300, 6]`; o bien DETR ResNet-50, con entrada de 800 x 800 y salida `[1, 100, 6]`, sin NMS. El script de exportacion embebe en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases de DETR, de modo que ambos detectores producen el mismo layout de salida y los mismos identificadores de clase (por defecto, las 80 clases de COCO). El rastreador es el elemento `gvatrack` de DLStreamer con `tracking-type=short-term-imageless`, basado en filtro de Kalman y sin necesidad de datos de imagen para la reidentificacion; como alternativa se ofrece `deep-sort` con un modelo de extraccion de caracteristicas (por ejemplo, `mars-small128`).

La innovacion tecnica del paquete esta en el pipeline de despliegue: exportacion a OpenVINO IR, cuantizacion INT8 con calibracion sobre fotogramas del video de prueba, y compatibilidad declarada de precision por dispositivo (FP32 en CPU y GPU pero no NPU; FP16 e INT8 en CPU, GPU y NPU). No se documentan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento de los detectores base, que provienen de sus respectivos proyectos originales.

## Capacidades

- Deteccion de objetos en tiempo real sobre las 80 clases de COCO (configurable).
- Seguimiento multiobjeto con asignacion de `track_id` persistente entre fotogramas mientras el objeto permanece visible.
- Generacion de trayectorias por objeto, aptas para analisis de caminos y calculo de dwell-time.
- Disparadores de eventos por zona (entrada o salida de areas definidas).
- Dos modos de rastreo: `short-term-imageless` (Kalman) y `deep-sort` con reidentificacion por caracteristicas.
- Inferencia en CPU, GPU y NPU mediante OpenVINO, con precisiones FP32, FP16 e INT8.
- Integracion con pipelines DLStreamer (`gvadetect` + `gvatrack`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un componente de vision, no un modelo generativo.

## Casos de uso

- Analisis de trayectorias de peatones en estaciones: el modelo asigna un `track_id` a cada persona y registra su recorrido, lo que permite mapear flujos de circulacion y optimizar la disposicion de accesos y senalizacion.
- Medicion de tiempos de permanencia: calculando el intervalo entre la primera y la ultima aparicion de un mismo `track_id` en una zona delimitada se obtiene el dwell-time, util para evaluar saturacion de andenes.
- Deteccion de eventos por zona: con disparadores sobre areas definidas, el pipeline emite alertas cuando un objeto rastreado entra o sale, aplicable a control de aforo o seguridad.
- Analitica de flujo de trafico: el seguimiento de vehiculos en intersecciones permite ajustar la temporizacion semaforica a partir de las trayectorias observadas.
- Reconstruccion forense de incidentes: las trayectorias persistidas por objeto permiten reproducir el recorrido de implicados tras un evento.
- Despliegue en el borde de alto FPS: las variantes `yolo26n` y `yolo26s` en FP16 o INT8 sobre NPU permiten procesar video en tiempo real en dispositivos de bajo consumo.
- Integracion en pipelines de videovigilancia existentes: al usar DLStreamer y OpenVINO, el componente se inserta en infraestructuras ya basadas en GStreamer sin reescribir el stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser modelos de deteccion pequenos (`yolo26n` es la variante minima), la huella es reducida, pero no se documentan cifras.
- GPU recomendadas: no se especifican modelos concretos; el paquete declara compatibilidad con GPU genericas via OpenVINO, ademas de CPU y NPU.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU (no NPU); FP16 e INT8 en CPU, GPU y NPU.
- Cabe en GPU de consumo: previsiblemente si para las variantes `n` y `s`, aunque no se aportan cifras de memoria que lo confirmen.
- Opciones de despliegue: OpenVINO Runtime, DLStreamer (`gvadetect` + `gvatrack`), con exportacion desde Ultralytics o Hugging Face Transformers y cuantizacion via NNCF.
- Latencia y throughput estimados: no disponibles; la model card solo indica que las variantes pequenas se recomiendan para despliegue de alto FPS en el borde y que DETR es mas pesado y corre a menor tasa de fotogramas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (este paquete, por defecto) | Detector CNN + tracker Kalman | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en el borde; variantes n/s/m/l |
| DETR ResNet-50 (alternativa en este paquete) | Detector transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Mas pesado, menor FPS; licencia permisiva |
| Rastreadores deep-sort (opcion de tracker) | Reidentificacion por caracteristicas | no aplica | no aplica | no disponible | Mas robusto que Kalman, requiere modelo de extraccion (p. ej. `mars-small128`) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con otras soluciones de deteccion y seguimiento.

## Limitaciones y advertencias

- El rastreador por defecto (`short-term-imageless`) no realiza reidentificacion: si un objeto sale de cuadro y vuelve, recibe un `track_id` nuevo.
- La variante DETR es mas lenta que YOLO26 y puede no alcanzar tasas de fotogramas propias de tiempo real en el borde.
- La cuantizacion INT8 requiere calibracion con fotogramas; la calidad de esa calibracion condiciona la precision del detector.
- El modelo solo procesa vision: no admite lenguaje natural, tool calling ni razonamiento; las etiquetas de clase estan en ingles.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de falsos positivos y de perdida de seguimiento en oclusiones o escenas densas.
- Restricciones de licencia: el empaquetado es MIT, pero YOLO26 esta bajo AGPL-3.0, lo que puede condicionar el uso comercial si se distribuye el modelo o un servicio basado en el; DETR (Apache-2.0) evita esa restriccion.
- El paquete depende de DLStreamer y OpenVINO instalados en el sistema; el entorno virtual debe crearse con `--system-site-packages`.
- No se documentan sesgos demograficos ni limitaciones de contexto o idioma mas alla de lo indicado.
- La validacion previa se realizo con un stack de desarrollo RC1, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/motion-tracking
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50: https://huggingface.co/facebook/detr-resnet-50
- Paper DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
