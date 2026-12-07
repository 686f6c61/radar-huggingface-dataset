# tysirai/Qwen3-VL-2B-STR

## Resumen

Qwen3-VL-2B-STR es un modelo de vision-lenguaje (VLM) especializado en reconocimiento de texto en escena (scene text recognition, STR), publicado por el usuario tysirai en Hugging Face bajo licencia Apache-2.0. Se construye sobre la arquitectura Qwen3-VL de 2.000 millones de parametros y se ajusta especificamente para la tarea de image-to-text aplicada a la transcripcion de texto presente en imagenes naturales: rotulos, senalizacion, matricula, carteles y documentos fotografiados.

El modelo resuelve un problema concreto y bien delimitado: convertir imagenes que contienen texto en cadenas de texto legibles, incluyendo escenarios dificiles como texto curvado, multi-orientado, artistico o de baja resolucion. Su relevancia actual radica en que ofrece un rendimiento competitivo en los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80) con un tamano reducido de 2B parametros, lo que facilita su despliegue en infraestructura modesta.

La ficha se basa en la model card oficial y en los resultados declarados por el autor en el model-index; no se dispone de informacion sobre composicion del dataset de entrenamiento, idiomas soportados ni detalles de la arquitectura interna mas alla de su base Qwen3-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje transformer), ajustada para STR |
| Parametros totales | 2B (segun nomenclatura del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, y se ajusta para la tarea de reconocimiento de texto en escena. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica si se aplicaron innovaciones como decodificacion especulativa o atencion lineal.

El autor declara que los datos de entrenamiento no se divulgan ("training_data: undisclosed"), aunque el codigo y los pesos se publican bajo Apache-2.0. Los resultados reportados se evaluan contra conjuntos de datos derivados del propio autor (por ejemplo, tysirai/IIIT5K-STR, tysirai/SVT-STR) en lugar de los splits originales, lo que conviene tener en cuenta al interpretar las cifras.

## Capacidades

- Reconocimiento de texto en escena (image-to-text): transcripcion de texto presente en imagenes naturales.
- Manejo de texto curvado, multi-orientado y artistico (benchmarks curve, multi-oriented, artistic de Union14M-L).
- Reconocimiento en condiciones de baja resolucion y ruido (evaluado en SVHN y COCO-Text-V2).
- Tarea especializada: no se documentan capacidades generales de generacion, razonamiento, codigo, matematicas, tool calling, agentes ni vision mas alla del STR.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo transcribe texto en fotografias de senalizacion urbana, util para inventarios de mobiliario urbano o accesibilidad.
- Lectura de matriculas y placas: reconocimiento de texto en imagenes de vehiculos para sistemas de control de acceso o peajes, con las cautelas propias de la precision en escenarios no controlados.
- Extraccion de texto en documentos fotografiados: conversion de facturas, recibos o formularios capturados con movil en texto editable.
- Procesamiento de imagenes de productos: lectura de etiquetas, precios y codigos en fotos de estanterias para logistica o retail.
- Accesibilidad: descripcion textual del texto visible en imagenes para lectores de pantalla en aplicaciones moviles.
- Analisis de imagenes historicas o artisticas: transcripcion de texto en carteles antiguos, obras o fotografias con tipografia decorativa, apoyandose en el buen rendimiento en el benchmark artistic.
- Preprocesado en pipelines de OCR: uso como etapa de reconocimiento sobre regiones recortadas por un detector de texto previo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el board TysirAI str 2026.3:

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 95,40 | 97,73 |
| SVT | 92,74 | 96,95 |
| IC03 | 94,23 | 96,14 |
| IC13 | 92,15 | 95,23 |
| IC15 | 81,85 | 92,10 |
| SVTP | 87,60 | 94,14 |
| CUTE80 | 93,06 | 96,56 |
| SVHN | 58,97 | 63,05 |
| COCO-Text-V2 (valid) | 67,37 | 80,78 |
| TextZoom | 87,83 | 92,20 |
| Union14M-L curve | 87,02 | 96,44 |
| Union14M-L multi-oriented | 80,20 | 90,95 |
| Union14M-L artistic | 75,33 | 91,57 |

No se han publicado en la informacion disponible resultados en benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones directas con otros modelos STR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 2B parametros en precision completa cabria esperar del orden de 4-5 GB de pesos, y menos con cuantizacion, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamano (2B) seria plausible en GPUs consumer con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: no disponible (la libreria declarada es "tysirai", sin detalle de integracion con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos STR en la informacion proporcionada. Como referencia de categoria, se trata de un VLM especializado de 2B parametros; alternativas tipicas serian modelos OCR/VLM de proposito general o reconocedores STR dedicados, pero no se aportan cifras comparativas verificables.

| Modelo | Parametros | Contexto | STR | Licencia |
|---|---|---|---|---|
| Qwen3-VL-2B-STR | 2B | no disponible | benchmarks STR declarados | Apache-2.0 |
| Alternativas STR dedicadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados ("verified: false"); ademas se evaluan sobre datasets derivados del propio autor, no sobre los splits originales.
- Rendimiento notablemente inferior en SVHN (58,97 de word accuracy) y COCO-Text-V2 (67,37), lo que sugiere dificultades con texto en entornos muy ruidosos o de baja calidad.
- El benchmark artistic de Union14M-L muestra la precision mas baja entre los conjuntos "limpios" (75,33), indicando margen de mejora en tipografias decorativas.
- Datos de entrenamiento no divulgados: no es posible auditar sesgos, composicion linguistica ni cobertura de dominios.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir texto plausible que no aparece en la imagen.
- Licencia Apache-2.0 permite uso comercial de codigo y pesos, pero la procedencia de los datos de entrenamiento queda sin aclarar.
- Modelo altamente especializado: no debe esperarse un comportamiento generalista de VLM fuera de la tarea STR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-STR
- Resultados del leaderboard STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia (arXiv:2511.21631): https://arxiv.org/abs/2511.21631
