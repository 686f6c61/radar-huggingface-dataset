# Xylolabs/Qwen3-14B-NVFP4

## Resumen

Qwen3-14B-NVFP4 es una version cuantizada del modelo Qwen3-14B de Qwen (Alibaba), publicada por Xylolabs el 13 de diciembre de 2026. Se trata de un checkpoint de generacion de texto de 14.000 millones de parametros convertido a precision NVFP4 (grupo de 16, formato FP4 E2M1) mediante la herramienta ModelOpt de NVIDIA y un metodo de cuantizacion OBS/GPTQ aplicado sobre las 40 capas del decoder. Embeddings, normas y la cabeza `lm_head` se mantienen en BF16.

El problema que resuelve es el de ejecutar un modelo de 14B en GPUs NVIDIA Blackwell —como la DGX Spark— o en H200 reduciendo el peso de 10,544 GB en vector FP16/BF16 a un unico empaquetado NVFP4 del mismo tamano de fichero (10,54 GB), con perdida de calidad medible y documentada: KL media de 0,02585 en modo W4A16 y 0,06571 en W4A4 frente al original BF16. Es relevante ahora porque NVFP4 es el formato nativo de FP4 que introduce la arquitectura Blackwell y vLLM 0.35.0 ya lo sirve con el flag `modelopt_fp4`.

El modelo base Qwen3-14B es un transformer denso de 14B con ventana de contexto nativa de 32.768 tokens; la ficha del quant no publica datos adicionales de entrenamiento ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B, 40 capas de decoder) |
| Parametros totales | 14.000 millones (modelo base Qwen/Qwen3-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt, grupo de 16, FP4 E2M1), W4A16 y W4A4 segun GPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 10,544 GB) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3-14B original: un transformer causal denso con 40 capas de decoder, capas de atencion con GQA y FFN tipo SwiGLU, sin componentes MoE. Sobre esa arquitectura, Xylolabs aplica cuantizacion NVFP4 con la libreria ModelOpt de NVIDIA: pesos en FP4 con escala compartida por grupos de 16 elementos y, en GPUs Blackwell, activaciones tambien redondeadas a 4 bits. Las operaciones de embedding, layer norm y la proyeccion final `lm_head` permanecen en BF16 para no degradar la salida logitica.

La cuantizacion se optimizo con un metodo OBS/GPTQ que minimiza el error de reconstruccion capa por capa usando estadisticas de calibracion. No hubo reentrenamiento del modelo base ni fine-tuning posterior a la cuantizacion. La informacion disponible no detalla el dataset de calibracion ni el numero de tokens de entrenamiento original del Qwen3-14B. La actualizacion del 23 de diciembre de 2026 reemplazo los pesos para que las capas que vLLM fusiona compartan una misma escala, lo que reduce el error practico en inferencia.

## Capacidades

- Generacion de texto conversacional en varios turnos, tal como hereda del Qwen3-14B base.
- Razonamiento y resolucion de problemas mediante chain-of-thought y, potencialmente, modo de pensamiento (etiquetas think) si el modelo base lo expone.
- Generacion de codigo y matematicas segun las capacidades del Qwen3-14B original.
- Soporte de tool calling y function calling condicionado a la plantilla de chat del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada; dependen del modelo base.
- Despliegue optimizado en vLLM 0.35.0 con el backend `modelopt_fp4`, compatible con endpoints compatibles con el protocolo TGI/OpenAI.
- En GPUs Blackwell, redondeo de activaciones a 4 bits (W4A4) para maximo ahorro de ancho de banda de memoria; en GPUs anteriores (H200, etc.), cuantizacion solo de pesos (W4A16).

## Casos de uso

- Inferencia de chatbot en produccion sobre NVIDIA H200: un servidor unico vLLM 0.35.0 con `--quantization modelopt_fp4` y 32.768 tokens de contexto sirve una experiencia cercana a BF16 (KL 0,02585, top-1 93,99% en W4A16) con huella de 10,54 GB.
- Despliegue en estaciones de trabajo con GPU Blackwell (por ejemplo DGX Spark): el modo W4A4 reduce el ancho de banda de memoria a la mitad respecto a FP16, permitiendo servir 14B en una GPU de gama compacta con perplexidad WikiText-2 de 13,7 frente a 13,1 del BF16.
- Generacion de codigo y asistencia a desarrollador: el modelo hereda las capacidades de codigo de Qwen3-14B y puede integrarse en IDE o CI/CD llamando al endpoint OpenAI-compatible que expone vLLM.
- Atencion al cliente multilingue: la ventana de 32.768 tokens permite conversaciones largas con historial completo sin truncamiento agresivo, siempre que el idioma este soportado por el modelo base.
- Razonamiento con tool calling en pipelines agenticos: la cuantizacion mantiene un top-1 del 93,99% frente al BF16, suficiente para mantener la tasa de acierto de llamadas a herramientas en la mayoria de los casos.
- Evaluacion de modelos y experimentacion en investigacion: permite reproducir evaluaciones del Qwen3-14B con un multiplicador de velocidad y memoria tipico de NVFP4, con metricas de degradacion publicadas en el repositorio.
- Ajuste fino ligero o Merge de LoRA (si es compatible): aunque el modelo esta cuantizado, al estar en safetensors y libreria transformers puede servir de base para experimentos que no requieran pesos FP16.

## Benchmarks y rendimiento

Datos publicados por Xylolabs en la model card, medidos con las escalas que aplica vLLM sobre 80 ventanas WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens:

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,54 GB | 0,02796 | 0,02986 | 0,01973 | 0,02585 | 93,99% | 6/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 10,54 GB | 0,06980 | 0,06866 | 0,05868 | 0,06571 | 89,91% | 7/7 (BF16 7/7) |

Perplexidad servida en vLLM:

| Modelo servido | Redondeo | WikiText-2 ppl | Held-out ppl |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | pesos | 13,4 | 10,3 |
| BF16, NVIDIA H200 | — | 13,1 | 10,3 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 13,7 | 10,4 |
| BF16, NVIDIA DGX Spark | — | 13,1 | 10,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden la perdida de fidelidad frente al checkbox BF16, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 11 GB de pesos en NVFP4, mas KV cache y activaciones; el checkpoint ocupa 10,544 GB en 3 shards safetensors. La VRAM total real depende de la longitud de contexto servida.
- GPU recomendadas: NVIDIA H200 (ejemplo documentado por el autor), NVIDIA DGX Spark (Blackwell) y demas GPUs Blackwell que soporten NVFP4 nativo.
- Compatibilidad en GPUs consumer: no disponible. El formato NVFP4 requiere soporte en la arquitectura de la GPU; las tarjetas Ampere/Ada anteriores no ejecutan NVFP4 de forma nativa.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4`; el modelo usa la libreria `transformers` y exporta un endpoint compatible con OpenAI/TGI. No se mencionan gguf.hpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Modos de ejecucion: W4A16 en H200 (solo pesos en 4 bits) y W4A4 en Blackwell (pesos y activaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-14B-NVFP4 | 14B densos | 32.768 | NVFP4 (safetensors, 3 shards, 10,54 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (BF16) | 14B densos | 32.768 (segun modelo base) | BF16/FP16 safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones NVFP4 de Qwen3-14B (por ejemplo via ModelOpt) | 14B densos | 32.768 | NVFP4 | Apache 2.0 | No disponible |
| Quantizaciones GGUF/INT4 de Qwen3-14B (p. ej. Q4_K_M) | 14B densos | 32.768 | GGUF | Apache 2.0 | Ecosistema llama.cpp |

La comparativa con otros quant de 4 bits no puede ampliarse con nombres concretos porque la info disponible solo menciona alternativas de WT, chat y held-out KL frente a BF16, no otros modelos similares publicados.

## Limitaciones y advertencias

- Es un checkpoint cuantizado en NVFP4: los pesos FP4 E2M1 con grupo de 16 implican una perdida inherente de precision. El autor mide KL media 0,02585 en W4A16 y 0,06571 en W4A4; en ambos casos hereda el sesgo y la tasa de alucinacion del Qwen3-14B original.
- El checkpoint original BF16 acierta 7/7 respuestas de prueba; la version NVFP4 W4A16 acierta 6/7 y la W4A4 tambien 7/7. Aunque el autor no detalla el conjunto de respuestas, esto advierte de que la cuantizacion puede alterar respuestas puntuales.
- Dependencia estricta de GPU NVIDIA: el formato NVFP4 solo se ejecuta de forma nativa en GPUs Blackwell y, de forma documentada, en H200 con cuantizacion de pesos. En GPUs consumer o Ampere/Ada no hay ejecucion testeada; no es portable a GGUF de momento.
- Version de vLLM: el ejemplo de despliegue esta validado en vLLM 0.35.0; versiones antiguas pueden no reconocer `modelopt_fp4` o la disposicion de escalas tras la actualizacion del 23 de diciembre.
- Los idiomas soportados no estan documentados en esta ficha; dependen de los del Qwen3-14B base y de la plantilla de chat que se use.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso NOTICE del repositorio por posibles condiciones adicionales de la libreria ModelOpt/NVIDIA.
- Al ser una cuantizacion de terceros (Xylolabs), no proviene del equipo de Qwen; su ciclo de actualizaciones y soporte es independiente.
- La informacion publicada no documenta el dataset de calibracion, el numero de tokens de entrenamiento ni datos sobre sesgos demograficos o de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-14b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas Xylolabs (logo inmutable, referencia de ModelOpt/GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL media: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1 agreement: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/resolve/main/accuracy-top1-dark.png
