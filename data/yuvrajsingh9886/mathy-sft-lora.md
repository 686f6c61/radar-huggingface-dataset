# YuvrajSingh9886/mathy-sft-lora

## Resumen
`YuvrajSingh9886/mathy-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`, orientado a la resolucion de problemas matematicos de aritmetica elemental del conjunto de datos GSM8K. Forma parte del proyecto Mathy, una serie de experimentos de post-entrenamiento de modelos instruct pequenos con etiquetas estructuradas think y answer, ejecutados en Apple Silicon (MPS).

El adaptador ensena al modelo base a emitir una traza de razonamiento paso a paso dentro de etiquetas think y una respuesta final dentro de etiquetas answer, mejorando la precision estricta en GSM8K de 0.0000 (prompting k=0 del modelo base) a 0.1835 sobre el conjunto de test de 1.319 ejemplos. Con 360 millones de parametros y un adaptador de apenas 0,1 GB, es un experimento de referencia para evaluar tecnicas de SFT y LoRA en modelos muy pequenos, mas que un modelo listo para produccion.

Su relevancia radica en que documenta de forma reproducible (recetas, logs, estudio de hiperparametros con Optuna) el comportamiento de LoRA frente a fine-tuning completo en modelos de menos de 1B de parametros, y sirve como inicializacion SFT para experimentos posteriores de GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct) con adaptador LoRA |
| Parametros totales | 360M (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (r=16, alpha=128, dropout=0.05 en todas las capas lineales) aplicado sobre `SmolLM2-360M-Instruct`, un transformer decoder-only de 360 millones de parametros. El entrenamiento se realizo con `SFTTrainer` de TRL en precision bf16 sobre MPS (Apple Silicon), usando el split de entrenamiento de `openai/gsm8k` (7.473 ejemplos) y un esquema de prompts sin demostraciones few-shot (k=0). La tasa de aprendizaje optima (2.607e-4) se obtuvo mediante un estudio de Optuna, con batch efectivo de 2 (bs=1, ga=2), 4 epocas, `max_length=512` y `packing=false`. Se conservo unicamente el checkpoint final, seleccionado por `eval_loss` (0.4247).

La innovacion principal es el formato de salida estructurado: el modelo aprende a emitir una seccion de razonamiento dentro de etiquetas think seguida de la respuesta numerica final dentro de etiquetas answer, lo que permite una evaluacion estricta (extraccion del numero dentro de answer) y flexible (cualquier numero en la salida). El adaptador se reutiliza como inicializacion SFT para el brazo de GRPO con LoRA k=0 de SmolLM2 dentro del mismo proyecto.

## Capacidades
- Generacion de texto y resolucion de problemas matematicos de aritmetica elemental (nivel GSM8K).
- Razonamiento paso a paso estructurado con etiquetas think y answer.
- Cumplimiento del formato de salida en el 96.6% de las generaciones evaluadas.
- Capacidad multilingue limitada al ingles (tag `en`).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta soporte de vision ni audio.
- Capacidad de seguir instrucciones conversacionales heredada del modelo base instruct.

## Casos de uso
- Investigacion academica sobre post-entrenamiento: sirve como punto de partida reproducible para comparar LoRA frente a fine-tuning completo en modelos de 360M, con recetas, logs y estudio de hiperparametros publicados.
- Evaluacion de formatos estructurados: permite medir la adherencia a etiquetas think y answer en modelos pequenos, util para disenar esquemas de extraccion en pipelines de evaluacion.
- Inicializacion para RL (GRPO): el adaptador se emplea como punto de partida SFT en experimentos de refuerzo sobre SmolLM2, reduciendo el coste de arranque de dichos experimentos.
- Prototipado de tutores de matematicas elementales: con 360M de parametros puede ejecutarse en portatiles o dispositivos con poca memoria para demostraciones de resolucion de problemas aritmeticos con traza de razonamiento.
- Generacion de datos sinteticos de razonamiento matematico: el formato de salida permite generar trazas etiquetadas para aumentar conjuntos de entrenamiento en tareas similares a GSM8K.
- Benchmarking de eficiencia en Apple Silicon: el flujo completo (entrenamiento y evaluacion en MPS con bf16) sirve como referencia para medir tiempos y consumo en hardware de consumo.

## Benchmarks y rendimiento

Evaluacion en GSM8K test (n=1319, greedy, 3 semillas {7, 42, 1234}, `max_gen_toks=1024`, float16 en MPS):

| Metrica | Valor |
|---|---|
| strict (exact_match dentro de answer) | 0.1835 ± 0.0000 |
| flex (cualquier numero en la salida) | 0.1835 ± 0.0000 |
| Etiquetas correctas (think y answer cerradas) | 96.6 ± 0.0% |
| eval_loss | 0.4247 |

Comparativa dentro del proyecto Mathy (SmolLM2-360M-Instruct, GSM8K strict):

| Modelo | Tipo | k | strict | flex | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| mathy-smollm2-sft-k0 | Full-FT | 0 | 0.1653 | 0.1653 | 97.4% |
| mathy-smollm2-sft-k1 | Full-FT | 1 | 0.1825 | 0.1825 | 99.2% |
| mathy-smollm2-sft-k3 | Full-FT | 3 | 0.166 | no disponible | 99.6% |
| mathy-smollm2-sft-lora-k0 (este modelo) | LoRA | 0 | 0.1835 | 0.1835 | 96.6% |
| mathy-smollm2-sft-lora-k1 | LoRA | 1 | 0.1676 | 0.1676 | 99.0% |
| mathy-smollm2-sft-lora-k3 | LoRA | 3 | 0.1706 | 0.1706 | 99.9% |
| SmolLM2-360M-Instruct base (prompting k=0) | base | 0 | 0.0000 | 0.0819 | 0.0% |
| SmolLM2-360M-Instruct base (prompting k=5) | base | 5 | 0.0882 | 0.0917 | 92.6% |

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en float16 para el modelo base de 360M mas el adaptador de 0,1 GB; aproximadamente 0,5-0,7 GB en cuantizacion de 4 bits (estimacion, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en Apple Silicon (MPS), lo que indica que cabe en hardware de consumo.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria unificada en Apple Silicon.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); llama.cpp, Ollama, vLLM o TGI no estan documentados para este adaptador, aunque seria posible fusionar el adaptador con el modelo base para usar dichos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-smollm2-sft-lora-k0 (este) | 360M + LoRA | no disponible | 0.1835 | apache-2.0 | Hugging Face (0 descargas) |
| mathy-smollm2-sft-k0 (Full-FT) | 360M | no disponible | 0.1653 | apache-2.0 | Hugging Face |
| mathy-gemma-sft-k1 (Gemma-3-270m-it) | 270M | no disponible | 0.1064 | no disponible | Hugging Face |
| SmolLM2-360M-Instruct (base) | 360M | no disponible | 0.0000 (k=0) / 0.0882 (k=5) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Precision muy baja en GSM8K (18,35% estricto): no es adecuado para uso en produccion como resolutor matematico.
- Entrenado exclusivamente en ingles y en el dominio de GSM8K; el rendimiento fuera de ese dominio no esta evaluado.
- Riesgo alto de alucinacion en problemas fuera de distribucion y de fallos en el formato de etiquetas (3,4% de salidas sin etiquetas correctas).
- Al ser un adaptador LoRA, requiere cargar el modelo base `SmolLM2-360M-Instruct` y la libreria PEFT; no es un checkpoint autonomo.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo tiene 0 descargas y 0 likes, sin validacion externa.
- El autor advierte que se re-ejecuto con `packing=false` y `eff_bs=2` para igualar a los brazos hermanos, lo que puede afectar la comparabilidad con otras recetas.
- No hay informacion sobre sesgos, contexto maximo efectivo ni comportamiento en conversaciones multi-turno.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset y logs del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/smollm2-lora-k0
- Estudio Optuna: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-lora-k0
- Trackio charts y DB: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft-lora
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG en GitHub: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
