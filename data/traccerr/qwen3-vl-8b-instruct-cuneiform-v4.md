# TRACCERR/Qwen3-VL-8B-Instruct-Cuneiform-v4

## Resumen

Qwen3-VL-8B-Instruct-Cuneiform-v4 es un ajuste fino (LoRA fusionado) del modelo vision-language Qwen3-VL-8B-Instruct de Alibaba Qwen, especializado en el reconocimiento optico de caracteres (OCR) y la traduccion de escritura cuneiforme sumeria y asiria. Lo desarrolla el usuario TRACCERR y se distribuye bajo una licencia propia denominada traccerr-tful-1.1, con acceso restringido que exige aceptar condiciones en Hugging Face.

El modelo parte de una arquitectura transformer densa de aproximadamente 8.190 millones de parametros (8,19 B) con capacidades multimodales imagen-texto, y ha sido adaptado mediante LoRA con la herramienta Unsloth sobre el dataset Sumtables-Cuneiform-Full-Fable5-Remaster. Su proposito es automatizar tareas de arqueologia y asiriologia que tradicionalmente requieren especialistas: leer tablillas cuneiformes a partir de imagenes, transcribir signos y proponer traducciones al ingles.

Es relevante ahora porque combina la base generalista de Qwen3-VL (razonamiento visual, contexto amplio y soporte conversacional) con un dominio muy especifico y escaso de datos, y porque publica pesos en safetensors y GGUF, lo que facilita su despliegue tanto en servidores como en entornos locales. La ficha se basa en la informacion disponible del repositorio; los detalles no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language (base Qwen3-VL), ajuste fino LoRA fusionado |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | GGUF (incluye imatrix); safetensors en precision completa; otras cuantizaciones no detalladas |
| Idiomas soportados | ingles (en) y sumerio (sux) |
| Licencia | traccerr-tful-1.1 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B-Instruct: un transformer denso multimodal que procesa pares imagen-texto y genera texto, con un codificador visual acoplado al decodificador de lenguaje. Sobre esta base se aplico un ajuste fino mediante LoRA (tecnicas de Unsloth), posteriormente fusionado en los pesos finales, orientado a la lectura y traduccion de tablillas cuneiformes. El repositorio incluye ademas artefactos GGUF con calibracion imatrix, pensados para inferencia cuantizada.

El entrenamiento se realizo sobre el dataset TRACCERR/Sumtables-Cuneiform-Full-Fable5-Remaster, segun los metadatos del repositorio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. Tampoco se detallan innovaciones tecnicas propias mas alla del ajuste de dominio; las capacidades de decodificacion y atencion son las del modelo base Qwen3-VL.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de tablillas cuneiformes, incluyendo transcripcion de signos.
- Traduccion de texto cuneiforme sumerio y asirio al ingles.
- Procesamiento imagen-texto: entrada de imagen con pregunta o instruccion en texto y salida textual.
- Conversacion multi-turno en formato instruct (pipeline image-text-to-text).
- Razonamiento visual general heredado de Qwen3-VL-8B-Instruct (descripcion de imagenes, lectura de documentos, etc.).
- Soporte de tool calling y function calling: no confirmado de forma especifica para este ajuste; disponible en el modelo base segun su model card, pero no verificado aqui.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingues: limitadas a ingles y sumerio segun los metadatos; el resto de idiomas del modelo base no se garantiza tras el ajuste.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos arqueologicos: procesar fotografias de tablillas de museos o excavaciones para obtener transcripciones preliminares que los asiriologos puedan revisar, reduciendo el trabajo manual de catalogacion.
- Investigacion academica en asiriologia: asistir en la lectura de tablillas administrativas o literarias sumerias, proponiendo una traduccion al ingles como punto de partida para el analisis filologico.
- Creacion de corpus paralelos: generar pares imagen-transcripcion-traduccion para entrenar o evaluar otros sistemas de OCR cuneiforme, aprovechando la salida conversacional del modelo.
- Herramientas educativas: construir interfaces que permitan a estudiantes de historia antigua introducir una imagen de una tablilla y obtener una explicacion en ingles de su contenido.
- Catalogacion museistica asistida: etiquetar automaticamente piezas de colecciones con texto cuneiforme, agilizando inventarios y busquedas por contenido.
- Verificacion cruzada de traducciones existentes: comparar la salida del modelo con traducciones publicadas para detectar discrepancias o signos dudosos que requieran revision experta.
- Despliegue local en entornos de investigacion: gracias a los pesos GGUF, ejecutar el modelo en estaciones de trabajo con GPU de consumo para experimentos sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (bf16/fp16) los 8,19 B parametros requieren aproximadamente 16-17 GB solo para pesos, mas memoria para el codificador visual y el contexto; en cuantizacion de 8 bits, en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 o L40S para despliegue en precision completa con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado o cuantizaciones de 8 bits.
- GPU de consumo: si cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion GGUF de 4-5 bits, en tarjetas de 8-12 GB como RTX 4070 o RTX 3060, asumiendo contexto reducido.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para safetensors en servidores; transformers con la clase adecuada de Qwen3-VL para uso conversacional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Cuneiform-v4 | 8,19 B | no disponible | OCR y traduccion cuneiforme | traccerr-tful-1.1 (gated) | Hugging Face, acceso restringido |
| Qwen3-VL-8B-Instruct (base) | ~8 B | no disponible | Vision-language general | licencia de Qwen (consultar) | Hugging Face, abierto |
| Otros modelos de OCR cuneiforme | no disponible | no disponible | OCR de tablillas | no disponible | no disponible |

La comparacion con alternativas especificas de OCR cuneiforme no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es la especializacion de dominio y la licencia propia con acceso restringido.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones de la licencia traccerr-tful-1.1 en Hugging Face antes de descargar los pesos; las clausulas de uso comercial no estan detalladas en la informacion disponible y deben revisarse antes de cualquier despliegue productivo.
- Dominio muy acotado: el ajuste puede degradar capacidades generales del modelo base fuera de la tarea cuneiforme; no se recomienda como sustituto de Qwen3-VL-8B-Instruct para usos generales.
- Riesgo de alucinacion: en traduccion de lenguas antiguas con datos escasos, el modelo puede generar lecturas o traducciones plausibles pero incorrectas; toda salida requiere validacion por un especialista.
- Idiomas limitados: solo se declaran ingles y sumerio; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre un dataset concreto de tablillas, puede reflejar los sesgos de seleccion de ese corpus.
- Contexto: la longitud de contexto efectiva tras el ajuste no se especifica; conviene validarla empiricamente antes de procesar documentos largos.
- Reputacion y trazabilidad: el autor es un usuario individual, con 1 like y 1270 descargas en el momento de la ficha; no hay evaluacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TRACCERR/Qwen3-VL-8B-Instruct-Cuneiform-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/TRACCERR/Sumtables-Cuneiform-Full-Fable5-Remaster
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Unsloth (herramienta de ajuste): https://github.com/unslothai/unsloth
