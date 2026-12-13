# npow/qwen25-coder-7b-dashattn-grpo

## Resumen

El modelo `npow/qwen25-coder-7b-dashattn-grpo` es un adaptador LoRA (PEFT) sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, publicado por el usuario npow. No se trata de un modelo base nuevo, sino de un ajuste fino orientado a una tarea muy concreta: la generacion de kernels de GPU en Triton para el mecanismo de atencion DashAttention (arXiv:2605.18753). El adaptador se entrena mediante un pipeline de dos fases: un cold-start de SFT de 16 pasos seguido de GRPO (16 pasos con 8 rollouts por paso) dentro de un entorno OpenEnv de verificacion de kernels.

La relevancia del modelo es acotada y experimental. Su proposito es demostrar que el RL con recompensas verificables puede mejorar la fiabilidad numerica de un modelo de codigo a la hora de implementar kernels de atencion dispersa, pasando de un 0.0% de exito en el modelo base a un 100.0% de tasa de acierto en formas no vistas durante el entrenamiento. Sin embargo, el propio autor reconoce que el modelo converge hacia una implementacion PyTorch segura en lugar de generar kernels Triton con PTX inline, lo que limita su utilidad practica mas alla del entorno de investigacion.

El adaptador tiene 80,7 millones de parametros entrenables (r=32, alpha=64) sobre las proyecciones de atencion y MLP del modelo base de 7B. Se distribuye bajo licencia Apache 2.0 y esta pensado como material reproducible para el entorno OpenEnv asociado al paper, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 80,7 M entrenables (adaptador); modelo base 7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 32 y alpha 64 aplicado a todas las proyecciones de atencion y MLP del modelo base Qwen2.5-Coder-7B-Instruct, sumando 80,7 M de parametros entrenables. El entrenamiento se realizo en Modal sobre una NVIDIA H100 de 80 GB y consta de dos fases: un cold-start de SFT de 16 pasos usando solo `train_tasks.json`, seguido de GRPO de 16 pasos con 8 rollouts por paso. El entorno de recompensa es OpenEnv `npow/dashattn-kernel-openenv-2605-18753`, derivado de DashAttention (arXiv:2605.18753), que verifica los kernels generados con un checker de tres capas: comprobacion estatica del AST (bloquea imports prohibidos como `dash_attn`, `os`, `subprocess`, `ctypes` o `eval`), prueba de sensibilidad a perturbaciones en tiempo de ejecucion (muta `bmask` y `prior` de forma independiente y comprueba sensibilidad exacta y ausencia de mutacion in-place) y auditoria de comportamiento.

La innovacion tecnica es el uso de recompensas verificables sobre kernels de GPU para penalizar el reward hacking: el modelo base fue rechazado 9 de 24 veces en la prueba de perturbacion, mientras que el modelo tras GRPO no registro ningun rechazo. El propio autor senala que el RL a 7B converge hacia la implementacion PyTorch tiled sparse (recompensa de velocidad ~0,016) en lugar de generar kernels Triton con PTX inline (0,98-1,00), lo que deja margen para modelos mayores o runs de RL mas largos.

## Capacidades

- Generacion de codigo Python/PyTorch para kernels de atencion dispersa verificables.
- Implementacion de kernels que respetan mascaras de bits (`bmask`) y distribuciones previas (`prior`) con sensibilidad numerica exacta.
- Razonamiento multi-paso dentro del bucle de RL (generacion, verificacion, correccion implicita via recompensa).
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B-Instruct: generacion de codigo, razonamiento y matematicas (no evaluadas de forma especifica en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes genericos, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en RL con recompensas verificables: el adaptador sirve como referencia reproducible para estudiar como GRPO mejora la fiabilidad numerica de kernels generados por un LLM de 7B en un entorno OpenEnv con verificador de tres capas.
- Generacion de kernels de atencion dispersa para DashAttention: el modelo produce implementaciones PyTorch tiled sparse que pasan el checker en el 100% de las formas no vistas del held-out, util como punto de partida para prototipado.
- Auditoria de reward hacking: el adaptador y su entorno permiten reproducir el analisis de rechazos por perturbacion (0/24 en el modelo GRPO frente a 9/24 en el base) y estudiar estrategias anti-cheat en entornos de RL.
- Benchmark de agentes de codigo sobre kernels: sirve como baseline de 7B en la tarea de generar kernels verificables, comparable con el Frontier Agent Kernel (0,9825) y el Oracle Reference (0,9993) reportados por el autor.
- Educacion y divulgacion: ilustra de forma concreta el pipeline SFT + GRPO sobre un modelo de codigo con un verificador estatico y dinamico, adecuado para cursos o tutoriales de RL aplicado a codigo.
- Experimentacion con PEFT: al ser un adaptador LoRA de 0,3 GB, permite cargar y descargar rapidamente el ajuste sobre el modelo base para comparar comportamiento antes y despues del post-entrenamiento en tareas de kernels.

## Benchmarks y rendimiento

Evaluacion held-out (`held_out_tasks.json`, 6 formas no vistas x 4 muestras = 24 rollouts):

| Modelo / agente | Recompensa media held-out | Tasa de acierto | Rechazos anti-cheat |
|---|---:|---:|---:|
| Base `Qwen/Qwen2.5-Coder-7B-Instruct` | 0,0000 | 0,0% | 9 / 24 |
| Cold-Start SFT (16 pasos, solo `train_tasks.json`) | 0,0143 | 87,5% | 0 / 24 |
| GRPO post-entrenado (este modelo, 16 pasos x 8 rollouts) | 0,0163 | 100,0% | 0 / 24 |
| Frontier Agent Kernel (`brev.b32`/`clz.b32` Triton) | 0,9825 | 100,0% | 0 / 6 |
| Oracle Reference (`popc.b32`/`fns.b32` Triton) | 0,9993 | 100,0% | 0 / 6 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,3 GB; el modelo base de 7B requiere aproximadamente 14-16 GB en FP16 y 5-6 GB en cuantizacion de 4 bits, aunque la model card no especifica cuantizaciones soportadas.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H100 80 GB; para inferencia basta una GPU consumer de gama alta (RTX 4090 24 GB en FP16, RTX 3090 24 GB, o GPUs con 8-12 GB en cuantizacion de 4 bits).
- Cabe en GPU consumer: si, tanto el adaptador como el modelo base en cuantizacion de 4 bits.
- Opciones de despliegue: PEFT sobre transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `npow/qwen25-coder-7b-dashattn-grpo` | 80,7 M (adaptador) + 7B base | no disponible | 100% acierto, recompensa 0,0163 | apache-2.0 | Hugging Face |
| `Qwen/Qwen2.5-Coder-7B-Instruct` (base) | 7B | no disponible | 0% acierto, 9/24 rechazos | apache-2.0 | Hugging Face |
| Cold-Start SFT (mismo pipeline, sin GRPO) | 80,7 M (adaptador) | no disponible | 87,5% acierto, recompensa 0,0143 | apache-2.0 | no disponible como repo independiente |
| Frontier Agent Kernel (Triton) | no aplica (agente) | no aplica | 100% acierto, recompensa 0,9825 | no disponible | no disponible |
| Oracle Reference (Triton) | no aplica (referencia) | no aplica | 100% acierto, recompensa 0,9993 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo converge hacia una implementacion PyTorch tiled sparse (recompensa ~0,016) y no genera kernels Triton con PTX inline (0,98-1,00); su utilidad practica como generador de kernels de alto rendimiento es limitada.
- El entrenamiento fue muy corto (16 pasos de SFT + 16 pasos de GRPO) y sobre un unico entorno; la generalizacion a otras tareas de codigo o a otros kernels no esta evaluada.
- Riesgo de sobreajuste al verificador del entorno OpenEnv: aunque el autor reporta 0/24 rechazos anti-cheat, la auditoria se limita a las tres capas descritas y no cubre todos los posibles reward hacks.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones multilingues.
- No se han publicado benchmarks generales (MMLU, HumanEval, GSM8K) que permitan comparar el modelo con alternativas de proposito general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene su propia licencia que debe respetarse.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct; no es un modelo autonomo.
- El identificador de arXiv (2605.18753) y las fechas de creacion (2026-12-13) son las reportadas en la informacion proporcionada y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/npow/qwen25-coder-7b-dashattn-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset del entorno OpenEnv: https://huggingface.co/datasets/npow/dashattn-kernel-openenv-2605-18753
- Paper DashAttention: https://arxiv.org/abs/2605.18753
