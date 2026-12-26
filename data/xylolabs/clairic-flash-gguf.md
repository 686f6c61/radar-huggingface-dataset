# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la distribucion cuantizada en formato GGUF de Cloudflare/clairic-flash, un modelo multimodal de 9B de parametros (8.953.803.264 segun los metadatos del Hub) afinado a partir de Qwen/Qwen3.5-9B para tareas de extraccion estructurada de informacion. La publica Xylolabs, que realiza la conversion a GGUF y la cuantizacion con matrices de importancia (imatrix), manteniendo la licencia Apache 2.0 del modelo base.

El modelo acepta imagenes y texto como entrada (pipeline image-text-to-text), incorpora el codificador de vision en el propio GGUF y esta disenado para generar salidas JSON conforme a un esquema proporcionado por el usuario, lo que lo hace adecuado para pipelines de extraccion de datos, clasificacion de documentos y agentes que requieren respuestas con estructura fija.

Su relevancia actual radica en que, con 5,69 GB para la cuantizacion Q4_K_M, permite ejecutar en local un modelo multimodal de 9B con decodificacion en llama.cpp y ventana de 32768 tokens en configuraciones de consumo, manteniendo una fidelidad media de 94,59% (top-1) frente a BF16. La ficha se centra en la version GGUF publicada por Xylolabs; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + LLM), base Qwen/Qwen3.5-9B (tag `qwen3_5`) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (sin definir en la model card; usado en el quickstart `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con sidecar `clairic-flash.imatrix.gguf` de 8,8 MB) |

## Arquitectura y entrenamiento

La model card indica que se trata de una cuantizacion GGUF de Cloudflare/clairic-flash, definido como un fine-tune de Qwen/Qwen3.5-9B para extraccion estructurada. La arquitectura subyacente es, por tanto, la de Qwen3.5-9B (transformer denso con capacidad multimodal), con el codificador de vision incluido en los ficheros GGUF para su uso en llama.cpp. Los tags `multimodal`, `structured-output`, `information-extraction` e `image-text-to-text` confirman el enfoque de entrada imagen+texto y la voluntad de generar salidas estructuradas.

No se confirma en la informacion disponible la composicion exacta del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO; tampoco se detalla si la decodificacion es especulativa o si existen optimizaciones de atencion lineales. Lo que si se documenta es la innovacion de cuantizacion con matrices de importancia (imatrix): la tabla de exactitud mide divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2 (80 x 512) y texto retenido (40 x 512), con llama.cpp e4b620af, `-ngl 99`. Los resultados mas relevantes: Q8_0 logra 0,0026 de KL media y 98,21% top-1; Q5_K_M, 0,0087 y 96,22%; Q4_K_M, 0,0156 y 94,59%; Q3_K_M, 0,0837 y 87,26%. Los quants por debajo de 4,5 bits/weight se marcan para hosts con memoria limitada, y en IQ1_S el top-1 cae al 46,27%.

## Capacidades

- Generacion de texto y razonamiento conversacional, con soporte de `enable_thinking` controlable via `--chat-template-kwargs '{"enable_thinking":false}'`.
- Entrada multimodal image-text-to-text: interpreta imagenes junto con texto en la misma conversacion.
- Salida estructurada: admite `response_format` con `json_schema` en llama-server y `--json-schema` en llama-cli, forzando JSON conforme a un esquema.
- Extraccion de informacion (tag `information-extraction`): disenado como fine-tune para extraer campos y entidades de documentos e imagenes.
- Tool calling / function calling: no disponible de forma explicita en la model card.
- Agentes y razonamiento multi-paso: soportado como modelo conversacional; no hay benchmarks especificos de agentes.
- Multilingue: no disponible; el autor no publica la lista de idiomas.
- Capacidades especiales: template Jinja (`--jinja`), endpoint compatible con servidores tipo API (`endpoints_compatible`), pipeline de vision integrado en llama.cpp.

## Casos de uso

- Extraccion de campos desde facturas y recibos escaneados: el modelo acepta la imagen y un texto con instrucciones, y devuelve JSON conforme a un `json_schema` con numero de factura, fecha, importe y proveedor. El schema obliga a la estructura y evita post-procesado fragil.
- Digitalizacion de formularios y encuestas: se envian imagenes de formularios rellenados y se obtiene un JSON consistente para bases de datos, aprovechando la ventana de 32768 tokens para lotes de documentos en una sola conversacion.
- Clasificacion y etiquetado automatico de imagenes y tickets de soporte: con salidas JSON que incluyen categoria, prioridad y campos extraidos, integrable en pipelines de triaje.
- Agentes de automatizacion documental: al soportar salida estructurada y ejecutarse en `llama-server`, puede actuar como backend de un agente que encadena extraccion, validacion de schema y escritura en base de datos.
- Procesamiento local de documentos sensibles: con Q4_K_M (5,69 GB) o Q5_K_M (6,50 GB) cabe en una GPU de consumo y evita enviar imagenes de documentos a la nube, util en entornos regulados.
- Pipeline CI/CD de validacion de schemas: como servidor compatible con API y salida `json_schema`, puede integrarse en tests de extraccion para comprobar que documentos de prueba se parsean correctamente antes de desplegar cambios.
- Prototipado rapido en portatiles: llama.cpp con `-ngl 99` y `-hf` unifica descarga y ejecucion; ideal para evaluar el fine-tune antes de invertir en despliegue GPU.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K). Publica una tabla de fidelidad de cuantizacion frente a BF16 en llama.cpp e4b620af, `-ngl 99`, sobre WikiText-2 (80 x 512) y texto retenido (40 x 512):

| Quant | Tamano | WikiText-2 KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0039 | 0,0014 | 0,0026 | 98,21% |
| Q6_K | 7,37 GB | 0,0060 | 0,0029 | 0,0045 | 97,31% |
| Q5_K_M | 6,50 GB | 0,0110 | 0,0064 | 0,0087 | 96,22% |
| Q4_K_M | 5,69 GB | 0,0169 | 0,0143 | 0,0156 | 94,59% |
| IQ4_NL | 5,42 GB | 0,0383 | 0,0324 | 0,0353 | 92,10% |
| Q4_K_S | 5,37 GB | 0,0256 | 0,0246 | 0,0251 | 93,06% |
| IQ4_XS | 5,27 GB | 0,0310 | 0,0281 | 0,0296 | 92,54% |
| Q3_K_M* | 4,69 GB | 0,0822 | 0,0852 | 0,0837 | 87,26% |
| IQ3_M* | 4,48 GB | 0,1017 | 0,0822 | 0,0919 | 87,32% |
| IQ3_S* | 4,37 GB | 0,1525 | 0,1121 | 0,1323 | 84,81% |
| Q2_K* | 3,93 GB | 0,1057 | 0,0994 | 0,1025 | 86,09% |
| IQ3_XXS* | 3,79 GB | 0,1306 | 0,1629 | 0,1468 | 83,23% |
| IQ2_M* | 3,41 GB | 0,2422 | 0,3148 | 0,2785 | 76,54% |
| IQ2_S* | 3,21 GB | 0,3343 | 0,4198 | 0,3771 | 72,76% |
| IQ2_XS* | 3,07 GB | 0,3364 | 0,4835 | 0,4100 | 71,87% |
| IQ2_XXS* | 2,86 GB | 0,4538 | 0,7032 | 0,5785 | 66,81% |
| IQ1_M* | 2,60 GB | 0,8224 | 1,2905 | 1,0564 | 54,56% |
| IQ1_S* | 2,45 GB | 1,2041 | 2,0191 | 1,6116 | 46,27% |

(*) Quants por debajo de 4,5 bits por peso, destinados a hosts con memoria limitada. Los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` del repo contienen rivales y top-1 por texto. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, DocVQA) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente el tamano del quant mas KV cache y buffer de vision. Referencia: Q4_K_M 5,69 GB, Q5_K_M 6,50 GB, Q6_K 7,37 GB y Q8_0 9,53 GB de pesos; anadir ~1-2 GB para KV cache con 32768 tokens segun configuracion y ~0,5-1 GB para el encoder de vision.
- Con `-ngl 99` se descarga toda la capa de red neuronal a GPU; con 16 GB de VRAM (RTX 4080/4090, L4) cabe Q8_0 con contexto medio; con 12 GB cabe Q6_K o Q5_K_M con contexto mas corto; con 8 GB cabe Q4_K_M y quants mas agresivos (Q3_K_M, IQ3_XS).
- GPU de datacenter: A100 40/80 GB, H100, L40S; en estos casos el cuello de botella no es VRAM sino throughput.
- En consumer GPU: RTX 4090 (24 GB) y RTX 4080 (16 GB) admiten sin problema los quants de 4 a 6 bits; GPU de 8 GB y sobremesa con 16 GB de RAM pueden ejecutar Q4_K_M con descarga parcial de capas.
- CPU-only: el repo contiene quants hasta IQ1_S (2,45 GB) pensados para hosts con memoria limitada; la calidad cae de forma aguda por debajo de Q3_K_M.
- Despliegue: llama.cpp (llama-server, llama-cli) con version e4b620af1 o superior; soporte de plantilla Jinja (`--jinja`). vLLM, TGI y Ollama no aparecen documentados en la model card; solo `llama-cpp` figura en los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-GGUF | ~9B (GGUF) | 32768 (usado en quickstart) | Multimodal + extraccion estructurada | Apache 2.0 | GGUF en HF, llama.cpp |
| Cloudflare/clairic-flash | ~9B | no disponible | Multimodal + extraccion estructurada | Apache 2.0 | Pesos originales en HF |
| Qwen/Qwen3.5-9B | ~9B | no disponible | LLM multimodal base | no disponible | HF, llama.cpp, vLLM |
| Qwen3-VL-8B (referencia de familia) | ~8B | no disponible | Multimodal | no disponible | HF, llama.cpp |

Comparativa adicional no disponible en la informacion proporcionada: no hay datos de benchmarks comparativos frente a alternativas publicadas por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un fine-tune de Qwen3.5-9B hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: presente como en cualquier LLM; en extraccion estructurada el `json_schema` reduce errores de formato pero no garantiza la veracidad de los valores.
- Limitaciones de contexto o idioma: el autor no publica lista de idiomas ni evaluaciones multilingues; el contexto de 32768 tokens se usa en el quickstart pero no se confirma como limite oficial.
- Cuantizacion: por debajo de Q3_K_M la divergencia KL crece notablemente (0,0837 en Q3_K_M; 0,5785 en IQ2_XXS; 1,6116 en IQ1_S con top-1 de 46,27%). Para produccion es prudente quedarse en Q4_K_M o superiores.
- Vision: no hay evaluaciones de calidad de OCR o extraccion sobre imagenes publicadas; la ventana de contexto, la resolucion de imagen y el comportamiento con documentos densos no estan cuantificados.
- Licencia: Apache 2.0 aplicada a esta cuantizacion; el autor indica que solo convertio pesos a GGUF y los cuantizo. Deben respetarse tambien las condiciones del modelo base (Cloudflare/clairic-flash) y de Qwen3.5-9B, cuya licencia no aparece explicitada en la informacion disponible.
- Produccion: el modelo requiere llama.cpp e4b620af1 o superior; versiones anteriores pueden romper el template Jinja o la salida estructurada. `endpoints_compatible` sugiere compatibilidad de API, pero no hay documentacion de throughput ni de concurrencia.
- Idiomas: al no haber lista publicada, no se garantiza calidad en castellano ni en otros idiomas distintos del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix BFP GPTQ (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/BENCHMARKS.md
- CSV de exactitud por tamano: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/accuracy-by-size.csv
- Grafica KL media: https://huggingface.co/Xylolabs/clairic-flash-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/Xylolabs/clairic-flash-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/LICENSE
