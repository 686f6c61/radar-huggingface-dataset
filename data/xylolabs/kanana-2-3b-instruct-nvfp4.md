# Xylolabs/kanana-2-3b-instruct-NVFP4

## Resumen

kanana-2-3b-instruct-NVFP4 es una cuantizacion NVFP4 de 4 bits (W4A16) del modelo konana-2-3b-instruct de Kakao, un small language model de 3.000 millones de parametros entrenado desde cero sobre clusters de TPU y afinado con supervised fine-tuning y aprendizaje por refuerzo. El modelo original forma parte de la serie Kanana-2 SLM, que Kakao diseno para ofrecer capacidades de razonamiento e instruccion en un parametraje compacto, con soporte de contexto de hasta 32.768 tokens.

La version publicada por Xylolabs reduce el peso de los checkpoint a 2,92 GB mediante cuantizacion NVFP4 (pesos en 4 bits, activaciones en 16 bits), con escalas de cuantizacion compartidas por capas para que vLLM pueda fusionarlas. Esta pensada para desplegarse en GPUs de consumo o en dispositivos como la NVIDIA DGX Spark, ejecutandose con el backend `modelopt_fp4` de vLLM.

Su relevancia ahora radica en que permite servir un SLM de 3B con ventana de 32K en una GPU de 12 GB, manteniendo una fidelidad frente a BF16 del 87,65% en top-1 sobre ventanas de 512 tokens. La licencia es la Kanana Open License, heredada del checkpoint original de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tag), con atencion hibrida de ventana deslizante y atencion completa |
| Parametros totales | 3B (modelo base kanana-2-3b-instruct; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits), escalas compartidas por capa |
| Idiomas soportados | no disponibles (la model card del snapshot no lo detalla; el modelo base es de Kakao, orientado a coreano e ingles) |
| Licencia | Kanana Open License (licencia `other` con terminos propios) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint cuantizado es una transformacion de `kakaocorp/kanana-2-3b-instruct` (commit `6a5d788996`), un modelo de 3B preentrenado desde cero por Kakao sobre clusters de TPU y posteriormente afinado con supervised fine-tuning y aprendizaje por refuerzo. La arquitectura se etiqueta como Qwen3 en los metadatos del repo; la familia Kanana-2 emplea un layout hibrido 3:1 de capas con sliding window attention (ventana de 1024 tokens) y capas de atencion completa, lo que reduce las lecturas de KV-cache por token hasta aproximadamente un 72,7% en contextos de 32K. No se documento ningun dato de usuario de Kakao en preentrenamiento ni en postentrenamiento.

La cuantizacion NVFP4 se aplica exclusivamente a los pesos (W4A16), con escalas de peso que vLLM puede fusionar entre capas y sin escalas de activacion en el archivo, de modo que el runtime redondea solo pesos. Sobre 80 ventanas de WikiText-2, 35 de chat y 39 held-out de 512 tokens, la divergencia KL media frente a BF16 es 0,07047 y la concordancia top-1 es del 87,65%. La perplejidad servida en vLLM con DGX Spark pasa de 17,2 (BF16) a 18,1 (NVFP4) en WikiText-2 y de 26,0 a 27,6 en held-out. Con activaciones tambien en 4 bits, la perplejidad se degrada a 30,2 y 46,5, por lo que la configuracion recomendada es W4A16.

## Capacidades

- Generacion de texto conversacional e instrucciones en un modelo afinado con SFT y RL.
- Razonamiento multi-turno con etiquetas `think` cuando el prompt lo solicita (segun el formato Qwen3 de los metadatos).
- Soporte de contexto largo de hasta 32.768 tokens gracias a la atencion hibrida con sliding window.
- Integracion en pipelines de text-generation-inference y vLLM (la model card incluye un comando `vllm serve` listo para usar).
- Disponibilidad en formato `modelopt_fp4` compatible con el backend de cuantizacion de vLLM.
- Capacidades multilingues: no disponibles en la informacion del snapshot.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en dispositivos con GPU de 12 GB: el modelo cabe en 2,9 GB de pesos mas 4,3 GB de cache KV para 32K, de modo que se puede servir localmente sin depender de la nube.
- Generacion offline en portatiles con RTX 4090 o GPU de 12 GB: usar `vllm serve` con `--quantization modelopt_fp4` y `--max-model-len 32768` permite atender peticiones de codigo, resumen o redaccion en local.
- Prototipado de agentes conversacionales: el modelo base hace instruction following tras SFT y RL, por lo que sirve como cerebro de un agente simple con estado gestionado por el orquestador.
- Evaluacion de cuantizacion NVFP4 en laboratorio: el repo publica metricas KL y top-1 comparables con BF16 y con activaciones en 4 bits, lo que permite reproducir el tradeoff precision/rendimiento en DGX Spark o GPUs con soporte NVFP4.
- Despliegue en entornos con memoria restringida en produccion: 2,9 GB de pesos permiten coexistir con otros servicios en la misma GPU mientras se mantiene un contexto largo de 32K.
- Filtrado y moderacion de texto en batch: la ventana de 32K permite procesar documentos completos en una sola peticion, aunque la calidad en idiomas distintos del coreano e ingles no esta verificada.
- Investigacion sobre modelos Qwen3 cuantizados: sirve como referencia para comparar la degradacion de perplejidad de NVFP4 W4A16 frente a W4A4 y BF16 en diferentes familias de capas.

## Benchmarks y rendimiento

| Metrica | Valor NVFP4 (W4A16) | BF16 (referencia) |
|---|---:|---:|
| Tamano de pesos | 2,92 GB | no disponible |
| WikiText-2 KL | 0,05636 | 0 |
| Chat KL | 0,08108 | 0 |
| Held-out KL | 0,07397 | 0 |
| Mean KL | 0,07047 | 0 |
| Top-1 agreement | 87,65% | 100% |
| WikiText-2 perplexity (DGX Spark, vLLM) | 18,1 | 17,2 |
| Held-out perplexity (DGX Spark, vLLM) | 27,6 | 26,0 |
| Perplexity con activaciones 4 bits | 30,2 / 46,5 | no aplica |

Las metricas KL se calcularon sobre 80 ventanas de WikiText-2, 35 de chat y 39 held-out de 512 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,9 GB de pesos mas 4,3 GB de KV-cache para un contexto de 32K; contando buffers de vLLM, se recomienda GPU de 12 GB.
- GPUs recomendadas: NVIDIA DGX Spark (verificado en la model card con `vllm 0.35.0rc1.dev499`); GPUs con soporte NVFP4 de generacion Blackwell o Hopper. El repo no detalla compatibilidad con tarjetas anteriores.
- Cabe en consumer GPU: si, en tarjetas con 12 GB o mas, como RTX 4090, siempre que el backend NVFP4 (`modelopt_fp4`) este disponible en la version de vLLM usada.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; text-generation-inference y transformers aparecen en los tags, pero la ruta documentada y verificada es vLLM. No se menciona soporte llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| kanana-2-3b-instruct-NVFP4 | 3B (no verificado) | 32.768 | NVFP4 W4A16, 2,92 GB | Kanana Open License | Hugging Face, vLLM |
| kakaocorp/kanana-2-3b-instruct | 3B | 32.768 | BF16 (upstream) | Kanana Open License | Hugging Face |
| kanana-2-1.3b-instruct | 1.3B | 32.768 | BF16 (upstream) | Kanana Open License | Hugging Face |

La familia Kanana-2 incluye tambien los modelos 3B-Base y 1.3B-Base; el 1.3B se obtiene del 3B mediante poda en cascada y destilacion. No se han publicado resultados de benchmarks comparativos con otros SLM de 3B en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible: mean KL de 0,07047 y concordancia top-1 del 87,65% frente a BF16, con perplejidad en held-out de 27,6 frente a 26,0.
- Con activaciones tambien en 4 bits la calidad cae de forma acusada (perplejidad 30,2 y 46,5); la unica configuracion documentada y recomendada es W4A16.
- Riesgo de alucinacion comun en modelos de 3B; no se publican evaluaciones de factualidad ni de seguridad.
- Idiomas soportados no documentados en el snapshot; el modelo upstream esta orientado a coreano e ingles.
- Licencia Kanana Open License (no Apache 2.0): su uso debe cumplir la legislacion aplicable y las Guidelines for Responsible AI de Kakao, y esas obligaciones se trasladan a cualquier tercero que reciba los archivos.
- El archivo `model.safetensors` fue reemplazado el 2026-12-23 (cambio en las escalas por capa y eliminacion de escalas de activacion); descargas anteriores a esa fecha deben repetirse.
- La cuantizacion depende del backend `modelopt_fp4` de vLLM y de hardware con soporte NVFP4; no se garantiza su ejecucion en GPUs mas antiguas ni en runtimes alternativos.
- El alcance del recuento de parametros de Hugging Face no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog tecnico de Kakao: https://tech.kakao.com/posts/826
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Guias responsables de IA de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Repositorio de cuantizacion Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4/blob/main/accuracy-by-size.csv
