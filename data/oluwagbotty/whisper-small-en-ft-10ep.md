# oluwagbotty/whisper-small-en-ft-10ep

## Resumen

Whisper-small-en-ft-10ep es un ajuste fino del modelo openai/whisper-small para reconocimiento automático de voz en inglés, especializado en habla no estándar de personas que tartamudean. Lo desarrolla el usuario oluwagbotty en el marco de un proyecto de investigación (Rwanda Innovation Sprint, impulsado por CDLI) sobre reconocimiento de voz de bajo coste para personas con disfluencias. El modelo parte de la arquitectura transformer encoder-decoder de Whisper y conserva sus 241,7 millones de parámetros.

El problema que aborda es concreto: los sistemas ASR comerciales rinden mal con habla tartamudeante (repeticiones, bloqueos, prolongaciones), y este ajuste busca mejorar la transcripción en ese dominio con recursos limitados. Se ha entrenado exclusivamente sobre el split de entrenamiento del dataset CDLI Rwandan English non-standard speech, con hablantes jóvenes adultos que tartamudean, grabado en interiores con bajo ruido.

Es relevante ahora porque demuestra que un ajuste fino ligero (hasta 10 épocas, learning rate 1e-5, batch 16) sobre un modelo pequeño de 244 M de parámetros puede reducir el WER en habla con disfluencias sin necesidad de infraestructura pesada. La licencia Apache 2.0 facilita su reutilización, aunque el acceso a los datos de entrenamiento está restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-small, un transformer encoder-decoder con 241,7 millones de parámetros diseñado originalmente para ASR multilingüe. El ajuste se realizó sobre el split de entrenamiento del dataset cdli/rwandan_english_nonstandard_speech_v1.0, con hasta 10 épocas, early stopping sobre el WER de validación (paciencia de 3 evaluaciones), semilla 42, learning rate 1e-5 y batch 16. El checkpoint final se eligió con el split de desarrollo y el split de test se evaluó una sola vez tras el entrenamiento; el split `extra` no se usó y ningún hablante aparece en más de un split.

Los datos provienen de grabaciones realizadas en Ruanda en 2026, en interiores con bajo ruido, mediante una app de tablet, a partir de descripciones libres de imágenes y lectura de frases. El dataset está restringido (acceso con aceptación de términos de CDLI) y no se incluye en el repositorio. No se documentan innovaciones técnicas adicionales como decodificación especulativa ni atención lineal; el modelo mantiene el mecanismo estándar de Whisper.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, con especial énfasis en habla tartamudeante y no estándar.
- Transcripción de habla leída y de descripciones libres de imágenes.
- Manejo de repeticiones propias del tartamudeo, ya que los transcripts verbatim incluyen las repeticiones escritas.
- Decodificación greedy, una grabación a la vez, según la evaluación publicada.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio más allá del ASR ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción asistida para personas que tartamudean: el modelo puede convertir grabaciones de habla con disfluencias en texto legible, pensado para que la persona revise y corrija la transcripción antes de actuar sobre ella.
- Investigación en ASR inclusivo: sirve como punto de partida para estudiar cómo el ajuste fino ligero afecta al WER en habla no estándar, con métricas reproducibles (WER y CER pooled y por utterance).
- Prototipos de bajo coste en contextos con recursos limitados: al ser un modelo de 244 M de parámetros, se puede desplegar en hardware modesto para pruebas de campo en regiones como Ruanda.
- Herramientas de accesibilidad en educación: transcripción de descripciones de imágenes o frases leídas en entornos de aprendizaje con ruido controlado.
- Generación de subtítulos en entornos indoor de baja contaminación acústica: adecuado para grabaciones de tablet con hablantes jóvenes adultos.
- Evaluación comparativa de modelos ASR pequeños: útil como referencia en experimentos que comparen Whisper-small ajustado frente a CTC u otros enfoques en habla con disfluencias.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy, normalizador de texto básico de Whisper):

| Split | WER pooled (%) | CER (%) | WER por utterance (%) | CER por utterance (%) | Bucles |
|---|---|---|---|---|---|
| test (9 hablantes) | 25,6 | 16,9 | 27,0 | 18,0 | 0 |
| dev (6 hablantes) | 32,1 | 22,1 | 30,8 | 21,0 | 0 |

El autor advierte que, con solo 9 hablantes en test, las diferencias inferiores a unos 3 puntos de WER entre dos modelos no pueden confirmarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 M de parámetros, en fp32 rondaría 1 GB de pesos y en fp16 unos 0,5 GB, más el overhead de activaciones y del encoder de audio.
- GPU recomendadas: no documentadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería poder ejecutarlo.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU con 4 GB o más de VRAM, aunque no hay cifras oficiales.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oluwagbotty/whisper-small-en-ft-10ep | 241,7 M | no disponible (ventanas de 30 s) | 25,6 % (pooled) | apache-2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | no disponible (ventanas de 30 s) | no disponible en esta ficha | apache-2.0 | Hugging Face |
| openai/whisper-base | 74 M | no disponible (ventanas de 30 s) | no disponible en esta ficha | apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparables de los modelos alternativos en el mismo dataset en la información proporcionada.

## Limitaciones y advertencias

- Pocos hablantes y condiciones estrechas: 9 hablantes en test, mayoritariamente hombres jóvenes adultos, grabaciones indoor silenciosas, habla leída y descrita por imágenes, no conversacional. El rendimiento con niños, otras discapacidades, entornos ruidosos, audio telefónico o habla con cambio de código es desconocido.
- Objetivos verbatim: las repeticiones del tartamudeo están escritas en los transcripts, y los modelos entrenados con ellos pueden escribirlas o no; los bloqueos y prolongaciones no son visibles en texto.
- Los prompts de texto son más fáciles: las frases leídas también aparecen en los transcripts de entrenamiento; los resultados con prompts de imagen son la mejor guía para habla abierta.
- No usar para decisiones sobre personas: no emplear para diagnosticar o evaluar ninguna condición del habla, identificar hablantes ni en decisiones clínicas, legales o de aplicación de la ley. Los términos de CDLI prohíben reidentificar hablantes y crear voces que imiten a una persona.
- Una transcripción errónea puede cambiar el significado de lo que dijo una persona: mostrar el texto al hablante antes de actuar sobre él.
- Restricciones de licencia: los pesos son Apache 2.0, pero el dataset de entrenamiento está restringido y no se puede compartir desde el repositorio.
- Riesgo de alucinación no cuantificado más allá de la métrica de bucles (0 en test y dev); no se documentan sesgos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oluwagbotty/whisper-small-en-ft-10ep
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/cdli/rwandan_english_nonstandard_speech_v1.0
- Repositorio del proyecto (referenciado en la model card): scripts/molab/run_experiments.py y experiments/finetune.yaml (no se proporciona URL directa)
