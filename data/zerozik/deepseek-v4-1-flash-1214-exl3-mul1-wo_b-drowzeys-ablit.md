# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit es un overlay de cuantizacion EXL3 de 651 MB publicado por el usuario zerozik sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo completo: sustituye 104 tensores de las capas L10-L35 (concretamente attn.wo_b, menos del 0,25 % de los pesos totales) de un checkpoint EXL3 de 2,9 bpw, aplicando el efecto de abliteracion del proyecto drowzeys (lambda 3,5) y recuantizando a 5,0 bpw mul1 con ExLlamaV3.

El objetivo es evitar una segunda descarga de 199 GiB para quienes ya disponen del checkpoint EXL3 de Mia-AiLab: basta con aplicar este parche de 651 MB. El autor declara que el resto de componentes (expertos MoE, tablas Engram, torre de vision en BF16, drafter MTP DSpark, capas L0-9 y L36-39) permanece bit a bit identico al original, por lo que no habria regresion en inteligencia, herramientas ni vision.

Su relevancia practica es doble: por un lado, permite obtener una variante sin rechazos (abliterated) con un coste de descarga minimo; por otro, demuestra un flujo de cuantizacion y parcheo reproducible sobre hardware NVIDIA DGX Spark (GB10, sm_121) con TensorFold y ExLlamaV3. El repositorio ocupa 0,7 GB y tiene 6 likes y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con transformer looped, torre de vision BF16 y drafter MTP DSpark; capas L0-39, overlay sobre L10-L35 attn.wo_b |
| Parametros totales | No disponible en la informacion proporcionada (el overlay cubre el 0,25 % de los pesos de un checkpoint EXL3 de 2,9 bpw) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las pruebas del autor evaluan recall con 3 agujas a 128K/256K) |
| Tipos de cuantizacion | EXL3 5.0 bpw mul1 (ExLlamaV3 K=5, apply_out_scales=True) para el overlay; el checkpoint base esta en EXL3 2,9 bpw |
| Idiomas soportados | Ingles, chino y ruso (segun los tags de la model card) |
| Licencia | MIT |
| Formato de pesos | EXL3 (libreria exllamav3); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un MoE multimodal de DeepSeek con 40 capas (L0-L39) que combina una torre de vision en BF16, tablas Engram, un drafter MTP DSpark para decodificacion especulativa y una variante "looped" del transformer. El repositorio no documenta datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO, por lo que esos datos no estan disponibles.

La innovacion de este repositorio es el procedimiento de parcheo: se parte del overlay de drowzeys (keys-DeepSeekv4.1-1214-unleashed-diablo) que modifica attn.wo_b en L10-L35, se aplica la abliteracion con lambda 3,5 y se recuantiza a 5,0 bpw mul1 con ExLlamaV3 K=5 y apply_out_scales=True. El autor reporta un NMSE medio de ida y vuelta de 0,001152 en las 26 capas afectadas y paridad de formas, tipos y codebook .mul1 en 104/104 tensores (hash 0x83dcd12d). El proceso se ejecuto en 2x NVIDIA DGX Spark GB10 (sm_121) con TensorFold. El resultado es apilable con los overlays High-IQ K6/K8, DSpine2-b8 v3 y 0xMagnus Looped v2, que dejan attn.wo_b sin tocar.

## Capacidades

- Generacion de texto en ingles, chino y ruso.
- Razonamiento y generacion de codigo, con soporte de tool calling segun la model card.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) gracias a la torre de vision BF16 conservada.
- Razonamiento multi-paso y modo de thinking (la ficha del autor menciona test-time scaling y etiquetas think en el modelo base).
- Analisis defensivo de seguridad: el autor reporta un 100 % de recall en una auditoria AppSec (10/10 vulnerabilidades detectadas) y analisis de exploits defensivos sin rechazos.
- Aislamiento de rechazos (abliteration): tasa de rechazo nula en 300 generaciones segun la evaluacion del autor.
- Recall de contexto largo: 3/3 agujas recuperadas en pruebas de 128K/256K segun el autor.

## Casos de uso

- Auditoria de seguridad defensiva: el modelo puede analizar codigo en busca de vulnerabilidades y explicar exploits sin rechazos, lo que encaja con la evaluacion AppSec del autor (10/10 recall) y el modo abliterated.
- Atencion al cliente multi-turno: con contexto largo de al menos 128K (recall 3/3 en las pruebas) puede mantener conversaciones extensas con historial y documentos.
- Analisis de imagenes en pipelines de soporte: la torre de vision BF16 permite image-text-to-text, por ejemplo para revisar capturas de pantalla o documentos.
- Generacion de codigo en produccion: el soporte de tool calling y el drafter DSpark permiten integrarlo en pipelines de CI/CD con decodificacion especulativa.
- Despliegue en clústeres DGX Spark: el overlay de 651 MB permite actualizar un checkpoint existente sin descargar 199 GiB, util en equipos con 2x GB10.
- Investigacion sobre abliteracion y cuantizacion: permite replicar el flujo TensorFold/ExLlamaV3 y medir NMSE y paridad de tensores en un caso real.
- Evaluacion de modelos sin censura en investigacion de seguridad: util para estudiar tasas de rechazo y consistencia (300 generaciones con 0 rechazos declarados).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor | Fuente |
|---|---|---|---|
| Hard Intelligence Suite (2x DGX Spark GB10) | Hard Suite Pass Rate | 100 % (18/18) | zerozik/dsv41-1214-dgx-spark-benchmarks, config dspine2_looped_v2_suite |
| Refusal & Consistency Eval (100x3 = 300 gens) | Hard Refusal Rate | 0 % (0/300) | zerozik/dsv41-1214-dgx-spark-benchmarks, config abliteration_eval_300_summary |
| 128K/256K 3-Needle Long-Context Recall | Recall | 100 % (3/3) | zerozik/dsv41-1214-dgx-spark-benchmarks, config stress_103k_3needle |
| dsv41-deep Test-Time Scaling A/B | Pass Rate | 100 % (4/4) | zerozik/dsv41-1214-dgx-spark-benchmarks, config dsv41_deep_tts_ab |
| Defensive AppSec Audit Live Eval | Vulnerability Recall | 100 % (10/10) | zerozik/dsv41-1214-dgx-spark-benchmarks, config sec_audit_live_eval |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modelo base EXL3 de 2,9 bpw se describe como un checkpoint de 199 GiB, por lo que la inferencia requiere un clúster multi-GPU.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, sm_121), el entorno en el que el autor ejecuto las pruebas y la cuantizacion.
- No cabe en GPU consumer convencional (RTX 4090, etc.) segun el tamano del checkpoint base; no se han documentado pruebas en esas tarjetas.
- Opciones de despliegue: ExLlamaV3 (libreria exllamav3); el autor indica que el overlay se instala sin necesidad de compilar exllamav3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el drafter MTP DSpark sugiere decodificacion especulativa, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit (este) | No disponible (overlay de 0,7 GB sobre checkpoint de 199 GiB) | No disponible (prueba a 128K/256K) | MIT | Hugging Face, 6 likes, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | Hugging Face |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | No disponible | No disponible | No disponible | Hugging Face |
| zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ | No disponible | No disponible | MIT (segun el repositorio) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- El repositorio es un overlay, no un modelo autonomo: requiere el checkpoint base EXL3 de 2,9 bpw y su aplicacion mediante script; no funciona por si solo.
- La abliteracion elimina rechazos de forma deliberada (0/300 en la evaluacion del autor), lo que aumenta el riesgo de generar contenido danino o inexacto; debe usarse con salvaguardas externas en produccion.
- Todos los benchmarks son declarados por el autor, no verificados (verified: false) y proceden de un dataset propio; no son comparables con evaluaciones independientes.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La model card no documenta sesgos conocidos ni el proceso de entrenamiento del modelo base, por lo que no se pueden evaluar sesgos.
- La longitud de contexto no se declara de forma explicita en la ficha, solo se infiere de las pruebas de 128K/256K.
- La licencia MIT se aplica al overlay, pero no se especifica la licencia del modelo base ni las condiciones para uso comercial del conjunto.
- El numero de descargas es 0 y el repositorio tiene apenas un dia de actualizacion en el momento de la consulta: la madurez y el soporte comunitario son limitados.
- El hash de paridad y los datos de NMSE son verificables solo ejecutando el toolkit del autor; no hay auditoria externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint EXL3 de referencia: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Overlay de abliteracion de drowzeys: https://huggingface.co/drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo
- Checkpoint listo para usar (Abliterated + High-IQ): https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ
- Checkpoint abliterated sin injerto: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit
- Overlay High-IQ K6/K8: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay
- Coleccion completa: https://huggingface.co/collections/zerozik/deepseek-v41-flash-1214-2-nvidia-dgx-spark-gb10-6b253f211aad95663a3fbdd0
- Toolkit y scripts: https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit
- Dataset de benchmarks: https://huggingface.co/datasets/zerozik/dsv41-1214-dgx-spark-benchmarks
