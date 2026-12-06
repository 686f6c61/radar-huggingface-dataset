# PHANES-AI/TouchWAM-Pretrain

## Resumen

TouchWAM Pretrain es un checkpoint fundacional de tipo World-Action Model (WAM) desarrollado por PHANES-AI, disenado para manipulacion robotica diestra con percepcion visuotactil. El modelo combina tres flujos de informacion —video, accion y tacto— en una arquitectura de doble sistema que acopla un DiT de video Wan2.2-TI2V-5B, un Action DiT de 1024 dimensiones basado en Mixture-of-Transformers y un flujo tactil regional de 6 capas, conectados mediante puentes residuales bidireccionales.

El modelo resuelve el problema de unificar representaciones heterogeneas de sensores tactiles (imagenes de gel optico, mapas de deformacion, matrices de presion y puntos de fuerza de 3 ejes) en 67 regiones anatomicas canonicas, y acciones de distintos robots (manos diestras bimanuales, pinzas paralelas) en un espacio unificado de 80 dimensiones que incluye accion y propiocepcion. Con 12.461 millones de parametros totales y un bundle de pesos de 23,26 GiB, se distribuye como checkpoint autocontenido que incluye el DiT de video, el VAE, el codificador de texto UMT5 y el codificador tactil congelado.

Es relevante ahora porque aborda la escasez de modelos fundacionales que integren tacto de forma nativa en la planificacion de acciones roboticas, un area donde la mayoria de los modelos se limitan a vision y lenguaje. Su licencia Apache 2.0 y su diseno como punto de partida para post-entrenamiento lo hacen accesible tanto a laboratorios academicos como a equipos de robotica industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-system regional TouchWAM: DiT de video Wan2.2-TI2V-5B + Action DiT (Mixture-of-Transformers, 1024-d) + flujo tactil regional de 6 capas, con puentes residuales bidireccionales |
| Parametros totales | 12.461.175.348 |
| Parametros activos | no disponible (no se especifica si es MoE disperso; el Action DiT usa Mixture-of-Transformers) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (el codificador de texto es UMT5-XXL, pero no se documentan idiomas de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bundle `touchwam-checkpoint-dir-v1`, `model.safetensors` de 23,26 GiB) |

## Arquitectura y entrenamiento

TouchWAM emplea una arquitectura de tres flujos acoplados. El backbone de video es un Diffusion Transformer (DiT) derivado de Wan2.2-TI2V-5B, que procesa observaciones visuales. El Action DiT, de 1024 dimensiones y basado en Mixture-of-Transformers, opera sobre un espacio unificado de 80 dimensiones que combina accion y propiocepcion, lo que permite entrenar conjuntamente robots con morfologias distintas. El tercer flujo es una red tactil regional de 6 capas que procesa las senales del codificador tactil unificado congelado. Los tres flujos se comunican mediante puentes residuales bidireccionales, de modo que la informacion tactil modula la generacion de video y la prediccion de acciones, y viceversa.

El entrenamiento se realizo sobre un corpus multi-embodiment de demostraciones de manipulacion robotica y visuotactiles, que abarca manos diestras bimanuales, pinzas paralelas y sensores tactiles heterogeneos, estandarizados en el espacio de accion anatomico de 80 dimensiones y las 67 regiones tactiles canonicas. El codificador tactil unificado se mantiene congelado durante el entrenamiento y mapea imagenes de gel optico, mapas de deformacion, matrices de presion y puntos de fuerza de 3 ejes a las regiones canonicas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Modelado de mundo visual-accion-tactil: predice video futuro y acciones condicionadas conjuntamente por observacion visual y senales tactiles.
- Manipulacion diestra multi-embodiment: soporta manos diestras bimanuales y pinzas paralelas gracias al espacio de accion unificado de 80 dimensiones.
- Percepcion tactil unificada: integra cuatro modalidades de sensor (gel optico, deformacion, presion, fuerza de 3 ejes) en 67 regiones anatomicas canonicas.
- Punto de partida para post-entrenamiento: disenado como inicializacion para fine-tuning en simulacion o robot real.
- Continuacion de preentrenamiento: soporta recetas de preentrenamiento adicional desde este checkpoint.
- Inferencia autocontenida: el bundle incluye DiT de video, VAE, codificador de texto UMT5 y codificador tactil, sin necesidad de descargar Wan2.2 por separado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, dialogo multilingue ni modos de razonamiento explicito.

## Casos de uso

- Post-entrenamiento para un robot diestro concreto: usar el checkpoint como inicializacion (`training.finetune_ckpt_path`) y ajustar con las estadisticas de normalizacion del robot objetivo para obtener una politica de manipulacion especifica.
- Investigacion en world models tactiles: emplear el modelo para estudiar como la informacion de contacto modula la prediccion de video y la planificacion de acciones en tareas de agarre.
- Manipulacion con pinzas paralelas en entornos industriales: el espacio de accion unificado permite adaptar el modelo a grippers de dos dedos mediante fine-tuning con datos propios.
- Aumento de datos sinteticos: generar trayectorias y videos de manipulacion condicionados por tacto para ampliar datasets de entrenamiento de otros modelos.
- Transferencia entre morfologias: aprovechar el espacio anatomico comun de 67 regiones para transferir politicas entre sensores tactiles distintos.
- Simulacion previa a despliegue real: validar politicas en simulador antes de ejecutar en hardware, tal como recomienda la model card.
- Benchmarking de percepcion visuotactil: usar el checkpoint como referencia para comparar codificadores tactiles o estrategias de fusion multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 23,26 GiB, por lo que se necesita al menos una GPU con 24 GB para cargar el modelo en precision nativa; con cuantizacion no documentada, el requisito podria reducirse, pero no hay variantes publicadas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPUs con 24 GB o mas para inferencia en precision completa.
- Cabe en consumer GPU: si, en modelos como RTX 3090 o RTX 4090 (24 GB) para inferencia en precision nativa, aunque con margen ajustado; no se documentan requisitos de VRAM para entrenamiento.
- Opciones de despliegue: el repositorio oficial (`github.com/PhanesAI/TouchWAM`) proporciona `touchwam.serving.model_loader.load_from_checkpoint_dir` para inferencia y `scripts/train.py` con `torchrun` para entrenamiento distribuido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con otras alternativas de world-action models tactiles.

## Limitaciones y advertencias

- El checkpoint no esta calibrado para el contrato de normalizacion de ningun robot concreto; el control downstream requiere fine-tuning especifico de tarea o embodiment y estadisticas de normalizacion propias.
- No debe ejecutarse en hardware real sin validacion exhaustiva en simulacion y respeto de los limites de seguridad del robot.
- No se documentan sesgos conocidos, pero al entrenarse con un corpus multi-embodiment no especificado, puede heredar sesgos de las plataformas y sensores incluidos.
- Riesgo de alucinacion en la prediccion de video y acciones no cuantificado en la informacion disponible.
- No se documentan idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre los datos de entrenamiento.
- El modelo base Wan2.2-TI2V-5B tiene su propia licencia y condiciones que conviene revisar antes de uso comercial.
- No hay variantes cuantizadas publicadas, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Coleccion de modelos TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Coleccion de datasets TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Codigo: https://github.com/PhanesAI/TouchWAM
- Pagina del proyecto: https://touchwam.phanes-ai.com/
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
