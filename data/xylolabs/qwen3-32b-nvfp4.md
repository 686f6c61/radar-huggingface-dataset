# Xylolabs/Qwen3-32B-NVFP4

## Resumen

Qwen3-32B-NVFP4 es una versión cuantizada del modelo Qwen/Qwen3-32B, desarrollada por Xylolabs. Se trata de un checkpoint de 32.762 millones de parámetros empaquetado en formato ModelOpt NVFP4 (4 bits con escalas FP8 E4M3), que reduce el peso del repositorio a 20,666 GB frente a los aproximadamente 65 GB del modelo original en BF16. El objetivo es permitir el despliegue de un modelo de razonamiento de gran tamaño en hardware con memoria limitada, manteniendo una fidelidad alta respecto al original.

La cuantización se aplica a las 448 proyecciones lineales del decodificador en sus 64 capas, mientras que `embed_tokens`, `lm_head` y las capas de normalización se conservan en BF16 bit-exacto. El autor reporta una reducción del 78,81 % en el error cuadrático medio (MSE) respecto a una cuantización RTN del mismo tamaño, y una divergencia KL media de 0,038487 en W4A16 sobre tres conjuntos de texto.

Es relevante porque demuestra que es posible comprimir un modelo de 32B a un formato de 4 bits con pérdida de calidad medida y acotada, lo que facilita su uso en GPUs de gama alta para consumidores o en nodos con menos VRAM. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en formato ModelOpt NVFP4 |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos empaquetados uint8, escalas de peso FP8 E4M3, escalas de segundo nivel FP32 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 20,666 GB), formato ModelOpt NVFP4 |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer decoder-only de 32B parámetros. La versión de Xylolabs no reentrena el modelo, sino que aplica una cuantización post-entrenamiento (PTQ) sobre las 448 proyecciones lineales del decodificador en las 64 capas. La técnica combina Full-Hessian Block-OBS con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas. Las proyecciones `gate_proj` y `up_proj` comparten el parámetro `weight_scale_2` unificado.

Los pesos se empaquetan en formato NVFP4 con escalas de peso FP8 E4M3 y escalas de segundo nivel FP32. `embed_tokens`, `lm_head` y las capas de normalización se preservan en BF16 bit-exacto, de modo que la pérdida de precisión se concentra en las multiplicaciones matriciales del decodificador. No se dispone de información sobre los datos de entrenamiento originales ni sobre si el modelo base empleó RLHF o DPO; esa información debe consultarse en la model card de Qwen/Qwen3-32B.

## Capacidades

- Generación de texto conversacional y razonamiento, heredadas del modelo base Qwen3-32B.
- Capacidades de código y matemáticas propias de Qwen3 (no verificadas de forma independiente en esta ficha).
- Etiquetas think del modelo base Qwen3 para modos de razonamiento, si el checkpoint las conserva (no confirmado en la información proporcionada).
- Soporte multilingüe: no disponible en la información proporcionada; el autor menciona un conjunto held-out multilingüe/código/prosa en la evaluación, pero no detalla los idiomas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Despliegue de un modelo de 32B en una sola GPU de 24-48 GB: el checkpoint de 20,666 GB permite cargar el modelo en GPUs como RTX 4090 (24 GB) o A6000 (48 GB) con margen para el contexto, algo inviable con el BF16 original.
- Razonamiento y generación de código en entornos con VRAM limitada: útil para asistentes de programación locales que necesitan un modelo de mayor capacidad que los de 7B-14B sin disponer de un clúster.
- Evaluación de pipelines de cuantización: el repositorio incluye BENCHMARKS.md, accuracy-by-size.csv y gráficos de KL y top-1, lo que lo convierte en un caso de referencia para comparar técnicas PTQ (NVFP4 frente a RTN).
- Servicio de chat multi-turno: el autor evalúa el modelo sobre un conjunto de chat (40x512) con KL de 0,036234 y top-1 del 94,07 %, lo que respalda su uso en conversación con activaciones BF16 (W4A16).
- Investigación sobre fidelidad de cuantización: la preservación bit-exacta de `embed_tokens`, `lm_head` y normas permite aislar el efecto de la cuantización en las proyecciones lineales.
- Prototipado en hardware SM90: el autor mide la precisión en una NVIDIA H200 (SM90) con transformers 5.27.0, por lo que es adecuado para entornos con GPUs Hopper que quieran evaluar NVFP4 antes de pasar a producción.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval) medidas en una NVIDIA H200 (SM90) con PyTorch y transformers 5.27.0, en W4A16 con activaciones BF16, frente a la referencia BF16 completa.

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 20,666 GB |
| WikiText-2 KL | 0,048747 |
| WikiText-2 top-1 | 90,72 % |
| Chat KL | 0,036234 |
| Chat top-1 | 94,07 % |
| Held-out KL | 0,030479 |
| Held-out top-1 | 92,92 % |
| Answer check | 38/40 (BF16: 39/40; 0 regresiones, 1 casi empate) |
| Reduccion de MSE vs RTN del mismo tamano | 78,81 % |
| KL media W4A16 en 3 textos | 0,038487 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 20,7 GB solo para pesos; con activaciones BF16 y contexto adicional, se recomienda un mínimo de 24 GB y preferiblemente 48 GB para contextos largos.
- GPU recomendadas: NVIDIA H200 (SM90, usada por el autor para las mediciones); GPUs Hopper (H100) y Ada (L40S, RTX 4090) con soporte de FP8 para las escalas.
- ¿Cabe en GPU de consumidor? Sí, en RTX 4090 (24 GB) de forma ajustada para contextos cortos; en RTX 3090 (24 GB) con limitaciones similares; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: transformers (verificado por el autor con la versión 5.27.0); el formato NVFP4 requiere motores con soporte ModelOpt NVFP4 (por ejemplo, TensorRT-LLM o vLLM con soporte NVFP4). No se confirma compatibilidad con llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no publica mediciones de rendimiento en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-NVFP4 | 32,76B | no disponible | NVFP4 W4A16 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-32B (BF16) | 32,76B | no disponible en esta ficha | BF16 | apache-2.0 | Hugging Face |
| Qwen3-32B en otras cuantizaciones (GPTQ/AWQ/GGUF) | 32,76B | no disponible | 4-8 bits | apache-2.0 (segun derivado) | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo, ya que no se dispone de datos de rendimiento de tareas que permitan comparar con alternativas de otros autores. El punto diferencial de esta versión es el formato NVFP4 con escalas FP8 y la preservación bit-exacta de embeddings y normas.

## Limitaciones y advertencias

- Pérdida de calidad medible: la cuantización introduce divergencia KL (0,030-0,049 según conjunto) y reduce el top-1 entre un 5,9 % y un 9,3 % respecto a BF16.
- El answer check baja de 39/40 en BF16 a 38/40 en NVFP4, con una respuesta casi empatada; en tareas sensibles a la precisión puede haber degradación adicional.
- El formato NVFP4 requiere hardware y software específicos (escalas FP8, soporte ModelOpt); no es portable a todos los motores de inferencia.
- No se han publicado datos sobre sesgos, alucinación ni comportamiento multilingüe específico de esta cuantización; deben asumirse los del modelo base Qwen3-32B.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas reportadas.
- No se dispone de información sobre la longitud de contexto efectiva tras la cuantización; conviene verificarla empíricamente antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/accuracy-by-size.csv
- Gráfico KL medio: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfico top-1: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/resolve/main/accuracy-top1-dark.png
