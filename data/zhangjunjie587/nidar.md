# zhangjunjie587/NIDAR

## Resumen

NIDAR (NIR-Guided Intrinsic Decomposition for Scalable Scene-Agnostic LiDAR Intensity Reconstruction) es un conjunto de artefactos de modelo presentado en IROS 2026 que sintetiza valores de intensidad sobre nubes de puntos LiDAR existentes a partir de apariencia RGB, un prior pseudo-NIR, descomposicion intrinseca y calibracion. No es un modelo de lenguaje: es un pipeline de vision por computador orientado a robotica y percepcion 3D, publicado por el autor zhangjunjie587 bajo el identificador `zhangjunjie587/NIDAR`.

El modelo resuelve un problema concreto de los sensores LiDAR economicos o de datos heredados: la ausencia o baja calidad de la intensidad de retorno. En lugar de depender de un LiDAR de alta gama, NIDAR reconstruye la intensidad combinando imagenes RGB, geometria XYZ y calibracion camara-LiDAR. El pipeline encadena una red transformadora espacial (STN) que convierte RGB en pseudo-NIR, una red IRNet (U-Net + DeepLab) que estima reflectancia, la proyeccion LiDAR-camara y un remapeo por cuantiles ajustado sobre Waymo.

La relevancia actual radica en que permite aumentar datasets existentes (nuScenes, Waymo) con intensidad sintetica sin re-capturar datos, lo que resulta util para entrenamiento de modelos de percepcion y para simulacion. El repositorio ocupa 1.1 GB y contiene checkpoints en PyTorch (`.pth`), una configuracion YAML y un modelo de calibracion en pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: STN RGB-a-pseudo-NIR + IRNet (U-Net + DeepLab) + proyeccion LiDAR-camara + remapeo por cuantiles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision original) |
| Idiomas soportados | en (documentacion y metadatos) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch), `.pkl` (calibracion), `.yaml` (configuracion de arquitectura) |

## Arquitectura y entrenamiento

NIDAR se organiza como una cadena de modulos. Primero, una red transformadora espacial (STN) basada en cs-stereo convierte la imagen RGB en una estimacion pseudo-NIR; este checkpoint fue entrenado por el equipo y se congela para inferencia. Despues, IRNet, con backbone U-Net combinado con DeepLab, estima la reflectancia `R` a partir de la pseudo-NIR. La reflectancia se proyecta sobre la nube de puntos LiDAR mediante la calibracion camara-LiDAR, y finalmente un remapeo por cuantiles (modelo ajustado sobre Waymo) convierte la reflectancia en valores de intensidad calibrados.

El entrenamiento de IRNet utiliza pseudo-NIR congelada como entrada y como objetivo de reconstruccion para el producto `R*S`, mientras que la intensidad LiDAR proyectada supervisa una cabeza auxiliar `I_hat` a traves de `R`. El autor indica explicitamente que no se asume ground truth de reflectancia. La ruta de despliegue por defecto es `R + remap`, no la cabeza directa `I_hat`. El repositorio incluye preparacion de datos con separacion por escenas (scene-disjoint), entrenamiento completo, reanudacion y comparaciones cualitativas por epoca. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Sintesis de intensidad LiDAR sobre nubes de puntos existentes a partir de RGB, geometria XYZ y calibracion camara-LiDAR.
- Conversion RGB a pseudo-NIR mediante STN congelada.
- Estimacion de reflectancia intrinseca con IRNet (U-Net + DeepLab).
- Proyeccion LiDAR-camara y remapeo por cuantiles para obtener intensidad calibrada.
- Exportacion de resultados en NPY y PLY (intensidad escalar y version coloreada).
- Generacion de previews estaticos y comparaciones GT/prediccion cuando hay objetivos de evaluacion.
- Visor interactivo opcional con Open3D.
- Ejecucion en CPU (`--device cpu`) o GPU, y modo headless (`--viewer none`).
- Soporte de flujos de demostracion para Waymo y nuScenes.
- Entrenamiento y reanudacion de IRNet con datos locales preparados por el usuario.

## Casos de uso

- Aumento de datasets de percepcion: enriquecer nuScenes o Waymo con intensidad sintetica para entrenar modelos de segmentacion o deteccion que se beneficien de la reflectancia, sin re-capturar datos con LiDAR de mayor gama.
- Simulacion y gemelos digitales: generar nubes de puntos con intensidad plausible para entornos simulados (el autor menciona demos en UE5 e Isaac Sim como trabajo planificado) y alimentar pipelines de validacion.
- Robotica movil y navegacion: dotar de intensidad a LiDAR economicos o a datos heredados para mejorar la discriminacion de materiales y superficies en tareas de localizacion y mapeo.
- Investigacion en descomposicion intrinseca: usar el pipeline como baseline reproducible para estudiar reflectancia, iluminacion y pseudo-NIR en escenas urbanas.
- Preprocesado en pipelines de percepcion 3D: integrar la salida PLY/NPY en flujos existentes de anotacion o aumento de datos.
- Evaluacion comparativa de calibracion: emplear el modelo de cuantiles de Waymo como referencia para estudiar el remapeo de reflectancia a intensidad en distintos sensores.
- Formacion y demos tecnicas: ejecutar el demo con el split mini de nuScenes o dos frames de Waymo para ilustrar el pipeline en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones cualitativas (imagenes GT frente a NIDAR en nuScenes) pero no tablas numericas de metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no especificadas por el autor; al ser un pipeline PyTorch con U-Net + DeepLab y STN, se espera que quepa en GPUs de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; el autor documenta ejecucion en CPU (`--device cpu`) como alternativa.
- Software: Python 3.10 y PyTorch 2.6 o superior.
- Opciones de despliegue: ejecucion directa con `inference/run_nidar_demo.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de sintesis de intensidad LiDAR con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Requiere obligatoriamente RGB, geometria XYZ y calibracion camara-LiDAR; no funciona solo con la nube de puntos.
- El autor advierte que no se incluye una replica bit a bit de los pesos alojados, ni el reentrenamiento de la STN, ni demos en UE5/Isaac Sim.
- El remapeo por cuantiles esta ajustado sobre Waymo; su transferencia a otros sensores o dominios no esta validada en la informacion disponible.
- No se asume ground truth de reflectancia; la supervision es indirecta, lo que puede introducir sesgos en escenas con condiciones de iluminacion atipicas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Los checkpoints y el pickle de calibracion deben verificarse con SHA-256 antes de cargarse; el autor aclara que los hashes establecen identidad, no certificacion de seguridad.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de intensidades fisicamente implausibles en regiones ocluidas o con poca textura RGB.
- Idiomas: solo ingles en documentacion y metadatos; no es un modelo linguistico.
- El repositorio no aloja Waymo ni nuScenes; el usuario debe descargarlos con sus propias cuentas y procesos oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhangjunjie587/NIDAR
- Paper (arXiv): https://arxiv.org/abs/2609.36878
- Codigo: https://github.com/Zjj587/NIDAR
- Pagina del proyecto: https://nidar-web.github.io/
- Guia de demo: https://github.com/Zjj587/NIDAR/blob/main/docs/DEMO.md
- Guia de entrenamiento: https://github.com/Zjj587/NIDAR/blob/main/docs/TRAINING.md
- Datos de entrenamiento: https://github.com/Zjj587/NIDAR/blob/main/docs/TRAINING_DATA.md
- Acceso a datos: https://github.com/Zjj587/NIDAR/blob/main/docs/DATA_ACCESS.md
- Behavior cloning: https://github.com/Zjj587/NIDAR/blob/main/bc/lift_c4_v1/README.md
- Progreso de publicacion: https://github.com/Zjj587/NIDAR#release-progress
- Base de la STN (cs-stereo): https://github.com/tiancheng-zhi/cs-stereo
