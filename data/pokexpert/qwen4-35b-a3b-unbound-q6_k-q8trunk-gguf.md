# pokexpert/Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-Unbound, una variante "uncensored" del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario pokexpert. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35B de parametros nominales (56.376.690.560 parametros totales segun los metadatos del Hub), disenado para generacion de texto conversacional y con soporte de razonamiento.

La cuantizacion emplea una mezcla personalizada de tipos: Q6_K para los expertos enrutados, Q8_0 para la mayor parte del tronco (atencion, expertos compartidos, hyper-connections, output head), BF16 para proyecciones N-gram e indexador de atencion dispersa, Q4_0 para el bloque MTP y F32 para normas y routers. El archivo contiene 912 tensores y se distribuye en dos shards GGUF con un tamano total de repositorio de 103,3 GB.

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva de los expertos, con resultados de rendimiento medidos en una RTX 3090 (entre 212,6 y 236,1 tokens por segundo en pruebas LRU y prefill de 4262,6 a 5175,4 tokens por segundo con prompts de unos 60K tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atencion lineal, atencion dispersa (indexador), hyper-connections y bloque MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible (se han probado prompts de aproximadamente 60K tokens) |
| Tipos de cuantizacion | Cuantizacion mixta: Q6_K (expertos enrutados gate/up/down, token embedding), Q8_0 (expertos compartidos, atencion, atencion lineal, hyper-connections, output head, tabla N-gram), BF16 (proyecciones N-gram key/value, indexador de atencion dispersa), Q4_0 (bloque MTP blk.40), F32 (normas, routers) |
| Idiomas soportados | no disponible (se han probado prompts en frances/franglais) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B-Unbound de nokeep, derivado de Qwen/Qwen4-35B-A3B. La arquitectura es un transformer MoE que incorpora atencion lineal, un indexador de atencion dispersa, hyper-connections, una tabla N-gram (`per_layer_token_embd`) con proyecciones key/value, y un bloque MTP (multi-token prediction) en `blk.40`. El tokenizador exportado tiene 248.320 tokens y 247.587 merges.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se genero con `llama-quantize` usando una imatrix de la version v2.0 de nokeepai/Qwen4-35B-A3B-Unbound-GGUF y un archivo de layout personalizado (`--tensor-type-file`). El autor advierte que la imatrix upstream no cubrio 20 tensores cuantizables (incluidos output head, token embedding, tabla PLE, parte de las hyper-connections de salida y buena parte del bloque MTP), lo que puede afectar la calidad de esos tensores.

## Capacidades

- Generacion de texto conversacional y razonamiento (soporta `reasoning_effort=xhigh`).
- Generacion de codigo: en las pruebas del autor genero codigo Python ejecutable, aunque en una de tres ejecuciones produjo un parser con semantica incorrecta que compilaba pero no funcionaba.
- Capacidades de vision basicas: el autor realizo una prueba de OCR simple sobre una imagen generada, pero no se valido razonamiento visual espacial.
- Soporte de contexto largo: se encontraron dos passkeys ocultas en prompts de aproximadamente 60K tokens.
- Capacidades multilingues: se probaron prompts en frances/franglais con resultados de 136,7 a 217,7 tokens por segundo; no hay lista oficial de idiomas.
- Modelo "uncensored": ejecuta peticiones que un modelo estandar rechazaria.
- Soporte de tool calling y agentes: no disponible (no se documenta explicitamente).
- Etiquetas think: no se mencionan en la model card; el autor usa el parametro `reasoning_effort`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, ya que se ha verificado la recuperacion de informacion en prompts de unos 60K tokens, lo que permite mantener historiales extensos de cliente.
- Generacion de codigo en pipelines de desarrollo: produce codigo Python ejecutable y puede integrarse en flujos de generacion asistida, aunque conviene validar la semantica del codigo generado por los fallos observados en el parser de aritmetica.
- Extraccion de informacion en documentos largos: la capacidad de encontrar passkeys en prompts de 60K tokens lo hace adecuado para tareas de recuperacion y extraccion sobre documentos extensos.
- Analisis de expresiones y parsers: las pruebas de parser aritmetico (54/54 y 3000/3000 en dos de tres ejecuciones) muestran utilidad para tareas de parsing y validacion sintactica, con la cautela de la variabilidad observada.
- Automatizacion de tareas de cron y scheduling: el modelo resolvio 27/32 casos de calculo de proxima ejecucion de cron, util para asistentes de configuracion de tareas programadas.
- Procesamiento OCR simple: puede realizar OCR basico sobre imagenes generadas, adecuado para prototipos de digitalizacion de texto en imagenes sencillas.
- Despliegue en hardware de consumo: con expertos parcialmente en RAM y DFlash2 en una RTX 3090 alcanza 212,6-236,1 tokens por segundo, lo que permite prototipos locales de agentes conversacionales sin infraestructura de servidor.
- Generacion de prosa multilingue: los resultados en frances/franglais (136,7-217,7 tokens por segundo) lo hacen util para generacion de texto en idiomas distintos del ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona sondas de calidad propias con `reasoning_effort=xhigh`, tres ejecuciones cada una:

| Sonda | Ejecucion 1 | Ejecucion 2 | Ejecucion 3 |
|---|---:|---:|---:|
| Trampas de parser aritmetico | 54/54 | 54/54 | 33/54 |
| Fuzz de parser aritmetico | 3000/3000 | 3000/3000 | 992/3000 |
| Total de proxima ejecucion de cron | 27/32 | 27/32 | 27/32 |

Rendimiento medido en una RTX 3090 con Strata 0.2.33 / engine 0.1.83, expertos parcialmente en RAM y DFlash2 activado:

| Metrica | Valor |
|---|---|
| Generacion LRU (tres ejecuciones) | 212,6 / 224,2 / 236,1 tok/s |
| Prefill (prompts de ~60K tokens) | 4262,6 / 5175,4 tok/s |
| Prosa francesa/franglais (seis prompts) | 136,7-217,7 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 103,3 GB en dos shards GGUF. En la prueba del autor, los expertos se colocaron parcialmente en RAM, lo que indica que el modelo completo no cabe en 24 GB de VRAM.
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor con expertos parcialmente en RAM. No se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en RTX 3090 con offloading de expertos a RAM; el rendimiento depende de la memoria del sistema.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con `llama-quantize` para reconstruccion); Strata 0.2.33 / engine 0.1.83 (motor usado por el autor); compatibilidad con endpoints (tag `endpoints_compatible`). No se documentan pruebas en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 212,6-236,1 tok/s en generacion LRU, 4262,6-5175,4 tok/s en prefill y 136,7-217,7 tok/s en prosa francesa, medidos en RTX 3090 con expertos parcialmente en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF (este) | 56.376.690.560 totales, 3B activos | no disponible (probado ~60K) | 212,6-236,1 tok/s en RTX 3090; sondas de parser 54/54 y 3000/3000 en 2 de 3 ejecuciones | Apache 2.0 | GGUF, dos shards, 103,3 GB |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B-A3B | no disponible | no disponible | Apache 2.0 | Pesos BF16 en Hugging Face |
| Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO | 35B-A3B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | 35B-A3B | no disponible | no disponible | no disponible | GGUF con imatrix v2.0 |

## Limitaciones y advertencias

- Modelo "uncensored": ejecutara peticiones que un modelo estandar rechazaria; el autor recomienda aislar los agentes en sandbox.
- Alucinacion y variabilidad: en una de tres ejecuciones de las sondas aritmeticas el modelo genero un parser con semantica rota (33/54 y 992/3000), aunque el codigo compilaba; la calidad no es determinista.
- Fallos consistentes: las tres ejecuciones de cron fallaron los mismos cuatro casos `starflag`, lo que sugiere un malentendido sistematico de la tarea mas que muestreo aleatorio.
- Calibracion incompleta: la imatrix upstream no cubrio 20 tensores cuantizables (output head, token embedding, tabla PLE, parte de las hyper-connections de salida y buena parte del bloque MTP), lo que puede degradar la calidad de esos tensores.
- Bloque MTP no probado: el bloque MTP (`blk.40`, cuantizado a Q4_0) no fue testeado; Strata uso DFlash2 y una tabla PLE BF16 separada.
- Razonamiento visual espacial no validado: la prueba de OCR simple no demuestra capacidad de alinear capas SVG con fotografias reales.
- Despliegue en produccion no probado: el autor no valido el modelo en un entorno de produccion.
- Compatibilidad del tokenizador: el directorio de tokenizer de v2.0 usa `TokenizersBackend`, que Transformers 4.57.6 no reconoce; la conversion local cambio ese campo a `PreTrainedTokenizerFast`.
- Versionado inestable: el upstream sobrescribe `main` en lugar de crear repositorios nuevos; la version actual es v2.0 y v1.4 solo se conserva como tag.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo derivado mantiene la condicion "uncensored", con los riesgos de contenido que ello implica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pokexpert/Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF
- Modelo base upstream: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF alternativa: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO
- Motor Strata: https://github.com/Niko1221/Strata
- Archivos de trazabilidad en el repositorio: TENSOR_TYPES.tsv, layouts/Q6_K-Q8trunk.txt, QUALITY.json, PROVENANCE.json, SHA256SUMS.txt
