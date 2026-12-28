# Xylolabs/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de coma flotante con escala de bloque) del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por Xylolabs el 13 de diciembre de 2026. El modelo original es un transformer de mezcla de expertos (MoE) de la familia MiniCPM5 de OpenBMB, con 15.000 millones de parametros totales y 2.500 millones activos por token, disenado para generacion de texto conversacional. La version NVFP4 reduce el peso del repositorio a 10,3 GB, lo que permite servirlo en una GPU de 16 GB junto con la cache de contexto.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de bajo coste para un modelo MoE de 15B: la cuantizacion NVFP4 de Xylolabs esta pensada especificamente para vLLM, con una perdida de fidelidad medida frente al modelo en BF16 (KL medio de 0,0467 y una tasa de coincidencia top-1 del 91,4 % en WikiText-2). Es un punto de entrada practico para evaluar MiniCPM5 en produccion antes de comprometerse con el peso completo en BF16.

La ficha se limita a los datos publicados por el autor de la cuantizacion y la model card enlazada; no se dispone de informacion sobre el entrenamiento del modelo base ni de resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tipo `minicpm5_moe` (según tag de Hugging Face) |
| Parametros totales | 15B (según nombre del modelo; el recuento no está verificado) |
| Parametros activos | 2.5B (según nombre del modelo; no verificado) |
| Longitud de contexto | 32.768 tokens (valor usado en la guía de arranque con vLLM; no se confirma el máximo nativo) |
| Tipos de cuantizacion | NVFP4 (4 bits, escala de bloque), con activaciones en BF16 según la model card; tags: `nvfp4`, `compressed-tensors`, `8-bit` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`), compatible con transformers y vLLM |
| Tamano del repositorio | 10,3 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Fecha de creacion | 2026-12-13 |
| Descargas | 595 |

## Arquitectura y entrenamiento

La informacion disponible describe la cuantizacion, no el entrenamiento del modelo original. El modelo base es un MiniCPM5 de arquitectura MoE con 15B de parametros totales y 2,5B activos por token; la model card de Xylolabs no detalla la configuracion de expertos, el numero de capas ni la composicion del dataset de entrenamiento. Tampoco se indica si el modelo base paso por fases de RLHF, DPO u otro ajuste por preferencias.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion a NVFP4. Segun la model card, los pesos se comprimen a 4 bits con escala de bloque y las activaciones se mantienen en BF16, y se mide la fidelidad frente al modelo BF16 con tres conjuntos: WikiText-2, chat y texto retenido. El resultado declarado es un KL medio de 0,0467, un KL de 0,0327 en WikiText-2 y tasas de coincidencia top-1 del 91,4 %, 91,7 % y 91,8 % respectivamente. La model card remite a un archivo BENCHMARKS.md con textos y metodos de otros publicadores, no incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Matematicas: no confirmado en la informacion disponible.
- Vision: no disponible; el pipeline declarado es solo texto.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la model card menciona un flujo de "quickstart con agentes" para arrancar el modelo con vLLM, pero se refiere al proceso de despliegue, no a capacidades de agente del modelo.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no mencionado en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto (valor configurado en vLLM), y la cuantizacion NVFP4 reduce el peso a 10,3 GB, lo que permite desplegarlo en una GPU de 16 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio proporciona metricas de fidelidad frente a BF16 (KL medio 0,0467, top-1 del 91,4 %), lo que lo hace util como referencia para decidir si la perdida de calidad es aceptable antes de migrar a NVFP4.
- Inferencia de alto throughput en servidor: al ser un MoE con 2,5B parametros activos, el coste por token es bajo; en una H200 con vLLM y `--max-num-seqs 64` se pueden atender varias secuencias concurrentes.
- Backend para aplicaciones de generacion de texto en entornos con restricciones de VRAM: la combinacion de 10,3 GB de pesos y 0,9 GB de cache para 32K de contexto encaja en GPUs de 16 GB, adecuadas para entornos de desarrollo o servidores de gama media.
- Prototipado de pipelines de text-generation con transformers: la libreria declarada es transformers y los pesos estan en safetensors, por lo que se integra en flujos de evaluacion con la API estandar.
- Despliegue via vLLM con endpoints compatibles con OpenAI: el tag `endpoints_compatible` y el comando `vllm serve Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 --max-model-len 32768 --max-num-seqs 64` permiten levantarlo como servicio HTTP en una H200 con vLLM 0.35.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 10,282 GB |
| KL medio | 0,0467 |
| KL WikiText-2 | 0,0327 |
| Top-1 WikiText-2 | 91,4 % |
| KL chat | 0,0739 |
| Top-1 chat | 91,7 % |
| KL texto retenido | 0,0335 |
| Top-1 texto retenido | 91,8 % |

Las metricas se midieron con activaciones en BF16 y comparan la salida del modelo cuantizado con la del modelo BF16 en tres conjuntos de texto.

## Requisitos de hardware

- VRAM estimada: 10,3 GB para los pesos, 0,9 GB de cache para un contexto de 32K y buffers de vLLM adicionales; la model card recomienda planificar para una GPU de 16 GB.
- GPU recomendadas: NVIDIA H200 para el despliegue de referencia (vLLM 0.35.0); no se especifican otras GPUs compatibles con el formato NVFP4.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el formato NVFP4 y el despliegue con vLLM no se documentan para RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: vLLM (documentado, version 0.35.0) y transformers (libreria declarada). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 (este) | 15B totales, 2,5B activos | 32K (configurado en vLLM) | Apache 2.0 | NVFP4, safetensors |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales, 2,5B activos | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de contexto de modelos comparables adicionales en la informacion proporcionada. La unica alternativa documentada es el modelo base sin cuantizar en BF16, del que no se ofrecen benchmarks en esta ficha.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad frente al modelo BF16: un KL medio de 0,0467 y una coincidencia top-1 del 91,4 % en WikiText-2. En tareas que dependen de detalles finos, la calidad puede degradarse.
- El recuento de parametros (15B totales, 2,5B activos) procede del nombre del modelo y no esta verificado; el tamano real de los pesos es de 10,3 GB en cuantizacion NVFP4.
- No se han publicado resultados de benchmarks estandar, por lo que no es posible validar el rendimiento en razonamiento, codigo o matematicas.
- No hay informacion sobre los sesgos del modelo base ni sobre su composicion de datos de entrenamiento.
- No hay informacion sobre los idiomas soportados; la model card no declara una lista de lenguas.
- El riesgo de alucinacion no esta cuantificado para esta cuantizacion concreta.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse los archivos LICENSE y NOTICE del repositorio, y las condiciones del modelo base.
- El despliegue documentado es solo con vLLM 0.35.0 en una H200; no hay datos de latencia, throughput ni compatibilidad con GPUs de consumo.
- No se conoce la longitud maxima nativa de contexto; los 32.768 tokens son el valor usado en la guia de arranque, no necesariamente el limite maximo del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-nvfp4/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/NOTICE
