# stefan-it/zeitunks-lm-v1

## Resumen

Zeitunks-LM v1 es un modelo de lenguaje bidireccional para alemán histórico, desarrollado por Stefan Schweter (stefan-it) y publicado en Hugging Face bajo licencia Apache 2.0. No es un transformer generativo al uso: se trata de un encoder sin atención basado en KronLSTM, una arquitectura de atención lineal derivada de la regla delta de Kronecker. Su objetivo es servir como base para tareas de comprensión sobre corpus de prensa histórica alemana, fundamentalmente reconocimiento de entidades nombradas (NER), donde el vocabulario y la ortografía han variado mucho a lo largo de los siglos.

El modelo tiene 96,9 millones de parámetros, un tamaño oculto de 512, 4 cabezas con dimensión de cabeza 128 y un vocabulario de 64K word-pieces reutilizado del Zeitungs-LM. La arquitectura, denominada BiXl-Kron, aplica 8 capas distintas dos veces con pesos compartidos (profundidad efectiva de 16) y fusiona las lecturas hacia delante y hacia atrás de cada capa mediante una puerta sigmoide. Se entrenó con enmascaramiento de palabras completas al 30% sobre 69,9G subtokens.

Su relevancia actual radica en dos factores: por un lado, demuestra que una arquitectura recurrente de atención lineal puede igualar a un encoder basado en atención en una tarea downstream exigente como el NER histórico, con la mitad de tokens de entrenamiento; por otro, ofrece una alternativa de menor coste computacional para digitalización de archivos y humanidades digitales. El modelo solo soporta alemán y no está pensado para generación de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiXl-Kron (encoder bidireccional sin atención, basado en KronLSTM; 8 capas aplicadas dos veces con pesos compartidos, profundidad efectiva 16) |
| Parametros totales | 96.935.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de), orientado a aleman historico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere custom_code) |

## Arquitectura y entrenamiento

BiXl-Kron es un encoder bidireccional sin atención ni transformer. Cada capa consta de un bloque KronLSTM hacia delante y otro hacia atrás, cuyas salidas se fusionan por posición con una puerta sigmoide. KronLSTM, presentado en el artículo "Kronecker Delta Rule for Long Context Linear Attention" (Hartl, Zólyomi, List, Klambauer, Böck y Hochreiter), sustituye la atención por una memoria matricial actualizada mediante la regla delta de Kronecker. A diferencia de la variante BiXL con bloques mLSTM y capas sLSTM para seguimiento de estado, BiXl-Kron usa un único tipo de bloque en todas las capas. El modelo aplica 8 capas distintas dos veces con pesos compartidos, lo que da una profundidad efectiva de 16 con la mitad de parámetros.

El preentrenamiento emplea masked language modelling de palabra completa con un 30% de enmascaramiento y pérdida únicamente en las posiciones enmascaradas. Se entrenó durante 2.125.000 pasos con batch size de 64 sobre 69,9G subtokens, aproximadamente la mitad que el Zeitungs-LM basado en atención, usando el mismo corpus: los datasets `biglam/europeana_newspapers` y `storytracer/German-PD-Newspapers`, con un total de 133 GB. El vocabulario de 64K word-pieces se hereda del Zeitungs-LM. No se menciona en la información disponible ninguna fase de RLHF, DPO ni ajuste instructivo; es un modelo base.

## Capacidades

- Codificación bidireccional de texto alemán, especialmente prensa histórica con ortografía y tipografía variables.
- Representaciones contextuales de palabra completa adecuadas para etiquetado de secuencias.
- Reconocimiento de entidades nombradas (personas, lugares, organizaciones) tras fine-tuning, evaluado en siete corpus históricos.
- Extracción de características para clasificación de documentos, búsqueda semántica o clustering sobre archivos digitalizados.
- Capacidad multilingüe: no disponible; solo alemán.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso o uso como agente: no soportado.
- Generación de texto libre: no soportada (no es un modelo causal).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reconocimiento de entidades en archivos de prensa histórica: fine-tuning sobre corpus como HIPE-2020 o ZEFYS 2025 para extraer personas, lugares y organizaciones de páginas OCRizadas, aprovechando que el modelo fue preentrenado sobre el mismo tipo de material.
- Enriquecimiento de metadatos en bibliotecas digitales: usar las representaciones del encoder para clasificar y agrupar artículos por tema o entidad mencionada, alimentando índices de búsqueda.
- Búsqueda semántica sobre colecciones de periódicos: generar embeddings de pasajes con el encoder y construir un índice vectorial que permita recuperar noticias por similitud conceptual pese a variaciones ortográficas históricas.
- Desambiguación de nombres en humanidades digitales: fine-tuning ligero para resolver si dos menciones de un nombre corresponden a la misma persona a lo largo de distintas décadas.
- Etiquetado de secuencias en pipelines de digitalización: integrar el modelo en un flujo OCR → NER → base de datos estructurada para proyectos de preservación patrimonial, con un coste de inferencia bajo al no usar atención cuadrática.
- Investigación en arquitecturas recurrentes: servir como referencia reproducible para comparar KronLSTM frente a transformers en tareas de comprensión, dado que el autor publica código de fine-tuning y resultados con 10 semillas.
- Detección de contenido en corpus periodísticos: clasificación de fragmentos (anuncios, obituarios, noticias) mediante una cabeza de clasificación sobre las representaciones del encoder.

## Benchmarks y rendimiento

Resultados de NER reportados como (dev) / test, F1 micro a nivel de span, media ± desviación estándar sobre 10 semillas. Fine-tuning con el mismo código e hiperparámetros para ambos modelos.

| Dataset | Zeitunks-LM | Zeitungs-LM |
|---|---|---|
| HIPE-2020 (de) | (82,63 ± 0,50) / 78,71 ± 0,74 | (80,96 ± 0,70) / 78,92 ± 0,61 |
| ZEFYS 2025 | (88,17 ± 0,39) / 87,01 ± 0,49 | (87,41 ± 0,32) / 86,45 ± 0,45 |
| HisGermaNER | (81,58 ± 1,22) / 85,73 ± 1,17 | (81,66 ± 0,75) / 85,49 ± 1,13 |
| NewsEye (de) | (41,21 ± 2,88) / 45,42 ± 4,29 | (42,72 ± 1,03) / 45,85 ± 3,41 |
| AjMC (de) | (89,57 ± 0,72) / 91,85 ± 1,05 | (89,53 ± 0,64) / 91,56 ± 1,07 |
| LFT | (79,86 ± 0,52) / 79,90 ± 0,36 | (78,66 ± 0,76) / 79,83 ± 1,10 |
| ONB | (88,90 ± 0,78) / 86,94 ± 1,14 | (88,54 ± 0,47) / 85,85 ± 0,72 |
| Media | (78,85) / 79,37 | (78,50) / 79,14 |

Sin NewsEye, la media sobre los seis datasets restantes es (85,12) / 85,02 para Zeitunks-LM y (84,46) / 84,68 para Zeitungs-LM. Las diferencias son pequeñas (unas dos veces el error estándar en test). El modelo requiere learning rates de fine-tuning más bajos (1e-5 a 3e-5) que el Zeitungs-LM (5e-5 a 1e-4); a 1e-4 pierde varios puntos. No se han publicado resultados de benchmarks en la información disponible para tareas distintas de NER.

## Requisitos de hardware

- VRAM estimada para inferencia: con 96,9M parámetros en fp32, aproximadamente 0,4 GB de pesos; en fp16, unos 0,2 GB. El repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en fp16; una RTX 3090 o RTX 4090 permite lotes grandes y fine-tuning cómodo. Para entrenamiento a escala, A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1660, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: requiere `custom_code` (el modelo no es compatible con transformers estándar sin cargar el código del repositorio). No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible; al no ser un modelo generativo causal, estas herramientas no son el destino natural.
- Latencia y throughput: no disponibles en la información proporcionada. Al usar atención lineal, se espera un coste lineal con la longitud de secuencia, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeitunks-LM v1 | 96,9M | no disponible | KronLSTM bidireccional sin atención | Apache 2.0 | Hugging Face |
| Zeitungs-LM v1 | no disponible | no disponible | Encoder transformer con atención | no disponible | Hugging Face |
| Modelos NER alemanes históricos (p. ej. basados en BERT alemán) | ~110M (BERT-base) | 512 tokens típicamente | Transformer con atención | variable | Hugging Face |

La comparación directa publicada por el autor es contra Zeitungs-LM, con resultados prácticamente equivalentes en NER y la mitad de tokens de entrenamiento. Frente a BERT-base alemán, el modelo está especializado en dominio histórico y no requiere tanto ajuste para vocabulario arcaico, aunque no se aportan cifras comparativas contra BERT en la información disponible.

## Limitaciones y advertencias

- Modelo solo para alemán; no soporta otros idiomas ni cambio de código.
- No es un modelo generativo: no puede usarse para chat, resumen ni generación de texto libre.
- Es un modelo base; requiere fine-tuning para cualquier tarea downstream.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir etiquetas erróneas en NER, especialmente en corpus con anotación incompleta (el caso de NewsEye, con F1 en torno a 45).
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con prensa histórica, puede reflejar sesgos de época presentes en el corpus.
- Longitud de contexto no especificada; conviene validar el comportamiento en documentos largos antes de producción.
- Requiere cargar código personalizado (`custom_code`), lo que complica el despliegue en entornos con restricciones de ejecución remota.
- Licencia Apache 2.0 permite uso comercial, pero el corpus de preentrenamiento puede tener condiciones propias que conviene revisar.
- El fine-tuning es sensible al learning rate: valores altos (1e-4) degradan el rendimiento varios puntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefan-it/zeitunks-lm-v1
- Zeitungs-LM (modelo comparable): https://huggingface.co/stefan-it/zeitungs-lm-v1
- Repositorio de fine-tuning NER de Zeitungs-LM: https://github.com/stefan-it/zeitungs-lm
- Dataset Europeana Newspapers: https://huggingface.co/datasets/biglam/europeana_newspapers
- Dataset German-PD-Newspapers: https://huggingface.co/datasets/storytracer/German-PD-Newspapers
- Artículo "Kronecker Delta Rule for Long Context Linear Attention": arXiv 2610.26834
- Artículo xLSTM: arXiv 2405.04517
- Artículo adicional referenciado: arXiv 2503.13427
- Artículo "A Named Entity Recognition Shootout for German": https://aclanthology.org/P18-2020/
