# YuvrajSingh9886/mathy-gemma-sft-lora-k1

## Resumen

`mathy-gemma-sft-lora-k1` es un adaptador LoRA publicado por el usuario YuvrajSingh9886 sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`. A pesar del nombre, el modelo base no es Gemma sino SmolLM2-360M-Instruct de Hugging Face, un transformer decoder-only de 360 millones de parametros orientado a instrucciones. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) sobre datos matematicos, con evaluacion en GSM8K.

La model card es extremadamente escueta: indica que se trata del trainer final (sin checkpoints intermedios), que la evaluacion se realiza sobre GSM8K test con tres semillas y `eval-k=1`, y que los artefactos del dataset estan en `YuvrajSingh9886/Mathy/sft/lora-k1/`. No se publican hiperparametros, tamaño del dataset, ni resultados numericos.

El modelo es relevante como ejemplo de adaptador LoRA de bajo coste para tareas de razonamiento matematico elemental sobre modelos pequenos, pero su utilidad en produccion es limitada por la ausencia de benchmarks publicados, de documentacion detallada y de datos de idiomas o cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-360M-Instruct) + adaptador LoRA |
| Parametros totales | 360M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base SmolLM2-360M-Instruct soporta 8K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `HuggingFaceTB/SmolLM2-360M-Instruct`, un transformer decoder-only de 360 millones de parametros. El entrenamiento se ha realizado mediante SFT (supervised fine-tuning) sobre un dataset matematico etiquetado como `mathy` y `gsm8k`, con los artefactos del dataset alojados en `YuvrajSingh9886/Mathy/sft/lora-k1/`.

La model card indica que solo se publica el trainer final (`final/`), sin checkpoints intermedios, y que la evaluacion se realiza sobre GSM8K test con tres semillas y `eval-k=1`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el rango o alpha del LoRA, la tasa de aprendizaje ni si hubo tecnicas adicionales como RLHF o DPO. Tampoco se mencionan innovaciones tecnicas destacables.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos elementales (entrenado especificamente sobre GSM8K).
- Razonamiento de varios pasos limitado al alcance de un modelo de 360M de parametros.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, function calling ni de agentes.
- No hay evidencia de capacidades multilingues declaradas; los idiomas figuran como "no disponibles".
- No hay evidencia de modo de pensamiento (thinking), vision ni audio.
- Capacidad de seguir instrucciones heredada del modelo base SmolLM2-360M-Instruct.

## Casos de uso

- Prototipado de razonamiento matematico elemental: el adaptador puede utilizarse para experimentar con resolucion de problemas aritmeticos de tipo GSM8K en entornos de investigacion con recursos limitados, gracias a que el modelo base de 360M cabe en una GPU consumer.
- Educacion y tutoria basica: integrado en un asistente de refuerzo escolar para problemas de primaria y secundaria, siempre que se valide la calidad de las respuestas y se añada una capa de verificacion.
- Evaluacion de tecnicas LoRA: sirve como caso de estudio reproducible para comparar estrategias de SFT sobre modelos pequenos, dado que la model card documenta la configuracion de evaluacion (GSM8K test x 3 semillas, eval-k=1).
- Generacion de datos sinteticos matematicos: puede usarse para producir borradores de soluciones paso a paso que luego se filtran con un modelo mayor.
- Despliegue en dispositivos con recursos muy limitados: al estar basado en un modelo de 360M, es viable en CPU o GPUs de gama baja mediante llama.cpp u Ollama si se convierte a GGUF (aunque no se proporcionan pesos GGUF en el repo).
- Investigacion sobre adaptadores de bajo rango: permite estudiar el efecto del rango y los datos de SFT en tareas de razonamiento sin necesidad de infraestructura de entrenamiento a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la evaluacion se realiza sobre GSM8K test con tres semillas y `eval-k=1`, pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 360M de parametros, la inferencia en FP16 requiere aproximadamente 0,7-1 GB de VRAM; en cuantizacion de 4 bits, alrededor de 0,3-0,5 GB (estimacion basada en el tamaño del modelo base, no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al ser un adaptador LoRA sobre SmolLM2, puede cargarse con la libreria `transformers` + `peft`; para despliegue en produccion se podria fusionar el adaptador con el modelo base y exportar a GGUF para llama.cpp u Ollama, o servir con vLLM o TGI tras la fusion (no se proporcionan pesos fusionados ni GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-gemma-sft-lora-k1 | 360M (base) + LoRA | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (adaptador LoRA) |
| SmolLM2-360M-Instruct | 360M | 8K (segun el modelo base) | Benchmarks publicados por Hugging Face | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | 32K | Benchmarks publicados | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | 2K | Benchmarks publicados | Apache-2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento del adaptador para comparar numericamente con las alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar la mejora real sobre el modelo base en GSM8K ni en otras tareas.
- Model card minima: no se documentan hiperparametros, tamaño del dataset, composicion ni proceso de evaluacion completo.
- Riesgo de alucinacion elevado: los modelos de 360M de parametros tienen capacidad limitada de razonamiento y tienden a producir cadenas de razonamiento incorrectas en problemas matematicos.
- Contexto e idiomas no declarados: no se confirma el soporte multilingue ni la longitud de contexto efectiva tras el ajuste.
- El nombre del repositorio menciona "gemma" pero el modelo base es SmolLM2, lo que puede inducir a confusion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base SmolLM2-360M-Instruct.
- Repositorio con 0 descargas y 0 likes y tamaño de 0.0 GB: sugiere que los pesos del adaptador podrian no estar subidos o ser de tamaño despreciable; conviene verificar antes de usarlo.
- No es adecuado para produccion sin validacion exhaustiva: el tamaño del modelo y la falta de documentacion lo hacen apropiado solo para experimentacion.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset referenciado en la model card: `YuvrajSingh9886/Mathy/sft/lora-k1/` (no se proporciona URL directa en la informacion disponible)
