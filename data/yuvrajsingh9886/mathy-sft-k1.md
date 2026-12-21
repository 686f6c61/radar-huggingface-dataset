# YuvrajSingh9886/mathy-sft-k1

## Resumen

`mathy-sft-k1` es un ajuste fino completo (full fine-tuning) del modelo instructivo SmolLM2-360M-Instruct de HuggingFaceTB, desarrollado por YuvrajSingh9886 dentro del proyecto Mathy. Su objetivo es especializar un modelo pequeno (361,8 millones de parametros) en la resolucion de problemas matematicos de primaria del tipo GSM8K, forzando una salida estructurada con etiquetas `reasoning` y `answer` que separan el razonamiento paso a paso del resultado final.

El modelo se entrena con 1 ejemplo few-shot incluido en las plantillas de entrenamiento (`fewshot_seed=7`) y se evalua con decodificacion greedy sobre las 1.319 preguntas del conjunto de test de GSM8K, promediando tres semillas. Alcanza un 18,25 % de exactitud estricta (extraccion del numero dentro de las etiquetas `answer`), frente al 16,53 % de la variante sin few-shot y al 0 % estricto del modelo base con prompting k=0.

Es relevante como referencia reproducible de post-entrenamiento de modelos muy pequenos en hardware de consumo (Apple Silicon con MPS en bf16), y como ejemplo de formateo estructurado de razonamiento en un modelo de menos de 400 millones de parametros, una categoria donde el margen de mejora mediante SFT es amplio y bien medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2, heredada del modelo base) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens durante entrenamiento (`max_length`); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas por el autor) |
| Idiomas soportados | Ingles (`en` en metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de 361,8 millones de parametros. El ajuste es de parametros completos (full-FT) mediante el `SFTTrainer` de TRL, ejecutado en MPS (Apple Silicon) en precision bf16. Se entrena sobre el split de entrenamiento de `openai/gsm8k` (7.473 ejemplos) durante 4 epocas, con `max_length=1024`, `packing=false`, batch efectivo de 2 (`bs=1`, `ga=2`) y tasa de aprendizaje 2,911e-4 seleccionada mediante un estudio de Optuna. El checkpoint final se elige por `eval_loss`. Solo se publica el directorio `final/`, sin checkpoints intermedios.

La innovacion principal es el formato de salida impuesto: cada respuesta debe contener un bloque `reasoning` con el desarrollo matematico y un bloque `answer` con el numero final. Ademas, los prompts de entrenamiento incorporan un ejemplo few-shot (k=1, semilla 7). El modelo se evalua con un task personalizado de `lm-eval` para GSM8K (`max_gen_toks=1024`, `batch_size=32`, float16 en MPS), midiendo exactitud estricta (numero dentro de las etiquetas `answer` cerradas), exactitud flexible (cualquier numero correcto en la salida) y porcentaje de etiquetas bien formadas.

## Capacidades

- Generacion de texto en ingles con formato estructurado de razonamiento y respuesta.
- Resolucion de problemas matematicos aritmeticos de varios pasos del estilo GSM8K.
- Emision consistente de etiquetas `reasoning` y `answer` cerradas (99,2 % de salidas con etiquetas correctas en test).
- Razonamiento paso a paso desacoplado del resultado final, lo que facilita el parseo programatico.
- Capacidades instructivas heredadas del modelo base (conversacion con plantilla de chat), aunque el ajuste se centra en matematicas.
- No hay informacion sobre tool calling, function calling, uso de agentes, vision, audio ni modo thinking adicional en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de SFT en modelos pequenos: sirve como punto de comparacion reproducible (full-FT frente a LoRA, k=0/1/3) para investigadores que estudian el efecto del few-shot en el entrenamiento de modelos de menos de 400 millones de parametros.
- Prototipado de tutores matematicos basicos: el formato `reasoning`/`answer` permite mostrar al usuario el desarrollo y extraer automaticamente la solucion final en aplicaciones educativas de aritmetica elemental.
- Generacion de datos sinteticos de razonamiento: las salidas con etiquetas bien formadas (99,2 %) pueden usarse como corpus de destilacion o para aumentar datasets de entrenamiento de modelos mayores.
- Validacion de pipelines de evaluacion GSM8K: el harness descrito (extraccion estricta y flexible, comprobacion de etiquetas) es directamente reutilizable para medir otros modelos con el mismo formato.
- Inferencia en dispositivos de recursos limitados: con 361,8 millones de parametros cabe en CPU, movil o portatil, lo que permite desplegar un asistente aritmetico offline sin GPU dedicada.
- Experimentos de post-entrenamiento en Apple Silicon: la configuracion MPS en bf16 documentada sirve de receta para reproducir ajustes completos en equipos Mac sin aceleradores NVIDIA.
- Filtrado y puntuacion de respuestas matematicas: el bloque `answer` cerrado simplifica la extraccion del numero final en pipelines de verificacion automatica.

## Benchmarks y rendimiento

Resultados en GSM8K test (`n=1319`, greedy, media de 3 semillas {7, 42, 1234}):

| Metrica | Valor |
|---|---|
| Exactitud estricta (numero dentro de `answer`) | 0,1825 ± 0,0031 |
| Exactitud flexible (cualquier numero) | 0,1825 ± 0,0031 |
| Etiquetas bien formadas | 99,2 ± 0,2 % |
| `eval_loss` | no disponible |

Comparativa dentro de la familia Mathy sobre SmolLM2-360M-Instruct:

| Modelo | Metodo | k | Estricta | Flexible | Etiquetas |
|---|---|---:|---:|---:|---:|
| mathy-smollm2-sft-k0 | Full-FT | 0 | 0,1653 | 0,1653 | 97,4 % |
| mathy-smollm2-sft-k1 (este) | Full-FT | 1 | 0,1825 | 0,1825 | 99,2 % |
| mathy-smollm2-sft-k3 | Full-FT | 3 | 0,166 | no disponible | 99,6 % |
| mathy-smollm2-sft-lora-k0 | LoRA | 0 | 0,1835 | 0,1835 | 96,6 % |
| mathy-smollm2-sft-lora-k1 | LoRA | 1 | 0,1676 | 0,1676 | 99,0 % |
| mathy-smollm2-sft-lora-k3 | LoRA | 3 | 0,1706 | 0,1706 | 99,9 % |
| SmolLM2-360M-Instruct (base, prompting k=0) | — | 0 | 0,0000 | 0,0819 | 0,0 % |
| SmolLM2-360M-Instruct (base, prompting k=5) | — | 5 | 0,0882 | 0,0917 | 92,6 % |

Referencia de otra familia (Gemma-3-270m-it, mismo proyecto): el mejor resultado es `mathy-gemma-sft-lora-k1` con 0,1112 estricta, por debajo de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,7-0,8 GB solo para pesos, mas cache KV (contexto de hasta 1024 tokens en entrenamiento; el contexto nativo del base no esta disponible).
- En cuantizacion de 8 bits o 4 bits (si se generan GGUF por cuenta propia) cabria en menos de 0,5 GB, aunque el autor no publica versiones cuantizadas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) y en CPU; tambien en Apple Silicon via MPS, que es el entorno usado para entrenar y evaluar.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado por el autor), y en principio llama.cpp/Ollama si se convierte a GGUF, aunque no se proporcionan artefactos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El harness de evaluacion uso `batch_size=32` y `max_gen_toks=1024` en float16 sobre MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K estricta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-smollm2-sft-k1 | 361,8 M | 1024 (entrenamiento) | 18,25 % | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | 361,8 M | no disponible | 0 % (k=0) / 8,82 % (k=5) | Apache 2.0 | Hugging Face |
| mathy-smollm2-sft-lora-k0 | 361,8 M (base) + adaptador | 1024 (entrenamiento) | 18,35 % | Apache 2.0 | Hugging Face |
| mathy-gemma-sft-lora-k1 (Gemma-3-270m-it) | ~270 M | no disponible | 11,12 % | no disponible en esta ficha | Hugging Face |

El modelo supera claramente al base con prompting y queda en un rango similar a la variante LoRA k=0 (18,35 % frente a 18,25 %), con la ventaja de publicar pesos completos en lugar de un adaptador.

## Limitaciones y advertencias

- Exactitud baja en terminos absolutos (18,25 % en GSM8K): no es adecuado para produccion matematica real; sirve como objeto de estudio o demo.
- Entrenado exclusivamente en ingles y en el dominio GSM8K; el rendimiento fuera de problemas aritmeticos escolares sera pobre.
- Riesgo alto de alucinacion numerica y de razonamiento plausible pero incorrecto, propio de un modelo de 361,8 M.
- La longitud de contexto de entrenamiento es 1024 tokens; problemas o conversaciones mas largos pueden degradar el formato de salida.
- El formato de salida depende de que el prompt de sistema indique explicitamente las etiquetas `reasoning`/`answer`; sin esa instruccion el modelo puede no respetarlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base SmolLM2 tiene sus propios terminos que conviene revisar.
- Solo se publica el checkpoint final; no hay checkpoints intermedios ni datos de `eval_loss` en la informacion disponible.
- Descargas muy bajas (47) y ningun "like": modelo de investigacion sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Dataset, logs y evaluaciones: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Estudio Optuna HPO: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-full-k1
- Trackio charts y DB: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft
- Codigo y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variantes relacionadas: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
