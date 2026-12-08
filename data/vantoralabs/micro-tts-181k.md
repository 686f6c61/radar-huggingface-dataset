# VantoraLabs/micro-tts-181k

## Resumen

Vocetta 181K es un sistema completo de síntesis de voz (text-to-speech) en inglés desarrollado por VantoraLabs que, con tan solo 181.189 parámetros, es capaz de generar audio inteligible a 24 kHz en tiempo real sobre CPU. Se compone de tres redes neuronales minúsculas (un predictor de duraciones, un modelo acústico y un decodificador de mel a forma de onda) más un front-end de grafema-a-fonema basado en diccionario. El modelo se distribuye con licencia MIT tanto para pesos como para el runtime.

La relevancia de este modelo radica en su extrema eficiencia: demuestra que es posible construir un pipeline TTS funcional mediante destilación de un profesor más grande (Kokoro-82M) sin sacrificar inteligibilidad en dominios acotados. Con un WER de 0.007 sobre un conjunto de evaluación con plantillas y una velocidad de aproximadamente 135 veces tiempo real en CPU, se posiciona como una opción viable para despliegues en dispositivos de bajos recursos, sistemas embebidos o aplicaciones donde el coste computacional es crítico.

No obstante, el propio autor marca esta versión como obsoleta y recomienda migrar a Vocetta2-147k, que según la model card mejora 0.45 puntos de SCOREQ con 34.000 parámetros menos. La naturalidad del modelo es limitada (SCOREQ 1.03, UTMOS 1.33, DNSMOS-OVRL 2.57), lo que lo aleja de sistemas TTS neuronales de gran escala en términos de prosodia y expresividad, pero lo mantiene competitivo en escenarios donde prima la inteligibilidad y el coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres redes convolucionales 1D (predictor de duraciones, modelo acústico, decodificador ConvNeXt1D) + G2P basado en diccionario con fallback neuronal |
| Parametros totales | 181.189 (duración 13.864 + acústico 65.299 + decodificador 102.026) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de fonemas por utterance, sin ventana declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (runtime y pesos); datos G2P incluidos bajo Apache-2.0 |
| Formato de pesos | safetensors (repositorio PyTorch); ficheros .pt individuales por etapa (duration.pt, acoustic.pt, decoder.pt) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro etapas secuenciales. Primero, un front-end G2P basado en diccionario (con diccionarios gold y silver incluidos) convierte texto en fonemas IPA mapeados a un vocabulario congelado de 62 símbolos; las palabras no encontradas pasan por un pequeño modelo neuronal de respaldo. Todo el G2P funciona solo con NumPy, sin espeak ni acceso a red. Después, un predictor de duraciones de 3 capas convolucionales 1D con bloques residuales estima cuántos frames de mel ocupa cada fonema, usando log-duraciones exponenciadas y redondeadas con un mínimo de un frame por fonema. El modelo acústico, el mayor de los tres, embebe los ids de fonemas, los refina con convoluciones de contexto, los expande a la rejilla de frames repitiendo cada fonema según su duración predicha y aplica una segunda pila de convoluciones para proyectar a 100 bandas mel. Finalmente, el decodificador ConvNeXt1D (convolución depthwise, LayerNorm, dos capas pointwise con GELU y residual) transforma el mel en un espectro complejo de 513 bins que la iSTFT convierte en audio; la cabeza de magnitud es exponencial con el bin 0 y el de Nyquist anulados, y un filtro DC-blocking elimina el offset restante. El decodificador recibe una entrada de ruido de 4 canales, aunque en inferencia el mejor resultado se obtiene con ruido cero.

El entrenamiento es íntegramente por destilación desde un profesor TTS mayor (Kokoro-82M en el script de referencia). La etapa 0 genera un pack de datos con ids de fonemas, audio del profesor, duraciones por fonema y mel spectrograms (100 bandas, n_fft 1024, hop 256), un `.npz` por línea. El estudiante de duraciones se entrena con smooth-L1 sobre log-duraciones más un término de longitud total (peso 0.35), learning rate 2e-3 con AdamW, unas 4.000 iteraciones a batch 32 (~10 minutos). El estudiante acústico usa L1 más convergencia espectral, con un crítico PatchGAN opcional sobre el mel (hinge loss, weight 0.1 desde el paso 1000) para evitar el sobresuavizado temporal; learning rate 2e-3, unas 50.000 iteraciones a batch 8. El decodificador no se entrena desde cero: se inicializa recortando los primeros N canales del decodificador de un vocoder preentrenado (Vocos: backbone de 512 dimensiones, 4 bloques ConvNeXt, pw 1536) y se recupera con fine-tuning sobre mels del profesor usando L1 de forma de onda, pérdida espectral multirresolución y loudness matching (~20.000 iteraciones a batch 4).

## Capacidades

- Síntesis de voz en inglés a 24 kHz mono a partir de texto, con pipeline completo texto → fonemas → duraciones → mel → forma de onda.
- Generación de audio en tiempo real sobre CPU, con un factor de velocidad de aproximadamente 135x tiempo real.
- Front-end G2P autónomo basado en diccionario con fallback neuronal, sin dependencias de espeak ni acceso a red.
- Inteligibilidad alta en dominios acotados: WER 0.007 sobre el conjunto de evaluación con plantillas (119 de 128 frases exactas).
- Orientación a lectura de texto tipo audiolibro (tag "audiobook") y frases de estilo hablado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No dispone de modo thinking ni etiquetas think.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Lectura de audiolibros y contenido largo en inglés: el modelo está etiquetado explícitamente para audiolibros y puede procesar texto por utterances, generando audio a 24 kHz con una velocidad de ~135x tiempo real en CPU, lo que permite renderizar horas de texto en minutos sin GPU.
- Sistemas embebidos y dispositivos de bajos recursos: con 181.189 parámetros y ejecución en CPU, cabe en entornos con memoria y cómputo muy limitados, como routers, Raspberry Pi o microcontroladores de gama alta, donde un TTS neuronal convencional no sería viable.
- Asistentes de voz offline en aplicaciones de escritorio: al no requerir acceso a red ni espeak, el pipeline completo puede empaquetarse en una aplicación local que sintetice respuestas sin conexión.
- Generación de avisos y notificaciones pregrabadas dinámicamente: para mensajes con plantilla (confirmaciones, recordatorios, alertas) donde la inteligibilidad es prioritaria y la naturalidad no es crítica, el WER de 0.007 en el conjunto con plantillas lo hace adecuado.
- Pruebas de concepto y prototipado de pipelines TTS: al ser un sistema completo y minúsculo, sirve como referencia educativa para estudiar destilación de TTS, diseño de decodificadores mel-a-onda y front-ends G2P sin grandes recursos de entrenamiento.
- Síntesis de voz en aplicaciones de accesibilidad con hardware modesto: lectura de texto en pantalla para usuarios con discapacidad visual en equipos sin GPU, donde el coste energético y la latencia importan.
- Generación de datasets de audio sintético a gran escala: la velocidad en CPU permite producir corpus de voz etiquetados para entrenar otros modelos o para aumentación de datos en dominios con vocabulario controlado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| WER | 0.007 (119/128 frases exactas) | Conjunto con plantillas (templated eval set) |
| SCOREQ | 1.03 | Conjunto diverso de 24 frases |
| UTMOS | 1.33 | Conjunto diverso de 24 frases |
| DNSMOS-OVRL | 2.57 | Conjunto diverso de 24 frases |
| Velocidad CPU | ~135x tiempo real | Inferencia en CPU |
| Velocidad GPU | ~85x tiempo real (RTF 0.0074) | GPU económica de 2014 |

No se han publicado resultados comparativos frente a otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (181.189 parámetros, menos de 1 MB de pesos en FP32); el repositorio ocupa 0.0 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU en tiempo real. En GPU, una tarjeta económica de 2014 ya alcanza ~85x tiempo real.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1050, etc.) y también en CPU sin aceleración.
- Opciones de despliegue: PyTorch nativo (librería declarada: pytorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo TTS convolucional de este tamaño.
- Latencia y throughput: ~135x tiempo real en CPU y ~85x en GPU económica de 2014 (RTF 0.0074); el autor no proporciona cifras de latencia por utterance.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Vocetta 181K | 181.189 | no disponible | inglés | MIT | Pipeline completo TTS en CPU, destilado de Kokoro-82M; versión marcada como obsoleta por el autor |
| Vocetta2-147k | 147.000 (aprox., según model card) | no disponible | inglés | no disponible en la informacion proporcionada | Sucesor recomendado por el autor; +0.45 SCOREQ con 34k parámetros menos |
| Kokoro-82M | 82 millones | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Profesor usado en la destilación según los scripts de entrenamiento |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Versión obsoleta: el propio autor recomienda usar Vocetta2-147k, que mejora la naturalidad (SCOREQ) con menos parámetros.
- Naturalidad limitada: SCOREQ 1.03, UTMOS 1.33 y DNSMOS-OVRL 2.57 sobre 24 frases diversas indican prosodia y expresividad lejos de sistemas TTS de gran escala.
- Inteligibilidad medida en un conjunto con plantillas; el WER en texto libre, dominios abiertos o vocabulario no visto puede ser sustancialmente peor.
- Solo inglés: no se declaran otros idiomas ni capacidades multilingües.
- Riesgo de alucinación acústica: al ser un modelo generativo destilado, puede producir artefactos, ruido o pronunciaciones incorrectas en palabras fuera de los diccionarios G2P.
- Dependencia de diccionarios G2P: las palabras no cubiertas pasan por un fallback neuronal pequeño, lo que puede degradar la pronunciación en nombres propios, tecnicismos y neologismos.
- El decodificador está inicializado desde un vocoder preentrenado (Vocos) y ajustado; puede heredar sesgos o artefactos de ese modelo base.
- En inferencia, el ruido cero es la mejor opción según el autor; usar la entrada de ruido puede empeorar la calidad.
- Licencia MIT para pesos y runtime, pero los datos G2P incluidos son Apache-2.0; verificar el cumplimiento de ambas licencias en uso comercial.
- Sin datos publicados sobre sesgos demográficos, acentos o variedades del inglés; se desconoce su comportamiento fuera del inglés estándar.
- No apto para clonación de voz ni control de estilo: no se documentan capacidades de voice cloning, emoción ni prosodia controlable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VantoraLabs/micro-tts-181k
- Sucesor recomendado: https://huggingface.co/VantoraLabs/Vocetta2-147k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
