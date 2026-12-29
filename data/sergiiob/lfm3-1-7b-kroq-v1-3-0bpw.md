# SergiioB/LFM3-1.7B-KroQ-v1-3.0bpw

## Resumen

LFM3-1.7B-KroQ-v1-3.0bpw es una cuantizacion del modelo LiquidAI/LFM3-1.7B en formato KroQ v1.0 (Kronecker-Fisher Quantization, flujo KRQ1) realizada por el usuario SergiioB. El objetivo es reducir el tamano del checkpoint de ~3,46 GB (BF16) a ~1,08 GB manteniendo una calidad cercana al original, con un presupuesto medio de 3,01815 bits por peso (bpw) en las 153 proyecciones lineales. El modelo base es un hibrido de capas ShortConv y atencion (completa y deslizante) de 24 capas y vocabulario de 128.000 tokens, con embeddings empatados.

La relevancia de esta ficha es acotada pero tecnica: es un ejemplo de cuantizacion de precision mixta orientada a GPUs Intel Arc Battlemage (Xe2, bmg_g31/bmg_g21) mediante el runtime xe-serve >= v0.20.0, y no es cargable con transformers ni llama.cpp estandar. El autor publica metricas de divergencia KL frente a EXL3-KFC en un conjunto held-out de 6 dominios, una tabla de rendimiento en Intel Arc Pro B70 y una verificacion de determinismo con decodificacion greedy. Conviene tratarla como una ficha de variante cuantizada experimental, no como un modelo nuevo.

El modelo base no publica idiomas soportados en la informacion disponible, y la model card de la variante tampoco los detalla. El ajuste de pesos tiene 539.118.661 parametros reportados en los metadatos del Hub; la cifra no coincide con el tamano nominal del nombre, por lo que se recomienda consultar la model card del modelo base antes de dimensionar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida ShortConv + atencion completa/deslizante (modelo base LFM3-1.7B, 24 capas), en formato cuantizado KroQ v1.0 (KRQ1) |
| Parametros totales | 539.118.661 (metadatos del Hub); 1,7B segun el nombre del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de ejemplo de xe-serve (`--max-seq 32768`); la medicion de rendimiento se hizo con `--max-seq 8192` |
| Tipos de cuantizacion | KroQ v1.0, objetivo lineal 3,0 bpw (logrado 3,01815 bpw en 153 proyecciones); embeddings y LM head BF16 empatados; normas y convoluciones BF16; sin cuantizacion Zipf (KRZ1 = 0 B) |
| Idiomas soportados | no disponible |
| Licencia | `other`: modelo base bajo LFM Open License v1.0 de LiquidAI; especificacion y herramientas KroQ bajo Apache-2.0 |
| Formato de pesos | safetensors con flujo KRQ1 (requiere xe-serve >= v0.20.0); repo de 1,1 GB y `model.safetensors` de 1.078.344.484 B (1,078 GB) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B combina capas ShortConv con atencion completa y deslizante en una pila de 24 capas, con vocabulario de 128.000 tokens y embeddings empatados entre entrada y head de salida. Sobre ese checkpoint, esta variante aplica KroQ v1.0 (Kronecker-Fisher Quantization): una asignacion de precision mixta con escalera de 1/8 bpw resuelta mediante Bresenham MCKP sobre 153 proyecciones lineales, con objetivo de 3,0 bpw y 37 niveles posibles en el rango 1,500 a 6,000 bpw, alineados a G = 4. La distribucion real de niveles incluye 39 proyecciones a 4,000 bpw, 25 a 2,500 bpw y el resto repartidas entre 2,625 y 3,875 bpw.

La transformacion usa una Fisher de Kronecker bilateral con shrinkage OAS adaptativo y `sv_p_cap = 0.50`, refinamiento de signo en 63 de las 153 capas lineales y una fase de curacion por forward-KL que reduce la divergencia de 82,68 a 82,03 mnat sin coste adicional en bytes. El formato de transporte es KRQ1 (lineal, `wire_ver_u32 = 1`) con transcodificacion de pesos `0x3600` sin SLM (`slm_bytes = 0`, `warped_lut_s8_bytes = 0`) y redondeo de sesgo A8 en FP32 (`0x4B400000`, `use_div = true`). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, RLHF/DPO ni fases de alineamiento).

## Capacidades

- Generacion de texto y conversacion multi-turno segun el pipeline declarado (`text-generation`, etiquetas `conversational` y `text-generation`).
- Cobertura evaluada de 6 dominios en el conjunto held-out: wiki, codigo, matematicas/STEM, JSON estructurado, multilingue y chat/instruct.
- Razonamiento, codigo y matematicas solo estan verificados de forma indirecta mediante divergencia KL frente a logits BF16 en esos dominios, no mediante benchmarks de tarea publicados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el dominio multilingue del conjunto de evaluacion muestra una divergencia KL de 134,81 mnat, pero no se declara lista de idiomas.
- Modo thinking, vision o audio: no disponible.
- Inferencia determinista verificada con decodificacion greedy a T = 0 (paridad en ejecuciones repetidas sin diferencias en 64 tokens y comprobacion de coherencia satisfactoria).

## Casos de uso

- Asistente conversacional en local sobre GPU Intel Arc: el modelo permite servir una API compatible con OpenAI desde xe-serve con ventana de hasta 32.768 tokens, lo que lo hace adecuado para conversaciones multi-turno que deben permanecer en hardware propio.
- Generacion de codigo en entornos con GPU Arc: la divergencia KL en el dominio de codigo es la segunda mas baja (67,36 mnat), de modo que el modelo sirve para autocompletado y explicacion de codigo cuando no se dispone de GPUs NVIDIA.
- Validacion de JSON estructurado: el dominio de JSON estructurado obtiene 62,61 mnat, por lo que el checkpoint es util para tareas de salida restringida a esquemas (extraccion de entidades, generacion de configuraciones) en pipelines locales.
- Investigacion en cuantizacion: el propio checkpoint es un artefacto de estudio para comparar KroQ v1.0 frente a EXL3-KFC a 3,0 bpw en los 6 dominios publicados, con contabilidad exacta de bytes por tensor.
- Pruebas de integracion de runtimes: sirve para validar xe-serve >= v0.20.0, la deteccion automatica de formato KRQ1 y el flag `--kv-quant bf16` en staging antes de desplegar checkpoints cuantizados mas grandes.
- Prototipado con presupuesto de VRAM reducido: el pico medido es de 1.464,3 MiB de VRAM y 0,32 GiB de RSS de host en Arc Pro B70 con ventana de 8.192, lo que permite ejecutar el modelo junto a otros servicios en GPUs de 12-16 GB.
- Aplicaciones multilingues acotadas: el dominio multilingue es el que mas mejora frente a la linea base comparada (-25,6%), pero no hay lista oficial de idiomas, por lo que solo es recomendable tras evaluacion propia del par de idiomas objetivo.

## Benchmarks y rendimiento

Divergencia KL forward de vocabulario completo en FP64 frente a logits BF16 exactos, medida sobre el conjunto held-out `sealed6` (49.104 tokens puntuados, ventanas de 2.048 tokens, `pos >= 1`, modo de paridad de pesos `A16`). Menor es mejor.

| Modelo / metodo | BPW lineal efectivo | Media macro KL (mnat) | Delta frente a EXL3-KFC | Dominios ganados |
|---|---:|---:|---:|---:|
| KroQ v1.0 (este checkpoint) | 3,01815 | 82,03 | -17,77 (-17,8%) | 6 / 6 |
| EXL3-KFC @ 3,0 bpw (linea base) | 3,01641 | 99,80 | — | 0 / 6 |

Desglose por dominio (mnat, menor es mejor):

| Dominio | KroQ v1.0 | EXL3-KFC @ 3,0 | Delta | Relativo |
|---|---:|---:|---:|---:|
| Wiki | 104,52 | 115,79 | -11,27 | -9,7% |
| Codigo | 67,36 | 87,55 | -20,19 | -23,1% |
| Matematicas / STEM | 53,29 | 59,58 | -6,29 | -10,6% |
| JSON estructurado | 62,61 | 73,19 | -10,59 | -14,5% |
| Multilingue | 134,81 | 181,13 | -46,32 | -25,6% |
| Chat / instruct | 69,57 | 81,56 | -11,99 | -14,7% |

Rendimiento en hardware real (1x Intel Arc Pro B70, `bmg_g31`, 32 GB GDDR6, 608 GB/s de ancho de banda de pin, xe-serve 0.19.0, `--kv-quant bf16`, `--max-seq 8192`, `--no-prefix-cache`, muestreo `T=1.0, top_p=0.95, top_k=20`, medianas de 3 ejecuciones tras 1 de calentamiento):

| Checkpoint | Pesos (GB) | pp512 (tok/s) | pp2048 (tok/s) | tg128 @ 512 (tok/s) | Ancho de banda efectivo @ 512 (GB/s) | VRAM pico (MiB) | RSS de host pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LFM3-1.7B-KroQ-v1-3.0bpw | 1,078 | 18.367,0 | 24.917,8 | 242,66 | 261,6 | 1.464,3 | 0,32 |
| LFM3-1.7B BF16 (referencia) | 3,458 | 16.308,1 | 21.748,3 | 137,84 | 476,6 | 3.665,9 | 1,78 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica comparativa disponible frente a EXL3-KFC es la divergencia KL descrita arriba.

## Requisitos de hardware

- VRAM estimada en inferencia: 1.464,3 MiB de pico medidos en Arc Pro B70 con ventana de 8.192 y KV en bf16; los pesos ocupan 1,078 GB, por lo que en 12 GB se dispone de margen amplio para ventanas mayores.
- Memoria de host: 0,32 GiB de RSS pico medidos; el autor sugiere comprobar el ajuste con `xe_check_hf_quant.py` usando `--vram-gb 12 --ram-gb 16`.
- GPUs soportadas: Intel Arc Battlemage (Xe2), concretamente `bmg_g31` y `bmg_g21`, con xe-serve >= v0.20.0. Medido en 1x Intel Arc Pro B70 (32 GB GDDR6, 608 GB/s).
- GPU de consumo: cabe en cualquier Arc Battlemage con al menos 2 GB de VRAM dedicada; no hay soporte declarado para GPU NVIDIA, AMD, Apple Silicon, CPU o NPU.
- Opciones de despliegue: exclusivamente `xe-serve serve --model ./LFM3-1.7B-KroQ-v1-3.0bpw --kv-quant bf16 --max-seq 32768 --port 8000`, que expone una API HTTP compatible con OpenAI. transformers, llama.cpp, Ollama y TGI no cargan los flujos KRQ1/KRZ1 de forma nativa.
- Latencia y throughput estimados: `pp512` de 18.367,0 tok/s, `pp2048` de 24.917,8 tok/s y `tg128 @ 512` de 242,66 tok/s en el hardware citado. El throughput de generacion es aproximadamente 1,76 veces el del referencia BF16 (137,84 tok/s) pese al menor ancho de banda efectivo (261,6 frente a 476,6 GB/s).
- Requisito de versiones: el checkpoint se midio con xe-serve 0.19.0, pero la model card exige >= v0.20.0 para el formato canonico KRQ1/KRZ1; conviene usar v0.20.0 o posterior en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-KroQ-v1-3.0bpw (este) | 539.118.661 segun metadatos; 1,7B en el nombre del base | 32.768 en la configuracion de ejemplo | 82,03 mnat de KL macro en sealed6; tg128 242,66 tok/s en Arc Pro B70 | `other` (LFM Open License v1.0 + Apache-2.0 para KroQ) | Hugging Face, 0 descargas, 0 likes; solo xe-serve |
| LiquidAI/LFM3-1.7B (BF16) | 1,7B nominales | no disponible | Referencia de calidad (logits BF16 exactos); tg128 137,84 tok/s; 3,458 GB de pesos | LFM Open License v1.0 | Publico en Hugging Face |
| EXL3-KFC @ 3,0 bpw (linea base del autor) | no disponible | no disponible | 99,80 mnat de KL macro; 3,01641 bpw lineal | no disponible | no disponible |
| LFM3-1.7B-KroQ-v1-4.0bpw (tier superior de la misma familia, citado) | no disponible | no disponible | No se reporta KL en la informacion disponible; ~184 MB mas de checkpoint | no disponible | no disponible en esta ficha |

Alternativas de otros fabricantes en el rango 1-2B con cuantizaciones GGUF estandar no se han detallado en la informacion proporcionada, por lo que no se comparan cifras concretas.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se publican evaluaciones de veracidad ni de alucinacion; la unica metrica es divergencia KL frente a BF16, que no mide factualidad.
- No hay benchmarks de tarea (MMLU, HumanEval, GSM8K) que permitan estimar el rendimiento funcional del modelo cuantizado.
- Riesgo de compatibilidad: los cargadores estandar de transformers y llama.cpp no admiten el flujo KRQ1; el checkpoint es inservible sin xe-serve >= v0.20.0 y una GPU Intel Arc Battlemage.
- Dependencia de un runtime joven: xe-serve se encuentra en version 0.20.x y la model card cita la medicion con 0.19.0, lo que implica riesgo de cambios de formato o regresiones entre versiones.
- El checkpoint no cuantiza la salida Zipf (`KRZ1 = 0 B`) y mantiene los embeddings empatados en BF16 (524.288.000 B), por lo que el ahorro se concentra en las proyecciones lineales y la ganancia de tamano tiene un techo estructural.
- Licencia sujeta a la LFM Open License v1.0 del modelo base: no se conoce en la informacion disponible si permite uso comercial sin condiciones adicionales; hay que revisar la licencia de LiquidAI antes de desplegar en producto.
- Idiomas soportados no declarados; el dominio multilingue tiene la mayor divergencia KL de la suite (134,81 mnat), lo que indica mayor degradacion relativa en ese tipo de contenido frente a matematicas o JSON.
- Discrepancia en el recuento de parametros: 539.118.661 en metadatos del Hub frente a 1,7B en el nombre del modelo base; verificar la configuracion real del checkpoint base antes de estimar requisitos en produccion.
- El checkpoint fue creado y actualizado el 28-29 de diciembre de 2026, con 0 descargas y 0 likes: no existe validacion comunitaria ni informes independientes.
- La model card advierte de que las mediciones de throughput usan muestreo no greedy (T=1,0) y que la decodificacion greedy a T=0 se reserva para pruebas de determinismo; mezclar ambas condiciones invalida cualquier comparativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/LFM3-1.7B-KroQ-v1-3.0bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio KroQ (especificacion y herramientas): https://github.com/SergiioB/kroq
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Release xe-serve v0.20.0: https://github.com/SergiioB/xe-serve/releases/tag/v0.20.0
