# Xylolabs/Mistral-7B-v0.3-NVFP4

## Resumen

Xylolabs/Mistral-7B-v0.3-NVFP4 es una cuantizacion en formato NVFP4 (4 bits en coma flotante de NVIDIA) de los pesos de Mistral-7B-v0.3, el modelo base de tipo decoder-only de Mistral AI con vocabulario extendido a 32.768 tokens. El modelo lo publica Xylolabs, un tercero que aplica compresion de pesos con la herramienta modelopt de NVIDIA para reducir el tamano del repositorio a 4,5 GB manteniendo una divergencia KL baja respecto al modelo en BF16. El problema que resuelve es la huella de memoria: permite servir un modelo de 7.000 millones de parametros en GPUs de 12 GB, algo inviable con pesos en BF16.

La relevancia reside en que el formato NVFP4 esta pensado para el hardware de NVIDIA (Tensor Cores FP4 en Blackwell y DGX Spark) y que Xylolabs documenta metricas de fidelidad numericamente concretas: KL media de 0,01533 en configuracion W4A16 y de 0,04097 en W4A4, con un 93,92 % y un 90,30 % de acuerdo top-1 frente a BF16. Ademas, el autor proporciona el comando exacto de lanzamiento en vLLM 0.35.0rc1.dev1031 con `--quantization modelopt_fp4`. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3), cuantizado en NVFP4 |
| Parametros totales | No disponible (el recuento del hub no esta verificado; no inferir a partir del tamano de pesos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (mencionado en la seccion de hardware de la model card) |
| Tipos de cuantizacion | NVFP4: W4A16 (pesos 4 bits, activaciones 16 bits) y W4A4 (pesos y activaciones 4 bits); etiquetado generico como "8-bit" en el hub |
| Idiomas soportados | No disponible (no especificado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; compatible con transformers, text-generation-inference y vLLM |

## Arquitectura y entrenamiento

La base es Mistral-7B-v0.3, un transformer causal denso de 7.000 millones de parametros derivado de Mistral-7B-v0.2, cuya unica diferencia documentada es la ampliacion del vocabulario hasta 32.768 tokens. No consta informacion sobre la composicion del dataset de entrenamiento, el numero de tokens ni el uso de tecnicas de alineamiento como RLHF o DPO en la informacion proporcionada.

La aportacion de esta version es unicamente la cuantizacion. Los pesos se comprimen a NVFP4 con modelopt de NVIDIA, aplicando escalas que vLLM utiliza en inferencia. Segun la model card, en la revision del 22 de diciembre de 2026 se sustituyeron los pesos para que las capas que vLLM fusiona compartan una unica escala; las descargas anteriores a esa fecha contienen un artefacto obsoleto. Los resultados de fidelidad se midieron con divergencia KL y acuerdo top-1 sobre ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out).

## Capacidades

- Generacion de texto autoregresiva en ingles como idioma principal inferido del modelo base; la lista de idiomas no esta disponible en la model card.
- Modelo base sin instrucciones: no incluye un ajuste instruct, por lo que responde a continuaciones de texto y no a dialogos guiados de forma nativa.
- Encaje en el prefijo de conversacion solo si se anaden plantillas propias; no hay chat template documentado ni mecanismos de moderacion.
- Sin capacidades de vision, audio ni multimodalidad.
- Soporte de tool calling y de agentes: no disponible; la model card no documenta funcion calling en el modelo base.
- Razonamiento multi-paso: no disponible como capacidad entrenada especifica; depende del prompting.
- Compatible con `text-generation-inference` y etiquetado como `endpoints_compatible` en el hub.

## Casos de uso

- Servicio de autocompletado y generacion de texto en GPUs de 12 GB: el modelo ocupa 4,5 GB en pesos, dejando margen para la cache KV y los buffers de vLLM, lo que permite desplegar un 7B en tarjetas consumer o en un DGX Spark sin cuantizacion adicional.
- Procesamiento por lotes de documentos largos: con 32.768 tokens de contexto y NVFP4, resulta adecuado para resumir, continuar o reformatear textos extensos en pipelines offline donde el coste por token en VRAM es critico.
- Prototipado de aplicaciones de NLP antes de pasar a modelos mayores: permite validar prompts y metricas de calidad con un modelo cuantizado cuya fidelidad frente a BF16 esta documentada (93,92 % top-1 en W4A16).
- Fine-tuning o evaluacion de tecnicas de cuantizacion: sirve como caso de referencia para comparar W4A16 frente a W4A4, con metricas KL publicadas y ficheros `accuracy-by-size.csv`.
- Despliegue en hardware Blackwell o DGX Spark: al emplear Tensor Cores FP4, es el escenario donde la aceleracion del formato NVFP4 se aprovecha de forma efectiva, usando el comando de vLLM documentado por el autor.
- Extractor de caracteristicas y scoring de secuencias: al ser un modelo base sin moderacion, puede utilizarse para calcular log-probabilidades de candidatos y puntuar respuestas en sistemas de ranking propio.
- Generacion en entornos con memoria compartida CPU-GPU: la model card indica ejecutar con `--gpu-memory-utilization 0.8` en DGX Spark para dejar memoria al CPU; sirve como plantilla de configuracion para plataformas integradas.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,46 GB | 0,01576 | 0,01345 | 0,01678 | 0,01533 | 93,92 % |
| Xylolabs NVFP4 (W4A4) | 4,46 GB | 0,03962 | 0,03704 | 0,04623 | 0,04097 | 90,30 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 9,3 | 5,1 |
| BF16, NVIDIA DGX Spark | - | 9,1 | 5,0 |

Las metricas de KL y top-1 se calcularon sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, frente a BF16 y con las escalas que aplica vLLM. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,5 GB de pesos mas 4,3 GB de cache KV para un contexto de 32.768 tokens; los buffers de vLLM se suman aparte, por lo que la model card recomienda planificar para 12 GB de GPU.
- GPU recomendadas: NVIDIA DGX Spark (entorno de referencia documentado) y GPUs NVIDIA con soporte de NVFP4, como la generacion Blackwell; el comando de lanzamiento usa `--quantization modelopt_fp4` en vLLM 0.35.0rc1.dev1031.
- Cabida en GPU consumer: si, en tarjetas con 12 GB o mas de VRAM siempre que vLLM soporte el formato NVFP4 en esa arquitectura; no se detalla el comportamiento en tarjetas anteriores a Blackwell.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Mistral-7B-v0.3-NVFP4 --quantization modelopt_fp4 --gpu-memory-utilization 0.8`), transformers y text-generation-inference (etiqueta `text-generation-inference` en el hub). No se menciona conversion a GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no se publican numeros de tokens por segundo.
- Nota de configuracion: en DGX Spark la opcion `--gpu-memory-utilization 0.8` reserva memoria para el CPU, que comparte memoria con la GPU; en GPU con memoria dedicada puede omitirse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-NVFP4 | 7B (cuantizado NVFP4, repo 4,5 GB) | 32.768 | KL media 0,01533 (W4A16) / 0,04097 (W4A4) frente a BF16; top-1 93,92 % / 90,30 % | Apache-2.0 | Hugging Face, 444 descargas |
| mistralai/Mistral-7B-v0.3 (BF16, referencia) | 7B | 32.768 | Referencia de fidelidad; sin cuantizar | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Mistral-7B-v0.3 (GPTQ, AWQ, GGUF) | 7B | 32.768 | No disponible en la informacion proporcionada | Apache-2.0 (derivadas) | Hugging Face |
| Modelos de 7B comparables (Llama 3 8B, Qwen 2.5 7B) | 7-8B | No disponible | No disponible; no se publican benchmarks comparativos en esta ficha | Licencias propias | Hugging Face |

## Limitaciones y advertencias

- El modelo base no incluye mecanismos de moderacion ni ajuste instruct; la propia model card de Mistral advierte de que no respeta guardrails y que no debe desplegarse sin moderacion en entornos que la requieran.
- Riesgo de alucinacion contenido en la generacion: el proceso de cuantizacion introduce deriva numerica mensurable (KL media 0,01533 en W4A16 y 0,04097 en W4A4; perplejidad en WikiText-2 de 9,3 frente a 9,1 en BF16), que puede acumularse en generaciones largas.
- La cuantizacion W4A4 degrada mas el acuerdo top-1 (90,30 % frente al 93,92 % de W4A16); conviene usar W4A16 cuando la fidelidad sea prioritaria.
- Requiere kernels que soporten NVFP4: no hay indicacion de conversion a GGUF ni de ejecucion en llama.cpp u Ollama, lo que limita el despliegue fuera de vLLM, transformers y TGI.
- Los pesos anteriores al 22 de diciembre de 2026 contienen escalas no unificadas en capas fusionadas por vLLM; es obligatorio redescargar el repositorio.
- La lista de idiomas soportados no esta documentada en la model card; el modelo base esta orientado al ingles, por lo que el rendimiento en castellano no esta garantizado.
- El recuento de parametros del hub no esta verificado; no debe inferirse el tamano desde el tamano de pesos.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar avisos y atribucion del modelo base Mistral-7B-v0.3.
- El repositorio tiene pocas descargas (444) y ninguna valoracion en el hub en la fecha de consulta; conviene validar la fidelidad en el dominio propio antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/blob/main/BENCHMARKS.md
- Datos por tamano: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/blob/main/accuracy-by-size.csv
