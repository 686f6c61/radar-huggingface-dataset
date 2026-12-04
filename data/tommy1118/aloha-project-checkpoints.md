# Tommy1118/aloha-project-checkpoints

## Resumen

`Tommy1118/aloha-project-checkpoints` es una coleccion de checkpoints de politicas de comportamiento (behaviour cloning) para el entorno `gym_aloha/AlohaTransferCube-v0`, la tarea de manipulacion robotica bimanual de transferir un cubo entre brazos del simulador ALOHA. No es un modelo de lenguaje ni un modelo fundacional: son pesos de politicas CNN-MLP (ResNet18 como extractor visual y una cabeza MLP) entrenadas por imitacion sobre los datasets `lerobot/aloha_sim_transfer_cube_human` y `lerobot/aloha_sim_transfer_cube_scripted`.

El repositorio agrupa 29 directorios de ejecucion con checkpoints cada 5.000 pasos, el mejor checkpoint por perdida de validacion (`best_val.pt`), un `config.json` y un `metrics.jsonl` por ejecucion. Se comparan tres funciones de perdida (MSE, L1 y flow matching con prediccion x y EMA 0.999), dos fuentes de datos (demostraciones humanas y scripted) y dos tamanos de cabeza oculta (H=1 y H=32), con semillas 0, 1 y 2, lo que lo convierte en un artefacto util para reproducir estudios de ablation en imitation learning.

Su relevancia es acotada y experimental: son checkpoints de investigacion para el simulador ALOHA, no un modelo listo para produccion. El tamano del repo (14,2 GB) se explica por la acumulacion de decenas de checkpoints de un ResNet18 por ejecucion. La licencia MIT permite reutilizacion, pero no hay model card con resultados de rollout ni idiomas declarados, porque el modelo no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-MLP (ResNet18 como backbone visual + cabeza MLP); variantes con flow matching y prediccion x |
| Parametros totales | no disponible (ResNet18 ~11,7 M mas cabeza MLP de tamano variable H=1 o H=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control robotico, no modelo de secuencia de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante `.pt`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints por paso), mas `config.json` y `metrics.jsonl` |

## Arquitectura y entrenamiento

Cada politica es una CNN-MLP: un ResNet18 preentrenado como extractor de caracteristicas visuales seguido de una cabeza MLP cuya capa oculta tiene H=1 o H=32 unidades. Se entrenan por behaviour cloning sobre `gym_aloha/AlohaTransferCube-v0`, con dos fuentes de datos: demostraciones humanas (`aloha_sim_transfer_cube_human`) y demostraciones generadas por politica scripted (`aloha_sim_transfer_cube_scripted`). El entrenamiento se organiza en ejecuciones de hasta 50.000 pasos con checkpoints cada 5.000, tres semillas (0, 1, 2) y directorios `*_cont` que reanudan una ejecucion desde su checkpoint de 10k.

Se comparan tres objetivos de perdida: MSE, L1 y flow matching con prediccion x y media movil exponencial (EMA 0.999). En las variantes de flow matching, los pesos entrenados se guardan bajo la clave `model` y los pesos EMA (que constituyen la politica efectiva) bajo `ema`; el autor advierte explicitamente que `best_val.pt` no debe usarse en esas ejecuciones porque la perdida de validacion no correlaciona con el exito de rollout. No se documenta aumento de datos, RLHF, DPO ni decodificacion especulativa, al no tratarse de un modelo generativo de texto.

## Capacidades

- Control robotico bimanual en simulacion para la tarea de transferencia de cubo (`AlohaTransferCube-v0`).
- Imitacion de demostraciones humanas y de politicas scripted mediante behaviour cloning.
- Prediccion de acciones continuas a partir de observaciones visuales (ResNet18) y estado del robot.
- Tres variantes de objetivo de entrenamiento (MSE, L1, flow matching) para comparar estabilidad y calidad de politica.
- Multiples semillas para analisis de varianza y reproducibilidad.
- Checkpoints intermedios para estudiar curvas de aprendizaje y sobreajuste.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de behaviour cloning: usar los checkpoints y `metrics.jsonl` para replicar las curvas de perdida publicadas y validar el pipeline del repositorio `github.com/tommyt18/aloha-project`.
- Estudio de ablation de funciones de perdida: comparar MSE, L1 y flow matching con las mismas semillas y datos para medir su efecto en la politica final.
- Analisis de sensibilidad al tamano de cabeza: contrastar H=1 frente a H=32 para evaluar si la capacidad de la MLP importa en esta tarea.
- Comparacion humano vs scripted: entrenar con `aloha_sim_transfer_cube_human` y `aloha_sim_transfer_cube_scripted` y medir diferencias de rendimiento en rollout.
- Punto de partida para fine-tuning en ALOHA: cargar un checkpoint intermedio y continuar el entrenamiento con datos propios o nuevas tareas del simulador.
- Docencia en imitation learning: usar el conjunto como ejemplo didactico de CNN-MLP, flow matching y evaluacion por validacion frente a exito de rollout.
- Baseline en investigacion de robotica: emplear `fmema_scripted_bc_h32_seed0` como referencia de politica scripted-imitada para comparar metodos nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta perdidas de validacion por ejecucion (MSE, L1 o flow matching) y no reporta tasas de exito de rollout, retornos medios ni comparaciones con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; un ResNet18 mas una MLP pequena cabe holgadamente en cualquier GPU consumer (menos de 1 GB en FP32 para los pesos del modelo).
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas RTX 3060, RTX 4090, A100 o H100; el cuello de botella es el simulador, no la politica.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas.
- Opciones de despliegue: PyTorch nativo cargando los `.pt`; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplicables).
- Latencia y throughput estimados: no disponibles; dependen del simulador `gym_aloha` y del hardware, no solo de la politica.
- Almacenamiento: el repo completo ocupa 14,2 GB; para inferencia basta con descargar un unico checkpoint de una ejecucion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tommy1118/aloha-project-checkpoints` | no disponible (ResNet18 + MLP) | no aplica | sin benchmarks publicados | MIT | Hugging Face |
| ACT (Action Chunking Transformer, Zhao et al.) | no disponible | no aplica | referencia en ALOHA | MIT (repo original) | GitHub / paper |
| Diffusion Policy (Chi et al.) | no disponible | no aplica | referencia en manipulacion | MIT | GitHub / paper |
| LeRobot (Hugging Face) | no disponible | no aplica | varía por politica | Apache 2.0 | Hugging Face / GitHub |

La comparacion es cualitativa: los tres alternativos son marcos o metodos de referencia para imitation learning en robotica, mientras que este repositorio es una coleccion concreta de checkpoints de behaviour cloning CNN-MLP sobre una unica tarea. No se dispone de numeros comparables de exito de rollout en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre la tarea `AlohaTransferCube-v0` en simulacion; no generaliza a otras tareas ni al robot real sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingues ni de razonamiento simbolico.
- No hay benchmarks de exito de rollout publicados; la perdida de validacion no es un proxy fiable del rendimiento en tarea.
- En las ejecuciones de flow matching, `best_val.pt` no debe usarse como politica; hay que cargar los pesos `ema`.
- Riesgo de sobreajuste a las demostraciones humanas o scripted segun la ejecucion; no se documentan tecnicas de regularizacion mas alla de la EMA.
- Sesgos conocidos: no documentados; en robotica por imitacion, la politica hereda los sesgos de las demostraciones (por ejemplo, trayectorias scripted poco naturales).
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat de produccion: el repo pesa 14,2 GB por la acumulacion de checkpoints; conviene descargar solo el directorio necesario y verificar `config.json` antes de cargar pesos.
- No se documentan versiones de dependencias, entorno de ejecucion ni procedimiento de evaluacion estandarizado.

## Enlaces

- Hugging Face: https://huggingface.co/Tommy1118/aloha-project-checkpoints
- Repositorio de codigo: https://github.com/tommyt18/aloha-project
- Dataset humano: https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human
- Dataset scripted: https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_scripted
- Entorno: `gym_aloha/AlohaTransferCube-v0` (referencia en el repositorio de codigo)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
