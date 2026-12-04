# sulabhkatiyar/indic-tiny-tts-marathi

## Resumen

Indic Tiny TTS: Marathi es un modelo de síntesis de voz (text-to-speech) para maratí, desarrollado por el usuario independiente sulabhkatiyar y publicado en Hugging Face dentro de la colección Indic Tiny TTS Models, que agrupa doce modelos pequeños, uno por idioma, para once lenguas de la India y para inglés indio. El modelo convierte texto en escritura devanagari en audio de 24 kHz y ofrece dos voces, femenina y masculina, con un tamaño de repositorio de solo 0,2 GB y 8,9 millones de parámetros reales según el archivo safetensors (la model card cita 22,5 millones de parámetros, cifra que no coincide con el recuento del tensor almacenado).

Su relevancia radica en la relación entre calidad y coste computacional: según la model card, obtiene una tasa de error de caracteres (CER) del 1,79 % en 100 frases de noticias de FLORES-200, mejor que cuatro modelos abiertos de maratí comparados y estadísticamente equivalente a tres modelos de mayor tamaño, incluido indic-parler-tts (937,8 M de parámetros). Está pensado para inferencia en CPU y despliegue en dispositivo (on-device), con pesos en safetensors y ONNX, y funciona con PyTorch o con ONNX Runtime sin necesidad de GPU.

El modelo se distribuye bajo licencia CC BY 4.0 y está entrenado sobre los conjuntos de datos indic-tts-mini-24k, indic-tts-multilingual-prepared, ai4bharat/Rasa y iAkashPaul/limmits-2024. Es una opción realista para aplicaciones de lectura en voz alta, accesibilidad y asistentes de voz en maratí donde el presupuesto de cómputo o el despliegue en servidor sin GPU son restricciones principales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; la model card no especifica la arquitectura interna) |
| Parámetros totales | 8.935.049 según safetensors; la model card indica 22,5 M (discrepancia no aclarada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz, no de contexto largo) |
| Tipos de cuantización | no disponible (se distribuyen pesos safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | maratí (mr), escritura devanagari |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors y ONNX |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces | femenina y masculina (`voice="female"` / `voice="male"`) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (no se especifica si es un transformer basado en VITS, un modelo acústico con vocoder integrado u otra variante). Lo que sí se documenta es el pipeline: síntesis de texto a voz a 24 kHz con dos voces diferenciadas, entrada en escritura devanagari y salida de audio, con pesos exportados tanto a safetensors como a ONNX para permitir inferencia en PyTorch y en ONNX Runtime.

El entrenamiento se realizó sobre el conjunto sulabhkatiyar/indic-tts-mini-24k, que a su vez deriva de sulabhkatiyar/indic-tts-multilingual-prepared. La voz femenina procede del corpus AI4Bharat Rasa y la voz masculina del corpus LIMMITS / SYSPIN. No se indica en la información disponible el número de tokens ni de horas de audio, la composición exacta del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (poco habituales en TTS). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; la contribución principal es la reducción de tamaño manteniendo una calidad competitiva en CER.

## Capacidades

- Síntesis de voz en maratí a partir de texto en escritura devanagari, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina y masculina.
- Inferencia en CPU sin GPU, con soporte de PyTorch y ONNX Runtime.
- Ejecución en dispositivo (on-device): el tamaño del repositorio (0,2 GB) permite empaquetarlo en aplicaciones locales.
- Rendimiento en tiempo real: factor de tiempo real de 0,136 en CPU x86 de un hilo (7× más rápido que tiempo real), 0,026 en Apple M1 (38×) y 0,016 en GPU T4 (62×).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es exclusivamente un modelo de texto a voz.
- Capacidad multilingüe limitada al maratí; no se indica soporte de otros idiomas.

## Casos de uso

- Lectura de noticias y artículos en voz alta: el modelo sintetiza frases de dominio periodístico con un CER del 1,79 % en FLORES-200, por lo que es adecuado para servicios de audio-noticias en maratí con calidad de pronunciación alta.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en CPU a 7× tiempo real en un solo hilo x86, puede integrarse en lectores de pantalla o dispositivos de bajo consumo que conviertan texto devanagari en voz sin depender de la nube.
- Asistentes de voz embebidos: el tamaño de 0,2 GB y la exportación ONNX permiten desplegarlo en aplicaciones móviles o dispositivos edge para respuestas habladas en maratí.
- Audiolibros y contenido educativo: las dos voces (femenina y masculina) permiten narrar materiales didácticos o cuentos con alternancia de locutores, con generación por lotes en servidores sin GPU.
- Atención al cliente telefónica automatizada: la baja latencia (factor 0,016 en T4, 62× tiempo real) hace viable la síntesis en tiempo real dentro de flujos IVR en maratí, aunque la calidad en dominios conversacionales no está evaluada en la model card.
- Preproducción de doblaje y prototipado: sirve para generar pistas de voz temporales en maratí antes de contratar locución humana, gracias a su velocidad de generación y a su licencia CC BY 4.0 que permite uso comercial con atribución.
- Investigación en TTS de bajos recursos: como modelo pequeño y abierto con benchmarks publicados frente a otros modelos de maratí, es una línea base útil para experimentos de destilación o comparación de arquitecturas.

## Benchmarks y rendimiento

Resultados de la model card. CER = tasa de error de caracteres, menor es mejor.

FLORES-200, 100 frases de noticias:

| Modelo | Tamaño | CER (%) | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 1,79 | — |
| ai4bharat/IndicF5 | 350,6 M | 1,40 | mejor el suyo |
| Indic-TTS (mr.zip) | 65,6 M | 1,54 | equivalente |
| ai4bharat/vits_rasa_13 | 31,3 M | 1,99 | equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 2,37 | equivalente |
| SYSPIN vits Marathi (fem.+masc.) | 29,1 M | 2,48 | mejor el nuestro |
| piper-voices (mr_IN-google-medium) | 19,2 M | 3,44 | mejor el nuestro |
| facebook/mms-tts-mar | 29,1 M | 5,41 | mejor el nuestro |
| VITS-OpenBible-Marathi | 29,1 M | 9,37 | mejor el nuestro |

Frases de test reservadas, 300 frases:

| Modelo | Tamaño | CER (%) | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 4,04 | — |
| Indic-TTS (mr.zip) | 65,6 M | 6,94 | mejor el nuestro |
| piper-voices (mr_IN-google-medium) | 19,2 M | 8,45 | mejor el nuestro |
| facebook/mms-tts-mar | 29,1 M | 12,81 | mejor el nuestro |
| ai4bharat/vits_rasa_13 | 31,3 M | 3,83 | equivalente |
| SYSPIN vits Marathi (fem.+masc.) | 29,1 M | 6,28 | mejor el nuestro |

Comparación con modelos mayores en las mismas frases reservadas: mismo CER que indic-parler-tts con 1/42 del tamaño y unas 113× más rápido en T4; mismo CER que IndicF5 con 1/16 del tamaño y unas 150× más rápido en T4.

Velocidad:

| Hardware | Configuración | Veces más rápido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1 (portátil), CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

## Requisitos de hardware

- VRAM: no requiere GPU; en CPU basta con memoria RAM del orden de unos cientos de MB dado el tamaño del repositorio (0,2 GB) y los 8,9 M de parámetros del safetensors.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM sirve; la model card reporta resultados en NVIDIA T4 (62× tiempo real). GPU de gama alta como A100 o H100 no aportan ventaja significativa para este tamaño.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque su diseño está orientado a CPU.
- CPU: funciona en un solo hilo tanto en x86 (7× tiempo real) como en Apple M1 (38× tiempo real).
- Opciones de despliegue: PyTorch y ONNX Runtime según la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: factor de tiempo real de 0,136 en CPU x86 de un hilo, 0,026 en M1 y 0,016 en T4, medido sobre 30 frases reservadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | CER FLORES-200 (%) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 22,5 M (card) / 8,9 M (safetensors) | maratí | 1,79 | CC BY 4.0 | Hugging Face, safetensors y ONNX |
| ai4bharat/IndicF5 | 350,6 M | varias lenguas indias | 1,40 | no disponible en la información | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | varias lenguas indias | 2,37 | no disponible en la información | Hugging Face |
| piper-voices (mr_IN-google-medium) | 19,2 M | maratí | 3,44 | no disponible en la información | rhasspy/piper-voices |
| facebook/mms-tts-mar | 29,1 M | maratí | 5,41 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo soporta maratí en escritura devanagari; no se documenta manejo de texto latino, transliteración ni otros idiomas.
- La model card no detalla sesgos de género, dialecto o registro; las dos voces proceden de corpus concretos (Rasa para la femenina, LIMMITS/SYSPIN para la masculina), lo que puede limitar la variedad de acentos y estilos.
- Riesgo de errores de pronunciación en nombres propios, siglas, números y palabras fuera del dominio de entrenamiento; el CER en frases reservadas (4,04 %) es más del doble que en noticias (1,79 %), lo que indica sensibilidad al dominio.
- Discrepancia entre los parámetros declarados en la model card (22,5 M) y los del safetensors (8,9 M); conviene verificar el artefacto antes de integrarlo en producción.
- Licencia CC BY 4.0: permite uso comercial con atribución al autor; no se documentan restricciones adicionales, pero debe conservarse la atribución.
- No se documentan cuantizaciones oficiales ni pipelines de despliegue en servidores de inferencia; la integración con ONNX Runtime debe validarse por el usuario.
- El campo `inference: false` de la model card indica que la inferencia alojada en Hugging Face no está habilitada; hay que ejecutar el modelo localmente.
- No hay resultados publicados de evaluación perceptual (MOS) ni de naturalidad en la información disponible; la evaluación se limita a CER mediante reconocimiento automático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingüe preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset LIMMITS 2024: https://huggingface.co/datasets/iAkashPaul/limmits-2024
- Gráfico de benchmark FLORES-200: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/assets/bench_flores.png
- Gráfico de benchmark en frases reservadas: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/assets/bench_rasa.png
- Gráfico comparativo con modelos mayores: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/assets/bench_big.png
- Muestras de audio (voz femenina): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/samples/female_1.wav y https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/samples/female_2.wav
