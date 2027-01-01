# Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-GPTQ

## Resumen

PaddleOCR-VL-1.8-UD-MXFP4-GPTQ es una version cuantizada en precision mixta OCP MXFP4 del modelo vision-lenguaje PaddleOCR-VL-1.8 de PaddlePaddle, publicada por Trinity-Inference. El checkpoint emplea el formato estandar `compressed-tensors` con safetensors y esta pensado para servir inferencia de OCR y analisis de documentos en vLLM y SGLang. Resuelve el problema del coste de memoria y del rendimiento de los modelos de OCR multimodales al reducir el peso de los ficheros de 1.828,4 MiB (BF16) a 1.484,8 MiB, un 18,8 % menos, sin degradar la precision de reconocimiento.

La relevancia de esta version radica en su estrategia de cuantizacion: en lugar de aplicar una cuantizacion de solo redondeo al mas cercano (RTN) que ignora la torre de vision, aplica GPTQ con compensacion de error de segundo orden sobre 118 capas lineales de la atencion visual NaViT y del decodificador de lenguaje, y protege en BF16 las capas sensibles (proyecciones QKV fusionadas del decodificador, proyecciones con valores atipicos, embeddings, `lm_head` y el FFN de vision NaViT). Segun las mediciones del autor en vLLM 0.36.0 sobre una GPU RTX 5090, el modelo mejora ligeramente la exactitud del BF16 original (CER micro de 4,996 % frente a 5,082 %) y mantiene un 100 % de tasas de fin de secuencia sin alucinaciones en imagenes en blanco.

El modelo base es un modelo vision-lenguaje especializado en OCR y analisis de documentos, con soporte de prompt prefixes como `OCR:` y de normalizacion de tablas en HTML, Markdown y OTSL. Su licencia Apache 2.0 facilita el uso comercial y la integracion en productos de digitalizacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (NaViT/SiglipAttention para vision + decodificador de lenguaje) cuantizada en precision mixta MXFP4-GPTQ |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue en vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | OCP MXFP4 (`mxfp4-pack-quantized`, `group_size = 32`, `weight_packed` + `weight_scale` en `uint8`), con capas protegidas en BF16 |
| Idiomas soportados | en, zh y multilingue |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`model.safetensors`, 1.556.889.176 bytes, 1.484,77 MiB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base PaddlePaddle/PaddleOCR-VL-1.8, que combina una torre de vision NaViT con atencion tipo SiglipAttention y un decodificador de lenguaje para tareas de OCR y analisis de documentos. La cuantizacion se aplica a 118 capas lineales (atencion de vision y decodificador) mientras que 179 tensores 2D se mantienen en BF16: el FFN de vision NaViT tiene `intermediate_size = 4.304` (no divisible por 64, por lo que vLLM mantiene el `SiglipMLP` en BF16), la proyeccion `mlp_AR` (con canales atipicos superiores a 1.000x), bloques sensibles de vision y decodificador, proyecciones QKV fusionadas del decodificador, embeddings y `lm_head`.

La innovacion tecnica principal es el uso de GPTQ con covarianza de activacion completa en `float64`: cada matriz de pesos MXFP4 se resuelve con el Hessian `H = X^T X` acumulado en `float64`, lo que reduce el error medio ponderado por Hessian de 8,80 % (RTN) a 3,76 % (GPTQ) con un residuo maximo de 8,8e-16. El formato de pesos sigue el diseno estandar `mxfp4-pack-quantized` de OCP: pesos E2M1 empaquetados en `uint8` con nibbles bajos primero (`weight_packed`) y escalas E8M0 por bloque de 32 elementos (`weight_scale`), con las claves de tensores originales de Hugging Face preservadas y verificacion de ida y vuelta bit-exacta (`max_abs_err = 0.0`). No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre el proceso de calibracion (numero de muestras, composicion del dataset o si hubo RLHF/DPO).

## Capacidades

- Generacion de texto y extraccion de texto a partir de imagenes (OCR) en imagenes de documentos, capturas de pantalla, fotos y contenido degradado o ruidoso.
- Analisis de documentos con normalizacion de tablas en HTML, Markdown y OTSL.
- Reconocimiento de formulas LaTeX.
- Reconocimiento de codigo y contenido de terminales.
- Procesamiento de imagenes de examenes y diapositivas.
- Soporte multilingue (en, zh y otros idiomas).
- Arquitectura vision-lenguaje conversacional (pipeline `image-text-to-text`).
- Compatibilidad con vLLM (verificado en la version 0.36.0 con el kernel `MarlinMxFp4LinearKernel`) y SGLang.
- Soporte de prompt prefixes segun el modelo base (`OCR:`, `Table:`).
- No se dispone de informacion sobre soporte de tool calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivo administrativo: procesar lotes de imagenes escaneadas y convertir su contenido en texto estructurado y tablas normalizadas en HTML o Markdown, aprovechando el rendimiento por lotes del modelo en vLLM.
- Extraccion de tablas de informes financieros: el modelo reconoce tablas complejas y las serializa en OTSL o Markdown, lo que facilita su volcado a hojas de calculo o bases de datos.
- Transcripcion de apuntes y diapositivas educativas: reconocimiento de diapositivas de examenes y documentos de clase con tasas de error inferiores al 1 % en las pruebas del autor.
- Procesamiento de capturas de pantalla en aplicaciones de escritorio o movil: extraccion de texto de fotos de pantalla reales para busqueda, accesibilidad o automatizacion de flujos.
- Conversion de formulas matematicas a LaTeX: digitalizacion de apuntes cientificos o articulos escaneados con salida compatible con editores de formulas, aunque con una tasa de error mayor en esta categoria (en torno al 27 % CER en las pruebas del autor).
- Extraccion de texto de contenido degradado o ruidoso: escaneos de baja calidad, fax o fotos con mala iluminacion, con un CER de 0,38 % en la suite de estres.
- Integracion en pipelines de automatizacion documental: el modelo puede servirse mediante la API compatible con OpenAI de vLLM o SGLang para procesar lotes a partir de un orquestador.
- Reconocimiento de codigo y salida de terminales: útil en herramientas de captura de errores o en la transcripcion de trazas para depuracion.

## Benchmarks y rendimiento

El autor publica resultados de una evaluacion de 252 imagenes fuera del conjunto de entrenamiento, con 8 suites y normalizacion de tablas entre HTML, Markdown y OTSL, ejecutada en vLLM 0.36.0 con `dtype=bfloat16`, `MarlinMxFp4LinearKernel`, `temperature=0.0`, `batch_size=16` para throughput y `batch_size=1` para latencia, sobre una RTX 5090.

| Checkpoint (PaddleOCR-VL-1.8 en vLLM 0.36.0) | Tamano de pesos | CER micro | Macro NED | Delta frente a BF16 (IC 95 % / p95) | EOS / alucinaciones | Lote (bs=16) | Una sola secuencia (bs=1) |
|---|---:|---:|---:|---|---:|---:|---:|
| BF16 original | 1.828,4 MiB | 5,082 % | 6,421 % | Referencia | 100,0 % / 0 de 12 | 3.683 tok/s (24,5 img/s) | 66,6 ms p50 (852 tok/s) |
| UD-MXFP4-GPTQ (este checkpoint) | 1.484,8 MiB | 4,996 % | 6,416 % | -0,087 pp [-0,346, +0,147] / +0,111 | 100,0 % / 0 de 12 | 3.789 tok/s (25,2 img/s) | 67,2 ms p50 (854 tok/s) |

Desglose por suite:

| Suite | Imagenes | BF16 (1.828 MiB) | UD-MXFP4-GPTQ (1.485 MiB) |
|---|---:|---:|---:|
| Texto de documento (`doc_text`) | 45 | 9,14 % | 9,18 % |
| Tablas (`doc_table`) | 30 | 6,66 % | 6,06 % |
| Formulas LaTeX (`doc_formula`) | 35 | 27,36 % | 27,19 % |
| Fotos de pantalla reales (`real5_screen`) | 30 | 10,76 % | 11,11 % |
| Codigo y terminales (`kvm_code_term`) | 40 | 0,89 % (99,2 % simb.) | 0,90 % (99,2 % simb.) |
| Diapositivas de examen (`kvm_exam_slide`) | 30 | 0,89 % | 0,83 % |
| Texto degradado o ruidoso (`stress_degraded`) | 30 | 0,51 % | 0,38 % |
| Imagenes en blanco / ruido | 12 | 0 de 12 | 0 de 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores corresponden a las pruebas de OCR del autor.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 1.484,8 MiB (frente a los 1.828,4 MiB del BF16). La VRAM total en inferencia depende de la longitud de contexto, el tamano de lote y los estados intermedios del modelo de vision; no se especifican valores exactos en la informacion disponible.
- GPU recomendadas: el autor verifico el modelo en una RTX 5090. Otras GPU con soporte del kernel `MarlinMxFp4LinearKernel` de vLLM y capacidad MXFP4 deberian ser compatibles; no se lista un conjunto de GPU recomendadas en la informacion disponible.
- Compatibilidad con GPU de consumo: por el tamano de pesos (en torno a 1,5 GB), el modelo cabe previsiblemente en GPU de consumo con al menos 8-12 GB de VRAM, como RTX 4090 o RTX 5090. Esta afirmacion no se verifica con datos explicitos del autor; consultar la compatibilidad de la GPU con el kernel MXFP4 de vLLM.
- Opciones de despliegue: vLLM 0.36.0 (verificado) y SGLang (compatible). El ejemplo de servicio es `vllm serve Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-GPTQ --dtype bfloat16 --max-model-len 8192 --port 8000`. Para despliegue en llama.cpp existe un repositorio hermano en formato GGUF: `Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-Q6-GPTQ-GGUF` (826,0 MiB), que incluye soporte de CPU con `CPU_REPACK`.
- Latencia y throughput: en una RTX 5090 con vLLM 0.36.0, 3.789 tok/s y 25,2 imagenes/s con `batch_size=16` (252 imagenes en 10,0 s), y 67,2 ms de p50 con `batch_size=1` (854 tok/s). La latencia y el rendimiento en otras GPU no se indican en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Licencia | Contexto | Rendimiento OCR | Disponibilidad |
|---|---|---|---|---|---|
| Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-GPTQ | 1.484,8 MiB | Apache 2.0 | no disponible (ejemplo con `--max-model-len 8192`) | CER micro 4,996 % (benchmark propio del autor) | Hugging Face |
| PaddlePaddle/PaddleOCR-VL-1.8 (BF16) | 1.828,4 MiB | Apache 2.0 | no disponible | CER micro 5,082 % (benchmark propio del autor) | Hugging Face |
| Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-Q6-GPTQ-GGUF | 826,0 MiB | Apache 2.0 | no disponible | no disponible en la informacion proporcionada | Hugging Face (repositorio hermano) |
| Otros modelos de OCR cuantizados MXFP4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card. No hay datos de modelos de OCR alternativos de PaddlePaddle u otros proveedores en la informacion disponible.

## Limitaciones y advertencias

- El modelo procede de una cuantizacion MXFP4 de un modelo base de OCR; aunque el autor reporta una precision igual o superior al BF16 en su benchmark propio, no hay una evaluacion independiente de estas cifras y podria haber degradacion en dominios no cubiertos por las 252 imagenes de prueba.
- El benchmark de 252 imagenes mejora el error en torno a 0,09 puntos porcentuales, pero el intervalo de confianza del 95 % [-0,346, +0,147] incluye el cero, por lo que la mejora no es estadisticamente significativa al nivel declarado.
- El rendimiento en formulas LaTeX es bajo en ambos checkpoints (en torno al 27 % de CER), por lo que no es fiable para digitalizacion masiva de formulas sin revision posterior.
- Sesgos conocidos: no se documentan sesgos especificos del modelo base ni de la cuantizacion en la informacion disponible.
- Riesgo de alucinacion: el autor reporta 0 de 12 alucinaciones en imagenes en blanco o de ruido, pero no se documenta el comportamiento en otros dominios ni en imagenes fuera de distribucion.
- Idiomas: los metadatos declaran ingles, chino y multilingue, pero no se especifica la cobertura real del resto de idiomas ni hay benchmark por idioma diferente del ingles y el chino.
- Compatibilidad: el checkpoint usa `custom_code` y `compressed-tensors`; no es utilizable con llama.cpp en su formato safetensors, por lo que si se necesita CPU o llama.cpp hay que recurrir al repositorio GGUF hermano.
- Licencia Apache 2.0: permite uso comercial, redistribucion y modificacion, con la obligacion de conservar el aviso de licencia y la atribucion correspondientes. No se han identificado restricciones adicionales en la informacion disponible.
- El ejemplo de servicio en vLLM fija `--max-model-len 8192`, pero no se especifica la longitud de contexto nativa del modelo base; confirmar antes de usarlo con entradas mas largas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-GPTQ
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio GGUF hermano: https://huggingface.co/Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-Q6-GPTQ-GGUF
- Documentacion de vLLM: no disponible en la informacion proporcionada
- Documentacion de SGLang: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
