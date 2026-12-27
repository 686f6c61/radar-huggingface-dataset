# Xylolabs/Qwen3-14B-NVFP4

## Resumen

Xylolabs/Qwen3-14B-NVFP4 es una version cuantizada a NVFP4 del modelo Qwen3-14B de Alibaba Qwen, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de 14.000 millones de parametros convertido a precision FP4 (formato E2M1 con grupo de 16) mediante la herramienta ModelOpt de NVIDIA, con calibracion OBS/GPTQ aplicada a las 40 capas del decoder. Las embeddings, las normalizaciones y la cabeza de salida (lm_head) se mantienen en BF16, de modo que el checkpoint completo ocupa 10,54 GB repartidos en tres shards.

Su relevancia radica en que reduce el peso del modelo original (28 GB en BF16) a aproximadamente un 37 % sin degradar de forma apreciable la calidad: el KL medio frente a BF16 es de 0,02585 con pesos redondeados a 4 bits y activaciones en 16 bits (W4A16), y de 0,06571 cuando tambien se redondean las activaciones (W4A4, disponible en GPU Blackwell). Ademas, funciona directamente en vLLM con el flag especifico de ModelOpt FP4, lo que permite servir el modelo en una unica GPU H200 con 32.768 tokens de contexto.

Es una opcion pensada para despliegue en produccion sobre hardware NVIDIA reciente (Blackwell, H200, DGX Spark), no para inferencia en CPU ni en GPU de consumo. La ficha se basa en la informacion disponible del repositorio de Hugging Face y de la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3 (40 capas decoder) |
| Parametros totales | 14B (modelo base Qwen/Qwen3-14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt, FP4 E2M1, grupo de 16), W4A16 por defecto y W4A4 en Blackwell; embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible en la informacion del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 shards, 10,54 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-14B original: un transformer decoder-only de 40 capas y 14.000 millones de parametros, sin mezcla de expertos. Sobre esa base, Xylolabs ha aplicado una cuantizacion de solo entrenamiento (PTQ) con ModelOpt de NVIDIA en formato NVFP4, que representa los pesos en FP4 (E2M1) agrupados en bloques de 16 elementos. La calibracion se ha realizado con OBS/GPTQ sobre todas las 40 capas del decoder, partiendo de la revision `40c069824f` del checkpoint upstream de Qwen/Qwen3-14B. Las embeddings, las capas de normalizacion y la cabeza de salida se mantienen en BF16 para preservar la precision en los extremos de la red.

En GPU Blackwell, el runtime de vLLM puede ademas redondear las activaciones a 4 bits (W4A16 pasa a W4A4); en GPU anteriores como la H200 solo se cuantizan los pesos. Segun la model card, el checkpoint se reemplazo el 23 de diciembre de 2026 para unificar las escalas de las capas que vLLM fusiona, por lo que versiones antiguas deben descargarse de nuevo. No se proporcionan datos sobre el corpus de entrenamiento original de Qwen3-14B, ni sobre procesos de RLHF/DPO, en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en multiples turnos (el pipeline declarado es `text-generation`).
- Razonamiento y resolucion de problemas, heredados del modelo base Qwen3-14B.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Qwen3; sin verificacion independiente en la informacion disponible).
- Modo de razonamiento con etiquetas think, propio de Qwen3 (no confirmado en la model card, pero inherente al linaje del modelo base).
- Compatibilidad con `text-generation-inference` y endpoints compatibles con API de OpenAI.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada, aunque se espera por herencia del modelo base.
- Capacidades multilingues: no disponible; la model card no detalla idiomas.
- Vision y audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Despliegue en produccion con cuantizacion FP4 sobre Blackwell o H200: el checkpoint de 10,54 GB permite servir Qwen3-14B con contexto de 32.768 tokens en una unica GPU de 80 GB o en DGX Spark, reduciendo el coste de memoria frente a los 28 GB del BF16.
- Asistentes conversacionales con contexto largo: la ventana de 32.768 tokens y el formato compatible con endpoints OpenAI permiten integrar el modelo en plataformas de atencion al cliente con historial extenso y multiples sesiones.
- Servicio de inferencia en vLLM con el flag `--quantization modelopt_fp4`: encaja en pipelines existentes de vLLM/TGI sin cambios en el codigo de aplicacion, aprovechando el kernel FP4 nativo del hardware.
- Prototipado rapido en entornos cloud con GPU Blackwell o DGX Spark: al reducirse la huella de memoria, es posible levantar instancias mas pequenas o consolidar varios servicios por GPU.
- Generacion de codigo asistida en equipos de desarrollo: el modelo base Qwen3-14B destaca en tareas de codigo y el checkpoint cuantizado mantiene una concordancia top-1 del 93,99 % con BF16, por lo que es viable para autocompletado y generacion de tests.
- Evaluacion de tecnicas de cuantizacion en investigacion: la model card publica metricas detalladas (KL, perplejidad en WikiText-2, acuerdo top-1) que sirven como referencia reproducible para comparar metodos de compresion a 4 bits.
- Razonamiento sobre documentos extensos: los 32.768 tokens permiten resumir informes tecnicos o analizar contratos en una sola pasada, manteniendo calidad cercana a BF16 (perplejidad 13,4 frente a 13,1 en H200).

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K), pero si metricas de fidelidad frente a BF16 medidas en 80 ventanas de WikiText-2, 39 de chat y 40 de validacion (512 tokens cada una):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,54 GB | 0,02796 | 0,02986 | 0,01973 | 0,02585 | 93,99 % | 6/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 10,54 GB | 0,06980 | 0,06866 | 0,05868 | 0,06571 | 89,91 % | 7/7 (BF16 7/7) |

| Configuracion en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | Solo pesos | 13,4 | 10,3 |
| BF16, NVIDIA H200 | - | 13,1 | 10,3 |
| Xylolabs NVFP4, NVIDIA DGX Spark | Pesos y activaciones | 13,7 | 10,4 |
| BF16, NVIDIA DGX Spark | - | 13,1 | 10,3 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para los pesos: 10,54 GB en NVFP4; el modelo BF16 equivalente ocupa unos 28 GB. A esto hay que anadir la cache KV para contexto (hasta 32.768 tokens) y el buffer de activaciones.
- GPU recomendadas: NVIDIA H200 (80 GB) con cuantizacion W4A16; GPU Blackwell (por ejemplo, B200 o DGX Spark) con cuantizacion W4A4, que activa el redondeo de activaciones a 4 bits.
- GPU de consumo: no es adecuada para GPU consumer con cuantizacion NVFP4, ya que los kernels FP4 de ModelOpt requieren arquitecturas recientes de centro de datos; no hay informacion de soporte en RTX 4090 o similares.
- Opciones de despliegue: vLLM (recomendado y probado, version 0.35.0 segun la model card) con `--quantization modelopt_fp4 --max-model-len 32768`; tambien compatible con text-generation-inference y endpoints compatibles con API de OpenAI. No se mencionan soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se indica que el ejemplo de despliegue se ejecuta en una unica GPU H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-NVFP4 | 14B | 32.768 tokens | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-14B | 14B | No disponible en la informacion | BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones alternativas de Qwen3-14B (GPTQ, AWQ, GGUF) | 14B | No disponible | 4-8 bits | Heredada de Qwen (Apache 2.0 en el base) | No verificado en la informacion |

Las cuantizaciones alternativas permiten ejecutar Qwen3-14B en GPU de consumo y CPU, pero no aplican los kernels FP4 nativos de NVIDIA ni ofrecen las metricas de fidelidad detalladas que publica este checkpoint. El modelo base BF16 mantiene una concordancia del 100 % consigo mismo, pero exige cerca del triple de memoria. No hay modelos comparables de otros autores documentados en la informacion disponible.

## Limitaciones y advertencias

- Requiere hardware NVIDIA reciente: los kernels NVFP4 son propios de Blackwell y H200; no funcionara en GPU consumer ni en entornos CPU.
- Diferencia de comportamiento segun GPU: en H200 se redondean solo los pesos (W4A16) y en Blackwell tambien las activaciones (W4A4), con una perdida de calidad algo mayor (KL medio 0,06571 frente a 0,02585, y top-1 del 89,91 % frente al 93,99 %).
- Riesgo de alucinacion: inherente a los modelos de 14B; el checkpoint reduce la precision numerica, aunque las metricas frente a BF16 muestran solo un impacto minimo en perplejidad y top-1.
- Sin datos de idiomas ni evaluaciones multilingues en la informacion disponible; no se puede garantizar calidad fuera del ingles o chino del modelo base sin verificacion.
- La model card advierte de que los tres shards se reemplazaron el 23 de diciembre de 2026 para unificar escalas en capas que vLLM fusiona; versiones anteriores pueden comportarse de forma inconsistente en vLLM.
- El contexto maximo practico depende de la memoria disponible tras reservar el buffer de activaciones; 32.768 tokens es el valor de ejemplo, no un limite verificado exhaustivamente.
- Licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y suministro de la licencia; no hay CLA ni restricciones adicionales documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Guia de ejecucion en Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-14b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de KL medio: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/resolve/main/accuracy-top1-dark.png
