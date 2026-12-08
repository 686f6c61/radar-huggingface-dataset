# sulabhkatiyar/indic-tiny-tts-marathi

## Resumen

Indic Tiny TTS Marathi es un modelo de síntesis de voz (text-to-speech) específico para el idioma maratí, desarrollado por el autor independiente sulabhkatiyar como parte de la colección INDIC TINY TTS MODELS, que agrupa doce modelos pequeños, uno por idioma, para once lenguas de la India y el inglés indio. El modelo convierte texto en escritura devanagari en audio de 24 kHz y ofrece dos voces, una femenina y otra masculina, con un tamaño reducido que lo hace apto para inferencia en CPU sin GPU.

La relevancia del modelo reside en su relación entre calidad y eficiencia: con un tamaño declarado de 22,5 millones de parámetros en la model card (frente a los 8.935.049 parámetros reales registrados en los pesos safetensors) logra una tasa de error de caracteres (CER) de 1,79 % en frases de noticias de FLORES-200, inferior a la de otros cuatro modelos abiertos de maratí y comparable a la de modelos hasta 42 veces más grandes, como indic-parler-tts. Se ejecuta 38 veces más rápido que el tiempo real en un solo hilo de CPU Apple M1 y 7 veces en un hilo de CPU x86.

El modelo se distribuye con pesos en safetensors y ONNX, lo que facilita su despliegue en dispositivos y entornos sin acelerador hardware. Está pensado para aplicaciones de lectura en voz alta, accesibilidad y asistentes de voz en maratí donde el coste computacional y la latencia son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS tipo VITS, inferido por comparación con la familia de modelos citados; no confirmado en la model card) |
| Parametros totales | 8.935.049 (safetensors); la model card declara 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | maratí (mr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Por el contexto de la colección y las comparaciones con modelos de la familia VITS (vits_rasa_13, SYSPIN/vits_Marathi, piper-voices, mms-tts), es plausible que se trate de una arquitectura TTS de tipo VITS o similar, pero este dato no se confirma explícitamente y debe considerarse no disponible. El modelo genera audio a 24 kHz y lee texto en escritura devanagari.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que combina dos fuentes: la voz femenina procede de AI4Bharat Rasa (derivada del corpus completo sulabhkatiyar/indic-tts-multilingual-prepared) y la voz masculina del corpus LIMMITS / SYSPIN. También se citan los datasets ai4bharat/Rasa y iAkashPaul/limmits-2024. No se especifica el número de tokens, horas de audio ni si hubo etapas de RLHF o ajuste fino preferencial, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Síntesis de voz a partir de texto en escritura devanagari para el idioma maratí.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Generación de audio a 24 kHz.
- Inferencia en CPU sin necesidad de GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecución en dispositivos de bajos recursos (on-device), gracias a su tamaño reducido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; el modelo es exclusivamente TTS.

## Casos de uso

- Lectura en voz alta de noticias y artículos en maratí: el modelo maneja frases de estilo periodístico con una CER de 1,79 % en FLORES-200, lo que lo hace adecuado para convertir titulares y párrafos en audio con calidad aceptable.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones móviles, permite narrar contenido en maratí en tiempo real incluso en dispositivos sin GPU, gracias a su velocidad de 38× tiempo real en CPU M1.
- Asistentes de voz embebidos: su tamaño reducido y su formato ONNX permiten desplegarlo en dispositivos de borde (edge) para respuestas habladas en maratí sin depender de la nube.
- Audiolibros y contenido educativo: la disponibilidad de dos voces permite generar narraciones con alternancia de género para materiales didácticos o cuentos.
- Sistemas de anuncios públicos y transporte: generación de avisos pregrabados o dinámicos en maratí para estaciones, aeropuertos o servicios municipales, donde la latencia baja y la inferencia en CPU son requisitos.
- Pruebas de concepto multilingües: al formar parte de una colección de doce modelos con la misma interfaz, facilita la creación de prototipos de TTS para varios idiomas indios con un coste de integración mínimo.

## Benchmarks y rendimiento

Resultados publicados en la model card. CER = tasa de error de caracteres, menor es mejor.

Frases de noticias FLORES-200 (100 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 1,79 | — |
| ai4bharat/IndicF5 | 350,6 M | 1,40 | mejor |
| Indic-TTS (mr.zip) | 65,6 M | 1,54 | igual |
| ai4bharat/vits_rasa_13 | 31,3 M | 1,99 | igual |
| ai4bharat/indic-parler-tts | 937,8 M | 2,37 | igual |
| SYSPIN/vits_Marathi (F+M) | 29,1 M | 2,48 | peor |
| piper-voices (mr_IN-google-medium) | 19,2 M | 3,44 | peor |
| facebook/mms-tts-mar | 29,1 M | 5,41 | peor |
| VITS-OpenBible-Marathi | 29,1 M | 9,37 | peor |

Frases de test reservadas (300 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 4,04 | — |
| Indic-TTS (mr.zip) | 65,6 M | 6,94 | peor |
| piper-voices (mr_IN-google-medium) | 19,2 M | 8,45 | peor |
| facebook/mms-tts-mar | 29,1 M | 12,81 | peor |
| ai4bharat/vits_rasa_13 | 31,3 M | 3,83 | igual |
| SYSPIN/vits_Marathi (F+M) | 29,1 M | 6,28 | peor |

Comparación con modelos mayores en las mismas frases reservadas: misma tasa de error que ai4bharat/indic-parler-tts con 1/42 del tamaño y aproximadamente 113× más rápido en T4; misma tasa de error que ai4bharat/IndicF5 con 1/16 del tamaño y aproximadamente 150× más rápido en T4.

Velocidad:

| Hardware | Configuracion | Mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para ejecutarse en CPU y no requiere GPU.
- GPU recomendadas: NVIDIA T4 es suficiente para inferencia acelerada (62× tiempo real); no se requieren A100 ni H100.
- Cabe en cualquier GPU de consumo e incluso en CPU de un solo hilo; no se necesita GPU dedicada.
- Opciones de despliegue: PyTorch y ONNX Runtime, según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo de CPU x86 y 0,026 en CPU M1; 0,016 en T4. El modelo sintetiza 30 frases de evaluación en menos tiempo que su propia duración de audio en todos los casos probados.
- Tamaño del repositorio: 0,2 GB, lo que facilita su distribución y almacenamiento en dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | CER FLORES-200, % | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Este modelo | 22,5 M | 1,79 | CC BY 4.0 | Hugging Face, ONNX y safetensors |
| ai4bharat/IndicF5 | 350,6 M | 1,40 | no disponible | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | 2,37 | no disponible | Hugging Face |
| piper-voices (mr_IN-google-medium) | 19,2 M | 3,44 | no disponible | Hugging Face / rhasspy |
| facebook/mms-tts-mar | 29,1 M | 5,41 | no disponible | Hugging Face |

El modelo destaca por ofrecer una calidad competitiva con un tamaño mucho menor que IndicF5 e indic-parler-tts, a costa de una CER ligeramente superior a IndicF5 en FLORES-200. Frente a piper-voices y mms-tts-mar, mejora claramente la precisión con un tamaño comparable. La licencia CC BY 4.0 es permisiva para uso comercial con atribución, aunque no se detallan las licencias de los modelos comparados.

## Limitaciones y advertencias

- Solo soporta maratí (código mr); no es multilingüe y no procesa otros idiomas indios.
- Requiere texto en escritura devanagari; no se documenta normalización de texto ni manejo de números, abreviaturas o caracteres latinos.
- Riesgo de errores de pronunciación en palabras fuera del dominio de entrenamiento (noticias y corpus Rasa/LIMMITS); la CER en frases reservadas sube al 4,04 %, más del doble que en FLORES-200.
- No se documentan sesgos de género, dialecto o prosodia; la model card no incluye análisis de sesgos.
- No se especifican restricciones adicionales de la licencia CC BY 4.0 más allá de la atribución; es apta para uso comercial con crédito al autor.
- La model card declara 22,5 M de parámetros, pero los pesos safetensors contienen 8.935.049 parámetros; conviene verificar el dato antes de dimensionar recursos.
- No hay información sobre el proceso de entrenamiento (horas de audio, epochs, técnica de alineación), lo que limita la reproducibilidad.
- El modelo tiene 0 likes y 541 descargas en el momento de la consulta, por lo que la validación por parte de la comunidad es aún escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi
- Colección INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingüe preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset LIMMITS 2024: https://huggingface.co/datasets/iAkashPaul/limmits-2024
- Muestras de audio: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/samples/female_1.wav y https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/samples/female_2.wav
- Gráficas de benchmarks: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/assets/bench_flores.png, https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/assets/bench_rasa.png y https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi/resolve/main/assets/bench_big.png
