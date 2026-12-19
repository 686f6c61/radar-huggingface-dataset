# Suzally/Not-All-Teachers-Are-Reachable

## Resumen

Not-All-Teachers-Are-Reachable es un repositorio de investigacion publicado por Suzally (autoria del articulo: Mohan Jing, Yue Yang, Kaili Zhang, Bo Tang, Tao Liu y Weiqing Li) que acompana al paper "Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation" (arXiv:2612.11322). No es un modelo unico, sino una coleccion de 13 checkpoints derivados de Qwen3 (1.7B, 4B y 8B) mas dos conjuntos de datos de entrenamiento, orientados a estudiar la "alcanzabilidad" de profesores en destilacion on-policy (OPD) desde una perspectiva de geometria de la informacion.

El repositorio incluye profesores de matematicas entrenados con GRPO, estudiantes de 1.7B destilados de profesores de distinto tamano, estudiantes con mezcla geometrica de distribuciones pre-RL y RL, y estudiantes multi-profesor (4B) que combinan profesores de matematicas y codigo mediante rutado por dominio o mezcla de probabilidades. La relevancia actual radica en que proporciona pesos y datos reproducibles para investigar cuando un estudiante puede o no alcanzar la distribucion de un profesor mas capaz, un problema central en destilacion de modelos de razonamiento.

El modelo base es Qwen3, con arquitectura transformer, licencia Apache 2.0 y pesos en safetensors para la libreria transformers. El repositorio ocupa 127 GB en total, aunque cada checkpoint individual corresponde al tamano de su variante Qwen3 (1.7B, 4B u 8B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base) |
| Parametros totales | 1.7B, 4B y 8B segun checkpoint |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (licencia de Qwen3) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 127 GB (13 checkpoints + datos) |

## Arquitectura y entrenamiento

Los checkpoints parten de Qwen3 en tres escalas (1.7B, 4B y 8B). El entrenamiento combina dos fases: primero, profesores de matematicas ajustados con GRPO sobre DAPO-Math-17k (17.398 prompts, 1 epoca, batch global 256, 8 rollouts por prompt, AdamW, LR constante 1e-6, weight decay 0.1, gradient clipping 1.0, temperatura 1.0, top-k 20, top-p 1.0, maximo 10.240 tokens de completion y 12.288 de secuencia, semilla 42). Los profesores provienen del paso 543 en 1.7B y 4B, y del paso 449 en 8B.

La segunda fase es destilacion on-policy (OPD) con distintas configuraciones: destilacion single-teacher (1.7B desde profesores de 1.7B, 4B u 8B, paso 362), mezcla geometrica (objetivo de entrenamiento = mezcla geometrica de las distribuciones pre-RL y RL del mismo tamano con peso lambda 1.2, pasos 362), y multi-teacher (4B, paso 181) con MOPD/ExOPD (rutado por dominio) y GeoMix/ProbMix (combinacion sin rutado de profesores de matematicas y codigo). En OPD single-teacher y geometrico: batch global 48, 1 rollout por prompt; en multi-teacher: batch global 192, 1 rollout por prompt, Adam con betas (0.9, 0.95), epsilon 1e-8 y sin warmup. La innovacion tecnica destacable es el analisis desde una variedad estadistica (statistical manifold) de la alcanzabilidad de profesores, con 13 checkpoints y dos splits de datos (matematicas y codigo, 17.398 prompts cada uno; codigo extraido de CodeContests, TACO, APPS y Codeforces con tests ejecutables).

## Capacidades

- Generacion de texto en ingles.
- Razonamiento matematico reforzado mediante GRPO y destilacion on-policy.
- Generacion y resolucion de problemas de codigo con tests ejecutables (split de codigo).
- Destilacion multi-profesor con rutado por dominio (matematicas vs. codigo) en los checkpoints 4B MOPD/ExOPD.
- Mezcla de distribuciones de profesores (GeoMix, ProbMix) y mezcla geometrica pre-RL/RL (lambda 1.2).
- Compatible con endpoints (tag endpoints_compatible) y con la libreria transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion on-policy: los 13 checkpoints permiten reproducir y comparar single-teacher, mezcla geometrica y multi-teacher para estudiar cuando un estudiante de 1.7B puede alcanzar a un profesor de 8B; es el proposito principal del repositorio.
- Analisis de geometria de la informacion en LLM: los pesos y datos permiten medir distancias entre distribuciones de profesores y estudiantes en la variedad estadistica, util para papers de teoria de destilacion.
- Entrenamiento de modelos de razonamiento matematico: los profesores GRPO (1.7B, 4B, 8B) sirven como referencia o punto de partida para experimentos de RL con DAPO-Math-17k.
- Generacion de codigo con verificacion: el split de codigo con tests ejecutables (CodeContests, TACO, APPS, Codeforces) permite evaluar y entrenar modelos en tareas de programacion competitiva.
- Rutado por dominio en produccion experimental: los checkpoints 4B MOPD/ExOPD demuestran como enrutar prompts de matematicas y codigo a profesores especializados sin un modelo unico.
- Reproduccion de experimentos de RL: los datos en JSONL listos para GRPO y los hiperparametros documentados permiten replicar los entrenamientos con transformers y frameworks de RL.
- Estudio de mezcla de distribuciones: GeoMix y ProbMix ofrecen checkpoints para comparar estrategias de combinacion de profesores en un mismo estudiante de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; orientativamente, un checkpoint de 1.7B en bf16 requiere ~3.4 GB de pesos, uno de 4B ~8 GB y uno de 8B ~16 GB, mas overhead de KV cache (estimacion estandar, no confirmada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: los checkpoints de 1.7B y 4B son aptos para GPUs consumer de 8-16 GB en bf16 o cuantizados; el de 8B requiere ~16 GB en bf16 o cuantizacion para GPUs de 12-16 GB (estimacion, no confirmada).
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Not-All-Teachers-Are-Reachable (este repo) | 1.7B, 4B, 8B | No disponible | Destilacion OPD multi-profesor sobre Qwen3 | Apache 2.0 | Hugging Face (13 checkpoints + datos) |
| Qwen3-1.7B / 4B / 8B (base) | 1.7B, 4B, 8B | No disponible | Modelos base generales | Apache 2.0 | Hugging Face |
| Profesores GRPO de matematicas (incluidos en el repo) | 1.7B, 4B, 8B | No disponible | RL con GRPO sobre DAPO-Math-17k | Apache 2.0 | Hugging Face (carpeta rl-models) |

La comparativa se limita al ecosistema Qwen3 porque no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenados sobre datos de matematicas y codigo en ingles, el sesgo de dominio y de idioma es previsible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos de razonamiento matematico y codigo pueden producir soluciones plausibles pero incorrectas.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 (licencia de Qwen3); los datos de matematicas y codigo (DAPO-Math-17k, CodeContests, TACO, APPS, Codeforces) tienen sus propios terminos que deben respetarse.
- Caveats para produccion: se trata de checkpoints de investigacion (pasos 181, 362, 449 y 543), no de modelos finales afinados para produccion; el repositorio de 127 GB agrupa 13 checkpoints, por lo que hay que descargar solo la carpeta necesaria; no hay benchmarks publicados que permitan validar calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Suzally/Not-All-Teachers-Are-Reachable
- Paper (arXiv): https://arxiv.org/abs/2612.11322
- Codigo (GitHub): https://github.com/Jmh0527/Not-All-Teachers-Are-Reachable
- Carpeta de datos: https://huggingface.co/Suzally/Not-All-Teachers-Are-Reachable/tree/main/data
- Carpeta rl-models: https://huggingface.co/Suzally/Not-All-Teachers-Are-Reachable/tree/main/rl-models
- Carpeta single-teacher: https://huggingface.co/Suzally/Not-All-Teachers-Are-Reachable/tree/main/single-teacher
- Carpeta geometric-mixed-teachers: https://huggingface.co/Suzally/Not-All-Teachers-Are-Reachable/tree/main/geometric-mixed-teachers
- Carpeta multi-teacher: https://huggingface.co/Suzally/Not-All-Teachers-Are-Reachable/tree/main/multi-teacher
- Licencia Qwen3: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
