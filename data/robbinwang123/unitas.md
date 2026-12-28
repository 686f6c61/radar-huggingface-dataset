# RobbinWang123/Unitas

## Resumen

UNITAS es un world action model (WAM) 3D-native orientado a manipulacion robotica encarnada, publicado por RobbinWang123 con enlaces a un paper propio (arXiv:2610.12099), a documentacion tecnica de DexForce y a un repositorio de codigo en GitHub. El modelo predice acciones de brazo y pinza a partir de observaciones visuales y las acopla con la prediccion de scene flow denso, es decir, combina modelado del mundo (que ocurrira en la escena) con la sintesis de la accion que el robot debe ejecutar.

El repositorio entrega ocho checkpoints de inferencia (politicas entrenadas desde cero y politicas fine-tuned en RoboTwin, LIBERO y VLABench), un checkpoint conjunto UNITAS-Mixed entrenado sobre las tres suites y un codec independiente de trayectorias de 7,42 MB para entrenar nuevas politicas. La observacion se codifica con Florence-2-large, descargado aparte, y todo el pipeline se sirve mediante un servidor de politicas HTTP en `http://127.0.0.1:8000`.

Su interes radica en que unifica varias suites de benchmark de manipulacion bajo una misma interfaz y separa explicitamente el codec de trayectorias del modelo de politica, lo que facilita adaptar el modelo a dominios nuevos. El tamano del repositorio es de 62,7 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model 3D-native con prediccion de scene flow; backbone de observacion basado en Florence-2-large (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible; ventanas de simulacion de 20 pasos a 20 FPS (LIBERO), 20 pasos a 15 FPS (RoboTwin) y 15 pasos a 10 FPS (VLABench) |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt`, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (tensores de modelo y configuracion de inferencia `model` y `args`, sin estado de optimizador) |
| Tamano del repositorio | 62,7 GB |
| Pipeline / tarea | robotics |

## Arquitectura y entrenamiento

UNITAS se presenta como un world action model 3D-native: recibe observaciones visuales codificadas con Florence-2-large y produce predicciones de accion. En la variante de scene flow, el modelo predice primero el movimiento de la pinza y despues lo utiliza como condicionamiento para predecir el flujo denso de la escena. El checkpoint `unitas_scene_flow.pt` se entrena de forma conjunta en RoboTwin, LIBERO y VLABench para accion y scene flow denso. Los checkpoints de politica se distribuyen en dos variantes por benchmark —desde cero y preentrenada y luego fine-tuned— lo que permite comparar la contribucion del preentrenamiento en cada suite.

El componente de codificacion de trayectorias esta separado del modelo: `unitas_codec_all_domain.pt` (7,42 MB) contiene los pesos del codec y la media y la desviacion tipica latentes por canal, provenientes del paso 15.000 de un entrenamiento sobre ocho dominios. Las ventanas de simulacion utilizadas fueron de 20 pasos a 20 FPS para LIBERO, 20 pasos a 15 FPS para RoboTwin y 15 pasos a 10 FPS para VLABench. El checkpoint UNITAS-Mixed, que comparte pesos y selecciona el dominio con `--domain robotwin`, `--domain libero` o `--domain vlabench`, se guardo en el paso 315.314. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, el uso de RLHF o DPO ni innovaciones de atencion o decodificacion especulativa.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales.
- Prediccion de scene flow denso condicionada por el movimiento de la pinza.
- Clasificacion de dominio explicita en tiempo de inferencia (`robotwin`, `libero`, `vlabench`) con una misma interfaz de servidor.
- Politica conjunta multi-dominio (UNITAS-Mixed) entrenada sobre RoboTwin, LIBERO y VLABench.
- Evaluacion en LIBERO-Plus con el modelo fine-tuned de LIBERO y en las cinco pistas (tracks) personalizadas de VLABench.
- Soporte del benchmark RoboTwin en modos Clean y Randomized.
- Codificacion y decodificacion de trayectorias en latentes mediante un codec entrenado sobre ocho dominios, reutilizable para entrenar politicas nuevas.
- Visualizacion interactiva de scene flow servida por HTTP en `http://127.0.0.1:8080`.
- Sin soporte documentado de tool calling, generacion de texto libre ni capacidades de audio.

## Casos de uso

- Evaluacion de politicas en RoboTwin Clean y Randomized: el checkpoint `unitas_robotwin_finetuned.pt` se sirve con `--domain robotwin` y el cliente del benchmark apunta a `http://127.0.0.1:8000`, lo que permite comparar directamente la variante fine-tuned frente a la entrenada desde cero.
- Evaluacion en LIBERO y LIBERO-Plus: la variante fine-tuned de LIBERO soporta explicitamente LIBERO-Plus, util para medir generalizacion ante perturbaciones sin reentrenar.
- Evaluacion en VLABench: los checkpoints `--domain vlabench` cubren las cinco pistas personalizadas de evaluacion, lo que da una bateria multi-tarea con una unica interfaz de servidor.
- Politica unica en despliegue multi-entorno: UNITAS-Mixed (paso 315.314) reutiliza los mismos pesos con distintos valores de `--domain`, simplificando infraestructura cuando un mismo robot debe operar en entornos de caracteristicas distintas.
- Prediccion de scene flow para planificacion de movimiento: `unitas_scene_flow.pt` genera un flujo denso condicionado por el movimiento previsto de la pinza, util para anticipar deformaciones o desplazamientos de objetos antes de ejecutar la accion.
- Entrenamiento de politicas nuevas con codec congelado: se descarga `unitas_codec_all_domain.pt` y se pasa con `--codec` al entrenador de UNITAS, evitando entrenar el codec desde cero en un dominio propio.
- Analisis de errores en postproduccion: el flujo generado se guarda en `.npz` y se visualiza de forma interactiva, lo que facilita inspeccionar trayectorias fallidas y diagnosticar el comportamiento del modelo.
- Integracion en pipelines de evaluacion automatizada: al exponerse como servidor HTTP local, el modelo puede encadenarse a scripts de CI que ejecuten benchmarks de manipulacion de forma repetible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Existen checkpoints orientados a RoboTwin, LIBERO, LIBERO-Plus y VLABench, pero la model card y los metadatos facilitados no incluyen tablas de puntuaciones ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los checkpoints se distribuyen en `.pt` sin cuantizacion publicada y no se indica el numero de parametros; el repositorio completo ocupa 62,7 GB, lo que sugiere que un checkpoint individual con el codificador Florence-2-large no deberia caber comodamente en GPUs de consumo, aunque no se puede confirmar con los datos disponibles.
- GPU recomendadas: no disponible. No hay indicaciones del autor sobre A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: servidor de politicas propio del repositorio (`src/unitas/inference/server.py`) sobre HTTP en el puerto 8000; inferencia de scene flow mediante `src/unitas/scene_flow/inference.py`; visualizacion con `src/unitas/scene_flow/visualize.py` en el puerto 8080; descarga de pesos con `huggingface_hub[cli]>=0.34,<1`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencia externa: Florence-2-large (`microsoft/Florence-2-large`) se descarga por separado y es compartido por todos los checkpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UNITAS (RobbinWang123) | no disponible | no disponible; ventanas de 15-20 pasos segun dominio | no disponible | MIT | Hugging Face, 8 checkpoints y codec |
| Alternativas de world action model o VLA para manipulacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables; la comparacion numerica queda pendiente.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks en la informacion disponible, por lo que no se puede verificar el rendimiento real frente a alternativas.
- El modelo esta especializado en manipulacion robotica y scene flow en simulacion (RoboTwin, LIBERO, VLABench); no se documenta traslado a robot fisico ni a sensores reales.
- Requiere Florence-2-large como codificador de observaciones descargado aparte; si se omite `--florence-dir` o la descarga no incluye los ficheros necesarios, la inferencia no arranca.
- La inferencia depende de un servidor HTTP local con dominio fijo; usar un `--domain` que no coincida con el checkpoint produce un comportamiento no documentado.
- El checkpoint UNITAS-Mixed se guardo en el paso 315.314 y los pesos no incluyen estado de optimizador ni metadatos de entrenamiento, lo que limita la reproducibilidad exacta del entrenamiento.
- Los checkpoints en `.pt` no traen estado de optimizador ni metadatos de entrenamiento, de modo que no sirven para reanudar entrenamiento sin el codec y el pipeline original.
- El codec `unitas_codec_all_domain.pt` proviene del paso 15.000 de un entrenamiento de ocho dominios; su comportamiento en dominios muy alejados de RoboTwin, LIBERO y VLABench no esta documentado.
- La licencia MIT permite uso comercial, pero el codigo de inferencia vive en el repositorio GitHub de DexForce, cuyas condiciones de uso deben revisarse por separado.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica, dado que el modelo no es linguistico; cualquier modulo de lenguaje en la pila de observacion (Florence-2-large) tiene sus propias limitaciones.
- El tamano del repositorio (62,7 GB) implica un coste de almacenamiento y descarga elevado; conviene descargar solo `config.json` y el checkpoint concreto en lugar del repositorio completo.

## Enlaces

- Hugging Face: https://huggingface.co/RobbinWang123/Unitas
- Paper: https://arxiv.org/abs/2610.12099
- Proyecto / informe tecnico: https://dexforce.com/technical-report/#/unitas-wam
- Codigo: https://github.com/DexForce/UNITAS
- Checkpoint Scene flow: https://huggingface.co/RobbinWang123/Unitas/blob/main/unitas_scene_flow.pt
- Checkpoint RoboTwin (desde cero): https://huggingface.co/RobbinWang123/Unitas/blob/main/unitas_robotwin_scratch.pt
- Checkpoint RoboTwin (fine-tuned): https://huggingface.co/RobbinWang123/Unitas/blob/main/unitas_robotwin_finetuned.pt
- Checkpoint LIBERO (desde cero): https://huggingface.co/RobbinWang123/Unitas/blob/main/unitas_libero_scratch.pt
- Checkpoint LIBERO (fine-tuned): https://huggingface.co/RobbinWang123/Unitas/blob/main/unitas_libero_finetuned.pt
- Checkpoint VLABench (desde cero): https://huggingface.co/RobbinWang123/Unitas/blob/main/unitas_vlabench_scratch.pt
- Checkpoint VLABench (fine-tuned): https://huggingface.co/RobbinWang123/Unitas/blob/main/unitas_vlabench_finetuned.pt
- Codificador de observaciones: https://huggingface.co/microsoft/Florence-2-large
