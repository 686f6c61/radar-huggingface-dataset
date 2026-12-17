# QuyWasim/robot-perception-models

## Resumen

`QuyWasim/robot-perception-models` es un repositorio espejo no oficial que agrupa ficheros de pesos de terceros orientados a percepcion robótica y vision por computador, para su uso en investigacion reproducible y evaluacion. No es un modelo entrenado por el autor del repositorio: es una coleccion que reune artefactos de Meta SAM 3, NVlabs FoundationPose, WAPR (SEU-WYL) y varios modelos de la familia Ultralytics YOLO/YOLOE, junto con el codificador de texto Apple MobileCLIP2-B en formato TorchScript.

El repositorio ocupa 4,5 GB y esta etiquetado con `pipeline: robotics`, `robotics` y `computer-vision`. Su relevancia es practica: permite descargar en un unico lugar pesos heterogeneos necesarios para pipelines de segmentacion, estimacion de pose 6D y deteccion de objetos, con avisos de licencia individuales y un fichero `SHA256SUMS` para verificar integridad.

No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto, idiomas o regimen de entrenamiento de los componentes, ya que la model card solo documenta procedencia, rutas y terminos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion heterogenea: segmentacion, estimacion de pose 6D, deteccion YOLO, codificador CLIP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en formato original de cada proyecto) |
| Idiomas soportados | no disponible |
| Licencia | multiple ("other"): SAM License, NVIDIA Source Code License (solo investigacion/evaluacion no comercial), CC BY-ND 4.0, AGPL-3.0, Apple Machine Learning Research Model License |
| Formato de pesos | PyTorch refiner/scorer (FoundationPose), `*.pt` (Ultralytics), TorchScript (`mobileclip2_b.ts`), pesos sin formato especificado para SAM 3 y WAPR |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura, datos de entrenamiento, numero de tokens ni procesos de ajuste (RLHF, DPO u otros) de ninguno de los componentes. Se trata de un espejo de artefactos ya entrenados por terceros.

Los unicos detalles tecnicos documentados son de trazabilidad: se recomienda usar el commit ID completo para reproducibilidad y verificar los ficheros descargados contra `SHA256SUMS`. El repositorio no incluye motores de despliegue ni entorno de ejecucion.

## Capacidades

- Segmentacion de imagenes y objetos mediante SAM 3 (Meta), con pesos distribuidos bajo SAM License.
- Estimacion de pose 6D de objetos mediante FoundationPose (NVlabs), con refiner y scorer en PyTorch.
- Deteccion de objetos con YOLO (`yolo_detect`), segmentacion con `yolo_seg` y deteccion abierta con YOLOE (`yoloe`), en ficheros `*.pt` de Ultralytics v8.4.0.
- Codificacion de texto multimodal mediante MobileCLIP2-B (Apple) en TorchScript, usado como componente de YOLOE.
- Pesos WAPR (SEU-WYL) para la tarea de percepcion asociada a ese proyecto; no se detalla en la informacion disponible que capacidad concreta cubre.
- No hay informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales (thinking, audio).

## Casos de uso

- Segmentacion de escenas roboticas: usar SAM 3 para obtener mascaras de objetos en imagenes de camara montada en robot, como paso previo a planificacion de agarre o navegacion.
- Estimacion de pose 6D para manipulacion: integrar FoundationPose con la mascara de segmentacion para estimar la pose de un objeto conocido y alimentar un planificador de agarre. Adecuado porque el repositorio incluye refiner y scorer originales de NVlabs.
- Deteccion de objetos en tiempo real: desplegar los pesos `yolo_detect` en un bucle de percepcion a bordo, aprovechando la madurez y el ecosistema de Ultralytics.
- Deteccion abierta de vocabulario: emplear `yoloe` junto con `mobileclip2_b.ts` para detectar categorias no vistas durante el entrenamiento mediante incrustaciones de texto.
- Segmentacion de instancias en pipelines de evaluacion: usar `yolo_seg` para generar mascaras por instancia en conjuntos de validacion y comparar con SAM 3 como referencia.
- Reproduccion de experimentos academicos: descargar el conjunto completo con commit ID fijo y verificar con `SHA256SUMS` para garantizar que los pesos coinciden entre ejecuciones.
- Benchmarking de percepcion: combinar deteccion (YOLO/YOLOE), segmentacion (SAM 3) y pose (FoundationPose) en un mismo entorno para medir precision y latencia de cada etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. El repo ocupa 4,5 GB en disco, pero el pico de VRAM depende de cada componente y no se documenta.
- GPU recomendadas: no disponible. FoundationPose y SAM 3 son componentes de vision que en la practica requieren GPU con CUDA; no se especifican modelos concretos en la model card.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio no incluye motores de despliegue ni entorno de ejecucion. Los pesos `*.pt` son compatibles con el ecosistema Ultralytics; FoundationPose se distribuye como codigo PyTorch de referencia; MobileCLIP2-B en TorchScript.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / coleccion | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuyWasim/robot-perception-models | no disponible | no disponible | no disponible | multiple (SAM, NVIDIA, CC BY-ND, AGPL-3.0, Apple) | espejo no oficial en Hugging Face |
| facebook/sam3 | no disponible | no disponible | no disponible | SAM License | oficial en Hugging Face |
| NVlabs/FoundationPose | no disponible | no disponible | no disponible | NVIDIA Source Code License (no comercial) | repositorio GitHub oficial |
| SEU-WYL/WAPR | no disponible | no disponible | no disponible | CC BY-ND 4.0 | oficial en Hugging Face |
| Ultralytics YOLO v8.4.0 | no disponible | no disponible | no disponible | AGPL-3.0 | releases oficiales en GitHub |

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del repositorio no respalda ni esta afiliado a los proyectos originales, y no hay endoso implicito de los autores de los modelos.
- Licencias heterogeneas y restrictivas: FoundationPose es solo para investigacion o evaluacion no comercial; MobileCLIP2-B es solo para investigacion cientifica no comercial; WAPR usa CC BY-ND 4.0 (sin obras derivadas); Ultralytics usa AGPL-3.0, que impone obligaciones de copyleft en despliegues en red. El acceso publico no implica derechos de uso comercial.
- No existe una licencia unica que cubra la coleccion: hay que revisar el aviso correspondiente a cada ruta antes de usar un componente.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero los componentes de deteccion y segmentacion pueden producir falsos positivos y mascaras imprecisas; no se documentan metricas de error.
- Sin informacion sobre sesgos, cobertura de idiomas, dominio de entrenamiento ni robustez ante condiciones de iluminacion u oclusion.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia externa sobre su uso y mantenimiento.
- No incluye entorno de ejecucion ni motores de despliegue: el usuario debe montar las dependencias de cada componente.
- Se recomienda fijar el commit ID completo y verificar contra `SHA256SUMS` para evitar discrepancias entre pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/QuyWasim/robot-perception-models
- Meta SAM 3: https://huggingface.co/facebook/sam3
- NVlabs FoundationPose: https://github.com/NVlabs/FoundationPose
- WAPR (SEU-WYL): https://huggingface.co/SEU-WYL/WAPR
- Ultralytics assets v8.4.0: https://github.com/ultralytics/assets/releases/tag/v8.4.0
- Ultralytics codigo fuente v8.4.0: https://github.com/ultralytics/ultralytics/tree/v8.4.0
- Apple MobileCLIP2-B: https://huggingface.co/apple/MobileCLIP2-B
