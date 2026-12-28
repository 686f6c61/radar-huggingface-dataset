# TheophaneBourdon/HoldTrack

## Resumen

HoldTrack es un sistema de seguimiento multiobjeto (multi-object tracking, MOT) de personas disenado para procesar videos completos grabados con una unica camara. No es un modelo unico, sino un pipeline de deteccion, asociacion y correccion de cajas que combina detectores de personas (RF-DETR, YOLO26X, D-FINE), redes de apariencia (ResNet-50, DINOv2) y modelos de correccion basados en arboles potenciados por gradiente. Lo desarrolla TheophaneBourdon y se distribuye en Hugging Face como conjunto de pesos verificados con SHA-256.

El sistema reporta 91,6 HOTA en el conjunto de test de DanceTrack y 70,5 en MOT17, metricas de referencia en seguimiento de Bailarines con oclusiones frecuentes y movimiento no rigido. Su relevancia radica en que aborda dos de los fallos tipicos del MOT: la fragmentacion de identidades por oclusiones y la asignacion erronea de identidades cuando varias personas cruzan. El repositorio pesa 1,7 GB e incluye detectores finetuneados, correctores de cajas, modelos de identidad y modelos de decision global sobre el video.

Los pesos no incluyen todas las dependencias: SAM 3, SAM 3D Body, RTMW-L, ViTPose+, DINOv2, YOLO26X-seg, SapiensID y dos modelos faciales deben descargarse por separado desde los repositorios de sus autores. La licencia es mixta: conviven componentes PML-1.0, Apache-2.0 y AGPL-3.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido de deteccion + asociacion + correccion: detectores RF-DETR / YOLO26X / D-FINE, redes de apariencia ResNet-50 y DINOv2, correctores de cajas con arboles potenciados por gradiente y redes secuenciales, y modelo de decision global sobre el video |
| Parametros totales | No disponible como cifra unica (sistema compuesto por multiples modulos; los pesos ocupan 1,7 GB en total) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision para video, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; sin procesamiento de lenguaje) |
| Licencia | Mixta (`other`, `license_name: mixed`): RF-DETR-2XL bajo PML-1.0, YOLO26X bajo AGPL-3.0, resto de componentes bajo Apache-2.0 |
| Formato de pesos | `.pth`, `.pt`, `.pkl`, `.npz`, `.json` (desde el repositorio oficial; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

HoldTrack es un sistema modular orientado a videos completos desde una camara unica, no un transformer de texto. La cadena de deteccion usa detectores de una sola clase (persona): RF-DETR-2XL a resolucion 1120 (508,9 MB, PML-1.0), RF-DETR-L a 1344 (540,8 MB, Apache-2.0) como prompts para las pasadas de SAM 3, YOLO26X a 1280 (236,7 MB, AGPL-3.0) y D-FINE-L a 640 (125,9 MB, Apache-2.0). RF-DETR fue preentrenado por el autor en CrowdHuman y ajustado en DanceTrack; YOLO26X se ajusto en CrowdHuman y DanceTrack, y D-FINE-L sobre videos de entrenamiento de DanceTrack.

Sobre las detecciones se aplican correctores de cajas con dos etapas de arboles potenciados por gradiente (`corrector/trees.pkl`, 40,2 MB) y redes secuenciales de 0,3 MB, entrenados con las anotaciones de DanceTrack y MOT17. La cadena de identidad incluye una red de apariencia ResNet-50 (`identity/appearance.pt`, 94,3 MB) entrenada para clasificar bailarines anotados, y una capa de decisiones globales sobre el video (`whole_video/models.pkl`, 10,9 MB) que gestiona sucesiones de fragmentos, puntuaciones, asignacion fotograma a fotograma y personas no detectadas. Tambien hay redes que comparan retratos del torso superior y de las piernas sobre caracteristicas congeladas de DINOv2, con una proyeccion asociada.

Ni el numero de tokens ni la composicion detallada del dataset estan disponibles en la informacion proporcionada. No se reporta uso de RLHF ni DPO, al no ser un modelo generativo de lenguaje.

## Capacidades

- Seguimiento multiobjeto de personas en videos completos desde una unica camara.
- Deteccion de personas con multiples detectores especializados de una sola clase.
- Asociacion de identidades a lo largo del video con corrector de cajas y modelos de apariencia.
- Manejo de oclusiones y cruces mediante decisiones globales sobre el video y comparacion de retratos (torso superior y piernas).
- Capacidades derivadas de los modelos externos declarados: segmentacion (SAM 3, YOLO26X-seg), estimacion de pose (RTMW-L, ViTPose+, SapiensID, SAM 3D Body), reconocimiento facial (dos modelos faciales) y caracteristicas visuales (DINOv2).
- No dispone de capacidades de lenguaje, tool calling ni razonamiento multi-paso.

## Casos de uso

- Analisis de videos de danza y espectaculos: el sistema esta optimizado para DanceTrack, con 91,6 HOTA, y permite seguir a cada bailarin a lo largo de un video completo aunque haya oclusiones repetidas y movimiento no rigido.
- Vigilancia y control de aforo en una camara fija: los detectores de personas finetuneados en CrowdHuman y DanceTrack funcionan con un pipeline unico para contar y seguir peatones en escenas con cruces frecuentes.
- Analisis deportivo con camara unica: el seguimiento de torso y piernas mediante DINOv2 y redes de retratos facilita mantener las identidades de jugadores en planos con oclusiones.
- Reidentificacion a nivel de video: la capa `whole_video` con asignacion fotograma a fotograma y gestion de personas no detectadas permite reconstruir trayectorias completas tras oclusiones largas.
- Generacion de etiquetas para datasets de tracking: el pipeline puede servir como anotador automatico para videos nuevos, dado que combina varios detectores y un corrector entrenado con anotaciones.
- Investigacion en MOT con licencia permisiva: los componentes bajo Apache-2.0 y el codigo de GitHub permiten reproducir experimentos en DanceTrack y MOT17 con pesos verificados mediante SHA-256.
- Sistemas de analitica de peatones en entornos controlados (MOT17): el repositorio incluye pesos especificos para MOT17 (`mot17/trees.pkl`, `mot17/whole_video.pkl` y redes secuenciales) con 70,5 HOTA.

## Benchmarks y rendimiento

| Modelo | HOTA DanceTrack (test) | HOTA MOT17 |
|---|---|---|
| HoldTrack | 91,6 | 70,5 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos de GPU ni de VRAM en la informacion proporcionada. El repositorio de pesos ocupa 1,7 GB.
- Como referencia de dimensiones: los detectores individuales pesan entre 125,9 MB (D-FINE-L) y 540,8 MB (RF-DETR-L); la red de apariencia ResNet-50 ocupa 94,3 MB y los correctores, entre 0,3 y 83,1 MB.
- La ejecucion completa requiere, ademas, descargar SAM 3, SAM 3D Body, RTMW-L, ViTPose+, DINOv2, YOLO26X-seg, SapiensID y dos modelos faciales de sus autores, por lo que el consumo de memoria real es superior al del repositorio.
- No hay datos disponibles sobre GPU recomendadas, encaje en GPU de consumo, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencia o throughput. Se recomienda consultar el repositorio de codigo de GitHub para requisitos de ejecucion.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion de la model card ni resultados de otros trackers para construir una tabla de comparacion.

## Limitaciones y advertencias

- Licencia mixta: el detector YOLO26X (`yolo.pth`) esta bajo AGPL-3.0 y el RF-DETR-2XL bajo PML-1.0; el uso comercial del sistema completo debe revisarse segun cada componente.
- El repositorio no es autocontenido: SAM 3, SAM 3D Body, RTMW-L, ViTPose+, DINOv2, YOLO26X-seg, SapiensID y dos modelos faciales se descargan de terceros, con sus propias licencias y condiciones.
- Los detectores son de una sola clase (persona), por lo que no cubren otros objetos ni clases genericas.
- Todo el rendimiento reportado se circunscribe a DanceTrack y MOT17; no hay datos de dominio abierto, escenas aereas, camaras en movimiento ni videos con cambios de plano.
- No hay datos sobre sesgos demograficos, de genero o de aspecto, ni sobre comportamiento con grupos poco representados en los datasets de entrenamiento.
- No se han publicado datos sobre cuantizacion, precision reducida ni despliegue en GPU de consumo.
- El sistema no incluye procesamiento de lenguaje ni idiomas; la columna de idiomas no aplica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheophaneBourdon/HoldTrack
- Codigo en GitHub: https://github.com/TofBoubou/HoldTrack
- Licencia local del repositorio: `LICENSE` en el propio repositorio de Hugging Face
