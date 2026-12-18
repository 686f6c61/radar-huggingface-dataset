# Yektsu/Kutsukey-Bilge-9B-Omni-v3.1

## Resumen
Kutsukey-Bilge-9B-Omni-v3.1 es un ajuste fino comunitario del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario Yektsu y publicado en Hugging Face. Se trata de un modelo de generacion de texto de ~9.030 millones de parametros (arquitectura Qwen3, segun las etiquetas del repositorio) orientado a turco e ingles, con capacidades combinadas de respuesta directa, razonamiento paso a paso (etiquetas think) y llamada a herramientas (etiquetas tool_call).

El modelo resuelve el problema de disponer de un asistente conversacional en turco con soporte nativo de tool calling y modo de razonamiento, algo poco comun en modelos de 9B. Su relevancia radica en que combina tres modos de operacion en un unico checkpoint BF16, con versiones GGUF cuantizadas (IMATRIX y estandar) publicadas en un repositorio separado y evaluaciones propias sobre tool calling zero-shot, GSM8K-TR y "higiene" de salida directa.

El autor declara explicitamente que se trata de un trabajo comunitario independiente, sin vinculo, aprobacion ni certificacion de TUBITAK o TUBITAK BILGEM, y se distribuye bajo la licencia bilge-community-license-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun etiquetas del repositorio) |
| Parametros totales | 9.031.693.312 (~9,03 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (repo principal), GGUF Q4_K_M, Q5_K_M, Q8_0 (repo GGUF) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-license-1.0 (etiqueta "other") |
| Formato de pesos | safetensors (BF16), GGUF e IMATRIX (repo GGUF) |

## Arquitectura y entrenamiento
El modelo parte de BILGEM-AI/Bilge-9B-base (arquitectura Qwen3) y se entrena en dos fases segun la model card. La fase 1 (v3) utiliza un dataset de aproximadamente 20.500 ejemplos en turco e ingles con mezcla de datos directos, de razonamiento (etiquetas think) y de tool calling, mediante LoRA puro en BF16 con r=32 y alpha=32, mas un entrenamiento quirurgico de las etiquetas tool_call sobre ranuras de tokens especiales no utilizadas (id=6 e id=7). La fase 2 (patch_v3_1) es un micro-ajuste de ~1.900 ejemplos sin truncar (<=896 tokens), con learning rate 1.5e-5, r=16, alpha=32 y 1 epoca, destinado a corregir fugas de HTML/emoji y bucles excesivamente largos de razonamiento.

Como calibracion de las cuantizaciones IMATRIX se reportan 60 chunks y 252 tensores, con una perplejidad de 3,9397 +/- 0,09312. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en turco e ingles.
- Modo directo (respuesta concisa sin razonamiento explicito).
- Modo de razonamiento con etiquetas think para problemas de matematicas y logica.
- Tool calling / function calling mediante etiquetas tool_call con payload JSON (`{"name": ..., "arguments": {...}}`).
- Capacidad de abstencion declarada: el modelo puede rechazar llamadas cuando no hay herramienta adecuada (aunque la tabla de evaluacion muestra 0% de abstencion en el conjunto negativo).
- Razonamiento multi-paso dentro del bloque think.
- No se declaran capacidades de vision, audio ni multimodalidad pese al sufijo "Omni" del nombre.
- No se declara soporte de agentes autonomos ni planificacion de largo horizonte mas alla del tool calling de un turno.

## Casos de uso
- Asistentes conversacionales en turco: el modelo esta afinado especificamente para turco e ingles, con modos directo y de razonamiento, lo que lo hace adecuado para chatbots de atencion al cliente en mercados turcoparlantes donde otros modelos 9B tienen un rendimiento mas debil.
- Integracion en pipelines de function calling: el formato tool_call con JSON validado (100% JSON valido en las pruebas del autor) permite conectarlo a APIs externas, bases de datos o servicios REST en aplicaciones de automatizacion.
- Resolucion de problemas matematicos en turco: el modo think eleva la precision en GSM8K-TR del 51,48% del modelo base al 67-70% en las cuantizaciones evaluadas, util para tutoria o generacion de ejercicios resueltos.
- Despliegue en hardware de consumo: las versiones GGUF Q4_K_M (5,2 GB) y Q5_K_M (6,1 GB) caben en GPUs de 8-10 GB de VRAM, lo que permite ejecutar el modelo en estaciones de trabajo o portatiles con RTX 4060/5060 Ti.
- Prototipado de agentes con razonamiento explicito: el bloque think permite auditar el razonamiento del modelo en aplicaciones de soporte tecnico o analisis de incidencias, aunque el autor advierte de posibles bucles largos.
- Generacion de texto directo en produccion: la evaluacion de "higiene" reporta 97,5% de EOS limpio y 0% de fugas de etiquetas o emojis en modo directo, lo que reduce la necesidad de post-procesado.
- Evaluacion comparativa de cuantizaciones: el repositorio GGUF incluye mediciones de velocidad (hasta 71,9 tok/s en Q4_K_M con RTX 5060 Ti) utiles para decidir el compromiso calidad/latencia en despliegues reales.

## Benchmarks y rendimiento
Los datos provienen de la model card del autor, medidos con llama.cpp b13269 sobre RTX 5060 Ti 16 GB, decodificacion greedy (temperature=0.0, top_k=1, top_p=1.0, seed=42). Las versiones BF16 no se han medido ("Henuz olculmedi").

Tool calling zero-shot con herramientas no vistas (100 preguntas: 75 positivas + 25 negativas):

| Modelo / Quant | Strict Pass (Pos) | JSON valido | Tool Name | Schema valido | Args Match | EOS limpio (Pos) | Abstencion (Neg) |
|---|---|---|---|---|---|---|---|
| Q4_K_M (IMATRIX) | 84,00% (63/75) | 100,00% | 96,00% | 94,67% | 85,33% | 100,00% | 0,00% (0/25) |
| Q5_K_M (IMATRIX) | 86,67% (65/75) | 100,00% | 96,00% | 94,67% | 88,00% | 100,00% | 0,00% (0/25) |
| Q8_0 | 84,00% (63/75) | 100,00% | 96,00% | 94,67% | 85,33% | 100,00% | 0,00% (0/25) |

GSM8K-TR (malhajar/gsm8k_tr-v0.2, 100 preguntas, seed=42, max_tokens=1024):

| Modelo / Quant | Exact Accuracy | think valido | Completados <1024 tok | Tokens medios |
|---|---|---|---|---|
| Bilge-9B-base (oficial) | 51,48% | no disponible | no disponible | no disponible |
| Q4_K_M (IMATRIX) | 67,00% | 91,00% | 89/100 | 458,0 |
| Q5_K_M (IMATRIX) | 70,00% | 95,00% | 93/100 | 446,3 |
| Q8_0 | 69,00% | 90,00% | 90/100 | 470,7 |

Higiene en modo directo (40 preguntas: 25 TR + 15 EN):

| Modelo / Quant | EOS limpio | Cero fugas de etiquetas | Cero fugas de emojis | Tokens medios |
|---|---|---|---|---|
| Q4_K_M (IMATRIX) | 97,50% | 100,00% | 100,00% | 111,5 |
| Q5_K_M (IMATRIX) | 97,50% | 100,00% | 100,00% | 100,2 |
| Q8_0 | 95,00% | 100,00% | 100,00% | 108,2 |

Velocidad y VRAM (llama-bench -p 512 -n 128 -ngl 99 -r 3):

| Archivo | Tamano | Metodo | pp512 (tok/s) | tg128 (tok/s) | VRAM (RTX 5060 Ti) |
|---|---|---|---|---|---|
| Q4_K_M | 5,2 GB | IMATRIX | 3470,04 | 71,90 | ~8,22 GiB |
| Q5_K_M | 6,1 GB | IMATRIX | 3167,00 | 63,59 | ~9,10 GiB |
| Q8_0 | 9,0 GB | Estandar | 3238,57 | 41,69 | ~12,84 GiB |

## Requisitos de hardware
- VRAM estimada: ~8,22 GiB para Q4_K_M, ~9,10 GiB para Q5_K_M y ~12,84 GiB para Q8_0 (medidos en RTX 5060 Ti 16 GB). El repo BF16 ocupa 18,1 GB, por lo que requiere ~20 GB de VRAM o descarga en CPU.
- GPU recomendadas: RTX 5060 Ti 16 GB (configuracion usada por el autor), RTX 4090, A100 o H100 para BF16; RTX 4060 Ti 16 GB, RTX 4070 o superiores para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: si, con Q4_K_M o Q5_K_M en GPUs de 8-10 GB de VRAM; Q8_0 requiere al menos 12-13 GB.
- Opciones de despliegue: llama.cpp (probado con b13269 y CUDA 13.5), GGUF compatible con Ollama y LM Studio; para BF16, vLLM o TGI con soporte Qwen3.
- Latencia y throughput: 71,90 tok/s en generacion y 3470 tok/s en prompt con Q4_K_M; 63,59 tok/s con Q5_K_M; 41,69 tok/s con Q8_0 (RTX 5060 Ti, -ngl 99).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco | Notas |
|---|---|---|---|---|---|
| Kutsukey-Bilge-9B-Omni-v3.1 | 9,03 B | no disponible | bilge-community-license-1.0 | Turco/ingles, tool calling, razonamiento | Ajuste comunitario sobre Bilge-9B-base |
| BILGEM-AI/Bilge-9B-base | ~9 B | no disponible | licencia Bilge | Turco/ingles | Modelo base oficial; 51,48% en GSM8K-TR |
| Qwen3-8B | ~8 B | no disponible | Apache 2.0 (segun el modelo original Qwen3) | Multilingue general | Arquitectura de referencia del ajuste |
| Llama 3.1 8B Instruct | 8,03 B | 128K (dato publico del modelo original) | Llama 3.1 Community License | Multilingue general | Alternativa popular en el mismo rango de tamano |

La comparativa de rendimiento directo con Qwen3-8B o Llama 3.1 8B no esta disponible en la informacion proporcionada; los datos publicados solo comparan con Bilge-9B-base en GSM8K-TR.

## Limitaciones y advertencias
- El autor declara que es un trabajo comunitario independiente sin respaldo, aprobacion ni certificacion de TUBITAK BILGEM.
- Abstencion en tool calling: 0% en el conjunto negativo (0/25), es decir, el modelo no rechaza llamadas cuando deberia; esto puede provocar ejecuciones erroneas de herramientas en produccion.
- Posibles bucles largos de razonamiento (la fase patch_v3_1 se creo precisamente para mitigarlos), lo que puede incrementar latencia y coste.
- Solo turco e ingles; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no especificada en la informacion disponible; no se puede garantizar el manejo de conversaciones largas sin verificar la configuracion.
- Licencia bilge-community-license-1.0: es necesario revisar el texto de la licencia antes de uso comercial, ya que no es una licencia permisiva estandar (Apache/MIT).
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factualidad ni de sesgos publicadas.
- El sufijo "Omni" no implica multimodalidad; no se declaran capacidades de vision ni audio.
- Rendimiento en BF16 sin medir: las cifras de calidad corresponden solo a cuantizaciones GGUF.
- El modelo tiene 113 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces
- Repositorio principal (BF16): https://huggingface.co/Yektsu/Kutsukey-Bilge-9B-Omni-v3.1
- Repositorio GGUF/IMATRIX: https://huggingface.co/Yektsu/Kutsukey-Bilge-9B-Omni-v3.1-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset de evaluacion GSM8K-TR: https://huggingface.co/datasets/malhajar/gsm8k_tr-v0.2
