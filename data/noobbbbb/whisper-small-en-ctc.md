# Noobbbbb/whisper-small-en-ctc

## Resumen

whisper-small-en-ctc es un modelo de reconocimiento automatico del habla (ASR) para ingles que reutiliza el codificador de openai/whisper-small congelado y sustituye el decodificador autorregresivo de Whisper por una cabeza CTC ligera de 9,9 millones de parametros. Lo desarrolla Md Hasibur Rahman (Evan), autor independiente, y esta pensado como pieza de transcripcion dentro de un sistema mayor en el que una sola pasada del codificador alimenta ademas cabezas de senales de voz y de sonido de fondo.

El problema que aborda es concreto: el decodificador original de Whisper entra en bucles de repeticion cuando el hablante dice la misma frase varias veces. Una cabeza CTC no puede repetir de esa forma porque emite exactamente un simbolo por fotograma de audio (50 fotogramas por segundo), lo que elimina estructuralmente ese fallo. A cambio, la precision cae de forma notable frente a Whisper completo.

El modelo es relevante por su planteamiento de eficiencia: al eliminar el decodificador de 153,6 millones de parametros, el conjunto pasa de unos 480 MB a unos 196 MB en fp16, y la inferencia en CPU es aproximadamente un 40 % mas rapida que Whisper-small con decodificador. Es una version inicial, con solo 100 horas de entrenamiento y sin modelo de lenguaje en la decodificacion, por lo que su uso tiene sentido cuando priman la ausencia de bucles, la velocidad en CPU o la reutilizacion del estado del codificador, no la calidad maxima de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Transformer de Whisper-small (congelado) + cabeza CTC con 3 capas Transformer encoder |
| Parametros totales | 98,1 M (88,2 M del codificador + 9,9 M de la cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s (audio mas largo se corta en fragmentos de 30 s) |
| Tipos de cuantizacion | Pesos distribuidos en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (encoder.safetensors, head.safetensors) |

## Arquitectura y entrenamiento

La arquitectura combina el codificador de Whisper-small sin modificar y congelado, ejecutado en fp16, con una cabeza CTC propia: layer norm, capa lineal de 768 a 512, tres capas de Transformer encoder (8 cabezas, feed-forward de 2048, pre-norm, GELU, dropout 0,1), layer norm y capa lineal final a 29 simbolos (blank CTC, espacio, apostrofo y a-z). La entrada es la salida de la ultima capa del codificador a 50 fotogramas por segundo; el audio se rellena a 30 s como en Whisper estandar y los fotogramas de relleno se enmascaran. No hay decodificador.

El entrenamiento uso exclusivamente LibriSpeech train-clean-100 (28.539 enunciados, unas 100 horas de voz leida de audiolibros), con perdida CTC, optimizador AdamW, learning rate pico de 5e-4, schedule one-cycle, weight decay de 0,01, batch de 24 y clipping de gradiente de 1,0. Se ejecuto en una unica GPU de portatil de 8 GB, con unas 45 minutos por epoca. El checkpoint publicado corresponde a la epoca 5; la sexta epoca planificada no llego a completarse. No se aplico RLHF ni DPO, y no hay modelo de lenguaje en la decodificacion (decodificacion greedy).

## Capacidades

- Transcripcion de voz a texto en ingles a partir de audio de cualquier duracion (segmentado internamente en piezas de 30 s).
- Salida restringida a letras minusculas, espacios y apostrofos: sin puntuacion, sin mayusculas y sin digitos (los numeros se escriben como palabras).
- Inferencia sin bucles de repeticion, incluso cuando el hablante repite la misma frase varias veces.
- Ejecucion en CPU mas rapida que Whisper-small con decodificador (1,85 s frente a 3,15 s por clip de 10 s en el equipo de referencia).
- Reutilizacion del estado del codificador para otras cabezas (el autor lo integra con cabezas de senales de voz y de sonido de fondo).
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla del ASR ni modo de razonamiento.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Transcripcion por lotes en CPU: al ser aproximadamente un 40 % mas rapido que Whisper-small con decodificador en CPU, encaja en pipelines de transcripcion masiva en servidores sin GPU, aceptando el coste de mayor WER.
- Audio con repeticiones deliberadas: entrevistas, clases o discursos donde el hablante repite frases; la cabeza CTC no puede entrar en bucle, a diferencia del decodificador de Whisper.
- Preprocesado para analisis multimodal de audio: una sola pasada del codificador alimenta la transcripcion y otras cabezas (senales de voz, sonido de fondo), lo que reduce el coste computacional frente a ejecutar varios modelos.
- Prototipado rapido en equipos de gama baja: con unos 196 MB en fp16 y entrenamiento e inferencia posibles en una GPU de 8 GB, sirve para experimentar con ASR en hardware modesto.
- Busqueda y indexacion de audio en ingles: transcripcion de archivos de voz limpios para generar indices de texto, asumiendo la ausencia de puntuacion y mayusculas en la salida.
- Sistemas de subtitulado internos con postproceso: la salida en minusculas sin puntuacion se puede normalizar y capitalizar con reglas o un modelo de lenguaje posterior antes de publicarse.

## Benchmarks y rendimiento

Resultados sobre LibriSpeech test-clean completo (2.620 clips, 5,4 horas), con normalizacion de texto inglesa de Whisper aplicada a salidas y referencias, decodificacion greedy:

| Modelo | WER | CER |
|---|---|---|
| Whisper-small con su propio decodificador | 3,5 % | 1,3 % |
| whisper-small-en-ctc (codificador + CTC) | 11,7 % | 3,3 % |

Evolucion del WER por epoca en un subconjunto fijo de 500 clips de test-clean:

| Epoca | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| WER | 21,7 % | 17,2 % | 14,1 % | 12,8 % | 12,2 % |

Velocidad medida en un portatil con RTX 2000 Ada de 8 GB y su CPU de 4 hilos:

| Escenario | Este modelo | Whisper-small con decodificador |
|---|---|---|
| CPU, clip de 10 s | 1,85 s | 3,15 s |
| GPU, test-clean completo en lotes de 16 | 134 s | 218 s |

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa unos 196 MB en fp16, por lo que cabe holgadamente en cualquier GPU consumer; el cuello de botella es el codificador, que domina el coste.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor lo entreno y evaluo en una RTX 2000 Ada de 8 GB. Funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU actuales, incluidas las de portatil.
- Opciones de despliegue: el repositorio incluye ctc_inference.py con la clase WhisperCTC; requiere torch, transformers, safetensors, librosa y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,85 s por clip de 10 s en CPU de 4 hilos y 134 s para las 5,4 horas de test-clean en GPU con lotes de 16. Como Whisper rellena la entrada a 30 s, un clip corto cuesta aproximadamente lo mismo que uno de 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER (LibriSpeech test-clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-en-ctc | 98,1 M (88,2 M codificador + 9,9 M cabeza) | Ventanas de 30 s | 11,7 % (CER 3,3 %) | Apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M (incluye decodificador de 153,6 M) | Ventanas de 30 s | 3,5 % (CER 1,3 %) | Apache-2.0 | Hugging Face, transformers |
| openai/whisper-small.en | No disponible en la informacion proporcionada | Ventanas de 30 s | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, transformers |

## Limitaciones y advertencias

- Precision claramente inferior a Whisper completo: aproximadamente el triple de WER en voz leida limpia (11,7 % frente a 3,5 %).
- Entrenado solo con 100 horas de voz limpia de audiolibros; no se ha evaluado en audio ruidoso, conversacional, telefonico ni con acentos, donde se espera un rendimiento peor.
- Decodificacion greedy sin modelo de lenguaje; el autor estima que una busqueda por haces con un modelo n-gram reduciria buena parte de los errores de deletreo (por ejemplo, "amids" por "amidst").
- Solo ingles y solo minusculas: sin puntuacion, mayusculas ni digitos en la salida, lo que exige postproceso para muchos usos.
- El audio largo se corta en fragmentos planos de 30 s, por lo que una palabra puede quedar partida en un corte.
- Riesgo de alucinacion: no documentado de forma especifica; la cabeza CTC no puede generar bucles de repeticion, pero el modelo puede producir palabras mal escritas o incorrectas sin mecanismo de correccion.
- Sesgos: no documentados en la informacion disponible; al entrenarse solo con audiolibros de LibriSpeech, es probable que refleje la distribucion de esa coleccion.
- Licencia Apache-2.0 para el modelo; los pesos de Whisper son Apache-2.0 (OpenAI) y la cabeza se entreno con LibriSpeech (CC BY 4.0), condiciones a respetar en uso comercial.
- Version inicial con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noobbbbb/whisper-small-en-ctc
- Modelo complementario de senales de voz: https://huggingface.co/Noobbbbb/whisper-small-voice-cues
- Perfil del autor en Hugging Face: https://huggingface.co/Noobbbbb
- GitHub del autor: https://github.com/evan-cse
- LinkedIn del autor: https://www.linkedin.com/in/evan-shareef/
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Modelo base: https://huggingface.co/openai/whisper-small
