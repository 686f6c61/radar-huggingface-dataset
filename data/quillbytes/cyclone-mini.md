# QuillBytes/cyclone-mini

## Resumen

Cyclone-mini es un sistema de síntesis de voz (text-to-speech) en inglés desarrollado por QuillBytes, entrenado desde cero sobre el corpus LJSpeech. Se compone de dos módulos: un modelo acústico de tipo FastSpeech con 9,36 millones de parámetros que predice espectrogramas log-mel de 80 bins, y un vocoder de tipo HiFi-GAN con 1,72 millones de parámetros que convierte esos espectrogramas en audio a 22,05 kHz. En total, el sistema suma aproximadamente 11,1 millones de parámetros, lo que lo sitúa en la categoría de modelos extremadamente ligeros.

El problema que resuelve es la generación de voz sintética en entornos con recursos muy limitados: al ser un modelo no autorregresivo y de tamaño reducido, puede ejecutarse en CPU o en GPU de gama baja con latencia baja, sin depender de servicios externos. Su relevancia radica en que demuestra que un pipeline TTS completo (alineamiento, predicción de duraciones, generación de mel y vocoder) puede entrenarse desde cero con un presupuesto computacional mínimo y publicarse con licencia MIT.

La arquitectura es un transformer no autorregresivo con predictor de duraciones y regulador de longitud, alimentado por caracteres en minúscula. No requiere phonemizer ni Montreal Forced Aligner: el alineamiento se aprende mediante un aligner convolucional entrenado conjuntamente con pérdida forward-sum y búsqueda de alineamiento monótono. El modelo está limitado a una única hablante femenina en inglés y a una frecuencia de muestreo de 22,05 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech-style no autorregresiva (encoder + duration predictor + length regulator + decoder) con vocoder HiFi-GAN |
| Parametros totales | ~11,1 M (9,36 M modelo acustico + 1,72 M vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de caracter, sin limite documentado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (codigo y pesos); LJSpeech es de dominio publico |
| Formato de pesos | safetensors (`tts.safetensors`, `vocoder.safetensors`, `vocoder_original.safetensors`) |

## Arquitectura y entrenamiento

El modelo acustico es un transformer no autorregresivo de estilo FastSpeech con 4 bloques FFT en el encoder y 4 en el decoder, dimension oculta d=256 y entrada a nivel de caracter (caracteres en minuscula con tokens en blanco intercalados). El texto pasa por el encoder, un predictor de duraciones asigna un numero de frames a cada token, un regulador de longitud expande la secuencia y el decoder predice un espectrograma log-mel de 80 bins con hop 256 a 22,05 kHz. El alineamiento se obtiene de un aligner convolucional entrenado conjuntamente con perdida forward-sum y búsqueda de alineamiento monótono, de modo que no se necesita MFA ni phonemizer; el aligner solo se usa en entrenamiento y no se distribuye en los pesos publicados.

El vocoder es un generador de estilo HiFi-GAN con upsampling 256x, entrenado con discriminadores multi-periodo y multi-escala. Primero se entrena con perdida mel y despues con perdida GAN (40k pasos), y finalmente se afina durante 15k pasos sobre los mels predichos por el modelo acustico (teacher forcing). El modelo acustico se entrena 50k pasos con AdamW en bf16 y EMA 0.999, con perdidas L1 mel, de duracion, forward-sum y de binarizacion. Los datos son LJSpeech 1.1 (dominio publico), con 13.000 clips de entrenamiento y 100 de validacion, aproximadamente 24 horas de audio de una única hablante femenina.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con salida en audio de 22,05 kHz en formato float32 (array numpy).
- Generacion no autorregresiva: predice el espectrograma completo en una pasada, sin decodificacion secuencial token a token.
- Prediccion de duraciones por token mediante aligner convolucional, sin necesidad de phonemizer ni alineador forzado externo.
- Dos vocoders alternativos: uno afinado sobre mels predichos (por defecto) y otro entrenado solo con mels reales (`vocoder_original.safetensors`).
- Inferencia en CPU o GPU con dependencias minimas (`torch`, `numpy`, `safetensors`, `soundfile`, `huggingface_hub`).
- Interfaz de linea de comandos (`python inference.py "texto" out.wav`) y API programatica (`TinyTTSPipeline`).
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura de textos en aplicaciones de accesibilidad: el modelo convierte articulos o avisos en audio a 22,05 kHz en CPU, lo que permite integrarlo en lectores de pantalla o dispositivos de bajo consumo sin conexion a servicios en la nube.
- Generacion de avisos por voz en sistemas embebidos: con ~11 M de parametros y pesos safetensors de pocos megabytes, cabe en una Raspberry Pi o en un movil y puede sintetizar frases cortas en tiempo real o casi real.
- Prototipado rapido de pipelines TTS: sirve como linea base reproducible (entrenamiento desde cero documentado, codigo de inferencia autonomo) para comparar mejoras de arquitectura o de vocoder antes de escalar a modelos mayores.
- Doctesting y pruebas automatizadas de sistemas de audio: permite generar clips de referencia deterministas en CI para validar pipelines de audio, formato WAV y frecuencia de muestreo sin depender de APIs externas.
- Educacion e investigacion: al ser un sistema completo y pequeno con licencia MIT, es util para ensenar alineamiento forward-sum, reguladores de longitud y entrenamiento adversarial de vocoders en cursos o laboratorios.
- Generacion de contenido de audio para demos y maquetas: frases cortas en ingles para videos, tutoriales o pruebas de concepto donde no se requiere calidad de estudio ni control de prosodia.
- Preprocesado de datos: puede generar pares texto-audio sinteticos para aumentar datasets de ASR o de clasificacion de audio en ingles con una unica voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento: perdida L1 mel de validacion de aproximadamente 0,33 frente a 0,25 en entrenamiento (sobreajuste leve), y una correccion global de velocidad de ~0,90 en `config.json` porque las duraciones predichas son sistematicamente un ~10% cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con ~11,1 M de parametros en float32 los pesos ocupan del orden de 45 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100) es mas que suficiente y el cuello de botella sera el vocoder, no la memoria.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: inferencia nativa con PyTorch mediante `inference.py` o `TinyTTSPipeline`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser no autorregresivo y de ~11 M de parametros, se espera latencia baja en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyclone-mini (QuillBytes) | ~11,1 M | Caracteres, sin limite documentado | Ingles | MIT | Hugging Face, safetensors |
| VITS (variantes ligeras) | Decenas de M (segun variante) | Fonemas o caracteres | Multiples | MIT / otras | Repositorios comunitarios |
| Piper (voces ligeras) | Decenas de M (segun voz) | Fonemas | Multiples | MIT / GPL segun voz | ONNX, ampliamente desplegado |
| Tacotron 2 + HiFi-GAN | ~28 M + ~14 M | Caracteres o fonemas | Ingles | MIT (implementaciones) | Repositorios de referencia |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparacion se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Una unica hablante (femenina) y solo ingles; no hay soporte multilingue ni cambio de voz.
- Frecuencia de muestreo limitada a 22,05 kHz, inferior a la calidad de estudio (44,1 o 48 kHz).
- Entrada a nivel de caracter sin normalizacion de texto: los numeros y abreviaturas deben escribirse como palabras ("twenty twenty four", no "2024"); los caracteres desconocidos se mapean a `<unk>`.
- Prosodia plana y sobresuavizada, con artefactos esperables por el tamano del modelo; no hay control de tono ni de energia.
- Sobreajuste leve del modelo acustico (L1 mel de validacion ~0,33 frente a ~0,25 en entrenamiento); los pesos publicados son el checkpoint EMA final, no el de mejor validacion.
- Las duraciones predichas son sistematicamente un ~10% cortas; la correccion global de velocidad (~0,90) se aplica por defecto desde `config.json`, pero no es adaptativa por frase.
- Riesgo de alucinacion acustica en entradas fuera de distribucion (siglas, simbolos, texto muy largo) que puede producir pronunciaciones incorrectas o silencios.
- Licencia MIT para codigo y pesos, lo que permite uso comercial; LJSpeech es de dominio publico, pero conviene verificar las condiciones de la voz original si se redistribuye audio generado.
- No dispone de variantes cuantizadas ni de soporte documentado en runtimes de inferencia de alto rendimiento; el despliegue en produccion requiere envolver el codigo de inferencia incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuillBytes/cyclone-mini
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
- Muestras de audio: https://huggingface.co/QuillBytes/cyclone-mini/resolve/main/samples/sample_0.wav (y `sample_1.wav`, `sample_2.wav`, `sample_3.wav` en la misma ruta)
- Codigo de inferencia incluido en el repositorio: `inference.py` en https://huggingface.co/QuillBytes/cyclone-mini
