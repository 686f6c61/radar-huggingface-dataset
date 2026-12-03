# ViuAI/Murli-V1.0

## Resumen

Murli V1.0 es un modelo de síntesis de voz (text-to-speech) en hindi desarrollado por ViuAI, diseñado específicamente para narración de baja latencia y contenido de formato largo. Se trata de un sistema ultraligero cuyo modelo acústico entrenable apenas alcanza los 8,17 millones de parámetros, que se combinan con un vocoder Vocos preentrenado de 13,53 millones para un total de 21,70 millones de parámetros en el sistema completo. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a despliegues en dispositivos de borde (edge AI), donde el consumo de recursos es crítico.

La arquitectura combina un codificador de texto basado en transformer con RoPE (4 capas, 4 cabezas, dimensión 256), un predictor de duración con alineamiento monotónico (MAS) y un campo vectorial de flujo matching por transporte óptimo (OT-CFM) implementado con ConvNeXt-V2 1D de 8 bloques. El modelo opera en espacio de mel-espectrograma HTK de 100 bins a 24 kHz y utiliza el vocoder iSTFT Vocos de 24 kHz para la reconstrucción de la forma de onda.

Su relevancia actual radica en la combinación de un tamaño extremadamente reducido con una calidad de inteligibilidad reportada de aproximadamente el 99 % (≈1 % WER) en narración larga en hindi, lo que lo posiciona como una opción viable para síntesis de voz en tiempo real en hardware modesto, un nicho tradicionalmente dominado por modelos mucho más pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con RoPE (texto) + ConvNeXt-V2 1D OT-CFM (campo vectorial) + Vocos iSTFT (vocoder) |
| Parametros totales | 21.701.835 (8.170.185 acústicos entrenables + 13.531.650 vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa texto por cláusulas con chunking automático) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Murli V1.0 desacopla la síntesis acústica en dos etapas: un front-end de alineamiento y duración, y un campo vectorial de flujo matching. El codificador de texto es un transformer de 4 capas con RoPE y dimensión 256 (2.765.312 parámetros). El predictor de duración emplea ConvNeXt 1D con búsqueda de alineamiento monotónico (MAS) en FP32 (395.009 parámetros). La proyección de prior mel es una cabeza lineal (25.700 parámetros). El campo vectorial CFM es un ConvNeXt-V2 1D con 8 bloques y convolución depthwise 7x7 (4.984.164 parámetros), que opera en espacio mel HTK de 100 bins a 24 kHz con hop size de 256. El vocoder es el Vocos 24 kHz iSTFT preentrenado de `charactr/vocos-mel-24khz` (13.531.650 parámetros).

El entrenamiento se realizó durante 500 épocas (71.368 pasos con warm-start) sobre 49,28 horas de audio (24.019 clips) del hablante `syspin_male_01`, parte del dataset ViuAI_Hindi_TTS_50h. La síntesis utiliza un solver ODE de Euler de 48 pasos con Sway Sampling (-1.0) y Classifier-Free Guidance (1.5). Entre las innovaciones destacables figuran el chunking automático a nivel de cláusula para texto largo, la normalización contextual de Anusvara, una guarda de duración mínima (`min_frames=2`) y un de-buzzing de alta frecuencia de fase cero. No se documenta uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en hindi a partir de texto en Devanagari, con salida mono PCM a 24 kHz.
- Narración de formato largo mediante chunking automático a nivel de cláusula.
- Control de velocidad mediante el parámetro `speed` (valor por defecto 0.92).
- Control de expresividad y fidelidad mediante `cfg_scale` (CFG) y `temperature`.
- Muestreo ODE configurable (`num_steps`, por defecto 48) con Sway Sampling.
- Voz única de locutor masculino de estudio (`syspin_male_01`), tono narrativo calmado.
- Inferencia en CPU o GPU (el código de ejemplo selecciona CUDA si está disponible).
- Interfaz Gradio incluida en el repositorio de inferencia (`app.py`).
- No soporta tool calling, function calling, agentes, visión ni audio de entrada.
- No soporta cambio de locutor ni diálogo multi-hablante.

## Casos de uso

- Audiolibros y narración larga en hindi: el chunking automático a nivel de cláusula y la evaluación reportada de ~1 % WER en historias de ~900 palabras permiten generar narraciones extensas de forma estable sin cortes por límite de contexto.
- Asistentes de voz embebidos: con 8,17 M de parámetros acústicos y soporte ONNX, el modelo cabe en dispositivos de borde (Raspberry Pi, móviles, SoCs) para respuestas habladas en hindi con baja latencia.
- Contenido educativo y cursos en hindi: síntesis de lecciones y material de e-learning con tono narrativo calmado, adecuado para locución didáctica de formato largo.
- Accesibilidad y lectores de pantalla: conversión de texto hindi a voz para usuarios con discapacidad visual, ejecutable localmente sin dependencia de servicios en la nube.
- Generación de avisos y anuncios institucionales: locuciones pregrabadas para sistemas de megafonía, IVR o notificaciones, donde la voz única de estudio es suficiente.
- Prototipado rápido de productos de voz: el tamaño reducido (repo de 0,1 GB) y la licencia Apache 2.0 permiten iterar y desplegar sin costes de licencia ni infraestructura pesada.
- Preprocesado de datos y aumento de corpus: generación de audio hindi sintético para entrenar otros sistemas (ASR, clasificadores de audio) a bajo coste computacional.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER en narración larga (~900 palabras, 6 min 30 s) | ~1,0 % (~99 % inteligibilidad de palabras) |
| Horas de entrenamiento | 49,28 h (24.019 clips) |
| Epocas | 500 (71.368 pasos con warm-start) |
| Frecuencia de muestreo de salida | 24.000 Hz mono PCM |
| Configuracion de muestreo por defecto | 48 pasos ODE, CFG 1.5, temperatura 0.667, speed 0.92 |

No se han publicado resultados de benchmarks comparativos (MOS, MCD, RTF) en la informacion disponible. Los datos de la tabla corresponden a la evaluacion interna reportada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo acústico tiene 8,17 M de parámetros y el sistema completo 21,70 M, por lo que en FP32 ocupa del orden de decenas de MB de pesos, más el estado del solver ODE.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; el modelo está pensado para CPU y edge, por lo que A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series antiguas) y previsiblemente en iGPU y SoCs con soporte ONNX.
- Opciones de despliegue: runtime propio `TTS_10M` (PyTorch), exportación ONNX, interfaz Gradio (`app.py`) e inferencia por CLI (`infer.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles de forma numérica; el autor destaca baja latencia y muestreo ODE de 48 pasos, pero no publica RTF ni métricas de tiempo por cláusula.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato largo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murli V1.0 | 21,70 M (8,17 M acústicos) | Chunking por cláusula; ~1 % WER en narración larga | Hindi | Apache 2.0 | Hugging Face (safetensors, ONNX) |
| Piper TTS | Variable (modelos de ~5-60 M) | Depende del modelo; pensado para edge | Múltiples | GPL/MIT según modelo | Hugging Face / GitHub |
| Coqui XTTS v2 | ~470 M | Clonación de voz y multilingüe | Múltiples | Coqui Public Model License (no comercial) | Hugging Face |
| VITS (variantes hindi) | ~20-80 M | Frase a frase | Hindi (según checkpoint) | Varía por checkpoint | Hugging Face |

No se dispone de comparaciones directas de calidad (MOS, WER) entre Murli V1.0 y estas alternativas en la informacion proporcionada; la tabla refleja únicamente características estructurales y de licencia.

## Limitaciones y advertencias

- Vocabulario de caracteres Devanagari sin G2P externo: pueden producirse errores de pronunciación (~1 % WER) en nombres propios raros y aspiradas retroflejas.
- Locutor único masculino de voz leída de estudio: no soporta multi-hablante ni diálogo; el tono calmado limita su uso para voces expresivas o dramáticas.
- Palabras en inglés o préstamos en script latino: la precisión máxima se obtiene con Devanagari puro; los términos en latín deben transliterarse antes de la síntesis.
- Riesgo de alucinación acústica: como todo modelo generativo TTS, puede producir artefactos o pronunciaciones incorrectas en texto ambiguo o mal puntuado.
- Sesgos: al entrenarse con un único hablante y un dataset de estudio, el modelo hereda las características prosódicas y dialectales de ese locutor; no se documentan análisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el vocoder Vocos preentrenado (`charactr/vocos-mel-24khz`) debe verificarse por separado en cuanto a sus términos.
- Idiomas: solo hindi; no hay soporte multilingüe.
- Datos de evaluación limitados: no se publican MOS, MCD ni comparativas con otros sistemas, por lo que las afirmaciones de calidad deben tratarse con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViuAI/Murli-V1.0
- Repositorio de inferencia TTS_10M: https://huggingface.co/ViuAI/TTS_10M
- Dataset de entrenamiento: https://huggingface.co/datasets/ViuAI/ViuAI_Hindi_TTS_50h
- Vocoder Vocos 24 kHz: https://huggingface.co/charactr/vocos-mel-24khz
- Muestras de audio: https://huggingface.co/ViuAI/Murli-V1.0/resolve/main/samples/sample_1_greeting.wav (y `sample_2_story.wav`, `sample_3_conversation.wav` en la misma ruta)
- Licencia Apache 2.0: https://huggingface.co/ViuAI/Murli-V1.0/blob/main/LICENSE
