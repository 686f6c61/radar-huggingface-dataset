# Sasikanth/qwen2.5-0.5b-first-step-grpo

## Resumen

Este repositorio contiene los pesos resultantes de dos ejecuciones de GRPO (Group Relative Policy Optimization) sobre Qwen/Qwen2.5-0.5B-Instruct en el entorno Harbor "first-step memorization", vinculado al trabajo "How Diffusion Models Memorize" (NeurIPS 2026, arXiv:2509.25705). El autor, Sasikanth, publica el resultado como un "negative result" honesto: ninguno de los dos intentos produjo una mejora medible de recompensa en tareas held-out con un modelo de 0,5B y 60 pasos de optimizacion. Los pesos de este repositorio corresponden al intento 2 (recompensa por componentes con credito parcial).

El modelo no es un modelo nuevo en sentido estricto, sino un fine-tuning de Qwen2.5-0.5B-Instruct (494.032.768 parametros reales segun safetensors) orientado a una habilidad muy concreta: estimar el primer paso de memorizacion en modelos de difusion, lo que requiere aritmetica de coma flotante precisa (divisiones con √ᾱ ≈ 0,07 y operaciones elementales de varios digitos). El valor del artefacto es metodologico: documenta con rigor por que el RL a esta escala no aprende esa habilidad, e incluye controles anti-reward-hacking.

Es relevante ahora como referencia negativa reproducible para quienes disenan entornos de RL y curriculos de razonamiento aritmetico, y como punto de partida para las variantes propuestas por el autor (integracion de calculadora/herramientas, modelo base mayor o curriculo aritmetico previo). No es un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning GRPO sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de aproximadamente 0,5B parametros. Sobre esa base se aplico GRPO mediante TRL, con un entorno Harbor (Sasikanth/first-step-memorization-harbor) que evalua la estimacion del primer paso de memorizacion de un modelo de difusion. El entrenamiento se realizo durante 60 pasos de optimizador en dos configuraciones distintas.

En el intento 1, la recompensa era la puntuacion del verificador sobre la distancia completa ‖x̂−x⋆‖₂/√d (1,0 dentro del 0,1% relativo, 0,25 dentro del 5%). La recompensa de entrenamiento se mantuvo plana en el suelo de formato de 0,05 con `frac_reward_zero_std = 1` en todos los pasos registrados: todas las completaciones puntuaban igual, de modo que GRPO carecia de senal de ventaja intra-grupo. En el intento 2 se reestructuro la recompensa segun la ecuacion 4 del entorno, con credito parcial por componentes (constantes de schedule √ᾱ y √(1−ᾱ) dadas numericamente y recompensa como fraccion de componentes de x̂ dentro de tolerancia, con granularidad 0,25). Este segundo entrenamiento fue estable (loss 0,17, sin colapso, ancla KL con `beta=0,04` tras la deriva del intento 1). No se mencionan decodificacion especulativa, atencion lineal ni otras innovaciones arquitectonicas; la innovacion es el diseno del entorno y de la funcion de recompensa.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-0.5B-Instruct.
- Formato de respuesta aprendido: en el intento 1 el modelo alcanzo una tasa de parseo de 1,0, es decir, produce respuestas con el formato esperado por el verificador.
- Estimacion del primer paso de memorizacion en el entorno de difusion: capacidad objetivo del entrenamiento, no adquirida de forma medible (recompensa held-out 0,013, identica a la base).
- Diversidad de respuestas: se registraron entre 20 y 38 completaciones unicas por evaluacion, sin colapso degenerado tras el ancla KL.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Referencia negativa reproducible en investigacion de RL: sirve para documentar que GRPO a 0,5B y 60 pasos no aprende aritmetica de coma flotante precisa sin calculadora, con controles de reward hacking y pools held-out disjuntos (semillas 123.000 frente a 901.000).
- Diseno de funciones de recompensa: el contraste entre el intento 1 (recompensa plana, `frac_reward_zero_std = 1`) y el intento 2 (credito parcial, loss estable) es un caso practico para estudiar como la granularidad de la recompensa afecta a la senal de ventaja en GRPO.
- Auditoria de entornos Harbor: el repositorio incluye `eval_results.json` con resultados por intento, util para validar pipelines de evaluacion y verificar que el verificador recalcula las referencias desde los parametros de la instancia.
- Baseline para comparaciones con el follow-up SFT: el modelo SFT (Sasikanth/qwen2.5-0.5b-first-step-sft) produjo una mejora pequena; este checkpoint GRPO sirve como control en esa comparacion.
- Estudio de estabilidad del entrenamiento: la deriva observada en el intento 1 y su correccion con ancla KL (`beta=0,04`) son un ejemplo concreto de ajuste de hiperparametros en RL con TRL.
- Pruebas de infraestructura de inferencia: al ser un checkpoint pequeno en safetensors compatible con text-generation-inference y endpoints, puede usarse para validar despliegues de TGI o transformers con modelos de 0,5B antes de escalar.

## Benchmarks y rendimiento

Los unicos datos publicados son las recompensas del entorno, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen en la informacion disponible).

| Metrica | Intento 1 | Intento 2 | Baseline |
|---|---|---|---|
| Recompensa de entrenamiento | Plana en 0,05 (suelo de formato), `frac_reward_zero_std = 1` | Loss 0,17, estable | no aplica |
| Recompensa held-out (tarea principal) | 0,0039 | 0,013 | 0,013 (base) |
| Tarea de transferencia (distancia) | no disponible | 0,0 | no disponible |
| Baseline de respuesta constante | 0,0 | 0,0 | no aplica |
| Tasa de parseo | 1,0 | no disponible | no disponible |
| Completaciones unicas por evaluacion | 20 | 20–38 | no disponible |

Conclusion del autor: no hay evidencia de reward hacking ni de aprendizaje de la aritmetica; el deficit es computacional, no motivacional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 494M parametros en fp16 el peso ocupa aproximadamente 1 GB, y el repo completo pesa 11,9 GB (incluye checkpoints de entrenamiento).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer moderna es suficiente en teoria.
- Cabe en GPU consumer: si, por el tamano del modelo (0,5B), aunque no hay mediciones publicadas en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sasikanth/qwen2.5-0.5b-first-step-grpo | 494M | no disponible | GRPO, 60 pasos, resultado negativo | apache-2.0 | Hugging Face |
| Sasikanth/qwen2.5-0.5b-first-step-sft | no disponible | no disponible | SFT, mejora pequena | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | no disponible en esta ficha | Instruct general | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No supera a su modelo base en la tarea objetivo: recompensa held-out 0,013 frente a 0,013 de la base; transferencia a la tarea de distancia 0,0.
- No aprende la aritmetica de coma flotante requerida; el autor lo atribuye a un deficit computacional a 0,5B sin calculadora.
- No usar en produccion para estimacion de memorizacion ni para calculo numerico: el checkpoint no aporta mejora medible.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen2.5-0.5B-Instruct.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo produce formato correcto sin garantia de correccion aritmetica.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: apache-2.0, uso comercial permitido segun la licencia declarada; verificar las condiciones del modelo base.
- Caveat de produccion: el repositorio pesa 11,9 GB e incluye artefactos de entrenamiento; conviene revisar que ficheros se descargan.
- El resultado negativo esta acotado a 60 pasos de optimizador y a esta configuracion; no demuestra que GRPO no pueda funcionar con otras condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-grpo
- Resultados de evaluacion: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-grpo/blob/main/eval_results.json
- Paper: https://arxiv.org/abs/2509.25705
- Entorno Harbor: https://huggingface.co/datasets/Sasikanth/first-step-memorization-harbor
- Follow-up SFT: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
