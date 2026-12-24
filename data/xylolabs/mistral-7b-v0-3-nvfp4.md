# Xylolabs/Mistral-7B-v0.3-NVFP4

## Resumen

Xylolabs/Mistral-7B-v0.3-NVFP4 es una version cuantizada en formato NVFP4 (FP4 de NVIDIA) del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs el 21 de diciembre de 2026 y actualizada un dia despues con pesos revisados. El modelo original es un LLM causal de arquitectura transformer con 7.000 millones de parametros y un vocabulario ampliado a 32.768 tokens respecto a Mistral-7B-v0.2. La cuantizacion reduce el tamano del repositorio a 4,5 GB frente a los aproximadamente 14 GB en BF16 del modelo original, manteniendo una divergencia KL media de 0,01533 y una tasa de coincidencia top-1 del 93,92 % respecto a BF16 en sus propias mediciones.

Su relevancia ahora radica en que permite servir un modelo de 7B en una unica GPU de NVIDIA con soporte nativo de FP4 (como la NVIDIA DGX Spark) usando vLLM con el backend `modelopt_fp4`, con una perdida de calidad medible y acotada. La licencia Apache-2.0 se hereda del modelo base, lo que facilita su uso comercial. La model card documenta explicitamente los hiperparametros de evaluacion (80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens) y compara dos variantes de cuantizacion: W4A16 (solo pesos) y W4A4 (pesos y activaciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Mistral-7B-v0.3) |
| Parametros totales | 7B (modelo base; recuento no verificado en la ficha del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 con dos variantes: W4A16 (pesos 4 bits, activaciones 16 bits) y W4A4 (pesos y activaciones 4 bits); tamano 4,46 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM via `modelopt_fp4`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3, un transformer causal decoder-only de 7.000 millones de parametros con vocabulario de 32.768 tokens. El autor de la ficha no documenta cambios estructurales en la arquitectura, solo la cuantizacion de los pesos en NVFP4 mediante la herramienta ModelOpt de NVIDIA. Se ofrecen dos configuraciones: W4A16, donde solo los pesos se cuantizan a 4 bits y las activaciones permanecen en 16 bits, y W4A4, donde tanto pesos como activaciones se cuantizan a 4 bits.

No se proporcionan datos sobre el entrenamiento del modelo original en esta ficha (numero de tokens, composicion del dataset, uso de RLHF o DPO), y deben consultarse en la model card de mistralai/Mistral-7B-v0.3. En cuanto a la cuantizacion, el autor verifica la fidelidad respecto a BF16 mediante divergencia KL y coincidencia top-1 sobre ventanas de 512 tokens, y documenta que las capas que vLLM fusiona comparten una unica escala de cuantizacion (cambio aplicado en la actualizacion del 22 de diciembre de 2026).

## Capacidades

- Generacion de texto autoregresiva en el dominio general (heredada del modelo base Mistral-7B-v0.3).
- Capacidad de razonamiento y matemticas en el nivel propio de un modelo de 7B sin instruccion; no dispone de modo de pensamiento.
- Generacion de codigo en el nivel del modelo base, sin ajuste de instrucciones documentado en esta ficha.
- Soporte de tool calling y function calling: no disponible explicitamente; depende del modelo base y no se documenta en la ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado en la ficha.
- Capacidades multilingues: no disponibles.
- Capacidad especial: cuantizacion NVFP4 con doble variante W4A16 y W4A4, orientada a ejecucion en GPUs NVIDIA con soporte de FP4.

## Casos de uso

- Inferencia en hardware NVIDIA de gama FP4: el modelo cabe en una NVIDIA DGX Spark en 4,46 GB y se sirve con `vllm serve --quantization modelopt_fp4`, reduciendo el requisito de memoria del 7B respecto a BF16 en aproximadamente un 68 %.
- Servicio de generacion de texto en produccion con vLLM: el repositorio esta etiquetado como `endpoints_compatible` y `text-generation-inference`, lo que facilita su despliegue como endpoint HTTP detras de un balanceador.
- Prototipado y evaluacion de tecnicas de cuantizacion: la ficha incluye metricas de KL y top-1 por ventana, utiles para comparar configuraciones W4A16 y W4A4 frente a BF16 en pipelines de investigacion.
- Despliegue en nodos edge con GPU Blackwell o DGX Spark: el tamano de 4,5 GB permite ejecutar el modelo en un nodo unico de memoria limitada donde BF16 no cabe junto a los servicios auxiliares.
- Generacion de texto en memoria (offline) dentro de marcos de investigacion: la libreria es transformers, por lo que se integra en scripts con `AutoModelForCausalLM` sin cambios en el codigo de llamada.
- Evaluacion comparativa de Fidelity de cuantizacion: las tablas de perplexity (9,3 frente a 9,1 en BF16 sobre WikiText-2; 5,1 frente a 5,0 en held-out) permiten calcular el coste real de la cuantizacion antes de decidir su adopcion.
- Fine-tuning ligero o adaptaciones posteriores: al mantener la licencia Apache-2.0 y el formato safetensors, puede servir de punto de partida para adaptaciones, aunque la cuantizacion FP4 no es directamente entrenable y requeriria de-cuantizar o re-cuantizar.

## Benchmarks y rendimiento

Datos publicados por el autor (divergencia KL y coincidencia top-1 frente a BF16, usando ventanas de 512 tokens):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,46 GB | 0,01576 | 0,01345 | 0,01678 | 0,01533 | 93,92 % |
| Xylolabs NVFP4 (W4A4) | 4,46 GB | 0,03962 | 0,03704 | 0,04623 | 0,04097 | 90,30 % |

Perplexity con vLLM en NVIDIA DGX Spark (redondeada):

| Configuracion | Redondeo | Perplexity WikiText-2 | Perplexity held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | pesos y activaciones | 9,3 | 5,1 |
| BF16 | - | 9,1 | 5,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria requerida: 4,46 GB de pesos por copia en NVFP4; la VRAM total dependerá de la longitud de contexto, el tamano de lote y las activaciones (no documentados en la ficha).
- GPU compatibles: NVIDIA DGX Spark (verificado por el autor con vLLM 0.35.0rc1.dev1031); se requiere una GPU con soporte de NVFP4 (familia Blackwell o equivalentes NVIDIA con FP4 nativo).
- Encaje en GPU de consumo: no disponible. No se indica compatibilidad con RTX 4090 ni otras GPUs sin soporte nativo de FP4.
- Despliegue: `vllm serve Xylolabs/Mistral-7B-v0.3-NVFP4 --quantization modelopt_fp4`. Compatibilidad con llama.cpp, Ollama y TGI no documentada (aunque el repo tiene el tag `text-generation-inference`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-NVFP4 | 7B | No disponible | NVFP4 (W4A16 y W4A4), 4,46 GB | Apache-2.0 | Hugging Face, vLLM con `modelopt_fp4` |
| mistralai/Mistral-7B-v0.3 (\(caa1feb0e5\)) | 7B | No disponible en esta ficha | BF16 | Apache-2.0 | Hugging Face, transformers, mistral-inference |
| Otras cuantizaciones de Mistral-7B-v0.3 (GGUF, AWQ, GPTQ) | 7B | No disponible | Diversas | Apache-2.0 | No verificado en la busqueda proporcionada |

La alternativa principal es el modelo original en BF16, que ofrece la referencia de calidad (perplexity 9,1 frente a 9,3 en WikiText-2) pero requiere aproximadamente el triple de memoria. No se proporcionan datos comparativos frente a otros formatos de cuantizacion en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: KL media de 0,01533 en W4A16 y 0,04097 en W4A4; la variante W4A4 pierde mas calidad (top-1 de 90,30 % frente a 93,92 %).
- El modelo base Mistral-7B-v0.3 no incorpora mecanismos de moderacion; el autor de la model card de Mistral advierte explicitamente que no tiene guardrails.
- El autor senala que el alcance del recuento de parametros no esta verificado; no debe inferirse tamano ni VRAM a partir de ese campo, sino del tamano real del repo (4,5 GB).
- Riesgo de alucinacion propio de un modelo base de 7B sin instruccion; no se documenta ajuste de instrucciones.
- Las capacidades multilingues y la longitud de contexto soportada no estan documentadas en la ficha; conviene verificar en la model card del modelo base antes de usarlo en produccion multilingue.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial; no obstante, el modelo base proviene de Mistral AI y cualquier condicion adicional del proyecto original debe revisarse en su licencia.
- Compatibilidad de despliegue limitada: la ficha solo documenta vLLM con `--quantization modelopt_fp4` y GPU con soporte NVFP4; el uso en GPUs Ampere o Ada no esta garantizado.
- La actualizacion del 22 de diciembre de 2026 cambio los pesos para que las capas fusionadas por vLLM compartan una unica escala de cuantizacion, por lo que versiones anteriores del mismo repo pueden dar metricas distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Mistral-7B-v0.2: https://huggingface.co/mistralai/Mistral-7B-v0.2
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- mistral-inference: https://github.com/mistralai/mistral-inference
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL por tamano: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1 por tamano: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/resolve/main/accuracy-top1-dark.png
