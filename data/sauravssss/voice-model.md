# sauravssss/voice-model

## Resumen

Voice-model (cpu_small, stage 0) es un sistema de síntesis de voz con clonación de voz desarrollado por sauravssss (saurav-shakya) y publicado en Hugging Face bajo licencia MIT. Resuelve el problema de generar habla en hindi, hinglish (tanto en escritura romana como mixta) e inglés indio a partir de unos segundos de audio de referencia, partiendo de cero y sin depender de modelos comerciales. Es relevante porque demuestra un pipeline completo de TTS con flow matching que funciona en CPU a velocidad superior al tiempo real, algo poco habitual en esta categoría.

Se trata de un checkpoint deliberadamente pequeño: 8,6 millones de parámetros, entrenado en una CPU de cuatro núcleos durante menos de seis horas (33 153 pasos) sobre 34 horas de audio de cinco hablantes. El autor lo presenta como una prueba de concepto del sistema completo, no como un modelo de producción. El mismo código entrena las configuraciones de 70M y 211M en GPU.

La arquitectura combina un encoder de texto tipo transformer, búsqueda de alineamiento monótono para las duraciones, un transformer de flow matching para el espectrograma condicionado por un vector de estilo, y el vocoder preentrenado Vocos (MIT) que produce audio a 24 kHz. Los pesos se distribuyen en PyTorch (cpu_small.pt, 17 MB) y en cinco grafos ONNX para navegador o cualquier runtime ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de texto + alineamiento monótono + flow-matching transformer + vocoder Vocos |
| Parámetros totales | 8,6 M (checkpoint cpu_small) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuyen pesos PyTorch y ONNX sin cuantizar) |
| Idiomas soportados | Hindi (devanagari), hinglish (romano y mixto), inglés indio |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, 17 MB) y ONNX (cinco grafos) |

## Arquitectura y entrenamiento

El pipeline normaliza el texto (números, rupias, lakh y crore, horas, abreviaturas), lo divide en caracteres y etiqueta cada palabra como devanagari, inglés o hindi romanizado. Un encoder de texto transformer predice un espectrograma aproximado por carácter; la búsqueda de alineamiento monótono lo convierte en duraciones; después un transformer de flow matching rellena el espectrograma condicionado por un vector de estilo del audio de referencia (y, opcionalmente, continuando desde la propia grabación) para conservar la voz. El vocoder Vocos preentrenado genera audio final a 24 kHz.

El entrenamiento se realizó sobre 34 horas de habla de cinco hablantes, extraídas de IndicTTS (TTS Consortium, IIT Madras), en una CPU de cuatro núcleos durante menos de seis horas y 33 153 pasos. El hinglish en escritura romana no dispone de corpus de habla, por lo que el modelo lo aprende a partir de transcripciones en hindi reescritas en romano casual durante el entrenamiento. El diseño se inspira en Matcha-TTS, P-Flow, Voicebox y F5-TTS.

## Capacidades

- Generación de voz (text-to-speech) en hindi, hinglish (romano y mixto) e inglés indio.
- Clonación de voz a partir de unos segundos de audio de referencia, con similitud razonable para voces vistas en entrenamiento.
- Normalización de texto específica para el dominio indio: números, rupias, lakh, crore, horas y abreviaturas.
- Etiquetado automático de script por palabra (devanagari, inglés, hindi romanizado).
- Inferencia en CPU más rápida que el tiempo real (7,3x en cuatro núcleos).
- Ejecución en navegador mediante los grafos ONNX y el Space de demostración.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la referencia ni modo de razonamiento.

## Casos de uso

- Pruebas de concepto de clonación de voz en local: permite validar un pipeline completo de TTS con clonación en un portátil sin GPU, usando los pesos ONNX o PyTorch y el paquete `voicemodel`.
- Síntesis de avisos y recordatorios en hinglish: el modelo maneja frases como "Kal subah 10 baje meeting hai" con normalización de horas y números, útil para asistentes de voz orientados al mercado indio.
- Generación de audiolibros o contenido leído en hindi e inglés indio: al dividir el texto en frases y sintetizar por partes, puede procesar documentos largos por lotes en CPU.
- Doblaje y localización de contenido corto: con una muestra de voz de referencia se puede generar una versión hablada de un guion en hindi o hinglish para vídeos y pódcast de baja latencia.
- Investigación y docencia sobre TTS: el repositorio incluye receta de entrenamiento y benchmark, lo que lo convierte en una base reproducible para experimentar con flow matching y alineamiento monótono.
- Demostraciones web sin backend: los cinco grafos ONNX permiten ejecutar la síntesis en el navegador del usuario, útil para demos interactivas o entornos con restricciones de privacidad.
- Prototipado de accesibilidad: lectura en voz alta de texto en hindi e inglés indio en aplicaciones de escritorio o móviles con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor: 40 frases (10 por idioma), cuatro voces de referencia, dos nunca vistas en entrenamiento. Las columnas de idioma son tasas de error de carácter medidas con Whisper large-v3-turbo (menor es mejor). La similitud es el coseno entre embeddings ECAPA de salida y referencia (mayor es mejor; dos grabaciones reales del mismo hablante promedian 0,71 y dos hablantes distintos 0,15).

| Modelo | Tamaño | Hindi | Hinglish (romano) | Hinglish (mixto) | Inglés indio | Similitud voces entrenadas | Similitud voces nuevas | Velocidad vs tiempo real, 4 núcleos CPU |
|---|---|---|---|---|---|---|---|---|
| Voice-model (este proyecto) | 8,6M | 16% | 22% | 24% | 8% | 0,59 | 0,21 | 7,3x más rápido |
| F5-Hindi | 151M | 8% | 79% | 47% | 87% | 0,68 | 0,39 | 6,5x más lento |
| Chatterbox Multilingual | 0,5B | 4% | 15% | 10% | 2% | 0,78 | 0,73 | 2,9x más lento |
| XTTS-v2 | 0,47B | 9% | 31% | 40% | 3% | 0,71 | 0,64 | 1,1x más lento |

## Requisitos de hardware

- Inferencia en CPU: el checkpoint cpu_small está pensado para CPU; el autor reporta 7,3x más rápido que el tiempo real en cuatro núcleos.
- VRAM estimada: no disponible; al ser un modelo de 8,6M de parámetros y 17 MB de pesos, cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras de VRAM.
- GPU recomendadas: no disponibles; el autor indica que las configuraciones de 70M y 211M se entrenan en GPU, pero no detalla modelos concretos.
- Cabe en GPU consumer: sí, por tamaño (17 MB de pesos), aunque no hay datos de latencia en GPU.
- Opciones de despliegue: paquete Python `voicemodel` (PyTorch), runtime ONNX (cinco grafos), navegador mediante el Space de demostración. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de TTS.
- Latencia y throughput: 7,3x más rápido que el tiempo real en cuatro núcleos CPU para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Similitud voces nuevas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voice-model (este proyecto) | 8,6M | Hindi, hinglish, inglés indio | 0,21 | MIT | Hugging Face, PyTorch y ONNX |
| F5-Hindi | 151M | Hindi, hinglish, inglés indio | 0,39 | No disponible en la información | Hugging Face |
| Chatterbox Multilingual | 0,5B | Multilingüe (incluye los evaluados) | 0,73 | No disponible en la información | Hugging Face |
| XTTS-v2 | 0,47B | Multilingüe (incluye los evaluados) | 0,64 | No disponible en la información | Hugging Face |

En hinglish el modelo comete menos errores que XTTS-v2 y F5-Hindi con una fracción de su tamaño, y es el único de los cuatro que corre más rápido que el tiempo real en CPU. Chatterbox es mejor en todas las métricas salvo velocidad; los modelos grandes son más claros en hindi e inglés puros y clonan mucho mejor voces nuevas.

## Limitaciones y advertencias

- Solo cinco hablantes de entrenamiento: una voz no vista no se copia fielmente (similitud 0,21).
- Habla leída únicamente: sin control de emoción ni estilo conversacional.
- El texto largo se divide en frases y se sintetiza por partes, lo que puede introducir inconsistencias en la prosodia.
- Entrenado con grabaciones de estudio; las referencias con ruido funcionan mal.
- El benchmark se basa en 40 frases, un reconocedor automático y modelos abiertos cronometrados en hardware distinto al suyo; los resultados deben interpretarse con cautela.
- Riesgo de alucinación acústica y de pronunciación incorrecta en palabras fuera del dominio de entrenamiento.
- El hinglish romano se aprende de transcripciones reescritas, no de habla real, lo que puede limitar su naturalidad.
- Licencia MIT permite uso comercial, pero el autor exige clonar solo voces con permiso y prohíbe la suplantación o el engaño.
- No dispone de tool calling, agentes ni otras capacidades de los LLM; es exclusivamente un modelo de texto a voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sauravssss/voice-model
- Repositorio de código, receta de entrenamiento y benchmark: https://github.com/saurav-shakya/Voice-model
- Demostración en navegador: https://huggingface.co/spaces/sauravssss/voice-model-demo
- Dataset de referencia: https://huggingface.co/datasets/sauravssss/voice-model-starter
- Vocoder Vocos: https://github.com/charactr-platform/vocos
- IndicTTS (TTS Consortium, IIT Madras): no disponible en la información proporcionada.
