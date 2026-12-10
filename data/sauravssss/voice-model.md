# sauravssss/voice-model

## Resumen

Voice-model es un sistema de síntesis de voz con clonación de voz (text-to-speech) desarrollado desde cero por el autor independiente sauravssss, orientado específicamente a hindi, hinglish (tanto en escritura latina romanizada como en escritura mixta) e inglés indio. El modelo recibe unos segundos de audio de referencia y una frase de texto, y genera esa frase con la voz de la referencia. Está publicado con licencia MIT y pipeline `text-to-speech` en Hugging Face.

El checkpoint principal de este repositorio es deliberadamente pequeño: 8,6 millones de parámetros, entrenado en una CPU de 4 núcleos durante menos de seis horas (33.153 pasos) sobre 34 horas de audio de cinco hablantes. Su propósito declarado es demostrar el sistema completo de extremo a extremo; el autor indica que el mismo código entrena configuraciones de 70M y 211M en GPU. El repositorio incluye además `gpu_small.pt` (70M parámetros, 140 MB, 39.729 pasos en una Kaggle T4) y cinco grafos ONNX para ejecución en navegador o en cualquier runtime ONNX.

La relevancia del proyecto reside en su enfoque: un modelo minúsculo que supera en tasa de error a XTTS-v2 y F5-Hindi en hinglish y que es el único de los cuatro comparados que corre más rápido que tiempo real en CPU, con una arquitectura de flow matching y un vocoder Vocos preentrenado. El tamaño del repositorio es de 0,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de codificación de texto + búsqueda de alineamiento monótono para duraciones + transformer de flow matching condicionado por vector de estilo + vocoder Vocos |
| Parámetros totales | 8,6M (checkpoint `cpu_small`, stage 0); 70M en `gpu_small.pt`; configuración de 211M mencionada pero no incluida en el repo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el texto largo se divide en frases y se sintetiza por partes) |
| Tipos de cuantización | no disponible (se distribuyen pesos PyTorch y grafos ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | hindi (devanagari), hinglish (romanizado y escritura mixta), inglés indio |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y ONNX (cinco grafos) |

## Arquitectura y entrenamiento

El pipeline normaliza el texto (números, rupias, lakh y crore, horas, abreviaturas), lo divide en caracteres y etiqueta cada palabra como devanagari, inglés o hindi romanizado. Un codificador de texto transformer predice un espectrograma aproximado por carácter; una búsqueda de alineamiento monótono lo convierte en duraciones; después, un transformer de flow matching rellena el espectrograma condicionado por un vector de estilo de la grabación de referencia (y, opcionalmente, continuando desde la propia grabación) para conservar la voz. El vocoder Vocos preentrenado (MIT) convierte el espectrograma en audio a 24 kHz.

El entrenamiento se realizó sobre 34 horas de audio de cinco hablantes provenientes de IndicTTS (TTS Consortium, IIT Madras), con 33.153 pasos en una CPU de 4 núcleos en menos de seis horas para el checkpoint de 8,6M. El hinglish en escritura latina no dispone de corpus de voz, por lo que el modelo lo aprende a partir de transcripciones en hindi reescritas en romanización casual durante el entrenamiento. El diseño se inspira en Matcha-TTS, P-Flow, Voicebox y F5-TTS. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en hindi, hinglish romanizado, hinglish de escritura mixta e inglés indio.
- Clonación de voz a partir de unos segundos de audio de referencia, con conservación del estilo mediante vector de estilo y continuación opcional desde la grabación.
- Normalización de texto específica para el dominio indio: números, rupias, lakh, crore, horas y abreviaturas.
- Etiquetado automático por palabra del script (devanagari, inglés, hindi romanizado).
- Ejecución en navegador mediante los cinco grafos ONNX incluidos (demo en Hugging Face Spaces).
- Inferencia en CPU más rápida que tiempo real (7,3x) para el checkpoint de 8,6M.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de la referencia de voz, ni modo thinking.

## Casos de uso

- Generación de voces para contenido en hinglish: el modelo sintetiza frases mezcladas de hindi romanizado e inglés indio, un caso que XTTS-v2 y F5-Hindi manejan con tasas de error mucho mayores (31% y 79% frente al 22% del modelo), lo que lo hace útil para narración de vídeos y pódcast dirigidos a audiencias indias.
- Prototipado de asistentes de voz en CPU: con 8,6M de parámetros y 7,3x más rápido que tiempo real en 4 núcleos, permite iterar en portátiles sin GPU y desplegar en dispositivos de gama baja.
- Demos web en el navegador: los grafos ONNX permiten ejecutar la síntesis en el dispositivo del usuario dentro de una página, sin enviar audio a servidores, útil para aplicaciones de accesibilidad o aprendizaje de idiomas.
- Investigación y reproducción de pipelines TTS: el código y la receta de entrenamiento están publicados, y el mismo código entrena configuraciones de 70M y 211M, lo que sirve como base para experimentos académicos sobre flow matching y alineamiento monótono.
- Avisos y locuciones automatizadas en hindi e inglés indio: para sistemas de megafonía, lectura de notificaciones o generación de audiolibros de frases cortas, donde la inteligibilidad (8% CER en inglés indio) prima sobre el naturalismo.
- Generación de audio de referencia para pruebas: al ser un modelo pequeño y rápido, puede producir clips de prueba en distintos idiomas y scripts para validar pipelines de ASR o de evaluación de hablantes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor: 40 frases (10 por categoría: hindi, hinglish romanizado, hinglish mixto, inglés indio), cuatro voces de referencia, dos nunca vistas en entrenamiento. Las columnas de idioma son tasas de error de carácter (CER) medidas con Whisper large-v3-turbo sobre la salida (menor es mejor). La similitud es el coseno entre embeddings de hablante ECAPA de salida y referencia (mayor es mejor); como referencia, dos grabaciones reales del mismo hablante promedian 0,71 y dos hablantes distintos 0,15.

| Modelo | Tamaño | Hindi | Hinglish (roman) | Hinglish (mixto) | Inglés indio | Similitud: voces entrenadas | Similitud: voces nuevas | Velocidad vs tiempo real, 4 núcleos CPU |
|---|---|---|---|---|---|---|---|---|
| Voice-model (este proyecto) | 8,6M | 16% | 22% | 24% | 8% | 0,59 | 0,21 | 7,3x más rápido |
| Voice-model gpu_small | 70M | 8% | 22% | 16% | 9% | 0,69 | 0,20 | unas 1,5x más lento |
| F5-Hindi | 151M | 8% | 79% | 47% | 87% | 0,68 | 0,39 | 6,5x más lento |
| Chatterbox Multilingual | 0,5B | 4% | 15% | 10% | 2% | 0,78 | 0,73 | 2,9x más lento |
| XTTS-v2 | 0,47B | 9% | 31% | 40% | 3% | 0,71 | 0,64 | 1,1x más lento |

El autor advierte que 40 frases es un conjunto de prueba pequeño, que un reconocedor automático no equivale a un oyente humano y que los modelos abiertos comparados se diseñaron para hardware mayor que la CPU usada en la medición de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8,6M de parámetros y pesos de 17 MB, la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el checkpoint `gpu_small` (70M) se entrenó en una Kaggle T4, lo que sugiere que una T4 es suficiente para esa configuración.
- Cabe en GPU consumer: sí, cualquier GPU consumer moderna puede ejecutar el modelo; el checkpoint de 8,6M está pensado para CPU.
- Opciones de despliegue: PyTorch mediante el paquete `voicemodel` (instalación desde el repositorio de GitHub), y ONNX Runtime con los cinco grafos incluidos, incluyendo ejecución en navegador.
- Latencia y throughput: el checkpoint de 8,6M es 7,3x más rápido que tiempo real en 4 núcleos de CPU; el de 70M es aproximadamente 1,5x más lento que tiempo real en la misma CPU. No se publican cifras absolutas de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas foco | CER hinglish roman | Similitud voces nuevas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voice-model | 8,6M (y 70M) | hindi, hinglish, inglés indio | 22% | 0,21 | MIT | Hugging Face, GitHub, demo web |
| XTTS-v2 | 0,47B | multilingüe | 31% | 0,64 | no disponible en la información | no disponible en la información |
| F5-Hindi | 151M | hindi | 79% | 0,39 | no disponible en la información | no disponible en la información |
| Chatterbox Multilingual | 0,5B | multilingüe | 15% | 0,73 | no disponible en la información | no disponible en la información |

Voice-model es el más pequeño de los cuatro y el único más rápido que tiempo real en CPU. Chatterbox es mejor en todas las métricas excepto velocidad; los modelos mayores son más claros en hindi e inglés estándar y clonan mejor voces nuevas. En hinglish romanizado, Voice-model supera a XTTS-v2 y F5-Hindi con una fracción de sus parámetros.

## Limitaciones y advertencias

- Solo cinco hablantes de entrenamiento: una voz no vista no se copia fielmente (similitud 0,21 frente a 0,71 de referencia entre grabaciones del mismo hablante).
- El habla es de lectura: no hay control de emoción ni estilo conversacional.
- El texto largo se divide en frases y se sintetiza por partes, lo que puede producir discontinuidades en la prosodia.
- Entrenado con grabaciones de estudio; los clips de referencia con ruido funcionan mal.
- Calidad declarada como inteligible pero no natural en este checkpoint de stage 0.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí existe riesgo de pronunciación incorrecta o artefactos en la síntesis.
- Sesgos: el modelo está limitado a cinco voces y a acentos indios; no se documentan sesgos adicionales.
- Restricciones de licencia: MIT permite uso comercial, pero el autor exige clonar solo voces con permiso y prohíbe su uso para suplantación o engaño.
- Evaluación con solo 40 frases y un reconocedor automático como juez; los resultados deben interpretarse con cautela.
- El checkpoint de 211M se menciona pero no se incluye en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sauravssss/voice-model
- Código y receta de entrenamiento: https://github.com/saurav-shakya/Voice-model
- Web, benchmark e investigación: https://github.com/saurav-shakya/Kantha
- Demo en navegador: https://huggingface.co/spaces/sauravssss/voice-model-demo
- Dataset de referencia: https://huggingface.co/datasets/sauravssss/voice-model-starter
