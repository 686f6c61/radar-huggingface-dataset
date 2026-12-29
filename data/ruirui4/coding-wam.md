# ruirui4/Coding-WAM

## Resumen

Coding-WAM es una familia de dos modelos world-action (WAM) para robótica publicados por el usuario ruirui4 y asociados al paper *Code2World2Action: Code-Guided World Action Models* (arXiv:2612.42338). Ambos derivan del checkpoint preentrenado `robbyant-research/zero-wam-pretrain` (Zero-WAM) y se han afinado sobre episodios del simulador RoboTwin 2.0 con el objetivo de actuar como políticas robóticas zero-shot: dado el estado de la escena y una instrucción de tarea, generan la secuencia de acciones del manipulador.

Los dos modelos se diferencian únicamente en el vídeo de referencia con el que se empareja cada episodio durante el ajuste: `robotwin-twin/` usa un vídeo gemelo (el gemelo digital del propio robot ejecutando la tarea en la escena del episodio) y `robotwin-human-baseline/` usa el vídeo humano de la tarea del release de Zero-WAM. El modelo con vídeo gemelo alcanza un 61,6 % de éxito medio en las siete tareas no vistas de RoboTwin 2.0, frente al 54,6 % de la línea base con vídeo humano.

Es relevante porque demuestra que la referencia visual usada para condicionar el modelo (vídeo gemelo generado por código frente a vídeo humano) mejora de forma medible la generalización a tareas no vistas con el mismo presupuesto de entrenamiento (16.080 pasos). El repositorio ocupa 59,9 GB, se distribuye en formato safetensors con estructura de `diffusers` (transformer, text encoder, tokenizer y VAE) y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (difusión, formato `diffusers`: transformer + text encoder + tokenizer + VAE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenamiento con lenguaje desactivado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout `diffusers`: `transformer/`, `text_encoder/`, `tokenizer/`, `vae/`) |

## Arquitectura y entrenamiento

Coding-WAM reutiliza la arquitectura de Zero-WAM: es un world-action model implementado sobre `diffusers` que combina un transformer de difusión, un codificador de texto con su tokenizer y un VAE. En cada una de las dos carpetas (`robotwin-twin/` y `robotwin-human-baseline/`) solo cambian los pesos del transformer; `text_encoder/`, `tokenizer/` y `vae/` son copias sin modificar de `robbyant-research/zero-wam-pretrain`. El modelo recibe como condicionamiento la instrucción/escena junto con un vídeo de referencia y produce la acción del robot para la tarea.

El ajuste fino parte del checkpoint preentrenado de Zero-WAM y emplea 4.109 episodios de un experto programado sobre 42 tareas de entrenamiento de RoboTwin, con el lenguaje desactivado. Para el modelo twin, cada episodio se empareja con su vídeo gemelo hindsight (el robot llevando a cabo la tarea en la escena del episodio); para el modelo human, con un vídeo humano de la misma tarea del release de Zero-WAM. Ambos modelos se entrenan durante 16.080 pasos y las siete tareas de evaluación nunca se usan para entrenar. Los datos de entrenamiento son episodios simulados (scripted expert) en RoboTwin 2.0; no se documenta el número de tokens ni el detalle del proceso de RLHF/DPO (no disponible).

## Capacidades

- Generación de acciones robóticas como política zero-shot en tareas de manipulación de RoboTwin 2.0.
- Condicionamiento por vídeo de referencia: distingue entre vídeo gemelo (digital twin del robot) y vídeo humano en los dos checkpoints.
- Manipulación de objetos en escena: colocar objetos, abrir microondas, apilar bloques, sellar, mover una grapadora, etc. (tareas evaluadas).
- Inferencia sobre escenas no vistas durante el entrenamiento (generalización zero-shot).
- No se documenta soporte de tool calling ni de agentes de varios pasos.
- No se documentan capacidades multilingües; el ajuste se hace con el lenguaje desactivado.
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de políticas zero-shot en RoboTwin 2.0: comparar el éxito de Coding-WAM frente a la línea base de vídeo humano en tareas retenidas (control de regresión sobre benchmarks).
- Generación de vídeos gemelos para condicionamiento: usar el dataset `ruirui4/Coding-WAM` (vídeos twin de las escenas de evaluación) para emparejar episodios con su referencia visual.
- Investigación sobre condicionamiento visual en world-action models: estudiar el efecto de cambiar el vídeo de referencia (twin vs. humano) con presupuesto de entrenamiento idéntico (16.080 pasos).
- Prototipado de aprendizaje por imitación en simulación: afinar o reentrenar sobre episodios de RoboTwin con el pipeline de Zero-WAM y la patch del repositorio Coding-WAM.
- Transferencia de tareas de manipulación en entornos digital twin: generar gemelos digitales de la escena para emparejar episodios y validar la mejora en tareas no vistas.
- Reproducción de resultados de paper: ejecutar `scripts/run_eval.sh twin|human <tarea>` con las instrucciones del repositorio para verificar la tabla de resultados.

## Benchmarks y rendimiento

Tasas de éxito zero-shot (%) en las siete tareas no vistas de RoboTwin 2.0 (200 episodios por tarea; ± es desviación estándar sobre semillas de escena):

| Tarea | Zero-WAM† (vídeo humano) | Coding-WAM (vídeo gemelo) |
|---|---:|---:|
| Colocar objeto en la báscula | 39,00 ± 7,14 | **59,00 ± 3,83** |
| Sellar | 70,50 ± 4,32 | **82,50 ± 3,69** |
| Abrir microondas | 37,50 ± 4,58 | **50,50 ± 4,26** |
| Mover grapadora a la almohadilla | 85,50 ± 3,12 | **91,50 ± 2,64** |
| Colocar pan en la cesta | 47,50 ± 6,32 | **54,00 ± 5,10** |
| Colocar vaso vacío | **92,50 ± 3,15** | 84,50 ± 3,87 |
| Apilar tres bloques | 9,50 ± 2,35 | 9,50 ± 2,66 |
| **Media** | 54,57 ± 1,78 | **61,64 ± 1,44** |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no consta el número de parámetros ni cuantizaciones publicadas; el repo pesa 59,9 GB, con dos checkpoints de unos 74 GB combinados según la model card).
- GPU recomendadas: no disponible en la documentación; por el tamaño del repo y la arquitectura de difusión se intuye necesidad de GPU con suficiente VRAM para cargar el transformer, VAE y text encoder, pero no se especifica modelo concreto.
- ¿Cabe en GPU consumer? No disponible.
- Opciones de despliegue: evaluación con el pipeline de Zero-WAM y la patch del repositorio Coding-WAM; formato `diffusers` (compatible con pipelines de difusión de Hugging Face). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Origen | Referencia usada en el ajuste | Éxito medio RoboTwin 2.0 (7 tareas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Coding-WAM (twin) | ruirui4 | Vídeo gemelo | **61,64 %** | Apache 2.0 | HF `ruirui4/Coding-WAM` |
| Zero-WAM† (human baseline) | robbyant-research | Vídeo humano | 54,57 % | Apache 2.0 | HF `ruirui4/Coding-WAM`, release de Zero-WAM |
| Zero-WAM (preentrenado) | robbyant-research | — | no disponible en esta ficha | Apache 2.0 | HF `robbyant-research/zero-wam-pretrain` |

No se han encontrado otros world-action models comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al tratarse de un modelo entrenado en simulación (RoboTwin), la generalización a dominios reales no está demostrada.
- Riesgo de alucinación: no aplica como en LLM, pero las políticas pueden fallar en tareas no vistas (por ejemplo, "Apilar tres bloques" queda en 9,50 % para ambos modelos).
- Limitaciones de contexto o idioma: el lenguaje está desactivado durante el ajuste; no consta ventana de contexto ni idiomas soportados.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Zero-WAM, cuyos términos conviene revisar; el baseline usa vídeos humanos del release de Zero-WAM.
- Caveats para producción: el repo pesa 59,9 GB, requiere descargar también el dataset de vídeos twin; la evaluación solo se ha publicado en simulación RoboTwin 2.0; no hay datos públicos de latencia, throughput ni VRAM mínima.
- El modelo gemelo depende de disponer de vídeos gemelos coerentes con la escena; sin ellos, los resultados pueden degradarse respecto al baseline.

## Enlaces

- Hugging Face: https://huggingface.co/ruirui4/Coding-WAM
- Paper: https://arxiv.org/abs/2612.42338
- Página del proyecto: https://bwr-hhh.github.io/Coding-WAM/
- Código: https://github.com/BWR-hhh/Coding-WAM
- Dataset de vídeos twin: https://huggingface.co/datasets/ruirui4/Coding-WAM
- Zero-WAM (código): https://github.com/robbyant-research/Zero-WAM
- Zero-WAM (checkpoint base): https://huggingface.co/robbyant-research/zero-wam-pretrain
