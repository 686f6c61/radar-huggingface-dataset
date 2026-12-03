# yours-research/Pragma-1-2B

## Resumen

Pragma-1-2B es un modelo de lenguaje de pesos abiertos de 1.541.037.888 parametros (aproximadamente 1,54B) desarrollado por Yours Research. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-2B, orientado a razonamiento matematico rapido, lectura con fundamento (grounded reading), generacion de codigo y tool calling estructurado, con un enfoque de diseno muy concreto: la inferencia en el lado del cliente mediante WebGPU en navegadores y smartphones.

La relevancia del modelo reside en su huella. Frente a los 2,27B parametros del modelo upstream, Pragma-1-2B reduce el total a 1,54B mediante una poda sin perdida del vocabulario (81.920 tokens, embeddings atados), manteniendo la ventana de contexto nativa completa de 262.144 tokens. Bajo su cuantizacion WGSL de 4 bits, el modelo completo ocupa 920,30 MiB (menos de 1 GiB), lo que permite ejecutarlo integramente en el navegador sin servidor.

Arquitectonicamente emplea Qwen3_5ForCausalLM (qwen3_5_text), con 24 capas que intercalan atencion lineal Gated DeltaNet (18 capas) y atencion completa con grouped-query attention (6 capas). La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), hibrida lineal + atencion completa |
| Parametros totales | 1.541.037.888 (1,54B, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16 (repositorio principal); WGSL Q4 de 4 bits (repositorio separado, 920,30 MiB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); cuantizacion WGSL Q4 empaquetada aparte |

Datos adicionales de arquitectura: 24 capas (18 de atencion lineal + 6 de atencion completa, `full_attention_interval=4`), hidden size 2.048, intermediate size 6.144, 8 cabezas de query y 2 de KV con `head_dim=256`, vocabulario de 81.920 tokens.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y conserva su arquitectura hibrida: 24 capas en las que 18 emplean atencion lineal Gated DeltaNet y 6 emplean atencion completa con grouped-query attention (8 cabezas Q, 2 KV, head_dim 256). Esta combinacion reduce el coste de memoria en contextos largos, lo que resulta coherente con la ventana nativa de 262.144 tokens y con el objetivo de ejecucion en dispositivos con recursos limitados.

La innovacion principal documentada es la compactacion del vocabulario: se aplica una poda sin perdida hasta 81.920 tokens con embeddings atados, identica a la del modelo hermano Pragma-1-4B, lo que rebaja el total de parametros de 2,27B a 1,54B sin sacrificar el contexto nativo. El autor no detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; unicamente se menciona el entrenamiento para razonamiento matematico, lectura con fundamento, codigo y tool calling estructurado, y la existencia de un modo de pensamiento adaptativo (adaptive thinking).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat y soporte de modo de pensamiento (etiquetas think) activable mediante `enable_thinking=True`.
- Razonamiento matematico: resolucion paso a paso de problemas de aritmetica y matematicas competitivas (GSM8K, MATH-500).
- Tool calling estructurado con adherencia del 100,0% al esquema en las evaluaciones del autor.
- Recuperacion en contexto largo: 100% de acierto en passkey retrieval NIAH a 4K y 32K tokens.
- Lectura con fundamento (grounded reading), orientada a responder sobre documentos y contenido web.
- Generacion de codigo y ejecucion en sandbox (pilar de coding and sandbox en YBI-100).
- Modo de pensamiento adaptativo, que decide cuando razonar y cuando responder directamente.
- Inferencia en navegador mediante WebGPU y en moviles, con cuantizacion WGSL Q4 optimizada y hashes SHA-256 por fragmentos de 16 MiB para streaming paralelo sobre OPFS.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Asistente en navegador sin servidor: el modelo se ejecuta integramente en el cliente via WebGPU con la cuantizacion Q4 de 920,30 MiB, de modo que las consultas del usuario no salen del dispositivo. Es adecuado por su huella inferior a 1 GiB y su retencion del 100% en YBI-100 Q4.
- Tutoria matematica interactiva: resuelve problemas paso a paso (55,0% en GSM8K BF16, 52,0% en MATH-500 BF16) con modo de pensamiento activable, util en aplicaciones educativas embebidas en el navegador.
- Automatizacion de herramientas web: con un 100,0% de adherencia al esquema de tool calling, puede orquestar llamadas a APIs y funciones del navegador en flujos de asistente.
- Analisis de documentos largos en el cliente: la ventana de 262.144 tokens y el 100% en NIAH 4K/32K permiten resumir o consultar documentos extensos sin enviarlos a un servidor.
- Extraccion de datos estructurados de paginas web: el pilar de grounded reading (83,3% en Q4) lo hace util para responder preguntas citando el contenido de la pagina cargada.
- Prototipado de agentes multi-paso en movil: su tamano y su empaquetado WGSL permiten desplegar agentes ligeros en smartphones con razonamiento encadenado y llamadas a herramientas.
- Generacion y revision de codigo en entornos sandbox: el pilar de coding and sandbox (70,5% BF16) respalda tareas de autocompletado y comprobacion en editores web.
- Clasificacion y respuesta a instrucciones en pipelines ligeros: con 64,1% en IFEval Strict Q4, sirve para tareas de instruccion acotada en produccion de bajo coste.

## Benchmarks y rendimiento

Resultados del arnes zero-shot del autor (BF16 frente a WGSL Q4):

| Benchmark | Pragma-1-2B (BF16) | Pragma-1-2B (WGSL Q4) |
|---|---:|---:|
| Tool-Calling Adherence | 100,0% | 100,0% |
| Adaptive Thinking Mode | 100,0% | 75,0% |
| NIAH 4K / 32K | 100% / 100% | 100% / 100% |
| GSM8K | 55,0% | 56,0% |
| MATH-500 | 52,0% | 42,0% |
| MMLU-Pro | 26,0% | 29,0% |
| IFEval (Strict) | 60,3% | 64,1% |

Comparativa en YBI-100 (indice de 2.128 casos con ventana de 40.960 tokens) frente a modelos de menos de 4B:

| Modelo | Parametros | BF16 | WGSL Q4 | Retencion Q4 |
|---|---:|---:|---:|---:|
| Pragma-1-2B | 1,54B | 51,41 | 53,58 | 100,00% |
| MiniCPM5-2B | 2,52B | 59,03 | 47,60 | 89,41% |
| Qwen2.5-3B-Instruct | 3,09B | 52,19 | 46,23 | 93,23% |
| gemma-4-E2B-it | 5,12B (2,3B ef.) | 44,24 | 43,59 | 99,38% |
| Qwen3.5-2B (upstream) | 2,27B | 49,34 | 41,34 | 92,38% |
| LFM2.5-1.2B-Instruct | 1,17B | 41,10 | 38,27 | 96,21% |
| SmolLM3-3B | 3,08B | 38,37 | 32,47 | 94,08% |

Desglose por pilares en YBI-100: browser tools 23,6% BF16 / 21,3% Q4; grounded reading 77,8% / 83,3%; instruction following 42,5% / 42,3%; practical knowledge 42,1% / 43,7%; browser readiness 68,1% / 77,8%; coding and sandbox 70,5% / 70,1%.

## Requisitos de hardware

- Inferencia BF16: aproximadamente 3,1 GB de pesos, por lo que se recomienda al menos 4-6 GB de VRAM o ejecucion en CPU con suficiente RAM.
- Inferencia WGSL Q4: 920,30 MiB de pesos, apta para GPUs integradas, moviles y navegadores con WebGPU; el consumo real de memoria debe sumar el estado KV y el contexto.
- GPU de servidor: A100, H100 o L40S para despliegues de alto throughput en BF16; el modelo es pequeno y permite alta concurrencia.
- GPU de consumo: cabe con holgura en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares; en cuantizacion Q4 puede ejecutarse en GPUs de 4 GB o en el propio navegador.
- Despliegue: transformers (BF16), vLLM o TGI para servidor, llama.cpp/Ollama si se generan pesos GGUF (no disponibles en la informacion), y el runtime WebGPU propio del autor para navegador y movil.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo documenta el objetivo de "fast mathematical reasoning" y la idoneidad para inferencia en el cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | YBI-100 BF16 / Q4 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Pragma-1-2B | 1,54B | 262.144 | 51,41 / 53,58 | Apache-2.0 | Hugging Face (BF16 + WGSL Q4) |
| Qwen3.5-2B (upstream) | 2,27B | no disponible | 49,34 / 41,34 | no disponible | Hugging Face |
| MiniCPM5-2B | 2,52B | no disponible | 59,03 / 47,60 | no disponible | Hugging Face |
| LFM2.5-1.2B-Instruct | 1,17B | no disponible | 41,10 / 38,27 | no disponible | Hugging Face |
| SmolLM3-3B | 3,08B | no disponible | 38,37 / 32,47 | no disponible | Hugging Face |

Frente al modelo upstream, Pragma-1-2B reduce parametros en un 32% y mejora el resultado Q4 en 12,24 puntos. MiniCPM5-2B obtiene mejor puntuacion en BF16, pero su retencion tras cuantizacion Q4 cae al 89,41% y su tamano es mayor; Pragma-1-2B mantiene el 100% de retencion Q4, lo que lo hace mas fiable en el escenario de navegador.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- MMLU-Pro bajo (26,0% BF16, 29,0% Q4): el conocimiento practico general es limitado, con riesgo elevado de alucinacion en preguntas factuales fuera de su dominio.
- El pilar de browser tools obtiene solo 23,6% en BF16 y 21,3% en Q4, lo que indica fragilidad en la orquestacion de herramientas del navegador pese al 100% de adherencia al esquema.
- El modo de pensamiento adaptativo cae del 100,0% al 75,0% al pasar a Q4, por lo que la cuantizacion afecta a la seleccion del modo de razonamiento.
- MATH-500 baja de 52,0% a 42,0% en Q4: la cuantizacion degrada el razonamiento matematico complejo aunque mejore GSM8K e IFEval.
- Los benchmarks YBI-100 y el arnes de evaluacion son propiedad del propio autor del modelo, lo que introduce un posible sesgo de evaluacion; conviene validar con conjuntos independientes.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan los datos de entrenamiento ni posibles sesgos heredados del modelo base Qwen3.5-2B.
- La cuantizacion WGSL Q4 esta en un repositorio separado y requiere el runtime WebGPU del autor; no se ofrecen pesos GGUF en la informacion disponible.
- El modelo se publico el 28 de noviembre de 2026 con 267 descargas y 0 likes, por lo que la validacion de la comunidad es todavia muy escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yours-research/Pragma-1-2B
- Cuantizacion WebGPU Q4: https://huggingface.co/yours-research/Pragma-1-2B-WGSL
- Modelo hermano 4B: https://huggingface.co/yours-research/Pragma-1-4B
- Demo en navegador: https://pragma.yours.sh
- Benchmarks YBI-100: https://pragma.yours.sh/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
