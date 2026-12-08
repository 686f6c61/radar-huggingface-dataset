# NewGame/libritts_codec_train_encodec_libritts

## Resumen

El modelo `NewGame/libritts_codec_train_encodec_libritts` es un codec de audio neuronal entrenado con la receta `egs3/libritts/esp2_codec` del framework ESPnet3. Lo publica el usuario NewGame como un bundle empaquetado de los artefactos de un experimento de entrenamiento, no como un modelo generativo de lenguaje. Su funcion es comprimir y reconstruir senal de voz: convierte audio en codigos discretos y lo vuelve a sintetizar, actuando como un cuello de botella de representacion util para pipelines posteriores.

El modelo pertenece a la clase `ESPnetGANCodecModel` y sigue la estela de EnCodec, con un encoder/decoder convolucional y un cuantizador vectorial residual de 32 niveles y 1024 bins por nivel. Tiene 20.175.980 parametros entrenables (unos 80,7 MB en float32) y opera a 24 kHz, con un unico canal. Es, por tanto, un modelo pequeno y ligero, disenado para integrarse en un sistema mayor de procesamiento de voz mas que para usarse de forma autonoma.

Su relevancia es acotada pero concreta: sirve como pieza de referencia y reproducibilidad para quien quiera inspeccionar o reutilizar un codec entrenado sobre LibriTTS dentro del ecosistema ESPnet3. Las cifras de reconstruccion publicadas (si-SNR de 3,47 dB, SDR de 6,05 dB, UTMOS de 3,99) indican una calidad de resintesis modesta, propia de un codec de baja tasa y de un experimento de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal con encoder/decoder convolucional y cuantizador vectorial residual (RVQ), clase `ESPnetGANCodecModel` |
| Parametros totales | 20.175.980 (80,7 MB en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible (entrenado sobre LibriTTS, corpus de ingles) |
| Licencia | No disponible |
| Formato de pesos | Bundle `model_pack` de ESPnet3 (artefactos de experimento; no se especifica safetensors ni GGUF) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Numero de codebooks | 32 |
| Bins por codebook | 1024 |
| Anchos de banda objetivo | 2, 4, 8, 16 y 32 kbps |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema EnCodec: un encoder convolucional con ratios de submuestreo [8, 5, 4, 2], 32 filtros iniciales, 3 capas residuales, activacion ELU, normalizacion por weight_norm y kernel de 7, que proyecta la forma de onda a una representacion latente. Sobre esa representacion actua un cuantizador vectorial residual con 32 codebooks de 1024 entradas cada uno, inicializado por k-means (50 iteraciones) y con umbral EMA para codigos muertos de 2. El decoder reconstruye la senal con una LSTM de 2 capas y una capa final sin activacion.

El entrenamiento es de tipo GAN, con un discriminador multi-escala STFT de cinco resoluciones (n_fft de 1024, 2048, 512, 256 y 128) y perdidas combinadas: adversaria (MSE), feature matching, mel (80 bandas, rango 6-11) y de reconstruccion. Los pesos de las perdidas son lambda_mel 45,0, lambda_feat_match 2,0, lambda_adv 1,0, lambda_reconstruct 1,0 y lambda_commit 1,0. Se usan dos optimizadores AdamW independientes (generador y discriminador) con lr 3e-4, betas (0,5; 0,9) y un scheduler exponencial con gamma 0,999875. El corpus de entrenamiento es LibriTTS, con splits train y valid, y la seleccion del mejor checkpoint se hace por `valid/mel_loss`.

## Capacidades

- Compresion y reconstruccion de voz: codifica audio en codigos discretos y lo resintetiza, con resampleo interno a 24 kHz y mezcla a mono.
- Cuantizacion residual multi-tasa: soporta anchos de banda objetivo de 2, 4, 8, 16 y 32 kbps mediante el mismo cuantizador.
- Procesamiento de audio de un solo canal: fuerza mono y normaliza la entrada antes de codificar.
- Integracion en pipelines ESPnet3: interfaz `InferenceModel.from_pretrained` que acepta rutas, pares (rate, samples) o arrays.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documentan capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Investigacion en codecs neuronales: sirve como punto de partida reproducible para comparar variantes de EnCodec dentro de ESPnet3, ya que el bundle incluye la configuracion completa del experimento.
- Tokenizacion de voz para modelos posteriores: los codigos discretos generados pueden alimentar modelos de lenguaje de audio o sistemas de TTS, usando el codec como representacion intermedia de baja tasa.
- Reconstruccion y evaluacion de calidad: util para medir si-SNR, SDR, UTMOS y DNSMOS sobre un conjunto de prueba y establecer una linea base frente a otros codecs.
- Preprocesado en pipelines de separacion o mejora de voz: el cuello de botella discreto puede emplearse para reducir ruido o compactar la senal antes de etapas posteriores.
- Prototipado de transmision de voz de baja tasa: con anchos de banda de 2 a 32 kbps, permite experimentar con compresion para escenarios de ancho de banda limitado.
- Docencia y formacion: modelo pequeno (80,7 MB) y con configuracion visible, adecuado para explicar el funcionamiento de un codec GAN y de un cuantizador vectorial residual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test:

| Metrica | Valor |
|---|---|
| ci_sdr | 5,992 |
| dns_overall | 3,115 |
| dns_p808 | 3,771 |
| plcmos | 4,3182 |
| sdr | 6,0536 |
| si_snr | 3,4668 |
| utmos | 3,9874 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en float32, dado el tamano de 80,7 MB de pesos mas los buffers (134,68 MB) y el estado del cuantizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Tambien puede ejecutarse en CPU para inferencia puntual, aunque el throughput sera menor.
- Opciones de despliegue: la via documentada es la API de ESPnet3 (`InferenceModel.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codec de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia | Codebooks | Anchos de banda | Licencia |
|---|---|---|---|---|---|
| NewGame/libritts_codec_train_encodec_libritts | 20,2 M | 24 kHz | 32 | 2-32 kbps | No disponible |
| EnCodec (Meta) | No disponible en la informacion | 24/48 kHz | Configurable | 1,5-24 kbps | No disponible en la informacion |
| SoundStream (Google) | No disponible en la informacion | 24 kHz | Configurable | 3-18 kbps | No disponible en la informacion |
| DAC (Descript) | No disponible en la informacion | 24/44,1 kHz | Configurable | Variable | No disponible en la informacion |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de los modelos de referencia no se han verificado en esta ficha.

## Limitaciones y advertencias

- Calidad de reconstruccion limitada: si-SNR de 3,47 dB y SDR de 6,05 dB son valores bajos para un codec de produccion, lo que sugiere artefactos audibles en la resintesis.
- Entrenado unicamente sobre LibriTTS, corpus de habla leida en ingles; el comportamiento sobre otros idiomas, acentos o audio musical no esta documentado.
- Fuerza mono y resamplea a 24 kHz, por lo que descarta informacion estereo y de alta frecuencia.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Riesgo de sobreajuste al dominio de LibriTTS y de degradacion en condiciones acusticas distintas (ruido, reverberacion, microfonos lejanos).
- El repositorio es un bundle de experimento, no un modelo mantenido con versionado semantico; la API de ESPnet3 puede cambiar.
- No se documentan sesgos especificos, pero al derivar de un corpus de habla leida en ingles puede heredar sesgos de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/NewGame/libritts_codec_train_encodec_libritts
- Repositorio de origen del codigo: https://github.com/NewGamezzz/espnet
- ESPnet (framework): https://github.com/espnet/espnet
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
