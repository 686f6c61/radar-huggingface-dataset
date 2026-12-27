# rishikksh20/olmicro-tts-300M

## Resumen

OLMicro-TTS-300M es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario rishikksh20 a partir del modelo de lenguaje allenai/olmicro-275m-base. Adapta un transformer causal de 275 M de parámetros al dominio del habla mediante la predicción autoregresiva de tokens NeuCodec, que un decodificador neuronal convierte después en audio mono a 24 kHz. La arquitectura resultante cuenta con 359,5 millones de parámetros tras ampliar el vocabulario con los códigos de voz.

El modelo resuelve dos tareas: conversión de texto a voz a partir de texto plano y clonación o condicionamiento de voz a partir de un clip de referencia corto junto con su transcripción. El autor lo entrenó en una única RTX 4080 de 16 GB durante aproximadamente dos días, lo que lo convierte en una referencia práctica de ajuste eficiente de un LLM pequeño para TTS en hardware de consumo.

Es relevante ahora porque demuestra que un modelo base de lenguaje de menos de 300 M de parámetros puede adaptarse a síntesis de voz con calidad utilizable (nivel de log-verosimilitud negativa de 8,0139 en códigos de voz sobre el conjunto de validación) sin infraestructura de entrenamiento de gran escala, y porque su pipeline completo (fonemizador eSpeak NG, predicción de tokens NeuCodec y decodificador ONNX) se puede ejecutar íntegramente en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal autorregresivo (base OLMicro 275M) con expansión de vocabulario para tokens NeuCodec |
| Parámetros totales | 359.543.680 (359,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento (incluye prompt y habla) |
| Tipos de cuantización | No disponible (checkpoint almacenado en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (fonemas de inglés estadounidense vía eSpeak NG) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 1,5 GB) |
| Librería | transformers (requiere `trust_remote_code=True`) |
| Pipeline | text-to-speech |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Ritmo de tokens de voz | 50 tokens por segundo de audio |
| Vocabulario de voz | 65.536 códigos NeuCodec (0–65.535) más token de fin de habla (100.355) |
| Modelo base | allenai/olmicro-275m-base |
| Dataset de entrenamiento | neuphonic/emilia-yodas-english-neucodec |

## Arquitectura y entrenamiento

OLMicro-TTS-300M parte de OLMicro 275M de Ai2, un transformer causal de lenguaje, y lo adapta a síntesis de voz mediante una expansión de vocabulario que incorpora los 65.536 tokens de NeuCodec más un token de fin de habla. El texto se convierte primero en fonemas de inglés estadounidense con estrés y puntuación mediante eSpeak NG; a continuación el modelo predice un token NeuCodec cada vez a un ritmo de 50 tokens por segundo de audio, y un decodificador NeuCodec (disponible como ONNX) transforma esos tokens en la forma de onda. El muestreo utiliza top-k igual a 50 y temperatura 1,0, restringido a los códigos de voz y al token de fin de habla (100.355), que es distinto del token EOS de texto del modelo base (100.257). El formato de prompt sigue el de NeuTTS.

El entrenamiento se realizó sobre Emilia-YODAS en inglés codificado con NeuCodec, procesando unas 3.837 horas acumuladas de habla en dos fases. La primera fase, de alineación, duró 1.500 pasos y entrenó únicamente los nuevos embeddings de tokens y las filas de salida. La segunda, de adaptación, consistió en 80.000 pasos de ajuste fino de todo el modelo con una ventana de contexto de 2.048 tokens y un objetivo de 8.192 códigos de voz por paso del optimizador, acumulados entre enunciados. Al paso 80.000, la log-verosimilitud negativa de validación fue de 8,0139 para los códigos de voz y de 1,6399 para el token de parada. La configuración completa de tokens, hiperparámetros y shard de validación está en speech_config.json.

## Capacidades

- Generación de voz en inglés a 24 kHz a partir de texto plano.
- Condicionamiento de voz: permite guiar el timbre usando un clip de referencia corto y su transcripción, codificados como tokens NeuCodec (lista plana de índices entre 0 y 65.535).
- Fonemización automática de entrada de texto a fonemas de inglés estadounidense con estrés y puntuación mediante eSpeak NG.
- Control de la generación mediante semilla: cambiar `--seed` produce una lectura distinta.
- Ejecución en CUDA cuando hay GPU disponible, con caída a CPU.
- Salida en fichero WAV mono, o en matriz NumPy (.npy) con los códigos de voz sin decodificar si no se dispone de acceso al decodificador NeuCodec.
- Interfaz de uso desde línea de comandos (`infer.py`) y desde Python (`synthesize(texto, ruta, seed)`).

## Casos de uso

- Audiolibros y lectura de artículos: el modelo convierte párrafos cortos en voz sintetizada a 24 kHz ejecutándose en local; al procesar una frase por llamada y concatenar los WAV, se evita el límite de 10 segundos de generación.
- Asistentes de voz integrados en aplicaciones de escritorio: como corre en una RTX 4080 con 16 GB de VRAM a través de PyTorch, el modelo puede incluirse en aplicaciones de escritorio que necesiten síntesis local sin depender de APIs externas.
- Prototipado de interfaces de voz para desarrollo: la API `synthesize(texto, ruta, seed)` y la salida en `.npy` con códigos NeuCodec permiten iterar sobre entradas de texto y analizar los tokens de voz sin desplegar infraestructura de servidor.
- Generación de avisos y locuciones de prueba: el entrenamiento con 3.837 horas de Emilia-YODAS hace al modelo adecuado para frases breves de demostración en pruebas automatizadas de audio.
- Investigación en TTS autoregresivo: el checkpoint sirve como línea base para comparar arquitecturas de predicción de tokens de voz y para reproducir el ajuste completo en una GPU de consumo (el autor reporta 80.000 pasos en unos dos días en una RTX 4080).
- Clonación de voz a pequeña escala en pruebas de mesa: con un clip de referencia limpio y su transcripción se puede cambiar el timbre de la voz generada; es adecuado para experimentos internos, no para producción.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Log-verosimilitud negativa de validación (códigos de voz, paso 80.000) | 8,0139 |
| Log-verosimilitud negativa de validación (token de parada, paso 80.000) | 1,6399 |

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que naturalidad y similitud con la voz de referencia deben evaluarse escuchando el audio generado, no a partir de las métricas de predicción del siguiente token.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el checkpoint FP32 ocupa 1,5 GB en el repositorio y son 359,5 M de parámetros; cabe holgadamente en 16 GB.
- GPU recomendadas: el autor usó una RTX 4080 de 16 GB para el entrenamiento; para inferencia son suficientes GPU de consumo del rango de 8–16 GB.
- Cabe en GPU de consumo: sí; el autor reporta entrenamiento con una RTX 4080 de 16 GB. No se documentan requisitos mínimos de VRAM para inferencia.
- Despliegue: PyTorch con transformers 5.15.1, phonemizer 3.6.0, espeakng-loader 0.2.4, onnxruntime, soundfile y numpy; el decodificador NeuCodec está disponible como ONNX y requiere aceptar las condiciones de acceso y un token de lectura de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 50 tokens NeuCodec por segundo de audio; la latencia real no se ha publicado.
- Permite ejecución en CPU cuando no hay CUDA.
- Restricción práctica: el script de ejemplo limita la generación a 10 segundos de audio.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. El autor indica que el formato de prompt sigue a NeuTTS (github.com/neuphonic/neutts) y que el decodificador de voz proviene de NeuCodec, de modo que NeuTTS es la referencia más directa, pero no se ofrecen mediciones comparativas entre ambos modelos en el material consultado.

## Limitaciones y advertencias

- Es un checkpoint experimental y solo de inglés. Funciona mejor con una frase por llamada; el ejemplo limita la generación a 10 segundos y los prompts o referencias largos dejan menos margen para la voz generada.
- El modelo puede fallar al producir el token de parada, especialmente cuando se usa una referencia; si se alcanza el límite, conviene cambiar la semilla o acortar la referencia.
- Los textos largos deben dividirse según los límites de frase.
- La pronunciación puede degradarse si no se escriben con claridad las fechas, los números y las abreviaturas.
- No se ha publicado la licencia, lo que bloquea cualquier evaluación de uso comercial serio.
- El decodificador NeuCodec requiere aceptar condiciones de acceso y un token de Hugging Face; sin acceso al decodificador solo se obtienen los códigos NeuCodec en `.npy`, no audio.
- El código del modelo se carga con `trust_remote_code=True` en una revisión fijada, lo que implica ejecutar código remoto.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni evaluación de alucinación en el material consultado.
- La calidad de la voz condicionada depende de que el clip de referencia sea limpio y de que el usuario tenga permiso sobre él.

## Enlaces

- Hugging Face: https://huggingface.co/rishikksh20/olmicro-tts-300M
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
- Dataset: https://huggingface.co/datasets/neuphonic/emilia-yodas-english-neucodec
- NeuCodec: https://huggingface.co/neuphonic/neucodec
- Decodificador NeuCodec ONNX: https://huggingface.co/neuphonic/neucodec-onnx-decoder
- Repositorio NeuTTS (formato de prompt): https://github.com/neuphonic/neutts
- Configuración del modelo: https://huggingface.co/rishikksh20/olmicro-tts-300M/blob/main/speech_config.json
- Código de inferencia: https://huggingface.co/rishikksh20/olmicro-tts-300M/blob/main/infer.py
