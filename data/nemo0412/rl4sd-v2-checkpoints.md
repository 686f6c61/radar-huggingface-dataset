# Nemo0412/RL4SD-v2-checkpoints

## Resumen

RL4SD v2 — Adaptive Speculative Tree Policy Checkpoints es un conjunto de checkpoints de agentes de aprendizaje por refuerzo (MAPPO) publicados por el usuario Nemo0412. No es un modelo de lenguaje, sino una coleccion de politicas entrenadas para controlar de forma adaptativa el ancho y el tamano del arbol de decodificacion especulativa en el stack RL4SD v2 (Static-KV CUDA-Graphed Draft, Zero-Copy Verify y Zero-Sync Rejection Sampling). Su funcion es decidir, en cada paso de generacion, cuantos tokens candidatos y de que tamano se verifican, con el objetivo de maximizar la velocidad de decodificacion sin degradar la calidad de la salida.

Los checkpoints estan entrenados con Stable-Baselines3 sobre siete combinaciones distintas de modelo objetivo y drafter EAGLE-3: Qwen3-8B, Llama-3.1-8B-Instruct, DeepSeek-R1-Distill-Llama-8B, Vicuna-13B-v1.3, Qwen3-14B, Qwen3-32B y Qwen3-30B-A3B. Todos comparten un espacio de acciones unificado (profundidad 12, top-k 24, 256 tokens totales, con mapas de ancho y tamano predefinidos), lo que permita reutilizar la misma interfaz de evaluacion entre modelos.

El repo ocupa aproximadamente 0,1 GB, tiene 512 descargas y 0 likes, y se publico el 26 de diciembre de 2026. Es relevante para equipos que investigan o despliegan decodificacion especulativa con EAGLE-3 y quieren politicas preentrenadas que adapten el arbol de borradores en funcion del contexto, en lugar de usar hiperparametros fijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de reinforcement learning (MAPPO, Stable-Baselines3) para control de arbol de decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints son archivos .zip de Stable-Baselines3, no pesos de LLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints .zip de Stable-Baselines3 (`ppo_speculative_decoder_controller_step_*.zip`) |

## Arquitectura y entrenamiento

Cada checkpoint es un agente cooperativo MAPPO entrenado con la libreria Stable-Baselines3 que actua como controlador conjunto de ancho y tamano del arbol especulativo. El agente recibe el estado del proceso de decodificacion (no se detalla la composicion exacta de la observacion en la informacion disponible) y selecciona una accion dentro de un espacio unificado: profundidad 12, top-k 24 y 256 tokens totales, con `--width_map 0 8 12 16 20 24 30` y `--size_map 63 95 127 159 191 255`. El entorno de entrenamiento es el stack RL4SD v2, que combina draft con CUDA Graphs sobre KV estatico, verificacion sin copia y rejection sampling sin sincronizacion.

Se publican siete checkpoints, cada uno asociado a un modelo objetivo y a un drafter EAGLE-3 concreto: `q8b` (Qwen3-8B + AngelSlim/Qwen3-8B_eagle3, paso 120000), `llama31_8b` (Llama-3.1-8B-Instruct + yuhuili/EAGLE3-LLaMA3.1-Instruct-8B, paso 80000), `dsr1_8b` (DeepSeek-R1-Distill-Llama-8B + yuhuili/EAGLE3-DeepSeek-R1-Distill-LLaMA-8B, paso 60000), `vicuna13b` (Vicuna-13B-v1.3 + yuhuili/EAGLE3-Vicuna1.3-13B, paso 120000), `q14b` (Qwen3-14B + AngelSlim/Qwen3-14B_eagle3, paso 20000), `q32b` (Qwen3-32B + AngelSlim/Qwen3-32B_eagle3, paso 140000) y `q30a3b` (Qwen3-30B-A3B + AngelSlim/Qwen3-a3B_eagle3, paso 100000). No se especifica el volumen de datos de entrenamiento, la composicion del dataset ni el numero total de pasos de RL.

## Capacidades

- Control adaptativo del arbol de decodificacion especulativa: selecciona ancho y tamano de verificacion por paso.
- Integracion con drafters EAGLE-3 para siete pares modelo-objetivo/drafter distintos.
- Interfaz comun de evaluacion mediante `--use_dyn_joint` y `--joint_model` en el script `eagle.evaluation.gen_ea_answer_qwen3`.
- Compatibilidad con el stack RL4SD v2 (Static-KV CUDA-Graphed Draft, Zero-Copy Verify, Zero-Sync Rejection Sampling).
- Soporte para generacion con temperatura 0.0 en los ejemplos de evaluacion proporcionados.
- No genera texto por si mismo: requiere un modelo base y un drafter EAGLE-3 para funcionar.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento propios.

## Casos de uso

- Aceleracion de inferencia con EAGLE-3 en Qwen3-8B: cargar el checkpoint `q8b` junto al modelo base y al drafter `AngelSlim/Qwen3-8B_eagle3` para adaptar el arbol especulativo por paso y reducir la latencia de generacion en produccion.
- Servicio de chat de baja latencia sobre Llama-3.1-8B-Instruct: usar `llama31_8b` con el drafter EAGLE-3 correspondiente para mantener el throughput en cargas interactivas con temperatura 0.
- Despliegue de modelos de razonamiento destilados: `dsr1_8b` con `--no-system` permite acelerar DeepSeek-R1-Distill-Llama-8B en pipelines de generacion de cadenas de razonamiento.
- Evaluacion comparativa de politicas: aprovechar el espacio de acciones unificado (depth 12, top-k 24, 256 tokens) para comparar el efecto de la politica adaptativa frente a hiperparametros fijos en MT-Bench.
- Integracion en frameworks de serving: los checkpoints se pueden cargar en pipelines que ya usen `eagle.evaluation.gen_ea_answer_qwen3` o el stack RL4SD v2 para reproducir resultados de investigacion.
- Experimentacion academica en RL para sistemas: reutilizar los checkpoints como inicializacion en nuevos entrenamientos MAPPO sobre otros pares modelo/drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica pasos de entrenamiento por checkpoint (20000-140000) y comandos de evaluacion, sin cifras de speedup, aceptacion o calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base y del drafter EAGLE-3 empleados (Qwen3-8B, Llama-3.1-8B, Vicuna-13B, Qwen3-14B, Qwen3-32B, Qwen3-30B-A3B).
- GPU recomendadas: no disponible; el stack RL4SD v2 usa CUDA Graphs y Static-KV, lo que implica ejecucion en GPU NVIDIA, aunque no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: evaluacion mediante `eagle.evaluation.gen_ea_answer_qwen3` del repositorio Nemo0412/RL4SD; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL4SD-v2-checkpoints | Politica RL para decodificacion especulativa | no disponible | no disponible | no disponible | Hugging Face (repo 0,1 GB) |
| EAGLE-3 (drafters referenciados) | Modelos drafter de decodificacion especulativa | no disponible en la informacion | no disponible | no disponible | Hugging Face (AngelSlim, yuhuili) |
| Politicas PPO genericas de Stable-Baselines3 | Agentes RL | no disponible | no disponible | MIT (segun la libreria) | Repositorios publicos |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Los checkpoints estan atados a pares concretos de modelo base y drafter EAGLE-3; no se documenta su transferibilidad a otros modelos.
- La evaluacion depende de scripts del repositorio Nemo0412/RL4SD y de dependencias adicionales (EAGLE, CUDA Graphs, Stable-Baselines3).
- No hay datos de idiomas, contexto ni benchmarks publicados, por lo que no se puede garantizar calidad ni velocidad.
- Repositorio con 0 likes y 512 descargas: sin validacion comunitaria conocida.
- Para `dsr1_8b` el autor indica pasar `--no-system`; omitirlo puede alterar resultados.
- No se han documentado sesgos ni tasas de alucinacion, ya que el artefacto no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/Nemo0412/RL4SD-v2-checkpoints
- Repositorio de codigo: https://github.com/Nemo0412/RL4SD
