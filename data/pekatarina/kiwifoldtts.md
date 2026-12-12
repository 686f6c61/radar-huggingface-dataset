# Pekatarina/KiwifoldTTS

## Resumen

KiwifoldTTS es un modelo de síntesis de voz (text-to-speech) en inglés (en-US) desarrollado por Pekatarina, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo compacto de 34,26 millones de parámetros (130,7 MB en safetensors) que emplea una arquitectura totalmente no autorregresiva basada en flow matching rectificado con transporte óptimo centrado en un prior, combinando bloques ConvNeXt 2D para el despliegue espectro-temporal y un vocoder Vocos preentrenado a 24 kHz.

El modelo aborda el problema de la latencia y el coste computacional en síntesis de voz: al sintetizar la locución completa en paralelo, evita la decodificación token a token, el crecimiento de la caché KV y los bucles de atención monótona que provocan palabras omitidas en modelos autorregresivos. Según el autor, alcanza un UTMOS de 4,089 con un WER del 2,32 %, compitiendo con modelos de hasta diez veces más parámetros como F5-TTS (335M) en naturalidad, con mejor inteligibilidad y una velocidad de síntesis muy superior (46,9× tiempo real en GPU frente a 7,0× de F5-TTS).

Su relevancia actual radica en la combinación de calidad de estudio y tamaño de borde: 103,1 ms de latencia p50 en una NVIDIA L4 y 5,17× tiempo real en CPU de 4 hilos, lo que lo hace apto para despliegue en hardware de consumo y en entornos de producción con requisitos estrictos de latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No autorregresiva; frontend de fonemas IPA (espeak-ng), pila LoopedCanvas1D (d=384, 4 bloques × 2 bucles), Canvas2DFreqTimeUnfold (ConvNeXt 2D), cabecera CanvasMelFlowHeadV35 (flow matching rectificado con transporte óptimo centrado en prior), vocoder Vocos 24 kHz |
| Parámetros totales | 34.261.805 (34,26M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; longitud limitada por la locución de entrada, no se especifica un límite numérico) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en-US) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (130,7 MB), librería PyTorch |

## Arquitectura y entrenamiento

KiwifoldTTS es un modelo no autorregresivo que sintetiza la locución completa en paralelo. El pipeline consta de seis etapas: (1) un frontend de fonemas IPA basado en espeak-ng con 89 símbolos y marcas de estrés (0/1/2); (2) una pila LoopedCanvas1D con dimensión 384, 4 bloques repetidos 2 veces, que incorpora RoPE bidireccional, QK-Norm, Value Residual, convolución depthwise Conv1d y activación SwiGLU, junto con un GatedUtteranceScratchpad de 16 ranuras bilaterales con compuerta LSTM de rango 128 que se arrastra entre frases; (3) un doble predictor de duración (fonemas hablados y pausas de puntuación) con expansión de tramas; (4) un Canvas2DFreqTimeUnfold que despliega la estructura lingüística verticalmente en bandas de frecuencia (4 → 8 → 16 → 32 → 64 bandas × T tramas dinámicas) mediante bloques ConvNeXt 2D espectro-temporales y FreqBandCrossAttn para el acoplamiento armónico vertical, proyectando un prior log-mel grueso μ_mel [B, 100, T] y un mapa de condicionamiento cond [B, 512, T]; (5) la cabecera CanvasMelFlowHeadV35, que aplica flow matching rectificado con transporte óptimo centrado en prior (x₀ = μ_norm + 0,65·ε) con 6 pasos ODE paralelos y CFG=1,5, usando 8 bloques AdaLN-Zero ConvNeXt-1D y 2 bloques de autoatención global con RoPE inyectados tras los bloques 2 y 5; y (6) el vocoder preentrenado Vocos 24 kHz (charactr/vocos-mel-24khz, iSTFT) que genera la forma de onda mono a 24 kHz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el despliegue 2D frecuencia-tiempo junto con la trayectoria de transporte óptimo centrada en prior, que sustituye la difusión desde ruido gaussiano puro por una refinación del espectrograma a partir de un prior log-mel estructurado, permitiendo síntesis paralela con solo 6 pasos ODE.

## Capacidades

- Síntesis de voz en inglés (en-US) a 24 kHz mono con calidad declarada de estudio (UTMOS 4,089).
- Síntesis paralela de la locución completa sin decodificación autorregresiva, sin caché KV creciente y sin bucles de atención monótona.
- Manejo de texto conversacional, expresivo, con números y términos técnicos, y de formato largo (long-form).
- Control de duración con predictor dual que modela tanto fonemas hablados como pausas de puntuación.
- Coherencia entre frases mediante el GatedUtteranceScratchpad con compuerta LSTM arrastrada entre oraciones.
- Acoplamiento armónico vertical entre bandas de frecuencia mediante FreqBandCrossAttn.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Agentes de voz en tiempo real: con 103,1 ms de latencia p50 en GPU y 46,9× tiempo real, el modelo puede generar respuestas habladas de forma interactiva en asistentes conversacionales sin que la latencia de síntesis domine la experiencia.
- Atención al cliente automatizada: la síntesis paralela de locuciones completas y el manejo de pausas de puntuación permiten generar mensajes multi-frase con entonación natural en sistemas IVR y chatbots telefónicos.
- Lectura de textos largos y audiolibros: el scratchpad entre frases y el soporte de formato largo mantienen la coherencia prosódica en párrafos extensos, con un WER del 2,32 % que reduce errores de pronunciación.
- Locución de números y contenido técnico: el autor declara 0,00 % de WER en las categorías de conversación y números/tecnología del banco PROD_SUITE_20, lo que lo hace adecuado para lectura de cifras, unidades y términos especializados.
- Despliegue en hardware de consumo y edge: con 130,7 MB de pesos y 5,17× tiempo real en CPU de 4 hilos, puede ejecutarse en dispositivos sin GPU dedicada, como raspberry pi o portátiles, para aplicaciones de accesibilidad.
- Generación de voces para vídeo y contenido educativo: la velocidad de 46,9× tiempo real en una L4 permite procesar guiones completos en segundos, facilitando la producción por lotes de narraciones.
- Pruebas A/B de locución en producción: los distintos modos (6 pasos Euler, 8 pasos Euler, 6 pasos Midpoint) permiten ajustar el compromiso entre calidad (UTMOS 4,089 / 4,062 / 4,034) y velocidad según el caso.

## Benchmarks y rendimiento

Resultados declarados por el autor en el 20-Sentence Production Arena Benchmark (PROD_SUITE_20, 5 categorías), evaluados en NVIDIA L4 (22 GB) y CPU de 4 hilos con SpeechMOS utmos22_strong, openai/whisper-small (WER/CER normalizados) y microsoft/wavlm-base-plus-sv para similitud de hablante. Ningún resultado está verificado de forma independiente.

| Modelo | Liga | Params | Disco | UTMOS ↑ | WER ↓ | Clean+Expr WER ↓ | Sim. hablante ↑ | Vel. GPU ↑ | p50 GPU ↓ | CPU-4T ↑ | Puertas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| KiwifoldTTS (6 pasos Euler) | Compacta (30–100M) | 34,26M | 130,7 MB | 4,089 | 2,32 % | 0,73 % | 0,9778 | 46,9× RT | 103,1 ms | 5,17× RT | 6/6 |
| KiwifoldTTS (8 pasos Euler) | Compacta (30–100M) | 34,26M | 130,7 MB | 4,062 | 2,32 % | 0,73 % | 0,9776 | 44,5× RT | 101,9 ms | — | — |
| KiwifoldTTS (6 pasos Midpoint) | Compacta (30–100M) | 34,26M | 130,7 MB | 4,034 | 3,72 % | 1,57 % | 0,9773 | 35,2× RT | 128,3 ms | 3,33× RT | 6/6 |

Métricas adicionales del modelo principal (6 pasos Euler): CER 0,85 %. El autor declara 0,00 % de WER en las categorías conversacional y de números/tecnología, y 6/6 puertas de producción superadas (cero clips muertos). Comparación declarada con F5-TTS (335M): UTMOS 4,096 frente a 4,089, WER 2,82 % frente a 2,32 %, similitud de hablante 0,9648 frente a 0,9778 y velocidad GPU 7,0× frente a 46,9× tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 130,7 MB de pesos en safetensors y 34,26M de parámetros, la huella es muy reducida y cabe holgadamente en cualquier GPU con al menos 1–2 GB de VRAM libre, aunque el autor no publica una cifra concreta.
- GPU recomendadas: el autor valida en NVIDIA L4 (22 GB). Por tamaño, cualquier GPU moderna (A100, H100, RTX 4090, RTX 3060 en adelante) es sobradamente suficiente.
- Cabe en GPU de consumo: sí, con 34,26M de parámetros y 130,7 MB de pesos es apto para GPUs de consumo e incluso para CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es PyTorch y el pipeline es text-to-speech.
- Latencia y throughput: 103,1 ms p50 y 46,9× tiempo real en NVIDIA L4 con 6 pasos Euler; 5,17× tiempo real en CPU de 4 hilos. Con 8 pasos Euler: 101,9 ms p50 y 44,5× tiempo real. Con 6 pasos Midpoint: 128,3 ms p50 y 35,2× tiempo real en GPU, 3,33× en CPU de 4 hilos.

## Comparativa con modelos similares

| Modelo | Params | Contexto | UTMOS | WER | Sim. hablante | Vel. GPU | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---:|---|---|
| KiwifoldTTS | 34,26M | No disponible | 4,089 | 2,32 % | 0,9778 | 46,9× RT | Apache 2.0 | Hugging Face |
| F5-TTS | 335M | No disponible | 4,096 | 2,82 % | 0,9648 | 7,0× RT | No disponible en la información | No disponible en la información |
| Modelos compactos de la liga 30–100M | 30–100M | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con F5-TTS procede de los datos declarados por el autor; no se dispone de resultados independientes ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (en-US); no se documentan otros idiomas.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index); deben tomarse como indicativos.
- El banco de evaluación PROD_SUITE_20 es personalizado y consta de solo 20 frases en 5 categorías, por lo que su representatividad es limitada.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado presumiblemente con datos en inglés, puede heredar sesgos prosódicos y de pronunciación de dicho corpus.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir pronunciaciones incorrectas o artefactos en entradas fuera de distribución (nombres propios, siglas, idiomas distintos del inglés).
- No se especifica la longitud máxima de entrada ni el comportamiento con textos muy largos más allá de la mención a formato largo.
- La licencia Apache 2.0 permite uso comercial, pero el vocoder Vocos preentrenado (charactr/vocos-mel-24khz) puede tener sus propias condiciones que conviene revisar.
- No se documentan cuantizaciones ni formatos GGUF/ONNX, lo que puede limitar el despliegue en algunos runtimes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Pekatarina/KiwifoldTTS
- Muestras de audio: https://huggingface.co/Pekatarina/KiwifoldTTS/resolve/main/samples/conversational.wav, https://huggingface.co/Pekatarina/KiwifoldTTS/resolve/main/samples/expressive.wav, https://huggingface.co/Pekatarina/KiwifoldTTS/resolve/main/samples/numbers_tech.wav, https://huggingface.co/Pekatarina/KiwifoldTTS/resolve/main/samples/long_form.wav
- Vocoder Vocos 24 kHz: https://huggingface.co/charactr/vocos-mel-24khz
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
