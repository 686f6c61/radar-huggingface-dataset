# ngiemboon/phone-recognizer-XLS-R-300M-ngiemboon

## Resumen

El phone-recognizer-XLS-R-300M-ngiemboon es un modelo de reconocimiento fonético (no ortográfico) desarrollado por el proyecto MENKIN para el ngiemboon, una lengua bantú de las Grassfields hablada en Camerún que posee tono fonémico. Se trata de un ajuste fino completo del modelo base facebook/wav2vec2-xls-r-300m, con la CNN extractora de características congelada y un cabezal CTC sobre un inventario de 74 unidades fonéticas. Su función es actuar como canal de evidencia acústica dentro de un sistema de corrección de ASR, reportando directamente desde el audio qué fonos se han pronunciado, incluso cuando un ASR ortográfico pierde el tono o la calidad vocálica en su salida de texto.

El modelo resuelve un problema específico de las lenguas de bajos recursos con tono: los transcriptores ortográficos convencionales (como los basados en Whisper) no capturan de forma fiable rasgos fonéticos finos. Esta variante está entrenada sobre 23 horas de etiquetas fonéticas construidas a partir del corpus de habla ngiemboon de MENKIN, con 11.767 clips, y alcanza un PER (phone error rate) de 0,102 en dev. No está pensada para transcripción ortográfica, sino como componente acústico de un pipeline mayor.

Con 315,5 millones de parámetros y un repositorio de 1,3 GB, el modelo es de tamaño medio y desplegable en hardware de consumo. Su relevancia actual radica en que aborda la documentación y el procesamiento de una lengua africana de bajos recursos con una arquitectura probada (XLS-R), publicada bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 XLS-R-300M (extractor CNN + 24 capas transformer) + cabezal CTC |
| Parámetros totales | 315.514.570 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; mejor en habla de longitud de frase) |
| Tipos de cuantización | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | ngiemboon (nnh) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un transformer de 24 capas con extractor de características convolucional, y añade un cabezal CTC sobre un inventario de 74 unidades fonéticas. El ajuste fino fue completo, con el extractor CNN congelado, en precisión bf16, batch efectivo de 16, optimizador AdamW con warmup lineal y 13 épocas. El mejor checkpoint se seleccionó por PER de dev, correspondiente a la época 12 (PER 0,1024). El entrenamiento se realizó en 2× RTX 3090.

Los datos de entrenamiento consisten en 23 horas de etiquetas fonéticas construidas por el equipo a partir del corpus de habla ngiemboon de MENKIN (11.767 clips), con secuencias de fonos sin tono y límites de palabra. Las nasales silábicas (ŋ̩, m̩) y las oclusivas prenasalizadas (mb, nd, ŋg) se tratan como unidades simples, coherentes con la práctica ortográfica del ngiemboon, y el símbolo `|` marca límites de palabra. El tono se excluye deliberadamente del modelado y se delega a un canal determinista de F0 separado. No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento fonético (phone recognition) por CTC a partir de audio de 16 kHz mono.
- Salida de posteriores CTC sobre 74 unidades fonéticas, con nasales silábicas y oclusivas prenasalizadas como unidades simples.
- Marcado de límites de palabra mediante el símbolo `|`.
- Manejo de habla de longitud de frase (el habla de palabras aisladas muy cortas queda fuera de dominio).
- No modela el tono de forma explícita (se cubre con un canal F0 separado).
- No soporta transcripción ortográfica; para ello se remite a los modelos Whisper del proyecto.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Casos de uso

- Corrección de ASR ortográfico: el modelo actúa como canal de evidencia acústica (Ch2) dentro del sistema MENKIN, aportando los fonos realmente pronunciados para corregir salidas de un ASR que pierde tono y calidad vocálica.
- Documentación lingüística del ngiemboon: permite obtener representaciones fonéticas alineadas con el audio para análisis de inventario y variación fonética en corpus de habla.
- Análisis de contraste vocálico: útil para estudiar pares como ʉ/u, aunque con la cautela de que ese contraste aparece parcialmente aplanado en el espacio de fonos.
- Investigación en lenguas de bajos recursos: sirve como referencia de ajuste fino de XLS-R sobre etiquetas fonéticas en una lengua bantú con tono.
- Evaluación comparativa de canales acústicos: puede integrarse en pipelines que combinen reconocimiento fonético con canales de F0 y capas de diccionario.
- Prototipado de sistemas de ASR para ngiemboon: como componente de un pipeline mayor que combine transcripción ortográfica y corrección fonética.

## Benchmarks y rendimiento

| Split / conjunto | PER (phone error rate) |
|---|---|
| dev | 0,102 |
| test retenido (536 clips) | 0,387 |
| — test: Common Voice | 0,345 |
| — test: TTS sintetizado | 0,339 |
| — test: AfriLang read speech | 0,401 |

Evolución del PER de dev por época (selección de las más relevantes): época 1: 1,0000; época 2: 0,2266; época 6: 0,1203; época 10: 0,1030; época 12: 0,1024 (mejor); época 13: 0,1031. La pérdida de entrenamiento descendió de 5,8371 (época 1) a 0,3416 (época 13). El autor advierte que las dos evaluaciones (dev y test) usan convenciones de referencia distintas (la construcción de etiquetas del laboratorio frente a la suya), y ambas se reportan por transparencia.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,3 GB de pesos; en fp16/bf16, alrededor de 0,7 GB, más memoria para activaciones de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en 2× RTX 3090.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs con 4 GB.
- Opciones de despliegue: transformers (Wav2Vec2ForCTC), con posibilidad de exportación y uso en frameworks de inferencia compatibles con wav2vec2; no se documentan opciones específicas de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phone-recognizer-XLS-R-300M-ngiemboon | 315,5 M | no disponible | Reconocimiento fonético (CTC) en ngiemboon | CC-BY-4.0 | Hugging Face |
| facebook/wav2vec2-xls-r-300m | ~300 M | no disponible | Modelo base multilingüe preentrenado (ASR) | no disponible en la información | Hugging Face |
| Modelos Whisper del proyecto MENKIN | no disponible | no disponible | Transcripción ortográfica | no disponible | mencionados en la model card |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es adecuado para transcripción ortográfica; para ello deben usarse los modelos Whisper del proyecto.
- El tono no se modela de forma explícita y se delega a un canal F0 separado.
- El contraste de calidad vocálica ʉ/u aparece parcialmente aplanado en el espacio de fonos, cubierto en el sistema MENKIN por el canal de tono/F0 y la capa de diccionario.
- El habla de palabras aisladas muy cortas queda fuera de dominio; el modelo rinde mejor en habla de longitud de frase.
- Existe una diferencia notable entre el PER de dev (0,102) y el de test (0,387), con convenciones de referencia distintas, lo que exige cautela al interpretar el rendimiento real.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo acústico de fonos, el riesgo de alucinación textual no aplica del mismo modo, pero sí el de errores de decodificación fonética.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de producción.
- Cobertura limitada a un único idioma (nnh) y a un corpus concreto de 23 horas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngiemboon/phone-recognizer-XLS-R-300M-ngiemboon
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Proyecto MENKIN: no disponible (paper en preparación según la model card)
- Repositorio de código: no disponible
- Demo: no disponible
