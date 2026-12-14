# zhouqh/harp-bench-diffusion-policy

## Resumen

Diffusion Policy baseline para HARP-Bench es una política de imitación para manipulación robótica, publicada por el usuario zhouqh en el marco del benchmark HARP-Bench, orientado a tareas de manipulación robótica en convivencia con humanos. El modelo es una de las cuatro políticas baseline de LeRobot (junto con ACT, π0 y SmolVLA) entrenadas de forma conjunta sobre 37 tareas del benchmark, y se distribuye como checkpoint final validado de LeRobot.

La arquitectura es una Diffusion Policy clásica: un backbone visual ResNet-18 preentrenado en ImageNet-1K, un codificador de estado y un cabezal de difusión DDPM que predice trayectorias de acciones. El modelo tiene 277.961.160 parámetros y genera acciones de dimensión 8 (posición absoluta de las articulaciones del robot Franka más el estado del gripper), a partir de dos cámaras RGB de 256×256 y el estado articular.

Su relevancia es doble: por un lado sirve como referencia reproducible para comparar políticas VLA frente a políticas de difusión puras en un benchmark común; por otro, el checkpoint incluye configuración de entrenamiento, procedencia y hashes de verificación, lo que lo convierte en un artefacto útil para estudiar protocolos de entrenamiento igualado (mismo presupuesto de ejemplos y pasos de optimizador para todas las políticas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (DDPM) con backbone visual ResNet-18 y MLP de difusión con dimensiones [512, 1024, 2048] |
| Parametros totales | 277.961.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 2 pasos (`n_obs_steps=2`), horizonte de predicción de 64 pasos y 32 pasos de acción ejecutables |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors de precisión completa) |
| Idiomas soportados | no disponible (las instrucciones de lenguaje forman parte del dataset, 36 instrucciones, pero el modelo no es lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (payload `pretrained_model/` de LeRobot, 1,04 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la formulación estándar de Diffusion Policy: dos observaciones consecutivas (`n_obs_steps=2`) de imagen de cabeza y muñeca derecha (3×256×256 cada una), codificadas con dos ResNet-18 separadas inicializadas con pesos ImageNet-1K, se combinan con el estado articular de dimensión 8. Un MLP de difusión con dimensiones [512, 1024, 2048], kernel de 5 y 8 grupos genera una secuencia de 64 acciones mediante un scheduler DDPM de 100 pasos de entrenamiento con `squaredcos_cap_v2` y predicción de epsilon. La normalización es MIN_MAX para acción y estado y MEAN_STD para visión.

El entrenamiento se realizó desde cero (salvo el backbone ResNet-18) sobre el dataset `zhouqh/harp_vla_data`: 11.100 episodios, 4.373.192 fotogramas, 37 tareas y 36 instrucciones de lenguaje, a 20 Hz y con robot Franka renderizado con NYX. Todas las políticas del benchmark consumieron exactamente 6.400.000 ejemplos de entrenamiento (unas 1,46 pasadas sobre el dataset), con batch global de 1024 en 4 nodos de 8 GPU NVIDIA B200, optimizador Adam (lr 1e-4, betas 0,95/0,999, weight decay 1e-6, grad clip 10,0) y scheduler coseno con 500 pasos de calentamiento. El checkpoint final corresponde al paso 6.250, con semilla 1000, sin aumento de imagen y con `use_amp=false`. No se menciona RLHF ni DPO; es aprendizaje por imitación supervisado.

## Capacidades

- Generación de trayectorias de acción para manipulación robótica: predice 32 pasos de acción ejecutables a partir de un horizonte de 64.
- Control de posición absoluta de articulaciones del robot Franka más estado del gripper (dimensión de acción 8).
- Percepción visual multimodal con dos cámaras RGB (cabeza y muñeca derecha) a 256×256.
- Condicionamiento por instrucción de lenguaje: el dataset incluye 36 instrucciones para 37 tareas, aunque el modelo no procesa lenguaje de forma explícita en la arquitectura descrita.
- Aprendizaje por imitación multi-tarea: una sola política entrenada conjuntamente sobre 37 tareas.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de modo thinking, visión general, audio ni capacidades multilingües.

## Casos de uso

- Baseline de referencia en investigación: usar este checkpoint como cota inferior de comparación frente a políticas VLA (π0, SmolVLA) en las mismas 37 tareas de HARP-Bench, gracias a que comparte presupuesto de entrenamiento y dataset con ellas.
- Evaluación de manipulación con humanos: desplegar la política en el simulador o entorno HARP-Bench para medir éxito en tareas de colaboración persona-robot, aprovechando que el checkpoint está validado y auditado.
- Reproducción de experimentos: el repositorio incluye `train_config.json`, `config.json`, `checkpoint_manifest.json` y `training_provenance.json` con hashes SHA-256, lo que permite replicar el entrenamiento y verificar la integridad del artefacto.
- Estudio de políticas de difusión frente a VLA: comparar latencia, robustez y tasa de éxito de una Diffusion Policy pura contra modelos vision-language-action con el mismo número de ejemplos.
- Prototipado de control robótico en laboratorio: cargar la política con `make_policy_from_pretrained` de LeRobot en una GPU y ejecutar inferencia sobre observaciones reales o renderizadas del robot Franka.
- Docencia y formación: utilizar el checkpoint como ejemplo didáctico de Diffusion Policy con LeRobot, ya que la configuración completa y las versiones de software están fijadas y documentadas.
- Análisis de ablaciones: reentrenar variantes (por ejemplo, cambiando `n_obs_steps` o `horizon`) partiendo de esta configuración para estudiar el efecto en el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,04 GiB en safetensors; con activaciones y dos codificadores ResNet-18 se estima un consumo de entre 2 y 4 GB en FP32, aunque no se proporciona una cifra oficial.
- GPU de entrenamiento utilizadas: 4 nodos × 8 NVIDIA B200 (32 GPU en total), con batch por proceso de 32 y batch global de 1024.
- GPU recomendadas para inferencia: cualquier GPU con al menos 4-6 GB de VRAM; una RTX 4090, A100 o H100 son suficientes y sobradas para una sola política.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: LeRobot (`make_policy_from_pretrained`), con PyTorch 2.8.0 y TorchVision 0.23.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La política ejecuta 32 pasos de acción por inferencia, lo que amortigua el coste del muestreo DDPM de 100 pasos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffusion Policy (este) | Difusión + ResNet-18 | 277.961.160 | 2 obs., horizonte 64, 32 acciones | no disponible | Hugging Face (zhouqh) |
| ACT | Baseline LeRobot | no disponible | no disponible | no disponible | Referenciado en HARP-Bench |
| π0 | VLA | no disponible | no disponible | no disponible | Referenciado en HARP-Bench |
| SmolVLA | VLA | no disponible | no disponible | no disponible | Referenciado en HARP-Bench |

Los tres modelos comparables forman parte del mismo benchmark y comparten dataset y presupuesto de entrenamiento (6.400.000 ejemplos), pero la información disponible no incluye sus especificaciones detalladas ni sus resultados.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje ni un VLA general; solo produce acciones de 8 dimensiones para un robot Franka con esquema `qpos_target_abs`.
- Dependencia del entorno: entrenado con el renderizador NYX y un esquema de observación concreto (cabeza + muñeca derecha, 256×256); el rendimiento fuera de ese dominio no está garantizado.
- Sin licencia declarada: la licencia del modelo no está disponible, lo que impide asumir uso comercial; el dataset asociado tiene licencia MIT en la revisión fijada, pero eso no cubre los pesos.
- Riesgo de sobreajuste al benchmark: al ser un baseline entrenado conjuntamente sobre 37 tareas, puede no generalizar a tareas nuevas fuera de HARP-Bench.
- Sin datos de benchmarks publicados: no se puede afirmar su rendimiento relativo frente a ACT, π0 o SmolVLA con la información disponible.
- Sin cuantizaciones publicadas: el checkpoint se distribuye en precisión completa; no hay versiones GGUF ni INT8 verificadas.
- No incluye estado del optimizador: el repositorio es un checkpoint de inferencia, no un bundle reanudable.
- Sin soporte de lenguaje explícito: aunque el dataset contiene instrucciones, la arquitectura descrita no incorpora un codificador de texto, por lo que no se debe asumir condicionamiento lingüístico.
- Sin información sobre sesgos: no se documentan sesgos demográficos ni de otro tipo, pero al tratarse de datos de simulación cabe esperar un desajuste con el mundo real (sim-to-real gap).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhouqh/harp-bench-diffusion-policy
- Dataset asociado: https://huggingface.co/datasets/zhouqh/harp_vla_data
- Revisión fijada del dataset: https://huggingface.co/datasets/zhouqh/harp_vla_data/tree/46691c4098ae2ca46a131745d1fe386d63a3fc33
- Benchmark HARP-Bench: https://harp-bench.vercel.app/
- Paper: https://arxiv.org/abs/2611.11123
- Código: https://github.com/UMass-Embodied-AGI/harp
