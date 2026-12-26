# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es una coleccion de cuantizaciones en formato GGUF de Cloudflare/clairic, un modelo multimodal de 27B de parametros derivado de Qwen/Qwen3.8-27B y ajustado especificamente para extraccion estructurada de informacion. El paquete lo publica Xylolabs y esta pensado para su uso con llama.cpp, incluyendo el codificador de vision en archivos sidecar (mmproj) para tareas de image-text-to-text.

El modelo resuelve el problema de obtener salidas JSON estrictamente conformes a un esquema a partir de texto e imagenes, algo critico en pipelines de extraccion documental. Su relevancia practica reside en que ofrece cuantizaciones calibradas con imatrix desde 11,10 GB (Q2_K) hasta 28,62 GB (Q8_0), con metricas de divergencia KL y acuerdo top-1 frente a BF16 publicadas por el autor, lo que permite elegir el compromiso tamano/precision segun la memoria disponible.

La arquitectura subyacente corresponde a la familia Qwen3.5/Qwen3.8, con 26.895.998.464 parametros totales segun los metadatos del Hub. La licencia es Apache 2.0 y el repositorio ocupa 156,9 GB en total, incluyendo todos los ficheros de cuantizacion y los sidecars.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen/Qwen3.8-27B |
| Parametros totales | 26.895.998.464 (27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K con Q4_K_M, 64K con Q6_K, 128K con Q8_0 (segun tabla de hardware del autor); el ejemplo de arranque usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars mmproj en Q8_0 y BF16, mas imatrix |

## Arquitectura y entrenamiento

Clairic es un fine-tune de Qwen/Qwen3.8-27B orientado a extraccion estructurada de informacion, con soporte multimodal mediante un codificador de vision distribuido como archivo mmproj independiente (`mmproj-clairic-Q8_0.gguf` de 629,25 MB o `mmproj-clairic-BF16.gguf` de 931,15 MB). El modelo base pertenece a la familia Qwen3.5/Qwen3.8, aunque la model card no detalla el numero de capas, dimensiones de atencion ni si emplea mecanismos de atencion lineal o decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion: Xylolabs convirtio los pesos a GGUF y genero cuantizaciones calibradas con un fichero imatrix (`clairic.imatrix.gguf`, 23,38 MB), midiendo divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2 (80 x 512) y en texto held-out (40 x 512). El modelo admite etiquetas think, desactivables mediante `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto y extraccion estructurada de informacion con salida JSON conforme a esquema (`response_format` con `json_schema` en llama-server, o `--json-schema` en llama-cli).
- Procesamiento multimodal image-text-to-text mediante el codificador de vision en mmproj.
- Conversacion multi-turno con plantilla Jinja (`--jinja`) y soporte de modo thinking (etiquetas think).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B, aunque no documentados especificamente para esta variante.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card.
- Capacidades de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible; el campo de idiomas no aparece en los metadatos.

## Casos de uso

- Extraccion de campos desde facturas y documentos escaneados: el modelo recibe la imagen junto con un esquema JSON y devuelve la estructura solicitada, aprovechando el codificador de vision y la restriccion por `json_schema` para evitar salidas malformadas.
- Pipelines de ingesta documental en produccion: integrado via llama-server con `response_format` de tipo `json_schema`, permite normalizar contratos, formularios o tickets en un formato consumible por bases de datos sin postprocesado heuristico.
- Asistente conversacional con contexto largo: con Q6_K o Q8_0 se dispone de 64K y 128K tokens de contexto respectivamente, adecuado para sesiones multi-turno sobre documentos extensos.
- Procesamiento en equipos con memoria limitada: las variantes Q3_K_M, IQ3_M y Q2_K (13,55, 12,82 y 11,10 GB) permiten ejecutar el modelo en hosts con 16 GB de VRAM o RAM, a costa de un acuerdo top-1 de entre el 83,55% y el 90,24%.
- Servicio de extraccion sobre imagenes en lote: el par modelo + mmproj Q8_0 (629,25 MB) cabe junto a una cuantizacion Q4_K_M de 16,78 GB en GPUs de 24 GB, habilitando un servidor de extraccion visual continuo.
- Integracion en flujos de agentes de codigo: la model card incluye un prompt de arranque para agentes que ejecutan el modelo en llama.cpp, util para prototipado rapido de pipelines de extraccion.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar la cuantizacion optima para un presupuesto de memoria concreto antes de desplegar.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion frente a BF16 publicadas por el autor (llama.cpp e4b620af, `-ngl 99`, WikiText-2 80 x 512 y texto held-out 40 x 512):

| Cuantizacion | Tamano | KL WikiText-2 | KL held-out | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 28,62 GB | 0,0009 | 0,0009 | 0,0009 | 98,76% |
| Q6_K | 22,11 GB | 0,0021 | 0,0030 | 0,0025 | 97,93% |
| Q5_K_M | 19,36 GB | 0,0041 | 0,0071 | 0,0056 | 97,07% |
| Q4_K_M | 16,78 GB | 0,0128 | 0,0252 | 0,0190 | 94,72% |
| Q4_K_S | 15,63 GB | 0,0157 | 0,0302 | 0,0230 | 94,29% |
| IQ4_XS | 15,35 GB | 0,0158 | 0,0307 | 0,0233 | 93,98% |
| Q3_K_M | 13,55 GB | 0,0498 | 0,0822 | 0,0660 | 90,24% |
| IQ3_M | 12,82 GB | 0,0671 | 0,0949 | 0,0810 | 89,36% |
| Q2_K | 11,10 GB | 0,1361 | 0,2139 | 0,1750 | 83,55% |

Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_M y Q2_K) estan marcadas por el autor como destinadas a hosts con memoria limitada. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,8 GB con Q4_K_M, 22,1 GB con Q6_K y 28,6 GB con Q8_0, sin contar el mmproj (629,25 MB en Q8_0 o 931,15 MB en BF16) ni la cache KV.
- Guia de memoria del autor: 24 GB -> Q4_K_M con 32K de contexto; 32 GB -> Q6_K con 64K; 48 GB -> Q8_0 con 128K.
- GPU recomendadas: no disponible de forma explicita; por capacidad de memoria encajan A100 40/80 GB, H100 y RTX 4090 (24 GB, para Q4_K_M).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M a 32K de contexto; en GPUs de 16 GB solo con cuantizaciones de 3 bits o inferiores.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con `--jinja -ngl 99`; requiere llama.cpp e4b620af1 o posterior. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Clairic GGUF (Xylolabs) | 27B | 32K-128K segun cuantizacion | GGUF + mmproj | Apache 2.0 | Fine-tune de Qwen3.8-27B para extraccion estructurada, con metricas KL por cuantizacion |
| Cloudflare/clairic | 27B | no disponible | safetensors (pesos originales) | Apache 2.0 | Modelo base sin cuantizar del que derivan estas GGUF |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors | no disponible | Modelo base original; Clairic es un fine-tune suyo |
| Otras cuantizaciones GGUF de la misma familia | 27B | no disponible | GGUF | Apache 2.0 | El autor menciona "rivals" en BENCHMARKS.md, sin detallarlos en la informacion disponible |

## Limitaciones y advertencias

- Las cuantizaciones de 3 bits o menos (Q3_K_M, IQ3_M, Q2_K) degradan notablemente la fidelidad: el acuerdo top-1 baja al 90,24%, 89,36% y 83,55% respectivamente, con KL medio de hasta 0,1750. No son recomendables para extraccion estructurada sensible a la precision.
- El contexto maximo depende de la cuantizacion elegida (32K con Q4_K_M, 64K con Q6_K, 128K con Q8_0); planificar el despliegue con la ventana real disponible.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta variante; al ser un fine-tune para extraccion estructurada, la salida JSON puede ser formalmente valida pero factualmente incorrecta si la imagen o el texto de entrada son ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia no detallada en esta informacion; conviene verificarla antes de produccion.
- El modelo requiere llama.cpp e4b620af1 o posterior y el codificador de vision como sidecar mmproj; omitirlo deshabilita las capacidades de imagen.
- El modo thinking esta activado por defecto en la plantilla; para extraccion estructurada conviene desactivarlo con `{"enable_thinking":false}` para reducir latencia y tokens de salida.
- El repositorio completo ocupa 156,9 GB; descargar solo la cuantizacion y sidecars necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/clairic-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/accuracy-by-size.csv
