# wzx999/Cracking-Mobile-Manipulation-Subtask-VLA

## Resumen

Cracking-Mobile-Manipulation-Subtask-VLA es un checkpoint de un modelo de vision-lenguaje-accion (VLA) orientado a manipulacion movil robotica, publicado por el usuario wzx999 y asociado al proyecto PKU-VaLuE-Lab/Cracking-Mobile-Manipulation. El modelo actua como una politica de control que, a partir de observaciones visuales de 224x224 y del estado del robot, predice acciones de 12 dimensiones (delta_ee) con un horizonte de accion de 50 pasos. Se distribuye como un unico checkpoint PyTorch (steps_19412_pytorch_model.pt, epoca 4) dentro de un repositorio de 32,7 GB.

El marco de trabajo es QwenPI, que combina el backbone Qwen/Qwen3-VL-4B-Instruct con una cabeza de accion DiT de 36 capas con atencion cruzada por capas y flow-matching. Se entreno sobre 115 conjuntos de datos RoboCasa365 generados por humanos (65 atomicos de preentrenamiento, 18 atomicos objetivo y 32 compuestos online-subtask), con un schedule coseno de 10 epocas, lr_vlm=2.5e-5, lr_action=1e-4 y batch global de 1.536.

Su relevancia radica en que forma parte de un sistema robotico agentico que aborda la manipulacion movil mediante diagnostico de fallos y descomposicion en subtareas, un enfoque poco comun frente a los VLA monolíticos. La licencia Apache-2.0 facilita su reutilizacion en investigacion y en desarrollos comerciales con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QwenPI: backbone Qwen/Qwen3-VL-4B-Instruct + cabeza de accion DiT de 36 capas con Layer-wise Cross-Attention y flow-matching |
| Parametros totales | no disponible (el backbone Qwen3-VL-4B-Instruct aporta ~4B; no se detalla el total con la cabeza de accion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), checkpoint steps_19412_pytorch_model.pt |
| Dimension de accion | action_dim=12 (delta_ee) |
| Dimension de estado | state_dim=16 |
| Horizonte de accion | action_horizon=50 |
| Resolucion de observacion | 224x224 (train_bicubic) |
| Dimensiones de la cabeza de accion | vl_hidden_dim=2560, cross_attention_dim=2560, num_layers=36, num_attention_heads=40, attention_head_dim=64 |
| Tamano del repositorio | 32,7 GB |

## Arquitectura y entrenamiento

QwenPI es una arquitectura VLA que acopla un modelo de vision-lenguaje Qwen3-VL-4B-Instruct con una cabeza de accion basada en Diffusion Transformer (DiT). La cabeza tiene 36 capas, 40 cabezas de atencion de 64 dimensiones cada una y una dimension oculta de 2560, igual que la dimension de atencion cruzada. Emplea atencion cruzada capa por capa sobre las representaciones del backbone y entrenamiento por flow-matching, lo que permite generar trayectorias de accion continuas de 12 dimensiones (delta_ee) con un horizonte de 50 pasos. El estado del robot se codifica en 16 dimensiones y las observaciones visuales se redimensionan a 224x224 con interpolacion bicubica (train_bicubic).

El entrenamiento se realizo sobre 115 conjuntos de datos RoboCasa365 generados por humanos: 65 atomicos de preentrenamiento, 18 atomicos objetivo y 32 compuestos online-subtask. El muestreo combina cobertura atomica completa sin reemplazo por epoca con un muestreo uniforme 1:1 de los compuestos. El checkpoint publicado corresponde a la epoca 4 (paso 19.412) de un schedule coseno de 10 epocas, con lr_vlm=2.5e-5, lr_action=1e-4 y batch global de 1.536. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla de la procedencia RoboCasa365.

## Capacidades

- Generacion de acciones roboticas continuas de 12 dimensiones (delta_ee) a partir de observaciones visuales y estado del robot.
- Percepcion visual mediante el backbone Qwen3-VL-4B-Instruct con entrada de 224x224.
- Planificacion de subtareas dentro de un sistema robotico agentico de manipulacion movil.
- Control con horizonte de accion de 50 pasos, adecuado para tareas de manipulacion de varios pasos.
- Integracion con el framework StarVLA y los entornos de evaluacion RoboCasa365 y BEHAVIOR-1K.
- Capacidad de ejecucion en pipelines de evaluacion multi-GPU (el script de evaluacion de referencia usa 8 GPU).
- No se documenta soporte explicito de tool calling, function calling, modo thinking, audio ni otras modalidades fuera de vision y accion.

## Casos de uso

- Evaluacion de politicas VLA en RoboCasa365: el checkpoint permite ejecutar 180 ensayos (18 tareas atomicas objetivo x 10 trials) con el script run_robocasa_atomic_18_8gpu.sh, sirviendo como linea base reproducible para comparar metodos de manipulacion movil.
- Investigacion en descomposicion de subtareas: al tratarse de un checkpoint "Subtask VLA", se usa para estudiar como un sistema agentico divide una tarea de manipulacion movil en subtareas atomicas y compuestas, y como el diagnostico de fallos retroalimenta la planificacion.
- Desarrollo de sistemas roboticos agenticos: el modelo se integra como modulo de accion de bajo nivel dentro de un agente que decide subtareas de alto nivel, aprovechando el horizonte de 50 pasos para ejecutar cada subtarea.
- Generacion de datos sinteticos de manipulacion: las trayectorias predichas por el modelo pueden usarse para aumentar datasets de entrenamiento en entornos simulados RoboCasa365 y BEHAVIOR-1K.
- Comparativa de backbones VLM en robotica: al usar Qwen3-VL-4B-Instruct como backbone, permite evaluar el impacto de distintas variantes de VLM en tareas de manipulacion movil con la misma cabeza DiT de 36 capas.
- Prototipado de control delta_ee: el espacio de accion de 12 dimensiones (delta_ee) y estado de 16 dimensiones es reutilizable en plataformas con efector final de 6-DoF mas pinza, facilitando transferencia a robots reales con adaptacion minima.
- Reproduccion de resultados del paper: el checkpoint corresponde al paso 19.412 (epoca 4) del schedule coseno de 10 epocas, lo que permite reproducir exactamente las cifras reportadas en el articulo Cracking Mobile Manipulation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el procedimiento de evaluacion (18 tareas atomicas objetivo, 10 trials por tarea, 180 ensayos totales, 8 GPU) pero no incluye tasas de exito ni metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El backbone Qwen3-VL-4B-Instruct en precision bf16 requiere aproximadamente 8-10 GB solo para pesos, a lo que se suman la cabeza DiT de 36 capas con dimension 2560 y los buffers de atencion cruzada; el repositorio completo ocupa 32,7 GB, lo que sugiere checkpoints en precision completa o multiples copias.
- GPU recomendadas: el script de evaluacion de referencia (run_robocasa_atomic_18_8gpu.sh) asume 8 GPU, lo que apunta a A100, H100 o similares para evaluacion completa en paralelo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible. Con cuantizacion del backbone a 8 o 4 bits y la cabeza DiT en bf16 podria caber en una RTX 4090 (24 GB), pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: el flujo oficial usa el entorno .venv_eval del repositorio Cracking-Mobile-Manipulation con RoboCasa365 y StarVLA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es de generacion de texto sino de prediccion de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencias contextuales mencionadas en la model card, el modelo se apoya en StarVLA, Harness VLA y los entornos RoboCasa365 y BEHAVIOR-1K, pero no se ofrecen cifras comparativas de parametros, contexto o rendimiento frente a otros VLA.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cracking-Mobile-Manipulation-Subtask-VLA | Backbone ~4B + cabeza DiT (total no disponible) | no disponible | no disponible | Apache-2.0 | Hugging Face (27 descargas) |
| Alternativas VLA de manipulacion movil | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse exclusivamente con datos RoboCasa365 generados por humanos, el modelo puede estar sesgado hacia las distribuciones de tareas y morfologias de ese simulador.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la cabeza de accion puede producir trayectorias fisicamente invalidas fuera de la distribucion de entrenamiento; no se reportan tasas de fallo.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo no es de proposito general linguistico; su entrada es visual y de estado, no conversacional.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; el backbone Qwen3-VL-4B-Instruct tiene su propia licencia que debe verificarse por separado.
- Caveat para produccion: el checkpoint corresponde a la epoca 4 de 10, no al modelo final del schedule; no se documenta si es el mejor checkpoint ni su rendimiento en tareas fuera de las 18 atomicas objetivo.
- Dependencia fuerte del entorno: la evaluacion oficial requiere los entornos .venv_train y .venv_eval del repositorio, RoboCasa365 y 8 GPU; el despliegue fuera de ese stack no esta soportado oficialmente.
- Repositorio de gran tamano (32,7 GB) con un unico archivo .pt, sin versiones cuantizadas ni formato GGUF/safetensors publicadas.
- Numero de descargas muy bajo (27) y ausencia de likes, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wzx999/Cracking-Mobile-Manipulation-Subtask-VLA
- Repositorio del proyecto: https://github.com/PKU-VaLuE-Lab/Cracking-Mobile-Manipulation
- Rama de entrenamiento y evaluacion: https://github.com/PKU-VaLuE-Lab/Cracking-Mobile-Manipulation/tree/training_subtask_vla
- Paper (PDF): https://github.com/PKU-VaLuE-Lab/Cracking-Mobile-Manipulation/blob/main/Cracking_Mobile_Manipulation__From_Failure_Diagnosis_to_Agentic_Robot_System.pdf
- RoboCasa365: https://robocasa.ai/
- BEHAVIOR-1K: https://behavior.stanford.edu/
- Harness VLA (arXiv:2607.08448): https://arxiv.org/abs/2607.08448
- StarVLA: https://github.com/starVLA/starVLA
- Contacto: wangzixuan2024@ia.ac.cn
