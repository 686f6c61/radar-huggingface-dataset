# shenasa/shenasa-asr-v1

## Resumen

Shenasa-ASR-v1 es un modelo de reconocimiento automático del habla (ASR) para persa coloquial, desarrollado por el equipo Shenasa. Se trata de un fine-tuning del encoder auto-supervisado multilingüe `facebook/w2v-bert-2.0` (unos 606 millones de parámetros) al que se le añade una cabeza CTC sobre caracteres persas y un adaptador. El modelo resuelve el problema de transcribir habla persa informal, incluyendo conversación espontánea y locución radiofónica, un dominio tradicionalmente mal cubierto por los sistemas ASR entrenados en corpus formales.

El modelo se entrena con un corpus propio de lectura coloquial (130 enunciados con prompts no vistos, repetidos 5 veces) más 15,8 horas de audio de radio persa (12.705 clips) con etiquetas verificadas por consenso. Los pesos publicados corresponden exactamente a los evaluados en la Tabla II del paper *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparación).

Es relevante porque demuestra que un ajuste fino ligero sobre un encoder multilingüe preentrenado, con solo 16 horas de datos específicos, puede alcanzar un WER del 7,1 % en lectura y del 15,5 % en radio, compitiendo con modelos entrenados en corpus mucho mayores. La decodificación es CTC voraz, sin puntuación ni modelo de lenguaje, y los clips deben ser de unos 30 segundos como máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT (encoder auto-supervisado) + cabeza CTC sobre caracteres persas + adaptador |
| Parametros totales | 605.752.201 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clips de audio de hasta ~30 s) |
| Tipos de cuantizacion | fp16 (pesos almacenados en fp16); fp32 en inferencia recomendado; no se documentan GGUF ni int8 |
| Idiomas soportados | persa (fa) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | facebook/w2v-bert-2.0 |
| Frecuencia de muestreo | 16 kHz |
| Tamano del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo parte del encoder `w2v-bert-2.0` de Facebook, un transformer auto-supervisado multilingüe de unos 600 millones de parámetros que combina preentrenamiento contrastivo y enmascarado sobre audio sin etiquetar. Sobre ese encoder se añade una capa de clasificación CTC que emite caracteres persas, más un adaptador. La decodificación es CTC voraz (greedy), sin modelo de lenguaje externo ni puntuación.

El ajuste fino se realizó con learning rate 5e-5, batch 8x2, 4 épocas, sin dropout ni masking, semilla 42, sobre una única GPU NVIDIA T4. Se conserva el checkpoint con menor pérdida de validación. Los datos de entrenamiento combinan 130 enunciados de lectura coloquial con prompts no vistos (repetidos 5 veces) y 15,8 horas de radio persa (12.705 clips) con etiquetas verificadas por consenso (6,9 % de WER frente a corrección humana en 300 clips). No se documenta RLHF ni DPO; es un ajuste supervisado puro con CTC.

## Capacidades

- Transcripción de voz a texto en persa (farsi), tanto lectura como locución radiofónica y conversación espontánea.
- Reconocimiento de habla coloquial persa, incluyendo formas verbales con prefijos (mi-, nemi-) escritos unidos al verbo.
- Salida a nivel de carácter persa mediante CTC, sin puntuación ni mayúsculas.
- Procesamiento de clips de audio de hasta aproximadamente 30 segundos a 16 kHz.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al persa; el encoder base es multilingüe pero el ajuste es monolingüe.

## Casos de uso

- Transcripción de programas de radio persa: el modelo se entrenó específicamente con 15,8 horas de radio verificada y alcanza un 15,5 % de WER en ese dominio, por lo que es adecuado para generar borradores de transcripción de archivos radiofónicos que luego se revisan manualmente.
- Subtitulado de contenido audiovisual coloquial: para vídeos donde los hablantes usan persa informal, el modelo maneja formas verbales coloquiales que los sistemas entrenados en corpus formales suelen fallar.
- Investigación lingüística sobre persa hablado: permite obtener transcripciones a nivel de carácter para análisis de fonética y morfología coloquial, con la ventaja de escribir los prefijos verbales unidos al verbo.
- Prototipado de asistentes de voz en persa: al ser un modelo de 606 M de parámetros con licencia MIT, se puede integrar en pipelines de ASR para aplicaciones de dictado o búsqueda por voz en fase de prueba.
- Anotación asistida de corpus: sirve como primer paso de transcripción automática en la creación de datasets de habla persa, reduciendo el esfuerzo de anotación manual (con revisión humana posterior dado el WER en espontáneo).
- Despliegue en CPU para entornos con recursos limitados: el modelo corre en 2 vCPU con fp32 a un RTF de 1,73, lo que permite transcripción por lotes en servidores sin GPU.
- Evaluación comparativa de modelos ASR persas: al publicar pesos y particiones de test, sirve como referencia reproducible en investigación.

## Benchmarks y rendimiento

WER en % (normalización básica / estándar). Test de lectura: 30 enunciados de hablantes y prompts no vistos; test de radio: 300 clips; espontáneo: 40 grabaciones telefónicas, 46 min; Common Voice: 200 enunciados.

| Modelo | Lectura | Radio | Espontáneo | Common Voice | RTF CPU (2 vCPU, fp32) |
|---|---|---|---|---|---|
| Shenasa-ASR-v1 | 7,1 / 7,0 | 15,5 / 14,3 | 25,0 / 20,8 | 34,1 | 1,73 |

Según la model card, en habla espontánea el modelo queda por detrás de Nemotron-Farsi (18,0 / 17,9) y Shenava-Koochik (18,5 / 18,9). Gran parte de esa diferencia se debe a convenciones de frontera de palabra (escribe mi-/nemi- unidos); con un CER sin espacios la brecha desaparece (6,4 frente a 6,5 y 7,0). En lectura y radio la ventaja sobre esos dos modelos no es significativa bajo la normalización estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 (606 M de parámetros) y unos 2,4 GB en fp32; el modelo se carga en fp16 y se convierte a fp32 para evaluar.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (RTX 3060/4060 en adelante).
- Opciones de despliegue: transformers (AutoProcessor + Wav2Vec2BertForCTC), endpoints compatibles de Hugging Face; no se documentan integraciones con vLLM, llama.cpp ni Ollama (no es un modelo generativo de texto).
- Latencia y throughput: RTF de 1,73 en 2 vCPU con fp32 (más lento que tiempo real en CPU); en GPU el RTF es mucho menor, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER espontáneo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenasa-ASR-v1 | 606 M | clips ~30 s | 25,0 / 20,8 | MIT | Hugging Face |
| Nemotron-Farsi | no disponible | no disponible | 18,0 / 17,9 | no disponible | no disponible en la información |
| Shenava-Koochik | no disponible | no disponible | 18,5 / 18,9 | no disponible | no disponible en la información |
| Whisper (fine-tune del paper) | no disponible | no disponible | no disponible | no disponible | misma organización Shenasa |

Los datos de Nemotron-Farsi y Shenava-Koochik provienen únicamente de la tabla comparativa de la model card; no se dispone de sus especificaciones técnicas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo ~16 horas de radio más 130 enunciados de lectura; en conversación espontánea queda por detrás de modelos entrenados con corpus persas mucho mayores.
- El test de lectura es pequeño (30 enunciados); los intervalos de confianza están en el paper, no en la model card.
- Las etiquetas de radio están verificadas por máquina (6,9 % de WER frente a corrección humana en 300 clips), no son transcripciones humanas.
- Decodificación CTC voraz sin puntuación ni modelo de lenguaje: la salida no incluye mayúsculas ni signos.
- Convención ortográfica particular: escribe los prefijos verbales mi-/nemi- unidos al verbo, lo que puede inflar el WER frente a referencias que los separan.
- Clips limitados a unos 30 segundos; no gestiona audio largo de forma nativa.
- Solo persa; no es multilingüe en la práctica pese al encoder base multilingüe.
- Lanzamiento de investigación: el autor no garantiza su uso en producción.
- Licencia MIT permite uso comercial, pero sin garantías del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenasa/shenasa-asr-v1
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de lectura coloquial: https://huggingface.co/datasets/shenasa/persian-colloquial-read-speech
- Dataset de radio verificado: https://huggingface.co/datasets/shenasa/persian-radio-verified-asr
- Test set espontáneo: https://huggingface.co/datasets/shenasa/persian-colloquial-spontaneous-test
- Versión experimental de 5 h: https://huggingface.co/shenasa/w2v-bert-2.0-persian-colloquial-ctc-ours-5h
- Paper: *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparación; sin enlace disponible)
