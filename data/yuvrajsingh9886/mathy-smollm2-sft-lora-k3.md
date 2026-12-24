# YuvrajSingh9886/mathy-smollm2-sft-lora-k3

## Resumen

`mathy-smollm2-sft-lora-k3` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`, desarrollado por YuvrajSingh9886 dentro del proyecto Mathy. El objetivo es especializar un modelo instructivo muy pequeno (360 millones de parametros) en la resolucion de problemas matematicos de primaria del dataset GSM8K, forzando una salida estructurada con etiquetas `reasoning` y `answer`.

El adaptador se entrena con LoRA (`r=16`, `alpha=128`, `dropout=0.05` en todas las capas lineales) y TRL `SFTTrainer` sobre Apple Silicon (MPS) en precision `bf16`, con 3 demostraciones few-shot en los prompts de entrenamiento (`fewshot_seed=7`). Es relevante porque demuestra que un adaptador pequeno puede elevar la precision exacta en GSM8K de un modelo de 360M de casi 0% estricto sin ajuste a un 17,06% estricto, manteniendo un 99,9% de cumplimiento del formato de etiquetas.

El modelo se distribuye como un repositorio de adaptador PEFT (safetensors) y requiere cargar primero el modelo base. Su licencia es Apache 2.0 y el idioma de entrenamiento y evaluacion es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 360M en el modelo base; rango LoRA `r=16` sobre todas las capas lineales (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; `max_length` de entrenamiento: 2048 |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; las cuantizaciones del base dependen de SmolLM2-360M-Instruct) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el base `HuggingFaceTB/SmolLM2-360M-Instruct` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `SmolLM2-360M-Instruct`, un transformer decoder-only de 360 millones de parametros. El ajuste se realiza con LoRA (`r=16`, `alpha=128`, `dropout=0.05` en todas las capas lineales) mediante TRL `SFTTrainer` en MPS con `bf16`. Los hiperparametros destacados son: tasa de aprendizaje `2.607e-4` (seleccionada por Optuna), tamano de batch efectivo 2 (`bs=1, ga=2`), 4 epocas, `max_length=2048` y `packing=false`. El checkpoint final se selecciona por `eval_loss` y solo se publica el `final/` (sin checkpoints intermedios).

El dataset de entrenamiento es `openai/gsm8k` (7.473 ejemplos de entrenamiento y 1.319 de test), con 3 demostraciones few-shot incorporadas a los prompts de entrenamiento (`fewshot_seed=7`). El formato objetivo de salida es `reasoning` ... `answer`, y el adaptador se evalua con un harness personalizado de `lm-eval` para GSM8K (`max_gen_toks=1024`, `batch_size=32`, `float16` en MPS). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con foco en resolucion de problemas matematicos de aritmetica y razonamiento paso a paso.
- Salida estructurada obligatoria en dos bloques: etiquetas `reasoning` para el desarrollo y etiquetas `answer` para el resultado final.
- Razonamiento de multiples pasos dentro de un unico turno, con cadenas de hasta 1024 tokens generados en evaluacion.
- Cumplimiento de formato muy alto: 99,9% ± 0,1% de respuestas con ambas etiquetas correctamente cerradas.
- Integracion con el chat template de SmolLM2-360M-Instruct (mensajes de sistema, usuario y asistente).
- No se reportan capacidades de tool calling, vision, audio, agentes ni multilingues.

## Casos de uso

- Resolucion de problemas aritmeticos de primaria en produccion educativa: el modelo recibe un enunciado en ingles y devuelve el desarrollo y la respuesta numerica en formato parseable, lo que permite extraer el resultado automaticamente mediante las etiquetas `answer`.
- Generacion de datos sinteticos de razonamiento matematico: sirve para producir pares enunciado-solucion con formato consistente que alimenten otros modelos o datasets, aprovechando el 99,9% de cumplimiento de etiquetas.
- Componente de evaluacion de pipelines NLP: al ser un adaptador pequeno y aislado, permite medir el efecto del SFT y del numero de ejemplos few-shot sobre un modelo base de 360M, tanto en precision estricta como flexible.
- Prototipado en hardware de bajo consumo: el modelo base de 360M y un adaptador LoRA pequeno caben en GPU de consumo y en portatiles con Apple Silicon (donde se entreno), facilitando demos locales.
- Filtrado y verificacion de enunciados GSM8K: el modelo puede validar si una pregunta esta bien planteada y generar una solucion candidata que luego se contrasta con la etiqueta de referencia.
- Investigacion sobre formatos de razonamiento: el formato `reasoning`/`answer` permite estudiar hasta que punto un modelo pequeno puede seguir cadenas de pensamiento estructuradas y donde falla (precision estricta del 17%).
- Generacion de respuestas explicadas para tutores automaticos: el bloque de razonamiento sirve como explicacion intermedia a mostrar al estudiante, aunque requiere revision por la precision limitada.

## Benchmarks y rendimiento

GSM8K test, `n=1319`, decodificacion greedy, 3 semillas `{7, 42, 1234}`, evaluado con un harness propio de `lm-eval` (`max_gen_toks=1024`, `batch_size=32`, `float16` en MPS).

| Metrica | Valor |
|---|---|
| `exact_match,strict-match` (valor dentro de `answer`) | 0,1706 ± 0,0023 |
| `exact_match,flexible-extract` (cualquier numero) | 0,1706 ± 0,0023 |
| Etiquetas correctas (`reasoning` y `answer` cerradas) | 99,9% ± 0,1% |

Comparativa interna del proyecto Mathy sobre SmolLM2-360M-Instruct:

| Modelo | Tipo | k | Strict | Flex | Etiquetas |
|---|---|---|---|---|---|
| `mathy-smollm2-sft-k0` | Full-FT | 0 | 0,1653 | 0,1653 | 97,4% |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0,1825 | 0,1825 | 99,2% |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0,1660 | no disponible | 99,6% |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0,1835 | 0,1835 | 96,6% |
| `mathy-smollm2-sft-lora-k1` | LoRA | 1 | 0,1676 | 0,1676 | 99,0% |
| `mathy-smollm2-sft-lora-k3` (este) | LoRA | 3 | 0,1706 | 0,1706 | 99,9% |

Referencia del base `SmolLM2-360M-Instruct` sin ajuste: k=0 da strict 0,0000 y flex 0,0819 (0% de etiquetas correctas); k=5 da strict 0,0882 ± 0,0134 y flex 0,0917 ± 0,0157 (92,6% ± 0,4% de etiquetas).

Comparativa de otra familia del mismo proyecto (Gemma-3-270m-it):

| Modelo | Tipo | k | Strict | Flex | Etiquetas |
|---|---|---|---|---|---|
| `mathy-gemma-sft-k0` | Full-FT | 0 | 0,0660 | 0,0667 | no disponible |
| `mathy-gemma-sft-k1` | Full-FT | 1 | 0,1064 | 0,1066 | no disponible |
| `mathy-gemma-sft-k3` | Full-FT | 3 | 0,0983 | 0,0983 | no disponible |
| `mathy-gemma-sft-lora-k0` | LoRA | 0 | 0,0462 | 0,0288 | 14,3% |
| `mathy-gemma-sft-lora-k1` | LoRA | 1 | 0,1000 | no disponible | no disponible (dato truncado en la informacion) |

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 360M de parametros; en `float16` ronda 0,7-0,8 GB de pesos y en cuantizacion de 4 bits aproximadamente 0,2-0,3 GB, a lo que se suma la memoria del adaptador LoRA (r=16) y la cache KV. Cifras orientativas: no se publican requisitos de VRAM en la model card.
- Cabe en cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) e incluso en GPU integradas si se usa llama.cpp/Ollama con cuantizacion; el ratio de VRAM es del orden de 1 GB en fp16.
- Entrenado en Apple Silicon con MPS y `bf16`, por lo que el flujo de entrenamiento y evaluacion funciona en Mac con memoria unificada.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), llama.cpp/Ollama y/o vLLM si se convierten los pesos del base y se fusiona el adaptador (no documentado en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion uso `batch_size=32` y `max_gen_toks=1024` en `float16` sobre MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | GSM8K flex | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mathy-smollm2-sft-lora-k3` | 360M (base) + LoRA | no disponible (entrenamiento max 2048) | 0,1706 ± 0,0023 | 0,1706 ± 0,0023 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `mathy-smollm2-sft-lora-k0` | 360M (base) + LoRA | no disponible | 0,1835 | 0,1835 | Apache 2.0 | Hugging Face |
| `SmolLM2-360M-Instruct` (base) | 360M | no disponible | 0,0000 (k=0) / 0,0882 (k=5) | 0,0819 (k=0) / 0,0917 (k=5) | Apache 2.0 | Hugging Face |
| `mathy-gemma-sft-k1` (Gemma-3-270m-it, Full-FT) | 270M | no disponible | 0,1064 | 0,1066 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Precision estricta baja: solo el 17,06% de los problemas GSM8K se resuelven de forma exacta, por lo que no es apto como unico componente de un sistema en produccion que requiera respuestas fiables.
- Solo ingles: el entrenamiento y la evaluacion son en `en`; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Dominio acotado: el ajuste se limita a GSM8K (problemas aritmeticos de primaria). Fuera de ese dominio puede degradar las capacidades instructivas del modelo base.
- Es un adaptador LoRA, no un modelo completo: el repositorio ocupa 0,0 GB y no funciona sin cargar `HuggingFaceTB/SmolLM2-360M-Instruct`; el pipeline no esta declarado en la ficha de Hugging Face.
- Sesgos: no se documentan evaluaciones de sesgo ni toxicidad del adaptador; el modelo base hereda los sesgos de los datos de pretraining de SmolLM2 (no detallados en la informacion).
- Riesgo de alucinacion: en problemas matematicos fuera de dominio el modelo puede inventar pasos intermedios o resultados; con 360M de parametros la fiabilidad del razonamiento es limitada.
- Las etiquetas `reasoning` y `answer` son parte del formato esperado; el 0,1% de las salidas no las cierra correctamente, por lo que el parser en produccion debe gestionar errores.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero debe respetarse la licencia del modelo base y de PEFT/usadas en el entrenamiento.
- Se conoce un aviso de la model card: el checkpoint publicado es solo el `final/`; los logs de Optuna y Trackio estan en el dataset `YuvrajSingh9886/Mathy`.
- No disponibles: longitud de contexto oficial, cuantizaciones, latencia/throughput, datos de sesgos y evaluaciones en otros benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset y logs del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Estudio Optuna: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-lora-k3
- Trackio charts y DB: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft-lora
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG (GitHub): https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
