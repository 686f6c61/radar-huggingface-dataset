# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-v0.3-GGUF es una colección de pesos cuantizados en formato GGUF del modelo base Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs. El modelo original es un transformer decoder-only de 7.248 millones de parámetros con una ventana de contexto de 32.768 tokens, entrenado por Mistral AI y distribuido bajo licencia Apache 2.0. Esta versión GGUF está pensada para ejecutarse con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.) en hardware de consumo.

La relevancia de esta ficha radica en que ofrece 18 variantes de cuantización (desde Q8_0 hasta IQ1_S) con métricas de degradación frente a BF16 (KL en WikiText-2 y en un conjunto held-out, además de top-1), lo que permite elegir el punto de equilibrio entre tamaño en disco y fidelidad al modelo original. El repo ocupa 63,3 GB en total y acumula 4.807 descargas.

Se trata de un modelo base (no instruct), por lo que no incluye plantilla de chat ni ajuste por instrucciones; su uso natural es la continuación de texto o el fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral 7B v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según model card: "up to 32K context") |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko (según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only de 7.248 millones de parámetros con atención de ventana deslizante y ventana de contexto de 32.768 tokens. El autor de esta ficha (Xylolabs) no ha realizado entrenamiento adicional: ha convertido los pesos originales a GGUF y los ha cuantizado en 18 variantes, incluyendo cuantizaciones de tipo IQ (i-quants) que emplean imatrix (etiqueta "imatrix" en el repo).

La model card documenta la degradación de cada cuantización frente a BF16 mediante KL divergence en WikiText-2 y en un conjunto held-out, junto con la precisión top-1. Los datos muestran que Q8_0 (7,703 GB) mantiene un KL de 0,000308 y un top-1 de 99,167 %, mientras que IQ1_S (1,615 GB) sube a un KL de 0,781037 y baja el top-1 a 62,784 %. El punto de equilibrio habitual, Q4_K_M (4,373 GB), presenta KL 0,008046 y top-1 95,789 % en WikiText-2.

No se dispone de información sobre el dataset de entrenamiento original de Mistral-7B-v0.3, ni sobre si hubo RLHF o DPO, en la información proporcionada. Al ser un modelo base, no se espera ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva (continuación de prompt), sin plantilla de chat nativa al ser modelo base.
- Razonamiento y conocimiento general propios de Mistral 7B v0.3.
- Generación de código y matemáticas básicas (capacidad heredada del modelo base).
- Capacidades multilingües limitadas: los metadatos declaran inglés y coreano; el modelo original está orientado principalmente al inglés.
- No incluye tool calling ni function calling nativo (modelo base sin ajuste de instrucciones).
- No incluye modo thinking, visión ni audio.
- Compatible con llama.cpp, por lo que hereda las capacidades del runtime (streaming, sampling, gramáticas GBNF, etc.).

## Casos de uso

- Continuación de texto y generación libre: usar `llama-completion -m Mistral-7B-v0.3-Q4_K_M.gguf -f prompt.txt -no-cnv` para completar prefijos de texto en tareas de redacción o generación de datos sintéticos.
- Fine-tuning posterior sobre el modelo base: partir de los pesos GGUF o del modelo original para adaptar a dominios específicos (legal, médico, código) con LoRA o SFT.
- Inferencia en portátiles y equipos de consumo: la variante Q4_K_M (4,4 GB) cabe en GPUs de 8 GB o más y en Apple Silicon con hasta 32K de contexto, según la model card.
- Prototipado local de pipelines NLP: usar IQ4_XS (3,9 GB) o Q3_K_M (3,5 GB) para pruebas rápidas en máquinas con poca VRAM antes de escalar a modelos mayores.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten seleccionar la cuantización óptima según restricciones de memoria y tolerancia a la degradación.
- Despliegue en entornos sin GPU: las variantes IQ2/IQ1 permiten ejecutar el modelo en CPU con 2-3 GB de RAM, a costa de una degradación significativa (top-1 por debajo del 85 % en IQ2_K y del 70 % en IQ1_M).
- Generación de código en local para autocompletado: con Q5_K_M o Q6_K se mantiene un top-1 superior al 97 % respecto a BF16, adecuado para asistentes de autocompletado en IDE sin conexión.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,703 GB | 0,000308 | 99,167 % | 0,000498 | 98,902 % |
| Q6_K | 5,947 GB | 0,001425 | 98,245 % | 0,002304 | 97,686 % |
| Q5_K_M | 5,128 GB | 0,002671 | 97,559 % | 0,003371 | 96,784 % |
| Q4_K_M | 4,373 GB | 0,008046 | 95,789 % | 0,008078 | 95,265 % |
| Q4_K_S | 4,145 GB | 0,010122 | 94,995 % | 0,012059 | 94,559 % |
| IQ4_NL | 4,130 GB | 0,010584 | 95,113 % | 0,013506 | 94,353 % |
| IQ4_XS | 3,912 GB | 0,011005 | 94,975 % | 0,013776 | 94,333 % |
| Q3_K_M | 3,523 GB | 0,027457 | 91,917 % | 0,036589 | 90,637 % |
| IQ3_M | 3,289 GB | 0,036483 | 91,441 % | 0,049925 | 89,402 % |
| IQ3_S | 3,186 GB | 0,037885 | 91,211 % | 0,053144 | 88,980 % |
| IQ3_XXS | 2,831 GB | 0,066923 | 87,907 % | 0,087644 | 85,520 % |
| Q2_K | 2,723 GB | 0,109719 | 85,328 % | 0,166658 | 80,882 % |
| IQ2_M | 2,504 GB | 0,127952 | 83,804 % | 0,162545 | 81,461 % |
| IQ2_S | 2,314 GB | 0,177725 | 81,074 % | 0,234873 | 77,363 % |
| IQ2_XS | 2,201 GB | 0,204583 | 79,691 % | 0,278603 | 75,647 % |
| IQ2_XXS | 1,995 GB | 0,301545 | 75,946 % | 0,397451 | 70,755 % |
| IQ1_M | 1,758 GB | 0,516130 | 69,343 % | 0,711325 | 60,618 % |
| IQ1_S | 1,615 GB | 0,781037 | 62,784 % | 0,999577 | 52,480 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,4 GB para Q4_K_M (recomendado por la model card para GPUs de 8 GB o más); 7,7 GB para Q8_0; 2,0-3,5 GB para cuantizaciones IQ2/IQ3.
- GPU recomendadas: RTX 3060 8 GB o superior, RTX 4070/4080/4090, A100/H100 para despliegues de mayor tamaño de lote. Cabe en GPUs consumer de 8 GB con Q4_K_M o inferiores.
- Apple Silicon: soportado con hasta 32K de contexto usando Q4_K_M, según la model card.
- CPU: las variantes IQ2/IQ1 (1,6-2,5 GB) permiten inferencia en CPU con RAM reducida, con penalización notable de calidad.
- Opciones de despliegue: llama.cpp (referenciado en la model card, build concreto `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), y por compatibilidad de formato GGUF, otros runtimes como Ollama o LM Studio (no citados explícitamente en la model card). El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo Hugging Face TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Mistral-7B-v0.3-GGUF | 7,248 M | 32.768 | GGUF (18 cuantizaciones) | Apache 2.0 | Cuantizaciones con métricas KL/top-1 publicadas |
| mistralai/Mistral-7B-v0.3 | 7,248 M | 32.768 | safetensors | Apache 2.0 | Modelo base original en BF16 |
| TheBloke/Mistral-7B-v0.3-GGUF | 7,248 M | 32.768 | GGUF | Apache 2.0 | Cuantizaciones GGUF de referencia de la comunidad |
| Mistral-7B-Instruct-v0.3 | 7,248 M | 32.768 | safetensors / GGUF | Apache 2.0 | Variante ajustada por instrucciones, con plantilla de chat |

La diferencia principal frente a otras cuantizaciones GGUF de Mistral-7B-v0.3 es la publicación de métricas de fidelidad (KL y top-1) para las 18 variantes, lo que facilita la selección objetiva de la cuantización.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat de forma fiable; requiere fine-tuning o prompting de continuación.
- Riesgo de alucinación propio de un modelo de 7B sin ajuste por instrucciones; no apto para tareas de alta precisión sin verificación.
- Idiomas: los metadatos declaran inglés y coreano; el rendimiento en castellano no está documentado y probablemente sea limitado.
- Las cuantizaciones por debajo de Q4_K_M degradan notablemente la calidad: IQ2_XXS cae al 70,755 % de top-1 en held-out e IQ1_S al 52,480 %.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe conservar la licencia y atribución correspondientes.
- El repo ocupa 63,3 GB; descargar todas las variantes no es práctico en discos pequeños.
- La model card cita un build específico de llama.cpp; versiones más antiguas pueden no soportar todas las cuantizaciones IQ.
- No hay benchmarks estándar publicados en la información disponible, por lo que el rendimiento en tareas concretas debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo base original: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guía de ejecución de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-gguf/
- llama.cpp (build referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- llama.cpp (repositorio principal): https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
