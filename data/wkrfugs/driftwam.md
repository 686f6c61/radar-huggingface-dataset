# wkrfugs/DriftWAM

## Resumen

DriftWAM es un checkpoint de un modelo de accion-mundo (world-action model, WAM) orientado a robotica, publicado por el usuario wkrfugs y disenado para la evaluacion en el benchmark RoboTwin 2.0. Se trata de un fine-tuning del modelo base LingBot-VA (robbyant/lingbot-va-posttrain-robotwin), del que reutiliza el VAE, el codificador de texto y el tokenizador, mientras que el transformer se distribuye en este repositorio. El modelo sigue la arquitectura WanTransformer3DModel, un transformer de difusion 3D para generacion de video condicionada por texto y observaciones.

Su relevancia radica en la propuesta del paper asociado (arXiv:2611.33797), titulado "DriftWAM: Faster World-Action Models via Action-Aware Video Drifting", que presenta un metodo para acelerar la inferencia de modelos mundo-accion mediante drifting de video consciente de la accion. El checkpoint esta pensado para reproducir la evaluacion con configuraciones de inferencia reducidas (1 paso de video y 2 pasos de accion), lo que lo hace interesante para investigacion en planificacion robotica eficiente.

El repositorio ocupa 20,4 GB e incluye unicamente los pesos del transformer en formato safetensors junto con su configuracion; el resto de componentes deben descargarse del modelo base. La licencia es Apache 2.0 y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion 3D (WanTransformer3DModel) para video mundo-accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en bfloat16 segun la model card) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors) + config.json |

## Arquitectura y entrenamiento

DriftWAM se basa en la implementacion WanTransformer3DModel empleada por LingBot-VA y Flash-WAM, un transformer de difusion tridimensional que genera secuencias de video condicionadas por texto y observaciones, y que produce acciones roboticas como salida. El checkpoint no incluye el VAE, el codificador de texto ni el tokenizador: estos se reutilizan sin cambios del modelo base robbyant/lingbot-va-posttrain-robotwin. El pipeline declarado es "robotics" y la libreria es "custom", lo que implica que la carga del modelo requiere el codigo especifico de LingBot-VA o Flash-WAM en lugar de una clase estandar de diffusers.

El entrenamiento parte del post-entrenamiento de LingBot-VA sobre RoboTwin y aplica el metodo descrito en el paper "DriftWAM: Faster World-Action Models via Action-Aware Video Drifting" (Li et al., 2026). La innovacion principal es el drifting de video consciente de la accion, que permite reducir el numero de pasos de difusion en inferencia: la configuracion recomendada usa 1 paso para el video y 2 pasos para la accion (o 1 paso para evaluacion one-step), con guidance_scale y action_guidance_scale fijados a 1.0. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video condicionada por texto y observaciones para simulacion robotica.
- Prediccion de acciones roboticas (action generation) en el entorno RoboTwin 2.0.
- Modelado mundo-accion: simulacion de la dinamica del entorno junto con la politica de accion.
- Inferencia acelerada mediante drifting de video consciente de la accion (1-2 pasos de difusion).
- Evaluacion one-step de acciones (action_num_inference_steps = 1).
- Soporte de condicionamiento por texto en ingles (text encoder y tokenizer heredados de LingBot-VA).
- Integracion con el entorno de evaluacion de LingBot-VA y Flash-WAM para RoboTwin 2.0.
- No se declaran capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento.

## Casos de uso

- Evaluacion de politicas roboticas en RoboTwin 2.0: el modelo se carga en el entorno de LingBot-VA con la configuracion va_robotwin_cfg.py y se usa para medir el exito de tareas de manipulacion, aprovechando la inferencia reducida a 1-2 pasos para acelerar barridos de evaluacion.
- Investigacion en world-action models eficientes: sirve como punto de partida para reproducir los resultados del paper DriftWAM y comparar el drifting de video consciente de la accion frente a metodos de difusion con mas pasos.
- Generacion de rollouts sinteticos para entrenamiento: al actuar como modelo mundo, puede generar trayectorias de video y acciones condicionadas por texto para aumentar datos de entrenamiento de politicas en simulacion.
- Planificacion basada en modelo (model-based planning): la prediccion conjunta de video y accion permite evaluar acciones candidatas en el espacio simulado antes de ejecutarlas en el robot.
- Fine-tuning posterior para nuevas tareas de manipulacion: al ser un checkpoint Apache 2.0 con transformer separado, se puede reentrenar sobre el modelo base para adaptar el modelo a tareas o entornos adicionales.
- Benchmarking de aceleracion de difusion en robotica: la configuracion one-step (action_num_inference_steps = 1) permite medir latencia y exito frente a configuraciones con mas pasos, util para estudiar el compromiso velocidad-calidad.
- Prototipado de pipelines de simulacion a realidad: el modelo puede integrarse en flujos de evaluacion en simulador antes de transferir politicas a hardware real, usando las observaciones y normalizacion de acciones del upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 20,4 GB en pesos safetensors del transformer, y la model card indica inferencia en bfloat16, por lo que se requiere al menos una GPU con memoria suficiente para los pesos del transformer mas el VAE y el text encoder del modelo base (no se detalla la cifra exacta).
- GPU recomendadas: no disponible; por el tamano del checkpoint y el uso de bfloat16, se espera que sea necesario hardware de centro de datos (A100, H100) o GPUs de gama alta con suficiente VRAM, aunque no se confirma en la documentacion.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante el codigo custom de LingBot-VA / Flash-WAM (WanTransformer3DModel) con attn_mode="torch" y bfloat16; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card solo indica que la inferencia usa 1 paso de video y 2 pasos de accion (o 1 para evaluacion one-step), con guidance_scale = 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DriftWAM | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (wkrfugs/DriftWAM) |
| LingBot-VA (robbyant/lingbot-va-posttrain-robotwin) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Flash-WAM | no disponible | no disponible | no disponible | no disponible | GitHub (NU-World-Model-Embodied-AI/Flash-WAM) |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion de dependencia (DriftWAM es un fine-tuning de LingBot-VA y comparte el entorno de evaluacion con Flash-WAM).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de simulacion robotica, la calidad de las trayectorias generadas depende del dominio de entrenamiento (RoboTwin) y no se documentan tasas de fallo.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles y no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base LingBot-VA y el codigo de evaluacion de LingBot-VA/Flash-WAM tienen sus propias licencias que deben verificarse por separado.
- El checkpoint no es autocontenido: requiere descargar VAE, text encoder y tokenizer del modelo base robbyant/lingbot-va-posttrain-robotwin para funcionar.
- Requiere codigo custom (WanTransformer3DModel de LingBot-VA/Flash-WAM) y no es cargable con clases estandar de diffusers pese a la etiqueta "diffusers".
- La evaluacion depende de mantener el procesamiento de observaciones y la normalizacion de acciones del upstream; cambios en esos pasos invalidan los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del checkpoint.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wkrfugs/DriftWAM
- Modelo base LingBot-VA: https://huggingface.co/robbyant/lingbot-va-posttrain-robotwin
- Paper: https://arxiv.org/abs/2611.33797
- Repositorio LingBot-VA (evaluacion en RoboTwin 2.0): https://github.com/Robbyant/lingbot-va#evaluation-on-robotwin-20
- Repositorio Flash-WAM: https://github.com/NU-World-Model-Embodied-AI/Flash-WAM#-quick-start
