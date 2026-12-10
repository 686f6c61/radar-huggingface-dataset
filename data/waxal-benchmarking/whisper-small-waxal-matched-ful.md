# waxal-benchmarking/whisper-small-waxal-matched-ful

## Resumen

whisper-small-waxal-matched-ful es un ajuste fino de openai/whisper-small (244 millones de parámetros) sobre la lengua fula, desarrollado por el equipo de waxal-benchmarking dentro del benchmark WAXAL ASR. Se trata de una ablación de investigación, no de un modelo recomendado para producción: su propósito es aislar el efecto del entrenamiento monolingüe frente al multilingüe bajo una receta idéntica. Concretamente, replica exactamente los hiperparámetros del modelo leave-one-out whisper-small-waxal-loo-ful (entrenado con las otras 18 lenguas del corpus), de modo que la comparación entre ambos sea limpia.

El modelo resuelve el reconocimiento automático de voz en fula, una lengua de bajos recursos hablada principalmente en África Occidental, y su relevancia radica en cuantificar cuánto aporta disponer de datos de la lengua objetivo. Los resultados son contundentes: el modelo monolingüe alcanza un WER de 56,0 y un CER de 23,1 en el split de test de fula, frente a 131,7 y 77,6 del modelo leave-one-out. Aun así, queda por detrás del modelo de referencia por lengua del benchmark (WER 42,6), lo que sugiere que la receta de entrenamiento también influye.

La arquitectura es la de Whisper-Small: un transformer encoder-decoder con 12 capas en cada bloque, entrenado originalmente por OpenAI sobre 680.000 horas de audio supervisado. El ajuste se realizó sobre 4.000 pasos con AdamW, learning rate 1e-5, batch size 16 y precisión fp16 en una única NVIDIA H200, usando todas las emisiones de fula del split de entrenamiento de google/WaxalNLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-Small) |
| Parametros totales | 241.734.912 (244M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana; 448 tokens de etiqueta |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; sin GGUF publicado) |
| Idiomas soportados | fula (ful) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura estándar de Whisper-Small: un encoder transformer que procesa espectrogramas log-Mel de 80 canales sobre ventanas de 30 segundos, y un decoder autorregresivo que genera tokens de texto con un límite de 448 tokens por secuencia. Whisper fue preentrenado por OpenAI sobre 680.000 horas de audio débilmente supervisado multilingüe, y este checkpoint parte de esa base.

El ajuste fino se realizó exclusivamente sobre las emisiones de fula del split de entrenamiento de google/WaxalNLP, en audio mono a 16 kHz. Las transcripciones se normalizaron en NFC, se pasaron a minúsculas y se eliminó la puntuación, preservando los diacríticos; las etiquetas de más de 448 tokens se truncaron. Los hiperparámetros son: 4.000 pasos, AdamW con learning rate 1e-5, 200 pasos de warmup, batch size 16 y precisión fp16 sobre una NVIDIA H200. No se utiliza token de idioma en la generación, igual que en el modelo leave-one-out, para mantener la comparabilidad de la ablación. No se aplicaron técnicas de RLHF ni DPO; es un ajuste supervisado puro con pérdida de entropía cruzada sobre transcripciones.

## Capacidades

- Reconocimiento automático de voz (ASR) en fula, con salida de texto transcrito.
- Transcripción de audio mono a 16 kHz en ventanas de hasta 30 segundos por pasada.
- Manejo de texto con diacríticos preservados y sin puntuación en la salida (según la normalización de entrenamiento).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada a fula; no se ha validado su comportamiento en otras lenguas tras el ajuste.
- No dispone de modo de razonamiento (thinking), visión ni audio más allá del ASR.
- No incluye detección de idioma ni marcas de tiempo explícitas en la receta descrita.

## Casos de uso

- Investigación en ASR de bajos recursos: sirve como punto de control en experimentos de ablación para medir el efecto de entrenar solo con la lengua objetivo frente a entrenar con las demás lenguas del corpus, usando exactamente la misma receta.
- Desarrollo de transcripción para fula en entornos de investigación: permite generar transcripciones preliminares de corpus orales en fula para su posterior revisión humana, dado su WER de 56,0 en test.
- Construcción de datasets de voz: se puede usar para preanotar audio en fula y acelerar el etiquetado manual, aceptando la tasa de error conocida y aplicando corrección posterior.
- Evaluación comparativa de recetas: al compartir hiperparámetros con whisper-small-waxal-loo-ful, permite aislar la contribución de los datos de la lengua en estudios de ablación reproducibles.
- Prototipado de aplicaciones de accesibilidad para comunidades fulaparlantes: transcripción de notas de voz o contenido educativo en fula en fase de prueba, con validación adicional antes de cualquier despliegue real.
- Análisis lingüístico y documentación de lenguas: apoyo a la transcripción de grabaciones de campo en fula para estudios de fonética y morfología, siempre con revisión experta.
- No es adecuado para usos de alto riesgo (salud, legal, emergencias) sin validación adicional en el dominio objetivo, tal como advierte el autor.

## Benchmarks y rendimiento

Resultados en el split de test de fula (2.391 emisiones), decodificación greedy, WER y CER calculados con jiwer sobre texto normalizado en NFC, en minúsculas y con diacríticos preservados.

| Configuracion | WER | CER |
|---|---|---|
| Leave-Fula-out (18 otras lenguas, misma receta) | 131,7 | 77,6 |
| whisper-small-waxal-matched-ful (solo fula, misma receta) | 56,0 | 23,1 |
| Whisper-Small por lengua publicado (receta del benchmark) | 42,6 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los 244M de parámetros, más el overhead de activaciones y del procesador de audio; en la práctica, menos de 2 GB en fp16 y alrededor de 1 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una NVIDIA H200, pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (como muestra la model card), vLLM no aplica a ASR, llama.cpp no soporta Whisper de forma nativa en este formato, TGI no es la vía habitual; alternativas habituales son faster-whisper, whisper.cpp (requiere conversión a GGML) y ONNX Runtime.
- Latencia y throughput estimados: no disponible en la información proporcionada; al ser un modelo de 244M, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER fula (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-waxal-matched-ful | 244M | 30 s audio / 448 tokens | 56,0 | cc-by-4.0 | Hugging Face |
| whisper-small-waxal-loo-ful | 244M | 30 s audio / 448 tokens | 131,7 | cc-by-4.0 | Hugging Face |
| whisper-small-waxal-ful | 244M | 30 s audio / 448 tokens | no disponible (referencia recomendada por el autor) | cc-by-4.0 | Hugging Face |
| openai/whisper-small (base) | 244M | 30 s audio / 448 tokens | no disponible | MIT | Hugging Face, OpenAI |

La comparación directa más relevante es con whisper-small-waxal-loo-ful, que comparte receta exacta y difiere solo en los datos de entrenamiento. El modelo recomendado para uso real en fula es whisper-small-waxal-ful, según indica el propio autor.

## Limitaciones y advertencias

- Es una ablación de investigación, no el modelo recomendado para fula; el autor remite explícitamente a whisper-small-waxal-ful para uso práctico.
- WER de 56,0 en test: demasiado alto para usos de alto riesgo como salud, legal o emergencias sin validación adicional en el dominio objetivo.
- Riesgo de alucinación en la transcripción, especialmente en audio ruidoso, con acentos no representados o con solapamiento de hablantes.
- Sesgos potenciales derivados de la composición del corpus WaxalNLP: dominios, hablantes y condiciones de grabación limitados; puede degradarse en variedades dialectales de fula no cubiertas.
- Limitación de contexto: ventanas de 30 segundos y 448 tokens de etiqueta; audios más largos requieren segmentación y pueden perder coherencia entre fragmentos.
- Monolingüe: no se ha validado su comportamiento en otras lenguas tras el ajuste; no debe asumirse capacidad multilingüe.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribución, pero el autor prohíbe usos no consentidos, vigilancia, grabación encubierta, clonación de voz e impersonación.
- No dispone de marcas de tiempo ni detección de idioma en la receta descrita, lo que limita su uso en pipelines que requieran alineación temporal.
- El repositorio tiene muy pocas descargas (8) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-matched-ful
- Modelo leave-one-out de referencia: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-loo-ful
- Modelo recomendado para fula: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-ful
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/google/WaxalNLP
- Paper del benchmark: https://arxiv.org/abs/2606.02375
- Lynguallabs: https://lynguallabs.org/
- Open Token: https://opentoken.global/
- CMU Africa: https://www.africa.engineering.cmu.edu/
