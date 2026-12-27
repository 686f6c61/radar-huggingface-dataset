# Xylolabs/Llama-3.1-8B-Instruct-NVFP4

## Resumen

Llama-3.1-8B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (punto flotante de 4 bits de NVIDIA) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. La cuantizacion se ha realizado con los flujos de ModelOpt de NVIDIA y el metodo OBS/GPTQ, cuantizando 224 proyecciones lineales del transformer y manteniendo las escalas de pesos que aplica vLLM. El objetivo es reducir el peso en disco del modelo a 6,03 GB frente a los aproximadamente 16 GB del checkpoint BF16 original, con una degradacion medible y acotada de la calidad.

El modelo hereda de Llama 3.1 8B Instruct una arquitectura transformer decoder-only de 8.000 millones de parametros con ventana de contexto de 128.000 tokens y licencia Llama 3.1 Community. Es relevante ahora porque permite servir un modelo instructivo de 8B en GPU NVIDIA con soporte nativo de NVFP4 en vLLM (cuantizacion `modelopt_fp4`), lo que reduce los requisitos de memoria y facilita el despliegue en hardware Hopper y Blackwell como H200 o DGX Spark.

La model card reporta metricas de fidelidad frente al BF16 original sobre 80 ventanas de WikiText-2, 39 de chat y 40 de held-out de 512 tokens: KL media de 0,03255 y acuerdo top-1 del 91,67%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.1 8B); 224 proyecciones lineales cuantizadas |
| Parametros totales | 8.000 millones (modelo base; recuento sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | NVFP4 (pesos de 4 bits en formato punto flotante de NVIDIA), cuantizacion W4A16 con escalas de pesos; etiquetado como 8-bit en el repo |
| Idiomas soportados | No disponibles (heredados del modelo base: ingles principal, multilingue segun Llama 3.1) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (repositorio de 6,0 GB, dos shards) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint meta-llama/Llama-3.1-8B-Instruct (revision 0e9e39f2). Se cuantizaron 224 proyecciones lineales mediante OBS/GPTQ con herramientas de NVIDIA ModelOpt, generando pesos NVFP4 que vLLM sirve con la opcion `--quantization modelopt_fp4`. Esta version cuantiza solo los pesos (W4A16): las activaciones se mantienen en 16 bits, y el archivo incorpora las escalas de pesos necesarias para vLLM. La model card advierte que si tambien se usan activaciones de 4 bits, la perplejidad empeora (12,2 y 13,8 en DGX Spark frente a 11,6 y 13,0 con solo pesos cuantizados).

La arquitectura, los datos de entrenamiento y el proceso de alineacion (RLHF/DPO) son los del modelo original Llama 3.1 8B Instruct; estos datos no se detallan en la informacion proporcionada. La actualizacion del 22 de diciembre de 2026 reemplazo ambos shards para que las capas que vLLM fusiona compartan una unica escala y para eliminar escalas de activacion de los archivos.

## Capacidades

- Generacion de texto e instrucciones conversacionales (pipeline text-generation, tag conversational).
- Razonamiento, generacion de codigo y matematicas inherentes al modelo base Llama 3.1 8B Instruct (no se aportan datos especificos en la ficha).
- Contexto largo de hasta 128.000 tokens para tareas de resumen, extraccion y conversacion multi-turno.
- Compatibilidad con endpoints y text-generation-inference, segun los tags del repo.
- Capacidades multilingues heredadas del modelo base (no detalladas en la informacion disponible).
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo thinking en la ficha proporcionada.

## Casos de uso

- Despliegue economico de un asistente conversacional en una unica GPU NVIDIA Hopper o Blackwell: al ocupar 6,03 GB, cabe junto a otros modelos o con margen amplio de memoria, y se sirve con `vllm serve --quantization modelopt_fp4`.
- Atencion al cliente automatizada con conversaciones multi-turno extensas: el contexto de 128.000 tokens permite mantener historiales largos y documentos de referencia en el mismo prompt.
- Procesado de documentacion tecnica y extraccion de informacion: el contexto largo y la cuantizacion reducida abaratan el coste de memoria en tareas por lotes.
- Generacion y revision de codigo en pipelines de CI/CD: un modelo instructivo de 8B con 91,67% de acuerdo top-1 frente a BF16 mantiene calidad cercana al original con menos memoria.
- Prototipado y evaluacion en DGX Spark: la model card reporta perplejidad de 11,6 y 13,0 en WikiText-2 y held-out sobre DGX Spark, lo que permite ejecutar evaluaciones locales sin servidor dedicado.
- Servicio multi-modelo en endpoints compartidos: el tamano reducido permite coexistir con otros modelos en una plataforma de inferencia compatible con endpoints y text-generation-inference.
- Investigacion sobre cuantizacion NVFP4: el repositorio incluye BENCHMARKS.md, accuracy-by-size.csv y graficas de KL y top-1 por tamano de archivo, utiles para comparar cuantizaciones.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 reportadas en la model card (80 ventanas WikiText-2, 39 de chat y 40 de held-out, 512 tokens, con las escalas de pesos que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,03 GB | 0,03424 | 0,03006 | 0,03335 | 0,03255 | 91,67% | 6/7 (BF16: 6/7) |

Perplejidad servida en vLLM:

| Modelo y hardware | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 11,7 | 13,0 |
| BF16, NVIDIA H200 | - | 11,3 | 12,7 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 11,6 | 13,0 |
| BF16, NVIDIA DGX Spark | - | 11,3 | 12,7 |

Con activaciones de 4 bits adicionales, la perplejidad en DGX Spark sube a 12,2 (WikiText-2) y 13,8 (held-out). No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,03 GB en disco; la VRAM en ejecucion es algo mayor por el cache KV y el overhead de vLLM, aunque no se proporciona una cifra exacta.
- GPU compatibles: la model card cita NVIDIA H200 (vLLM 0.35.0, un solo H200) y NVIDIA DGX Spark; el formato NVFP4 esta asociado a arquitecturas Hopper y Blackwell.
- Cabe en GPU consumer: no se especifica; NVFP4 con `modelopt_fp4` en vLLM no esta documentado para RTX 4090 en la informacion disponible.
- Opciones de despliegue: vLLM es la unica ruta documentada (`vllm serve Xylolabs/Llama-3.1-8B-Instruct-NVFP4 --quantization modelopt_fp4`). El repo esta etiquetado como compatible con endpoints y text-generation-inference. No se documenta soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-NVFP4 | 8.000M (base) | 128.000 tokens (base) | NVFP4 W4A16, 6,03 GB, safetensors | Llama 3.1 Community | Publicado en HF, 612 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8.000M | 128.000 tokens | BF16 safetensors, ~16 GB | Llama 3.1 Community | Modelo base oficial |
| Otras cuantizaciones del mismo base (4 bits) | 8.000M | 128.000 tokens | P.ej. GGUF/INT4 | Segun autor | No disponibles en la informacion |

No se dispone en la informacion proporcionada de datos comparativos con alternativas de otro autor ni de sus metricas de fidelidad.

## Limitaciones y advertencias

- Riesgo de alucinacion y sesgos: hereda los del modelo base Llama 3.1 8B Instruct, que no se detallan en la ficha.
- Idiomas: la ficha no enumera idiomas soportados; el rendimiento en idiomas distintos del ingles puede degradarse respecto al BF16 original y no se han publicado metricas por idioma.
- Cuantizacion: W4A16 degrada ligeramente la calidad (KL media 0,03255 y 91,67% de acuerdo top-1); usar activaciones de 4 bits empeora la perplejidad en DGX Spark (12,2 y 13,8).
- Restricciones de licencia: Llama 3.1 Community License con politica de uso aceptable (USE_POLICY.md); se deben cumplir sus condiciones para uso comercial.
- Compatibilidad: solo documentada en vLLM con `--quantization modelopt_fp4` y hardware NVIDIA; no se garantiza su funcionamiento en otros motores ni en GPU sin soporte NVFP4.
- Versiones de archivos: el 22 de diciembre de 2026 se reemplazaron ambos shards; descargas anteriores pueden contener escalas de activacion obsoletas.
- Parametros: el recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
