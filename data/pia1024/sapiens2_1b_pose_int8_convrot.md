# pia1024/sapiens2_1b_pose_int8_convrot

## Resumen

Sapiens2 Pose 1B int8_convrot es una version cuantizada a 8 bits de los pesos de Sapiens2 Pose 1B, un modelo de estimacion de pose humana 2D en imagen a partir de una unica imagen desarrollado originalmente por Meta (repositorio `facebook/sapiens2-pose-1b`). El modelo predice 308 keypoints en el formato Sociopticon-308 / goliath, que pueden convertirse a un formato compatible con OpenPose de 134 keypoints.

Esta conversion la publica el usuario pia1024 y esta pensada para usarse con nodos personalizados de ComfyUI. El unico artefacto es un fichero `.safetensors` de aproximadamente 1,48 GB con cuantizacion int8 por tensor con rotacion convrot y tamano de grupo 256. No se ha realizado ningun entrenamiento ni ajuste fino adicional: los pesos provienen directamente de los oficiales de Meta y solo se han convertido.

Es relevante para desarrolladores que quieran ejecutar estimacion de pose con los nodos de Sapiens2 Pose en ComfyUI reduciendo el espacio en disco y, presumiblemente, la memoria de GPU respecto a los pesos en punto flotante, siempre que asuman la restriccion de licencia no comercial y la dependencia exclusiva de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de estimacion de pose 2D de Sapiens2 (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 1B (denominacion del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de una unica imagen) |
| Tipos de cuantizacion | int8_convrot (int8 por tensor con rotacion convrot, grupo de 256) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | Safetensors (un unico fichero de ~1,48 GB) |

## Arquitectura y entrenamiento

El modelo es una red de estimacion de pose humana 2D que recibe una unica imagen y produce 308 keypoints en el layout Sociopticon-308 / goliath, convertibles a OpenPose de 134 keypoints. La arquitectura concreta (bloques, atencion, resolucion de entrada) no se detalla en la informacion proporcionada mas alla de pertenecer a la familia Sapiens2 Pose 1B de Meta.

No se ha realizado ningun proceso de entrenamiento ni ajuste fino por parte del autor de esta conversion: los pesos se han obtenido aplicando el script `tools/convert_int8_convrot.py` del proyecto ComfyUI-Sapiens2Pose sobre los pesos oficiales de `facebook/sapiens2-pose-1b`. La cuantizacion es int8 por tensor con rotacion convrot y grupo de 256, y cada capa incluye un informe de error numerico (`*.quant_report.json`). No se especifican datos de entrenamiento, numero de tokens ni uso de RLHF/DPO, ya que no son aplicables o no estan disponibles para esta ficha.

## Capacidades

- Estimacion de pose humana 2D a partir de una unica imagen.
- Prediccion de 308 keypoints en formato Sociopticon-308 / goliath.
- Conversion a formato compatible con OpenPose de 134 keypoints.
- Salida de imagenes de esqueleto y de superposicion del esqueleto sobre la imagen original.
- Devolucion del numero de personas detectadas (`people_count`).
- Integracion directa con los nodos de Sapiens2 Pose en ComfyUI (`keypoints`, `people_count`, `skeleton`, `overlay`).
- Ejecucion con cuantizacion int8_convrot solo en CUDA (no hay implementacion CPU).
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidad multilingue.

## Casos de uso

- Postprocesado de imagenes en ComfyUI: usar los pesos cuantizados para estimar la pose de una imagen dentro de un flujo de ComfyUI que necesite esqueleto o superposicion, aprovechando el nodo nativo y las salidas `skeleton` y `overlay`.
- Control de personajes en generacion de imagen: obtener keypoints en formato OpenPose de 134 puntos para alimentar pipelines de control de pose en la generacion de imagenes con ComfyUI.
- Analisis de escenas con varias personas en investigacion: el nodo devuelve `people_count` y los keypoints de 308 puntos por persona, util para estudios de comportamiento o vision por computador en contextos academicos.
- Prototipos de seguimiento o analisis de movimiento no comercial: enmarcar la estimacion de pose 2D como paso previo en proyectos de investigacion sobre accion humana o ergonomia con uso no comercial.
- Revision de pipelines de cuantizacion: los `*.quant_report.json` por capa permiten estudiar el impacto de la cuantizacion int8_convrot sobre la precision de la estimacion de pose en comparacion con los pesos originales.
- Despliegue en estaciones de trabajo CUDA con VRAM limitada (uso personal): al estar cuantizado en un fichero de ~1,48 GB, ocupa un espacio de disco menor que los pesos en punto flotante del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico asociado al rendimiento de la cuantizacion son los informes de error numerico por capa que acompana el autor en cada `*.quant_report.json`, inexistentes en esta memoria. No hay datos de latencia, throughput ni metrica de precision (por ejemplo, PCK o AP) en los ficheros disponibles.

## Requisitos de hardware

- GPU: CUDA obligatorio; el formato int8_convrot no tiene implementacion en CPU.
- Espacio en disco: unos 1,48 GB para el fichero safetensors (tamano del repo: 1,8 GB).
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; con los parametros de un modelo de ~1B y una cuantizacion de 8 bits, es razonable esperar una demanda inferior a la de los pesos en punto flotante, pero no hay cifras publicadas.
- GPUs recomendadas: no se especifican modelos concretos; se asume cualquier GPU NVIDIA compatible con ComfyUI.
- Encaje en GPU de consumo: no disponible como dato publicado; en la practica, un modelo de 1B en int8 suele ser ejecutable en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: ComfyUI con los nodos de Sapiens2 Pose (`ComfyUI-Sapiens2Pose`). Los pesos deben colocarse en `ComfyUI/models/checkpoints/`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| pia1024/sapiens2_1b_pose_int8_convrot (esta version) | 1B, 308 keypoints | Estimacion de pose 2D | CC BY-NC 4.0 | HF y ComfyUI |
| facebook/sapiens2-pose-1b | 1B, 308 keypoints | Estimacion de pose 2D | CC BY-NC 4.0 (heredada) | HF |
| Otros estimadores 2D tipo OpenPose | No disponible | Estimacion de pose 2D | No disponible | No disponible |

Frente al modelo base `facebook/sapiens2-pose-1b`, esta version difiere en el empaquetado: un unico safetensors de ~1,48 GB con pesos int8_convrot, frente a los pesos originales en punto flotante. Las demas caracteristicas de arquitectura y salida (308 keypoints, layout goliath, conversion a OpenPose de 134) se heredan del modelo base. No se dispone de datos para comparar frente a otros estimadores de pose 2D de la misma categoria.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: solo se permite uso no comercial (investigacion o personal); para uso comercial hay que obtener autorizacion directamente de Meta, que es el propietario de los pesos originales.
- Requiere CUDA: int8_convrot no tiene implementacion CPU, por lo que no se puede ejecutar en entornos sin GPU NVIDIA.
- Sin entrenamiento adicional: al tratarse solo de una conversion de pesos, los errores del modelo base y los propios de la cuantizacion int8 se acumulan; el informe de error por capa permite evaluar el impacto, pero no hay validacion de precision publicada.
- Dependencia de un nodo externo: la inferencia descrita esta ligada a los nodos de `pia1024/ComfyUI-Sapiens2Pose`, cuyo mantenimiento y compatibilidad con versiones de ComfyUI pueden cambiar.
- Sin datos de sesgo ni de robustez documentados en la informacion proporcionada.
- Riesgo de que los resultados de pose varíen respecto a los pesos en punto flotante; no se han publicado metricas comparativas de error de keypoints.
- Las salidas son 2D; no se documenta estimacion de profundidad ni reconstruccion 3D.

## Enlaces

- [Hugging Face: pia1024/sapiens2_1b_pose_int8_convrot](https://huggingface.co/pia1024/sapiens2_1b_pose_int8_convrot)
- [Modelo base: facebook/sapiens2-pose-1b](https://huggingface.co/facebook/sapiens2-pose-1b)
- [Repositorio original: facebookresearch/sapiens2](https://github.com/facebookresearch/sapiens2)
- [Nodos ComfyUI: pia1024/ComfyUI-Sapiens2Pose](https://github.com/pia1024/ComfyUI-Sapiens2Pose)
