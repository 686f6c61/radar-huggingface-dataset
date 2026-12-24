# zbzzbz/DAWN

## Resumen

DAWN es un conjunto de modelos y componentes para manipulacion robotica publicados por el proyecto DAWN (LogosIntelligenceLab), con autores como Yajie Li, Bozhou Zhang, Chun Gu, Xiaofei Wei, Nan Song, Xiatian Zhu y Li Zhang. El repositorio de Hugging Face `zbzzbz/DAWN` (29,7 GB) incluye politicas de vision-lenguaje-accion (VLA) entrenadas para entornos simulados, junto con RobotLTX, un adaptador del transformer de video LTX-Video para observaciones roboticas y modelado de mundo-accion.

La propuesta tecnica del trabajo, titulado "Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation" (arXiv:2612.23828), es destilar conocimiento de un modelo de mundo (video) hacia una politica de accion mediante un esquema desacoplado: un profesor de video genera caracteristicas y un estudiante de accion las aprovecha para predecir acciones. El repositorio distribuye dos politicas concretas, `DAWN-LIBERO-50K.pt` (cabezal de accion 8 x 7 para LIBERO y LIBERO-Plus) y `DAWN-RoboTwin-60K.pt` (cabezal 50 x 14 para 50 tareas de RoboTwin), mas los modelos RobotLTX-Video y RobotLTX-WAM.

Es relevante ahora porque combina dos lineas activas: los modelos VLA basados en modelos de lenguaje multimodal (aqui Qwen3-VL-4B-Instruct) y los world action models (WAM) que generan video y acciones de forma conjunta. La liberacion es exclusivamente para simulacion y requiere componentes upstream de terceros (Qwen3-VL, LTX-Video, InstructPix2Pix) que no se redistribuyen en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica VLA basada en Qwen3-VL-4B-Instruct con cabezal de accion; RobotLTX basado en el transformer de video LTX-Video con Q-Former y cabezal de accion (WAM) |
| Parametros totales | no disponible (el repositorio ocupa 29,7 GB; la base Qwen3-VL-4B-Instruct tiene 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`language: en` en la model card) |
| Licencia | other (licencia no estandar; el repositorio indica que la licencia del codigo no otorga derechos blanket sobre los archivos del modelo y hay que conservar avisos upstream) |
| Formato de pesos | PyTorch `.pt` (checkpoints de policy, RobotLTX-Video y RobotLTX-WAM); se incluye `SHA256SUMS` para verificacion |

Checkpoints distribuidos:

| Archivo | Uso previsto |
|---|---|
| `policies/libero/checkpoints/DAWN-LIBERO-50K.pt` | Politica Qwen3-VL ajustada con cabezal de accion 8 x 7; sirve tambien para LIBERO-Plus zero-shot |
| `policies/robotwin/checkpoints/DAWN-RoboTwin-60K.pt` | Politica conjunta de 50 tareas con cabezal 50 x 14; requiere condicionamiento de estado activado |
| `models/RobotLTX/RobotLTX-Video.pt` | Transformer de video multi-vista adaptado a robots, para caracteristicas del profesor DAWN e inicializacion de WAM |
| `models/RobotLTX/RobotLTX-WAM.pt` | World action model standalone sin estado para fine-tuning en simulacion; incluye backbone de video, Q-Former y cabezal de accion |

## Arquitectura y entrenamiento

DAWN se estructura en dos piezas. Por un lado, las politicas de manipulacion adaptan Qwen3-VL-4B-Instruct anadiendo un cabezal de prediccion de acciones y destilacion de caracteristicas desde un modelo de mundo; el resultado son checkpoints de 8 x 7 acciones (LIBERO) y 50 x 14 (RoboTwin, con 50 tareas). Por otro, RobotLTX adapta el transformer de video LTX-Video a observaciones roboticas multi-vista: `RobotLTX-Video` se emplea para extraer caracteristicas del profesor y para inicializar el WAM, mientras que `RobotLTX-WAM` anade un Q-Former y un cabezal de accion para actuar como world action model sin estado, con fine-tuning especifico por tarea.

El pipeline de entrenamiento descrito en la model card combina: (1) un profesor de mundo basado en video (LTX-Video) que aporta senal de video/caracteristicas, (2) destilacion desacoplada mundo-a-accion hacia la politica VLA, y (3) para la parte de generacion de video, editores InstructPix2Pix usados durante el entrenamiento de DAWN. No se detallan en la informacion disponible el numero de tokens de imagen/accion, la composicion exacta de los datasets ni si hubo RLHF o DPO. El export de WAM omite 410 tensores de T5 y VAE sin cambios, que se restauran en carga desde los componentes upstream fijados (Qwen3-VL-4B-Instruct, LTX-Video y codigo de InstructPix2Pix).

## Capacidades

- Generacion de acciones de manipulacion robotica en simulacion: prediccion de deltas/posiciones de efector y estado de pinza con cabezales especificos (8 x 7 en LIBERO, 50 x 14 en RoboTwin).
- Vision-lenguaje-accion: percepcion visual multi-vista integrada con instrucciones en lenguaje natural (hereda el backbone multimodal Qwen3-VL-4B-Instruct).
- Modelado de mundo generativo de video: `RobotLTX-Video` produces representaciones de video de observaciones roboticas; `RobotLTX-WAM` genera video y acciones de forma conjunta (world action model).
- Condicionamiento de estado: la politica de RoboTwin usa estado conjunto normalizado junto con la observacion para predecir acciones; la WAM es "state-free".
- Destilacion de caracteristicas mundo-a-accion como mecanismo de entrenamiento y transferencia.
- Multilingue: solo ingles segun los metadatos del modelo.
- Tool calling, agentes y razonamiento multi-paso en texto: no disponibles como capacidades declaradas de estas politicas; el uso esta acotado a la tarea robotica.

## Casos de uso

- Evaluacion de politicas de manipulacion en LIBERO y LIBERO-Plus: utilizacion directa de `DAWN-LIBERO-50K.pt` sobre los benchmarks simulados para medir tasas de exito en tareas de manipulacion, incluida evaluacion zero-shot sobre LIBERO-Plus.
- Hijacking de fine-tuning multi-tarea con RoboTwin: empleo de `DAWN-RoboTwin-60K.pt` con el cliente proporcionado para reordenar y normalizar posiciones conjuntas y pinzas, cubriendo 50 tareas simultaneamente.
- Investigacion en world action models: uso de `RobotLTX-WAM.pt` como inicializacion para fine-tuning de tareas simuladas, aprovechando que unifica backbone de video, Q-Former y cabezal de accion.
- Extraccion de caracteristicas de video robotico: uso de `RobotLTX-Video.pt` como codificador de video multi-vista para entrenar o inicializar profesores y estudiantes en pipelines de destilacion.
- Benchmark de destilacion mundo-a-accion: reproducir experimentalmente la propuesta del paper comparando politicas con y sin destilacion del profesor de video en los mismos entornos simulados.
- Integracion en bucle de simulacion con cliente RoboTwin: desplegar la politica condicionada por estado en un bucle de evaluacion cerrada en simulacion para generar rollouts y analizar errores de manipulacion.
- Preparacion de pipelines de video robotico para investigacion: emplear RobotLTX junto con LTX-Video y Qwen3-VL para construir datasets de observaciones multi-vista y estudiar transferencia de modelos de video a robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 29,7 GB, incluyendo cuatro checkpoints `.pt`; la politica se basa en Qwen3-VL-4B-Instruct y la parte de video en LTX-Video, por lo que el requisito real dependera de si se cargan ambos componentes simultaneamente.
- GPU recomendadas: no disponible de forma explicita; por el tipo de modelo (VLA con backbone de 4B y transformer de video) se espera uso intensivo de memoria de GPU, pero no se han publicado requisitos concretos.
- GPU consumer: no disponible. No hay datos de si cabe en RTX 4090 u otras consumer; el tamano del repo (29,7 GB) sugiere que al menos la descarga completa requiere espacio en disco considerable, pero no hay confirmacion de VRAM.
- Opciones de despliegue: el repositorio proporciona scripts propios (`load_policy.py`, `scripts/assets.py libero|robotwin|train|wam|release`) sobre Linux con Python 3.10 y PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI. Se usa `DAWN_ATTN=sdpa` para la atencion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de rendimiento ni comparativas en la informacion disponible. La comparativa se limita a componentes upstream usados y a otros modelos VLA de dominio robotico sin datos de la ficha:

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAWN (LIBERO / RoboTwin) | VLA + destilacion mundo-a-accion | Qwen3-VL-4B-Instruct | no disponible | other | Hugging Face `zbzzbz/DAWN` |
| RobotLTX (WAM) | World action model de video | LTX-Video | no disponible | other | Hugging Face `zbzzbz/DAWN` |
| Qwen3-VL-4B-Instruct | VLM generalista | Qwen3-VL | no disponible | no disponible | Hugging Face `Qwen/Qwen3-VL-4B-Instruct` |
| LTX-Video | Transformer de video | LTX-Video | no disponible | no disponible | Hugging Face `Lightricks/LTX-Video` |

## Limitaciones y advertencias

- Licencia "other": la licencia del repositorio de codigo no concede derechos generales sobre los archivos de modelo; hay que conservar los avisos y licencias upstream (Qwen3-VL, LTX-Video, InstructPix2Pix) al redistribuir, y citar el paper y los modelos base.
- Alcance limitado a simulacion: la model card indica explicitamente que esta release cubre simulacion; no se valida despliegue en robot real.
- Dependencias upstream no incluidas: el descargador solo obtiene parte del conjunto; Qwen3-VL-4B-Instruct, LTX-Video (encoder de texto, tokenizador y VAE) e InstructPix2Pix deben obtenerse de sus maintainers, con riesgo de incompatibilidad si cambian las versiones fijadas.
- Normalizacion critica: no se deben intercambiar `config.yaml` ni `dataset_statistics.json` entre directorios de politica; hacerlo invalida las predicciones. La WAM requiere fine-tuning y normalizacion especificos por tarea antes de hacer rollout.
- Export incompleto de WAM: faltan 410 tensores de T5 y VAE sin cambios, restaurados en carga desde los componentes upstream; se verifico contra el checkpoint original, pero conviene ejecutar la comprobacion `sha256sum -c SHA256SUMS`.
- Seguridad de checkpoints: solo cargar checkpoints PyTorch de confianza; el formato `.pt` permite ejecucion de codigo arbitrario al deserializar.
- Idioma: solo ingles en los metadatos; no hay informacion sobre el resto del soporte linguistico.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de alucinacion; al tratarse de un modelo VLA en simulacion, los errores se manifiestan como acciones incorrectas en tareas de manipulacion y no como texto libre.
- Ausencia de benchmarks publicados en la informacion disponible para esta ficha, lo que impide validar rendimiento frente a alternativas desde los datos proporcionados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zbzzbz/DAWN
- Paper: https://arxiv.org/abs/2612.23828
- Codigo e instrucciones: https://github.com/LogosIntelligenceLab/DAWN/tree/main
- Proyecto y videos: https://logosintelligencelab.github.io/DAWN/
- Qwen3-VL-4B-Instruct (componente upstream): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- LTX-Video (componente upstream): https://huggingface.co/Lightricks/LTX-Video/tree/8984fa25007f376c1a299016d0957a37a2f797bb
- InstructPix2Pix (editor upstream): https://github.com/timothybrooks/instruct-pix2pix
- Blog del autor Bozhou Zhang: https://zbozhou.github.io/
