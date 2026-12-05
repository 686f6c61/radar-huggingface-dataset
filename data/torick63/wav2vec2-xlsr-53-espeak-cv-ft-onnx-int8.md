# Torick63/wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8

## Resumen

`Torick63/wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8` es una exportación a ONNX con cuantización int8 del modelo `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, desarrollado originalmente por Facebook AI (Xu, Baevski y Auli, 2021) para reconocimiento fonético multilingüe zero-shot. El modelo realiza reconocimiento de fonemas en notación IPA mediante una cabeza CTC sobre el vocabulario de espeak-ng, lo que permite transcribir audio en cualquiera de los idiomas cubiertos por XLSR-53 sin necesidad de entrenamiento específico por idioma.

La aportación de esta ficha no es un modelo nuevo, sino un artefacto de despliegue: pesos wav2vec2 XLSR-53 (300 M de parámetros) cuantizados dinámicamente a int8 con onnxruntime (per channel, limitado a operadores MatMul y Gemm) y empaquetados en un único grafo ONNX de aproximadamente 0,4 GB. El autor lo publica como dependencia fija de su aplicación Torick's Language Trainer, que ofrece retroalimentación de pronunciación en el dispositivo del usuario.

Es relevante para desarrolladores que necesiten transcripción fonética ligera y ejecutable en CPU sin framework de deep learning pesado, ya que la inferencia ONNX con int8 reduce requisitos de memoria y dependencias frente al checkpoint original en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder Transformer) con cabeza CTC |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base XLSR-53 ronda los 300 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de longitud variable, frames de 20 ms) |
| Tipos de cuantizacion | int8 dinamica (onnxruntime, per channel, MatMul/Gemm) |
| Idiomas soportados | no disponibles explicitamente; el modelo base XLSR-53 es multilingue y la salida usa el inventario de fonemas de espeak-ng |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int8) |
| Entrada | `audio` de forma (1, samples), 16 kHz mono, normalizada a media cero y varianza unitaria |
| Salida | `log_probs` de forma (1, frames, 392), posteriores CTC sobre fonemas espeak-ng |
| Resolucion temporal | 1 frame por cada 20 ms |
| Tamano del repo | 0,4 GB |
| Modelo base | facebook/wav2vec2-xlsr-53-espeak-cv-ft (commit 2c733782da5604684829819a5eb744c193fe9398) |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2: un extractor de características convolucional que procesa la onda de audio a 16 kHz, seguido de un encoder Transformer que produce representaciones contextuales, y una cabeza lineal con pérdida CTC. El modelo base fue entrenado por Facebook AI con el objetivo de reconocimiento fonético zero-shot cross-lingual, descrito en el trabajo "Simple and Effective Zero-shot Cross-lingual Phoneme Recognition" (Xu, Baevski, Auli, 2021). La particularidad del checkpoint es que su vocabulario de salida son fonemas en notación IPA alineados con el inventario de espeak-ng (392 clases), lo que desacopla la salida del idioma de entrada.

Sobre el entrenamiento del modelo base no se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino supervisado más allá del fine-tuning fonético. La exportación aquí descrita no reentrena nada: aplica cuantización dinámica int8 de onnxruntime sobre los pesos originales, restringida a operadores MatMul y Gemm con granularidad per channel, y fija el checkpoint de origen a un commit concreto para garantizar reproducibilidad.

## Capacidades

- Reconocimiento de fonemas en notación IPA a partir de audio de 16 kHz mono.
- Transcripción fonética multilingüe zero-shot gracias a la base XLSR-53 y al inventario compartido de espeak-ng.
- Salida de posteriores CTC por frame (392 clases cada 20 ms), apta para alineamiento temporal y puntuación de pronunciación.
- Ejecución en CPU mediante ONNX Runtime sin necesidad de PyTorch en producción.
- Integración sencilla en aplicaciones de escritorio o móviles por el tamaño reducido del artefacto (0,4 GB) y la cuantización int8.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo acústico-fonético puro.
- No genera texto libre ni traducción; su única salida es la secuencia de fonemas.

## Casos de uso

- Retroalimentación de pronunciación en aplicaciones de aprendizaje de idiomas: el modelo convierte la grabación del alumno en una secuencia de fonemas IPA que se compara con la transcripción de referencia para señalar errores concretos, tal como hace Torick's Language Trainer.
- Evaluación automática de pronunciación en exámenes orales: los posteriores CTC permiten calcular puntuaciones por fonema y detectar sustituciones u omisiones sin depender de un reconocedor de voz completo.
- Análisis fonético de corpus lingüísticos: transcripción rápida de grabaciones de campo a IPA para estudios de dialectología o fonología comparada, ejecutable en portátil.
- Investigación en adquisición de segundas lenguas: cuantificación objetiva de la precisión fonética de aprendices antes y después de un programa de entrenamiento.
- Herramientas de accesibilidad para logopedas: detección de patrones de error articulatorio en pacientes mediante la comparación de la salida fonética con la esperada.
- Preprocesado para pipelines de síntesis de voz o reconocimiento: obtención de alineamientos fonéticos a nivel de frame que alimenten modelos TTS o sistemas de corrección.
- Aplicaciones offline en dispositivos de gama baja: al ser ONNX int8 y no requerir GPU, puede desplegarse en entornos sin conectividad ni aceleradores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU el grafo ONNX int8 ocupa del orden de 0,4 GB de memoria, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles; el artefacto está pensado para inferencia en CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer moderna por el tamaño del artefacto, aunque no se documenta soporte CUDA específico.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con el grafo y el fichero `tokens.txt` incluidos en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| Torick63/wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8 | no disponible (base ~300 M) | Fonemas IPA (392 clases) | ONNX int8 | apache-2.0 | Audio 16 kHz, frames de 20 ms |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | no disponible (base ~300 M) | Fonemas IPA (392 clases) | PyTorch (safetensors/bin) | apache-2.0 | Audio 16 kHz, frames de 20 ms |
| Reconocedores ASR multilingües tipo Whisper | no disponible | Texto | PyTorch / varios | licencias variables | Audio hasta 30 s por ventana |

La comparación directa más justa es con el checkpoint original de Facebook: misma arquitectura y mismas salidas, con la diferencia de la cuantización int8 y el empaquetado ONNX, que sacrifican algo de precisión numérica a cambio de menor tamaño y despliegue sin PyTorch. Frente a un ASR como Whisper, este modelo no transcribe texto sino fonemas, por lo que cubre una tarea distinta.

## Limitaciones y advertencias

- La cuantización int8 dinámica puede degradar ligeramente la precisión de los posteriores CTC frente al modelo original en float32; no se documenta la magnitud de esa pérdida.
- El inventario de 392 fonemas proviene de espeak-ng; variantes alofónicas o sonidos fuera de ese inventario no se representan correctamente.
- El modelo base XLSR-53 tiene cobertura desigual entre idiomas; el rendimiento en lenguas con pocos recursos puede ser notablemente inferior.
- No se especifican en la información disponible los sesgos acústicos del modelo base (por ejemplo, sensibilidad a acentos, ruido de fondo o calidad del micrófono).
- Al ser un modelo fonético, no produce texto: cualquier aplicación que necesite transcripción ortográfica requiere un paso adicional de conversión.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Facebook y del inventario espeak-ng empleado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- El autor fija el uso a un commit concreto del modelo base; cambios posteriores en el repositorio de origen no se reflejan automáticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Torick63/wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Paper de referencia (Xu, Baevski, Auli, 2021): "Simple and Effective Zero-shot Cross-lingual Phoneme Recognition"
- Proyecto espeak-ng (inventario de fonemas): https://github.com/espeak-ng/espeak-ng
- ONNX Runtime: https://onnxruntime.ai/
