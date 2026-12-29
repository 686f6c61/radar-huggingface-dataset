# RahulPi/Bommy

## Resumen

Bommy es un modelo ligero de texto a voz (TTS) desarrollado por RahulPi y publicado en Hugging Face. Sintetiza voz femenina en inglés de la India de forma natural, con especial atencion a nombres propios indios, ciudades, siglas y frases coloquiales Hinglish. Su principal atractivo es que funciona completamente en local y en CPU sin necesidad de GPU, lo que lo hace suitable para despliegues en entornos con recursos limitados.

La arquitectura combina un codificador lingüístico ALBERT-base-v2 con un TTS de flow matching condicional basado en Matcha-TTS (OT-CFM) y un vocoder Vocos a 24 kHz. El modelo completo pesa 38,11 M de parámetros en formato ONNX (148,07 MB en FP32) e incluye un lexicón de 5.165 entradas IPA de inglés indio para mejorar la pronunciación de terminología local.

Con más de 6× tiempo real en CPU (RTF medio de 0,1587) y sin dependencias de PyTorch ni Transformers en inferencia, Bommy es relevante para aplicaciones de accesibilidad, asistentes embebidos y pipelines de audio en servidores modestos que necesiten síntesis de voz en inglés indio sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS condicional con flow matching (Matcha-TTS / OT-CFM) + ALBERT-base-v2 + Vocos-24kHz |
| Parametros totales | 38,11 M en ONNX (24,58 M acústicos + 13,53 M del Vocos preentrenado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos ONNX en FP32) |
| Idiomas soportados | Inglés (inglés de la India, `en`) |
| Licencia | MIT + No Capture License (MITNC-1.1) |
| Formato de pesos | ONNX (opset 17) + `speaker_embeddings.npy` + `tokenizer.json` + ficheros JSON de configuracion |

## Arquitectura y entrenamiento

Bommy es un TTS híbrido construido sobre Matcha-TTS con flow matching condicional (OT-CFM). El pipeline consta de: un codificador lingüístico ALBERT-base-v2 (12 capas con pesos compartidos, d=768, 12 cabezas, FFN 3072) que procesa el texto; un codificador de fonemas formado por 6 capas Transformer con RoPE (d=256, 4 cabezas, FFN 1024) más una fusión con compuerta (σ(g)=0,538); un predictor de duración (2 Conv1d con k=3 + 1 BiLSTM de d=256); un predictor de prosodia (2 Conv1d con k=3 + 1 BiLSTM de d=256) que estima log F₀, voicing (UV) y energía; un decodificador de flujo en U-Net 1D de dos etapas (canales 256/256, cuello de botella con 2 capas RoPE, NFE=24, CFG s=1,30); y un vocoder Vocos-24kHz preentrenado (8 bloques ConvNeXt, d=512) con iSTFT. El audio de salida se genera a 24 kHz con espectrograma log-mel de 100 bins (n_fft=1024, hop=256).

El vocabulario de entrada combina 55 tokens fonéticos/control IPA, 4 niveles de acento, 5 clases de frontera de palabra y 30.000 subwords. Además, se incorpora un lexicón de 5.165 entradas IPA de inglés indio (`lexicon_en_in.json`) para pronunciación de nombres, ciudades y siglas locales. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales más allá de las propias de Matcha-TTS y Vocos.

## Capacidades

- Síntesis de voz femenina en inglés de la India a 24 kHz.
- Pronunciación cuidada de nombres propios indios, ciudades y siglas mediante lexicón IPA específico.
- Manejo de frases coloquiales Hinglish.
- Ejecución offline completa en CPU con ONNX Runtime, sin PyTorch ni Transformers.
- Inferencia rápida en CPU: RTF medio de 0,1587 (≈6,3× tiempo real) con 4 hilos.
- Control fino de prosodia a través de parámetros de inferencia (F₀, energía, pausas, duración, temperatura).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multimodal: solo texto a audio (voz).
- No dispone de modo thinking.

## Casos de uso

- **Lectores de pantalla y accesibilidad**: integración en aplicaciones de lectura de texto para generar voz natural en CPU sin GPU, gracias a su bajo consumo de memoria (RSS pico de 424,2 MB) y RTF de 0,1587.
- **Asistentes de voz embebidos**: despliegue en dispositivos de recursos limitados (Raspberry Pi, mini-PC, servidores sin GPU) mediante el bundle ONNX de 148,07 MB.
- **Atención al cliente automatizada en inglés indio**: respuesta hablada en IVRs y chatbots centrados en usuarios de la India, con pronunciación correcta de nombres locales y siglas.
- **Locución de notificaciones y alertas**: generación de avisos de voz en sistemas de monitorización o domótica con latencia baja y sin dependencia de servicios externos.
- **Generación de audio para contenidos educativos**: locución de material didáctico en inglés indio, con control de velocidad, pausas y entonación mediante los parámetros de inferencia.
- **Prototipado de aplicaciones TTS Hinglish**: uso de plataforma para experimentar con síntesis en contextos de código mixto hindi-inglés, apoyándose en el lexicón IPA y en los tokens de control.
- **Pipelines de audio en servidores modestos**: integración en backends con CPU sin aceleradores, aprovechando el tiempo de carga de 0,425 s y la ausencia de dependencias de PyTorch.
- **Herramientas de lectura de documentos técnicos**: lectura en voz alta de manuales y guías con abundancia de nombres propios indios y acrónimos gracias al lexicón de 5.165 entradas.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica un benchmark propio de inferencia en CPU:

| Metrica | Valor |
|---|---|
| Entorno | 20 frases no vistas, 4 hilos CPU, ONNX Runtime |
| Audio total generado | 115,84 s en 18,23 s de cómputo |
| RTF medio (p95 / max) | 0,1587 (0,1750 / 0,1874) |
| Factor tiempo real | ≈6,3× |
| Tiempo de carga del modelo | 0,425 s |
| RSS pico | 424,2 MB |
| Tamano en disco del bundle | 148,07 MB |

Parámetros por defecto usados: `NFE=24`, `cfg_scale=1.30`, `length_scale=0.84`, `pause_scale=0.70`, `min_vowel_frames=4`, `f0_scale=1.35`, `energy_scale=1.15`, `temperature=0.62`.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo está pensado para CPU. En GPU el uso de memoria sería mínimo (<500 MB en FP32), pero no se proporcionan medidas en GPU.
- **CPU**: se recomienda al menos 4 hilos para alcanzar el RTF 0,1587 publicado.
- **RAM**: RSS pico de 424,2 MB, por lo que cabe en sistemas con 512 MB disponibles.
- **GPU recomendadas**: no disponible; la model card no documenta requisitos de GPU ni aceleración.
- **Cabe en GPU consumer**: sí, aunque el fabricante no documenta rendimiento con GPU; en una RTX 4090 o similar el cuello de botella no sería memoria sino el soporte de ONNX Runtime.
- **Opciones de despliegue**: ONNX Runtime (único runtime documentado). No hay soporte explícito de vLLM, llama.cpp, Ollama ni TGI (son runtimes orientados a LLM, no aplican).
- **Latencia y throughput**: RTF 0,1587 en CPU (4 hilos), carga del modelo en 0,425 s, aprox. 6,3× tiempo real.
- **Almacenamiento**: 148,07 MB para el bundle completo (ONNX más tokenizer, lexicón y embeddings).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Factor RTF en CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bommy | 38,11 M ONNX (148 MB) | No disponible | 0,1587 (≈6,3× tiempo real) | MITNC-1.1 | Hugging Face + GitHub |
| Matcha-TTS (referencia) | ~18 M | No aplica | No disponible | MIT (habitualmente) | GitHub |
| Piper TTS (referencia) | Variable por voz (~15-70 M) | No aplica | No disponible | MIT | GitHub / ONNX Runtime |
| VITS (referencia) | ~30-40 M | No aplica | No disponible | MIT | Múltiples repos |

La model card no incluye comparativas con otros modelos TTS. Bommy comparte base arquitectónica con Matcha-TTS y Vocos, y se posiciona frente a Piper o VITS por su enfoque offline en CPU con lexicón IPA de inglés indio. No hay datos públicos comparables de tasas RTF de los modelos de la tabla para una comparación cuantitativa directa.

## Limitaciones y advertencias

- **Sesgo de acento**: el modelo está entrenado específicamente para inglés de la India; el rendimiento en inglés británico o americano no está documentado.
- **Idioma único**: solo soporta inglés (`en`); no gestiona otros idiomas.
- **Riesgo de alucinación en audio**: como todo TTS, puede malinterpretar abreviaturas o texto no cubierto por el lexicón, generando pronunciaciones incorrectas.
- **Sin contexto documentado**: no se especifica la longitud máxima de texto que puede procesarse en una sola pasada.
- **Licencia específica**: la MITNC-1.1 (MIT + No Capture) restringe el uso para captura de datos, lo que puede afectar a pipelines de entrenamiento o evaluaciones que graben las salidas.
- **Runtime restrictivo**: solo ONNX Runtime; no hay conversión oficial a GGUF ni soporte para otros runtimes.
- **Sin garantías de naturalidad frente a modelos grandes**: al ser un modelo de 38 M de parámetros, su calidad subjetiva no se ha comparado con modelos basados en LLM TTS ni con sistemas de mayor tamaño.
- **Sin benchmarks estándar públicos**: no hay puntuaciones MOS ni evaluaciones formales de inteligibilidad.
- **Autoría única y pocas descargas**: 51 descargas y 0 likes; no hay comunidad amplia validando el modelo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RahulPi/Bommy
- GitHub (TUI/CLI): https://github.com/RahulGPi/Bommy
