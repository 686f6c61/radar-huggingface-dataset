# strangelab/disk-lightglue-kornia-fp16-storage

## Resumen

DISK + LightGlue para Kornia es un paquete de pesos empaquetados que combina el detector de puntos de interes DISK con el matcher de correspondencias LightGlue, ambos listos para cargarse a traves de la libreria Kornia. Lo publica el usuario strangelab y su proposito es reducir el coste de descarga del flujo clasico de registro de imagenes: en lugar de bajar 52,01 MB repartidos entre el detector y el matcher originales, este paquete ofrece un unico fichero safetensors de 28,17 MB que almacena el detector en float32 y el matcher en float16.

El modelo resuelve el problema de estimar la homografia entre dos fotografias con solapamiento, es decir, el registro geometrico de imagenes. No es un modelo de lenguaje ni un transformer generativo: es un par de redes convolucionales especializadas en deteccion de keypoints y matching de descriptores, con 12.977.003 parametros en total segun el fichero safetensors. Su relevancia practica esta en que permite ejecutar el pipeline completo en CPU con un consumo de memoria reducido, algo util para aplicaciones de vision por computador en entornos sin GPU.

La ficha se limita a lo que declara el autor: no hay informacion sobre idiomas (no aplica), ni sobre benchmarks estandar de vision mas alla de la evaluacion propia sobre HPatches que se describe en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DISK (CNN) + matcher LightGlue (attention-based) sobre Kornia |
| Parametros totales | 12.977.003 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | Detector en float32, matcher en float16 (almacenamiento); Kornia ejecuta ambos en float32 |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors` con prefijos `disk.` y `lightglue.`) |

## Arquitectura y entrenamiento

El paquete agrupa dos componentes con arquitecturas distintas. DISK es un detector de keypoints basado en una red convolucional que predice, de forma densa, mapas de probabilidad de punto de interes y descriptores de 128 dimensiones; en este paquete se cargan los pesos de la release "DISK depth". LightGlue es un matcher basado en atencion que, dado un par de conjuntos de keypoints con sus descriptores y el tamano de imagen, predice la matriz de correspondencias; aqui se usa la variante entrenada para descriptores DISK (`input_dim=128`).

No hay informacion en la model card sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si hubo RLHF o DPO (no aplica en vision). La innovacion tecnica del paquete es puramente de empaquetado y almacenamiento: comprimir el matcher a float16 en disco para reducir la descarga, manteniendo la inferencia en float32 dentro de Kornia. El autor reporta que el paquete compacto resuelve 60 de 72 pares de HPatches con error medio de esquina proyectada por debajo de 5 pixeles a 640x480, frente a 58 del paquete original; en los 24 pares de confirmacion no tocados, ambos resuelven 22.

## Capacidades

- Deteccion de puntos de interes (keypoints) en imagenes RGB con el detector DISK.
- Extraccion de descriptores locales de 128 dimensiones por keypoint.
- Matching de correspondencias entre dos imagenes mediante LightGlue.
- Estimacion de homografia a partir de las correspondencias (el ejemplo usa RANSAC de OpenCV).
- Registro de imagenes con solapamiento y alineacion geometrica.
- Ejecucion en CPU: el ejemplo de la model card se ejecuto en una CPU de Mac con arquitectura Arm.
- No soporta tool calling, agentes, texto, vision generativa ni capacidades multilingues.

## Casos de uso

- Registro de fotografias aereas o de satelite: emparejar dos tomas con solapamiento para estimar la homografia y alinear mosaicos, aprovechando que el pipeline corre en CPU y no requiere GPU.
- Costura (stitching) de panoramicas: detectar keypoints en cada imagen, matchearlos con LightGlue y usar la homografia resultante para transformar y unir las tomas.
- Alineacion de imagenes medicas o de microscopia: registrar dos capturas del mismo campo con desplazamiento o rotacion leve, usando el error de esquina proyectada como criterio de calidad.
- Verificacion de cambios en documentacion escaneada: alinear un escaneo con una plantilla para detectar diferencias, con un coste de descarga de solo 28,17 MB.
- Preprocesado en pipelines de vision embebidos: el paquete permite incluir el registro de imagenes en dispositivos sin GPU, ya que el ejemplo oficial fija 4 hilos de CPU y usa OpenCV headless.
- Prototipado rapido en investigacion: cargar detector y matcher con Kornia y un unico fichero safetensors para experimentar con homografias sin gestionar dos descargas separadas.
- Evaluacion comparativa de matchers: usar el paquete como baseline compacto frente a la version original de 52,01 MB en conjuntos como HPatches.

## Benchmarks y rendimiento

El autor reporta una evaluacion propia sobre pares de HPatches. El criterio es el error medio de esquina proyectada a 640x480 con umbral de 5 pixeles.

| Metrica | Paquete compacto (fp16 storage) | Paquete original Kornia |
|---|---|---|
| Pares resueltos (72 HPatches) | 60 | 58 |
| Pares resueltos (24 de confirmacion) | 22 | 22 |
| Descarga de pesos | 28,17 MB | 52,01 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no aplica; el ejemplo oficial se ejecuta en CPU. El peso en disco es de 28,17 MB.
- GPU recomendadas: no disponibles; el autor no documenta ejecucion en GPU.
- Cabe en cualquier consumer GPU y en CPU; el ejemplo se valido en una CPU de Mac Arm.
- Despliegue: via Kornia 0.8.2 con PyTorch 2.8.0, safetensors 0.8.0, huggingface-hub 1.33.0, pillow 12.2.0 y opencv-python-headless 4.12.0.88. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/disk-lightglue-kornia-fp16-storage | 12.977.003 | DISK + LightGlue empaquetado fp16 | safetensors | Apache 2.0 | Hugging Face |
| Paquete original Kornia (DISK + LightGlue) | no disponible | DISK + LightGlue sin empaquetar | pesos separados | Apache 2.0 (segun fuentes) | Kornia |
| ETH-CVG/lightglue_disk | no disponible | LightGlue para DISK en formato Transformers | no disponible | no disponible | Hugging Face |

La comparativa se limita a las alternativas citadas en la model card; no se dispone de datos de rendimiento de las otras dos opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta pensado para el flujo de Kornia; el autor advierte que el checkpoint de Transformers (ETH-CVG/lightglue_disk) tiene configuracion y loader distintos y no debe usarse con esta receta.
- La evaluacion se limita a 72 pares de HPatches y 24 de confirmacion; no hay validacion en otros dominios (aereo, medico, nocturno).
- El matcher se almacena en float16 pero se ejecuta en float32; el ahorro es de descarga, no de computo en inferencia.
- Las correspondencias y homografias pueden diferir entre el paquete compacto y el original, segun el propio autor.
- No hay informacion sobre sesgos; al ser un modelo de vision no aplican sesgos linguisticos, pero si posibles fallos en escenas con poca textura o cambios de iluminacion.
- Riesgo de homografias erroneas cuando hay menos de 4 correspondencias; el ejemplo devuelve `homography: null` en ese caso.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia de DISK y LightGlue incluidos en el paquete.
- No hay datos de latencia ni throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/disk-lightglue-kornia-fp16-storage
- Pesos DISK depth: https://github.com/cvlab-epfl/disk/blob/8dc6d4d65b47210f629e21ad1fbfb56944b11696/depth-save.pth
- Release LightGlue v0.1_arxiv: https://github.com/cvg/LightGlue/releases/tag/v0.1_arxiv
- Documentacion de Kornia (features): https://kornia.readthedocs.io/en/latest/feature.html
- Datos de evaluacion HPatches: https://huggingface.co/datasets/vbalnt/hpatches/tree/594f211e80b75081ad84a396c93960c8653235f8
- Checkpoint Transformers alternativo: https://huggingface.co/ETH-CVG/lightglue_disk
