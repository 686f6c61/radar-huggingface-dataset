# veripazari/qwen3-tts-tiny-tr

## Resumen

Qwen3 TTS Tiny Turkish es un modelo de síntesis de voz (text-to-speech) en turco, desarrollado originalmente por erkamk y archivado con documentación traducida por VeriPazarı. Se trata de una versión destilada y reducida del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base, en la que solo se conserva y entrena la parte del hablante (talker), pasando de 915M parámetros a 199M (excluyendo el códec), lo que supone una reducción de 4,6 veces.

El modelo resuelve la generación de voz en turco con clonación de voz zero-shot: basta con una grabación de referencia limpia de 5 a 10 segundos en turco para determinar el timbre, sin necesidad de ajuste fino por voz ni de una lista fija de hablantes. Alcanza un 1,28 % de WER y un 0,42 % de CER en el conjunto Freya-TR-Eval (495 frases), a la altura del modelo completo Qwen3 0.6B Turkish.

Es relevante porque demuestra que es posible mantener calidad competitiva en TTS turco con un coste computacional muy inferior: RTF de 1,08 frente a 2,19 en GPU L4, y ejecución más rápida que en tiempo real en CPU de MacBook con menos de 4 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (transformer de hablante/talker con codec de audio) |
| Parametros totales | ~370M empaquetados (199M hablante y codificador de voz + 171M tokenizador de habla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (condicionamiento `Auto`, sin token de idioma nuevo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-0.6B-Base (revisión `5d83992`). La arquitectura es un sistema TTS de dos componentes: un hablante (talker) de 8 capas × 512 canales (frente a 28 × 1024 del base) y un predictor de código de 2 capas × 1024 (frente a 5 × 1024). Las capas y canales se seleccionaron de los pesos base según su importancia sobre el habla turca y después se entrenaron. Solo se entrenó la parte del hablante; el tokenizador de habla no se modificó y el codificador de hablante es el codificador base con la salida reducida a 512 canales. La tasa de fotogramas de audio es de 12 Hz y la frecuencia de muestreo de 24 kHz; la salida es no streaming.

El entrenamiento usó el dataset Alania Turkish Synthetic Speech (configuración `cc-by`, revisión `30639fa`): 1.451.721 clips de hasta 12 segundos, unas 1.863 horas de audio y 2.728 voces sintéticas, con una partición de evaluación de 24 voces y 12.834 clips. El proceso tuvo dos fases: SFT con 90.000 pasos de 64 clips, seguido de RL con optimización de política relativa a grupo (253 pasos de 16 frases × 8 muestras), con recompensas de similitud de hablante respecto a la referencia (WavLM) y naturalidad (UTMOS22), y penalización KL respecto a los pesos de SFT. El RL mejora ligeramente la naturalidad; la diferencia respecto al SFT es pequeña. El control de voz se realiza mediante un x-vector de hablante extraído de la grabación de referencia.

## Capacidades

- Generación de voz en turco a partir de texto, con frecuencia de muestreo de 24 kHz.
- Clonación de voz zero-shot mediante 5-10 segundos de audio de referencia limpio en turco.
- Condicionamiento automático de idioma (`Auto`), sin token de idioma adicional.
- No requiere ajuste fino por voz ni lista fija de hablantes.
- Salida no streaming (generación completa por frase).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Audiolibros y narración de contenidos largos en turco: el modelo sintetiza párrafos completos con una voz consistente a partir de una única referencia de 5-10 segundos, y su bajo coste (RTF 1,08 en L4) permite procesar horas de texto en lotes.
- Atención al cliente automatizada en turco: integrado en un pipeline de IVR o chatbot, convierte respuestas de texto en voz con el timbre corporativo definido por una grabación de referencia, sin entrenar un modelo por agente.
- Accesibilidad y lectura de pantalla: su ejecución más rápida que en tiempo real en CPU de MacBook con menos de 4 GB de RAM lo hace apto para aplicaciones de escritorio que leen texto en turco sin GPU.
- Locución de vídeo y publicidad: generación de voces en off para vídeos cortos con control de timbre mediante referencia, útil cuando se necesita una voz concreta sin grabar al locutor.
- Prototipado de asistentes de voz: al ser un modelo de 199M parámetros (excluyendo códec), permite iterar rápido en entornos de desarrollo con recursos limitados antes de pasar a un modelo mayor.
- Evaluación y benchmarking de TTS turco: sirve como línea base ligera para comparar WER, CER, similitud de hablante y UTMOS frente a modelos más grandes en el conjunto Freya-TR-Eval.

## Benchmarks y rendimiento

Resultados sobre 120 frases de Freya-TR-Eval, locutadas con voces reales no vistas en entrenamiento. WER/CER medidos con Whisper large-v3, similitud de hablante con ECAPA y naturalidad con UTMOS22.

| Modelo | WER | CER | Similitud de hablante | UTMOS |
|---|---|---|---|---|
| Qwen Tiny SFT | 3,2 % | 0,8 % | 0,45 | 3,41 |
| Qwen Tiny RL (este modelo) | 3,3 % | 0,7 % | 0,46 | 3,58 |
| Qwen3 0.6B Turkish | 2,0 % | 0,5 % | 0,39 | 3,76 |

| | Qwen Tiny | Qwen3 0.6B Turkish |
|---|---|---|
| Parámetros (sin códec) | 199M | 915M |
| GPU L4, una frase por llamada | RTF 1,08, 0,84 GB | RTF 2,19, 2,18 GB |

Notas del autor: la similitud de hablante es superior a la del modelo completo (0,46 frente a 0,39 con voces reales; 0,71 frente a 0,45 con voces sintéticas separadas). Whisper transcribe algunos números como dígitos, lo que se cuenta como error en todos los modelos; puntuar los números como palabras reduce el WER en torno a 0,3 puntos. La naturalidad del modelo completo sigue siendo mayor. Las puntuaciones se midieron con los ajustes de muestreo originales de Qwen (0,9 / 0,9 / 1,05); los ajustes por defecto de este repositorio dan resultados más fluidos.

## Requisitos de hardware

- VRAM estimada: 0,84 GB en GPU L4 para una frase por llamada (frente a 2,18 GB del modelo completo).
- GPU recomendadas: L4 (datos medidos); por tamaño, cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- Cabe en GPU consumer: sí, el consumo de 0,84 GB permite ejecutarlo en RTX 3060, RTX 4060, RTX 4090 y similares.
- CPU: funciona más rápido que en tiempo real en Apple M5 con 4 hilos y PyTorch FP32, usando menos de 4 GB de RAM.
- Opciones de despliegue: librería `qwen-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 1,08 en L4 (aproximadamente tiempo real); RTF 2,19 en el modelo completo. En CPU Apple M5, más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros (sin códec) | Contexto | WER / CER | Similitud de hablante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3 TTS Tiny Turkish (este) | 199M | no disponible | 3,3 % / 0,7 % | 0,46 | apache-2.0 | Hugging Face (veripazari y erkamk) |
| Qwen3 0.6B Turkish | 915M | no disponible | 2,0 % / 0,5 % | 0,39 | no disponible en la información | Hugging Face (erkamk) |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | no disponible | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (Qwen) |

No se dispone de datos de otros modelos TTS turcos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con habla sintética (2.728 voces sintéticas del dataset Alania); el comportamiento con voces reales puede diferir, aunque la evaluación usa voces reales no vistas.
- Solo soporta turco; no hay soporte multilingüe documentado.
- La naturalidad (UTMOS 3,58) es inferior a la del modelo completo Qwen3 0.6B Turkish (3,76).
- Salida no streaming: no apta para aplicaciones que requieran audio incremental de baja latencia.
- Riesgo de alucinación o errores de pronunciación en números y texto no normalizado; el autor señala que Whisper transcribe dígitos y esto afecta al WER.
- El modelo es una versión reducida y destilada del base; no se documentan sesgos específicos, pero hereda los del dataset sintético de origen.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del dataset `cc-by` de origen para atribución.
- El repositorio tiene pocas descargas (31) y 0 likes; es un modelo reciente y poco validado por la comunidad.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/qwen3-tts-tiny-tr
- Modelo original: https://huggingface.co/erkamk/qwen3-tts-tiny-tr
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Qwen3 0.6B Turkish: https://huggingface.co/erkamk/qwen3-0.6b-tr
- Dataset de entrenamiento: https://huggingface.co/datasets/cloud0day3/alania-synthetic-speech-tr
- Dataset de evaluación: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- Plataforma VeriPazarı: https://veripazari.com.tr
- Muestras de audio: https://huggingface.co/veripazari/qwen3-tts-tiny-tr/resolve/main/samples/paragraph-01.wav (y paragraph-02.wav, paragraph-03.wav, paragraph-04.wav)
