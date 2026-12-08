# TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.50

## Resumen

MiniCPM5-15B-A2.5B-TFQ-2.50 es una cuantizacion del modelo Mixture-of-Experts openbmb/MiniCPM5-15B-A2.5B realizada por TensorFold mediante su codec propietario TFQ (TensorFold Quantization), en su variante TFP6 v6. El checkpoint resultante ocupa 7,04 GB frente a los 30,02 GB del modelo base en BF16, una reduccion del 76,6 %, manteniendo intactos en BF16 todos los pesos no pertenecientes a las capas MoE (embeddings, lm_head, capa densa L00, atencion con puerta de las 28 capas, normalizaciones y routers en FP32).

El modelo base es un transformer MoE de 28 capas decodificadoras (una densa y 27 MoE), con 160 expertos enrutados top-16 mas un experto compartido, dimension oculta H=2048, intermedia I=512 y vocabulario de 130.560 tokens. La cuantizacion aplica un esquema de asignacion de bits por capa basado en MCKP con jacobiano SwiGLU, con expertos compartidos protegidos a 6,0 bpw y expertos enrutados entre 1,5 y 5,0 bpw, lo que da una media de 2,50 bpw en el bloque MoE.

Su relevancia practica es que permite ejecutar un MoE de gran tamano nominal en GPUs de 8-10 GB o en un Mac de 16 GB, un rango de hardware consumer, a costa de una degradacion medible pero moderada en fidelidad de distribucion (KL de 0,0994 en WikiText-2 64x4K, top-1 del 86,57 % respecto al modelo BF16 de referencia). Es, por tanto, una opcion para prototipado y despliegue en hardware limitado, no un sustituto del checkpoint original en escenarios de maxima calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas: L00 densa + L01-L27 MoE), atencion GQA con puerta |
| Parametros totales | 1.328.077.024 (segun safetensors del repo); el nombre comercial indica 15B-A2,5B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | 2,5B (segun nombre del modelo base; no verificado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 nativo con signo, zero-LUT, FLAG_A8_HADAMARD); 2,50 bpw medio en MoE, expertos compartidos a 6,0 bpw, resto en BF16 |
| Idiomas soportados | no disponible (el calibrado incluye un 22 % multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards .tffp6 para MoE + tensores BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con mezcla de expertos: 27 capas MoE con 160 expertos enrutados y seleccion top-16, mas un experto compartido por capa; una capa densa inicial (L00); atencion GQA con puerta; dimension oculta 2048 e intermedia 512 (multiplos exactos de 128, sin relleno TFP6); vocabulario de 130.560 tokens. Los routers se mantienen en FP32 y el resto de componentes no MoE en BF16 original.

La cuantizacion de TensorFold no reentrena el modelo: es post-entrenamiento. El proceso incluye calibracion con 1.048.576 tokens diversos (512 secuencias de 2.048 tokens en cinco dominios: 22 % multilingue, 22 % codigo, 18 % matematicas/CoT, 18 % chat/tool-calling, 20 % prosa FineWeb-Edu, deduplicado por SHA-256 y sin solapamiento con WikiText-2 ni con conjuntos de evaluacion), propagacion cruzada secuencial A8 entre capas L01-L27 y una busqueda de escala con pulido por grupos. La asignacion de bits por capa usa MCKP temperado sobre el jacobiano SwiGLU (power=0,75, floor_frac=0,10, refuerzo de +0,35 bpw en las capas extremas L01 y L27) y water-filling por SNR inversa. Los 27 shards MoE estan verificados con XXH64.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational en el repo).
- Generacion de codigo (etiqueta coding en el repo; el calibrado dedica un 18 % a codigo).
- Razonamiento y cadenas de pensamiento (18 % del calibrado en matematicas/CoT).
- Tool calling y function calling (18 % del calibrado en chat/tool-calling).
- Capacidades multilingues parciales (22 % del calibrado multilingue; lista de idiomas no publicada).
- Inferencia en Apple Silicon y CUDA (etiquetas apple-silicon y cuda).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Prototipado en portatil con GPU de 8-10 GB: el checkpoint de 7,04 GB cabe en VRAM consumer, permitiendo probar un MoE de 160 expertos sin infraestructura dedicada.
- Desarrollo asistido de codigo en local: la etiqueta coding y el calibrado con 22 % de codigo lo hacen adecuado para autocompletado y generacion en entornos sin conexion.
- Agentes con tool calling en estaciones de trabajo: el calibrado incluye function calling, lo que permite integrarlo en pipelines de agentes ligeros sobre CUDA.
- Chat conversacional de bajo coste: su tamano reducido permite desplegar varias instancias en un solo servidor o en un Mac de 16 GB para demos y entornos de staging.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de TFQ 2,50 frente a las variantes 4,50, 4,00, 3,00 y 2,00 del mismo autor sobre la misma tarea.
- Filtrado y clasificacion de texto a gran escala en hardware modesto: el bajo coste por token del checkpoint permite procesar volumenes altos en GPUs pequenas.
- Educacion e investigacion: util para estudiar el efecto de la cuantizacion extrema por capa en modelos MoE con metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

Datos de fidelidad respecto al modelo BF16 de referencia (no son benchmarks de tarea, sino divergencia de distribucion):

| Benchmark | Tokens evaluados | KL (gold vs cand) | Rev-KL | Top-1 | Top-5 | PPL (gold a cand) | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| WikiText-2 64x4K | 262.080 | 0,099363 | 0,106904 | 86,57 % | 99,038 % | 8,8518 a 9,1959 | +3,888 % |
| WT2 16x2K | no disponible | 0,103190 | no disponible | 86,06 % | no disponible | no disponible | no disponible |
| 40x4K 5 dominios | no disponible | 0,050903 | no disponible | 91,66 % | no disponible | no disponible | no disponible |

Comparativa de la linea TFQ del mismo autor (KL en WT2 64x4K y top-1):

| Variante | Tamano total | KL WT2 64x4K | Top-1 | Hardware objetivo |
|---|---:|---:|---:|---|
| TFQ 4.50 | 10,43 GB | 0,012565 | 94,92 % | GPU 12-16 GB |
| TFQ 4.00 | 9,58 GB | 0,019172 | 93,87 % | GPU 12 GB |
| TFQ 3.00 | 7,89 GB | 0,053401 | 90,05 % | GPU 10-12 GB |
| TFQ 2.50 (este) | 7,04 GB | 0,099363 | 86,57 % | GPU 8-10 GB |
| TFQ 2.00 | 6,19 GB | 0,209046 | 80,69 % | GPU 8 GB |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,04 GB de pesos (6,55 GiB); con overhead de contexto y KV cache, apunta a 8-10 GB en GPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para mayor margen de contexto; A100 y H100 sobradas para servir varias instancias.
- Cabe en GPU consumer de 8 GB (con cuantizacion adicional o contexto corto) y en Mac de 16 GB unificados.
- Opciones de despliegue: el autor no documenta backend especifico; el formato .tffp6 requiere el runtime de TensorFold (github.com/ashhart/TFQ), por lo que vLLM, llama.cpp, Ollama y TGI no son compatibles directamente salvo conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (BF16) | 15B nominales, 2,5B activos | no disponible | Apache-2.0 | Hugging Face (openbmb) | Referencia de calidad; 30,02 GB |
| TFQ 3.00 (misma familia) | idem | no disponible | Apache-2.0 | Hugging Face (TensorFold) | Mejor fidelidad (KL 0,0534) a cambio de 0,85 GB mas |
| TFQ 2.00 (misma familia) | idem | no disponible | Apache-2.0 | Hugging Face (TensorFold) | Mas pequeno (6,19 GB) pero top-1 cae al 80,69 % |
| Alternativas externas de tamano similar | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion |

## Limitaciones y advertencias

- Degradacion medible: KL de 0,0994 y top-1 del 86,57 % frente al BF16; para tareas sensibles a la fidelidad, usar TFQ 3.00 o superior.
- El runtime TFQ (.tffp6) no es estandar; requiere tooling propio del autor, lo que limita la portabilidad frente a GGUF o safetensors convencionales.
- Discrepancia entre el nombre comercial (15B-A2,5B) y los parametros reales del repo (1.328.077.024); conviene verificar antes de dimensionar infraestructura.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el calibrado no garantiza comportamiento factual.
- Idiomas soportados no publicados; el multilingue esta presente en calibrado pero sin evaluacion por idioma.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el codec deben revisarse por separado.
- Sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan resultados de benchmarks de tarea, solo metricas de fidelidad de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.50
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repo TensorFold: https://github.com/ashhart/TensorFold
- Codec TFQ: https://github.com/ashhart/TFQ
- Variante TFQ 4.50: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.50
- Variante TFQ 4.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.00
- Variante TFQ 3.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-3.00
- Variante TFQ 2.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00
- Licencia: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.50/blob/main/LICENSE
