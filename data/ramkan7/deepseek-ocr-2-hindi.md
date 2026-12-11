# Ramkan7/DeepSeek-OCR-2-Hindi

## Resumen

DeepSeek-OCR-2-Hindi (publicado por el autor Ramkan7 bajo el nombre interno HindiDoc-OCR-2) es un adaptador LoRA de PEFT construido sobre el modelo multimodal deepseek-ai/DeepSeek-OCR-2. No es un modelo independiente, sino un ajuste fino de aproximadamente 3,05 millones de parametros entrenables (el 0,09 % de los 3.390 millones del modelo base) orientado especificamente al reconocimiento optico de caracteres (OCR) de palabras impresas en hindi, en escritura devanagari. El problema que aborda es la baja calidad del OCR en hindi impreso del modelo base en recortes de palabra: el adaptador reduce el CER del 1.442,2 % a un 4,00 % en el conjunto de desarrollo de Mozhi.

Se trata de un checkpoint de investigacion (Stage 1A, paso 2500) pensado para experimentos internos y no para produccion. El pipeline declarado es image-text-to-text y la licencia es de uso exclusivamente investigador e interno, sin cesion adicional de derechos comerciales. El repositorio, de 0,0 GB, contiene unicamente los pesos del adaptador en safetensors junto con las metricas de evaluacion.

La relevancia actual radica en que demuestra que un ajuste LoRA muy ligero (unas 20 GPU-horas en una unica NVIDIA L4 de 24 GB) puede especializar un modelo OCR multimodal grande en un idioma y dominio concretos, sirviendo como plantilla reproducible para otros scripts indicos. No obstante, su alcance es muy estrecho: palabras impresas aisladas, sin maquetacion, sin escritura manuscrita y sin otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal DeepSeek-OCR-2 (DeepEncoder V2 + decodificador) |
| Parametros totales | 3.390 millones en el modelo base; adaptador de ~3,05 M (0,09 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor usa bfloat16 en la carga de referencia) |
| Idiomas soportados | hindi (hi), escritura devanagari; solo texto impreso |
| Licencia | research-and-internal-use (uso investigador e interno; el modelo base se declara Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Pipeline | image-text-to-text |
| Revision del modelo base | aaa02f3811945a91062062994c5c4a3f4c0af2b0 |
| Entorno de referencia | Python 3.12, PyTorch 2.6.0, Transformers 4.46.3, PEFT 0.13.2 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-OCR-2, un modelo multimodal de tipo image-text-to-text con un codificador visual (DeepEncoder V2) y un decodificador de lenguaje. El ajuste emplea LoRA con dos configuraciones: rango 16 y alpha 32 sobre la atencion del decodificador, con tasa de aprendizaje 1e-4, y rango 8 y alpha 16 sobre la atencion de DeepEncoder V2, con tasa de aprendizaje 5e-5. El dropout es de 0,05 y solo se entrenan unos 3,05 M de parametros.

Los datos de entrenamiento son recortes de palabras impresas en hindi del corpus Mozhi-Hindi: 79.762 palabras de entrenamiento, muestreadas como 80.000 ejemplos por epoca durante dos epocas (160.000 muestras). Cada recorte se procesa como una unica vista de 768 × 768 pixeles, sin mosaico ni tiling. La optimizacion usa AdamW con lote global 64, programacion coseno, 3 % de calentamiento, decaimiento de peso 0,01, recorte de gradiente en 1,0, bfloat16 y checkpointing de gradiente. El entrenamiento completo consumio aproximadamente 20 GPU-horas en una NVIDIA L4 de 24 GB. No se menciona RLHF ni DPO; es un ajuste supervisado de OCR.

## Capacidades

- Reconocimiento de texto impreso en hindi (devanagari) sobre recortes de palabra limpios, con 4,00 % de CER y 91,0 % de coincidencia exacta en el conjunto de desarrollo de Mozhi.
- Generacion de texto a partir de imagen mediante el pipeline image-text-to-text heredado del modelo base.
- Inferencia con el metodo `infer` del modelo base, con parametros de tamano de imagen (base_size 1024, image_size 768) y control de modo de recorte.
- Soporte de carga como adaptador PEFT sobre el modelo base con `trust_remote_code=True`.
- No soporta tool calling ni function calling de forma declarada.
- No soporta agentes ni razonamiento multi-paso de forma declarada.
- Capacidad multilingue limitada al hindi; no se ha entrenado para ingles ni otros scripts.
- No incluye vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de glosarios y listados de palabras en hindi: el adaptador reconoce palabras impresas aisladas con alta exactitud, adecuado para convertir indices o vocabularios escaneados en texto editable.
- Extraccion de terminos en formularios y etiquetas: para recortes de una sola palabra en documentos limpios, el modelo ofrece un CER bajo que reduce la revision manual posterior.
- Construccion de corpus linguisticos en hindi: permite transcribir listas de palabras impresas para entrenar otros modelos o alimentar diccionarios, gracias a su 91 % de coincidencia exacta en el conjunto de desarrollo.
- Preprocesado en pipelines de OCR de varias etapas: se puede usar como etapa de reconocimiento de palabras tras un detector de lineas o palabras, siempre que la entrada sea un recorte limpio de 768 × 768.
- Investigacion en adaptacion LoRA para lenguas indicas: sirve como referencia reproducible (codigo y configuracion publicados) para especializar modelos OCR multimodales en otros scripts.
- Evaluacion comparativa de OCR indico: util como punto de partida para medir la mejora de un adaptador frente al modelo base en tareas de palabra impresa.
- Prototipos internos de lectura de documentos en hindi: para pruebas de concepto en entornos controlados, verificando siempre la salida antes de usarla.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Elementos | CER (%) ↓ | AER (%) ↓ | WER (%) ↓ | 1 − NED (%) ↑ | Coincidencia exacta (%) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Mozhi hindi palabras impresas (desarrollo) | 200 | 4,00 | 5,25 | 9,00 | 96,92 | 91,0 |
| IIIT-HW palabras manuscritas (desarrollo; fuera del alcance de entrenamiento) | 200 | 77,98 | 87,13 | 97,00 | 29,48 | 3,5 |

El modelo base sin adaptar obtuvo 1.442,2 % de CER y 0,5 % de coincidencia exacta en el mismo conjunto de 200 palabras impresas de Mozhi; el autor advierte que ese valor refleja una salida desbocada en recortes de palabra y no debe interpretarse como una puntuacion general del modelo base. La evaluacion se realizo con decodificacion greedy, una unica vista de imagen de 768 pixeles y tamano de lote 1 en una RTX 3060. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 3.390 millones de parametros; en bfloat16 requiere aproximadamente 6,8 GB solo para los pesos, mas memoria para activaciones y el codificador visual.
- El entrenamiento se realizo en una unica NVIDIA L4 de 24 GB durante unas 20 GPU-horas, lo que indica que la inferencia cabe holgadamente en GPU de 24 GB.
- GPU recomendadas: NVIDIA L4, A10G, RTX 3090, RTX 4090 y superiores; el autor evaluo en una RTX 3060, por lo que cabe en GPU de consumo.
- Opciones de despliegue: carga mediante Transformers y PEFT con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- La atencion se configura con `_attn_implementation="eager"` en el ejemplo de referencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-OCR-2-Hindi (este adaptador) | 3,05 M adaptador sobre base de 3,39 B | no disponible | OCR de palabras impresas en hindi | research-and-internal-use | Hugging Face (PEFT) |
| deepseek-ai/DeepSeek-OCR-2 (base) | 3,39 B | no disponible | OCR multimodal general | Apache-2.0 (segun el autor) | Hugging Face |
| Modelos OCR indicos especializados (p. ej. Mozhi) | no disponible | no disponible | OCR para lenguas indicas | no disponible | no disponible |

La comparacion con alternativas de la misma categoria es limitada porque la informacion proporcionada no incluye datos de otros modelos OCR indicos. El unico punto de comparacion directo es el modelo base, frente al cual el adaptador reduce el CER de 1.442,2 % a 4,00 % en el conjunto de desarrollo de Mozhi.

## Limitaciones y advertencias

- Es un adaptador de investigacion (Stage 1A, paso 2500), no un sistema OCR de produccion; el autor lo declara explicitamente.
- No reconoce escritura manuscrita: en IIIT-HW obtuvo 77,98 % de CER y 3,5 % de coincidencia exacta, fuera de su alcance de entrenamiento.
- No se ha entrenado para ingles, otros scripts, deteccion de maquetacion de pagina completa, cajas delimitadoras, orden de lectura ni traduccion.
- No se garantiza que funcione en parrafos, formularios, imagenes de baja resolucion u otros dominios distintos de los recortes de palabra limpios.
- Riesgo de alucinacion y de salida desbocada fuera de su dominio, como demuestra el comportamiento del modelo base en recortes de palabra.
- La licencia es de uso investigador e interno y no concede derechos comerciales adicionales; deben respetarse la licencia del modelo base y los terminos del dataset Mozhi (CC BY 4.0, con atribucion).
- El repositorio no redistribuye los datasets de entrenamiento ni de evaluacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del modelo base; conviene revisarlo antes de habilitarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ramkan7/DeepSeek-OCR-2-Hindi
- Modelo base DeepSeek-OCR-2: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2/blob/main/LICENSE.txt
- Repositorio de codigo de entrenamiento (HindiDoc-OCR): https://github.com/ramprasathk07/ocrTraining
- Dataset Mozhi-Hindi: https://ilocr.iiit.ac.in/dataset/7/
- Dataset IIIT-INDIC-HW-WORDS-Hindi (solo evaluacion): https://ilocr.iiit.ac.in/dataset/18/
- Articulo Mozhi-Hindi (ICPR 2024): https://doi.org/10.1007/978-3-031-78495-8_11
- Articulo IIIT-INDIC-HW-WORDS (ICDAR 2021): no disponible enlace directo en la informacion proporcionada
