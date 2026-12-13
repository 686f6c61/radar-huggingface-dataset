# QuillBytes/cyclone-mini

## Resumen

Cyclone Mini es un sistema de síntesis de voz (text-to-speech) en inglés desarrollado por QuillBytes, entrenado desde cero sobre el corpus LJSpeech (una única voz femenina, aproximadamente 24 horas de audio). Se compone de dos piezas: un modelo acústico de tipo FastSpeech no autorregresivo de 9,36 M de parámetros y un vocoder de tipo HiFi-GAN de 1,72 M, sumando unos 11,1 M de parámetros en total. La entrada es a nivel de carácter, en minúsculas, sin necesidad de fonemizador ni de alineamientos externos como MFA.

Su relevancia radica en el tamaño: es un TTS "tiny" que se ejecuta en CPU o GPU modesta, con pesos en safetensors y código de inferencia autónomo incluido en el repositorio. Sirve como referencia didáctica de un pipeline TTS completo (encoder, predictor de duraciones, regulador de longitud, decoder a espectrograma log-mel de 80 bins y vocoder) y como base para prototipos de voz sintética en inglés donde el coste computacional importa más que la naturalidad máxima.

La licencia es MIT tanto para código como para pesos, y el dataset de origen (LJSpeech) es de dominio público, lo que facilita su reutilización y experimentación sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Acústico FastSpeech no autorregresivo (transformer, 4+4 bloques FFT, d=256) + vocoder HiFi-GAN (upsampling 256x) |
| Parametros totales | ~11,1 M (9,36 M acústico + 1,72 M vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de carácter; sin límite declarado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors float; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (código y pesos); LJSpeech en dominio público |
| Formato de pesos | safetensors (`tts.safetensors`, `vocoder.safetensors`, `vocoder_original.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El modelo acústico es un transformer FastSpeech no autorregresivo: el texto pasa por un encoder, un predictor de duraciones asigna un número de frames a cada token, un regulador de longitud expande la secuencia y un decoder predice un espectrograma log-mel de 80 bins. El alineamiento se obtiene mediante un alineador convolucional entrenado conjuntamente (forward-sum loss más búsqueda de alineamiento monótona), de modo que no se requiere MFA ni fonemizador; dicho alineador solo se usa en entrenamiento y no se incluye en los pesos publicados. La entrada son caracteres en minúsculas con tokens en blanco intercalados.

El vocoder es un generador estilo HiFi-GAN con upsampling 256x, entrenado con discriminadores multi-periodo y multi-escala, y posteriormente ajustado fino sobre los mels generados por el propio modelo acústico (teacher forcing). Se publican dos variantes: la ajustada (`vocoder.safetensors`, por defecto) y la entrenada solo con mels reales (`vocoder_original.safetensors`). El modelo acústico se publica con pesos EMA. El entrenamiento se realizó desde cero sobre LJSpeech; no se documentan número de tokens, composición del dataset más allá de LJSpeech, ni etapas de RLHF/DPO (no aplicables a un TTS de este tipo).

## Capacidades

- Síntesis de voz en inglés a partir de texto a nivel de carácter (minúsculas).
- Salida de audio a 22,05 kHz en formato float32 (array NumPy) o WAV mediante `soundfile`.
- Voz única femenina, heredada de la hablante de LJSpeech.
- Inferencia en CPU o GPU con dependencias mínimas (`torch`, `numpy`, `safetensors`, `soundfile`, `huggingface_hub`).
- Uso por línea de comandos (`python inference.py "texto" out.wav`) y por API Python (`TinyTTSPipeline`).
- Selección de vocoder entre la variante ajustada y la original.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento (no aplicable).

## Casos de uso

- Prototipado rápido de TTS en local: al ocupar unos 11 M de parámetros, se puede cargar y ejecutar en un portátil sin GPU para validar pipelines de voz antes de invertir en modelos mayores.
- Generación de avisos y locuciones cortas en inglés: frases de sistema, notificaciones o mensajes de estado donde la latencia y el coste son prioritarios frente a la naturalidad.
- Educación y docencia: sirve como implementación de referencia completa y legible de un pipeline FastSpeech + HiFi-GAN con alineador conjunto, útil para explicar TTS de extremo a extremo.
- Pruebas de integración en aplicaciones: su API simple y sus dependencias mínimas permiten incrustarlo en scripts de CI o utilidades de escritorio para generar audio de prueba.
- Investigación en modelos tiny: base para experimentos de destilación, cuantización o comparación de vocoders (ajustado frente a original) con un coste computacional muy bajo.
- Generación de datasets sintéticos de audio en inglés: producción masiva de clips cortos para aumentar datos en tareas de ASR o clasificación de audio, aceptando la limitación de voz única.
- Demos y aplicaciones offline: al no requerir servicios en la nube, encaja en entornos sin conectividad o con requisitos de privacidad donde el texto no debe salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~11 M de parámetros en float32 los pesos ocupan del orden de 44 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente (RTX 4090, A100 o H100 no son necesarias).
- Cabe en GPU consumer: sí, en cualquier modelo actual; también funciona en CPU.
- Opciones de despliegue: código de inferencia propio incluido en el repositorio (`inference.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyclone Mini (QuillBytes) | ~11,1 M | Carácter, sin límite declarado | Inglés | MIT | Hugging Face |
| Tacotron 2 + HiFi-GAN (referencia clásica) | Decenas de millones (no disponible con exactitud) | Carácter/fonema | Inglés (según entrenamiento) | Varía según implementación | Repositorios públicos |
| VITS (referencia) | ~20-40 M según configuración (no disponible con exactitud) | Fonema/carácter | Multilingüe según entrenamiento | MIT en implementaciones comunes | Repositorios públicos |

No se dispone de datos de rendimiento comparativo publicados para Cyclone Mini, por lo que la comparación se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Voz única femenina: no hay control de hablante ni de estilo; no es un modelo multi-hablante.
- Solo inglés: no soporta otros idiomas ni mezcla de lenguas.
- Entrada a nivel de carácter en minúsculas: puede fallar con números, siglas, símbolos o texto no normalizado; conviene preprocesar el texto.
- Naturalidad limitada por el tamaño (~11 M de parámetros) y por el corpus de entrenamiento (LJSpeech, ~24 h de una sola hablante).
- Riesgo de artefactos y pronunciaciones incorrectas en palabras fuera del vocabulario o poco frecuentes; no se documentan métricas de calidad (MOS u otras).
- El alineador no se incluye en los pesos publicados: no es posible reentrenar el alineamiento solo con los archivos liberados.
- No se documentan sesgos específicos más allá del sesgo inherente a la voz y el estilo de LJSpeech (lectura de audiolibros en inglés).
- Licencia MIT para código y pesos, y LJSpeech en dominio público: no se declaran restricciones comerciales adicionales, pero conviene verificar el cumplimiento en el despliegue final.
- No apto para clonación de voz ni para aplicaciones que requieran control prosódico fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuillBytes/cyclone-mini
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
- Muestras de audio: https://huggingface.co/QuillBytes/cyclone-mini/resolve/main/samples/sample_0.wav (y sample_1.wav, sample_2.wav, sample_3.wav)
- Código de inferencia: `inference.py` incluido en el repositorio del modelo
- Pesos: `tts.safetensors`, `vocoder.safetensors`, `vocoder_original.safetensors` en el repositorio del modelo
