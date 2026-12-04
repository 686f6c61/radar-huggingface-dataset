# oddadmix/tiny-voca-urdu

## Resumen

tiny-voca-urdu es un modelo de síntesis de voz (text-to-speech) para urdu desarrollado por el usuario oddadmix. Se trata de un modelo muy compacto, con 4.535.179 parámetros, entrenado desde cero sin pesos preentrenados sobre el conjunto de datos oddadmix/tiny-voca-urdu-dataset, que contiene 151 horas de audio sintético tras los controles de alineamiento. Genera audio a 24 kHz directamente en CPU y ofrece dos voces: masculina (ur_male) y femenina (ur_female).

El modelo se apoya en la arquitectura y el código de entrenamiento de tiny-voca, creado por Muhammed Nazeem bajo licencia Apache-2.0. Su front-end procesa texto urdu convencional: escribe números en palabras con escalas sudasiáticas (ہزار، لاکھ، کروڑ، ارب) y años del estilo انیس سو پچانوے, unifica las formas de letras árabes y urdu, y obtiene la pronunciación y el acento léxico del motor de urdu de eSpeak NG, mapeado a un inventario de 53 fonemas que incluye oclusivas aspiradas, retroflejas y vocales nasales.

Su relevancia actual reside en la combinación de tamano mínimo (el repositorio ocupa 0,1 GB), inferencia en CPU sin GPU y una calidad medida mediante transcripción con Whisper large-v3: tasas de error de palabra del 11,6-15,2 % en test, inferiores a las de las grabaciones de referencia transcritas del mismo modo (15,8-18,9 %). Es un modelo de nicho para urdu, con licencia permisiva y un coste de despliegue prácticamente nulo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca (arquitectura y código de entrenamiento de n4ze3m/tiny-voca) |
| Parámetros totales | 4.535.179 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto frase a frase, sin límite declarado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y checkpoint PyTorch (tiny-voca-urdu.pt) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, un diseno de TTS compacto cuyo código de inferencia y front-end se incluye en el repositorio bajo code/tiny_voca/ (con los módulos text.py y ur_normalize.py). Se entrenó desde cero, sin inicialización a partir de pesos preentrenados, sobre el dataset oddadmix/tiny-voca-urdu-dataset, compuesto por 151 horas de voz sintética tras las comprobaciones de alineamiento. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su carácter sintético y multi-hablante (dos voces).

El front-end constituye la innovación técnica principal: normaliza el texto urdu (números en palabras con escalas sudasiáticas, unificación de formas de letras árabes y urdu), delega la pronunciación y el acento léxico en la voz de urdu de eSpeak NG (GPL-3.0, cargada mediante el paquete espeakng-loader) y la mapea a un inventario de 53 fonemas urdu con oclusivas aspiradas, retroflejas y vocales nasales. El checkpoint incluye una huella del front-end y una calibración de duración (teléfono +0,03, pausa +0,00). La inferencia produce audio a 24 kHz en CPU y la función speak_text acepta los parámetros speed, pitch_shift y seed, procesando el texto frase a frase. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Síntesis de voz en urdu a 24 kHz a partir de texto en escritura árabe-urdu.
- Dos voces seleccionables: masculina (ur_male) y femenina (ur_female).
- Normalización de texto: expansión de números en palabras (ہزار، لاکھ، کروڑ، ارب) y de años (por ejemplo, انیس سو پچانوے).
- Unificación de formas de letras árabes y urdu antes de la fonemización.
- Fonemización y asignación de acento léxico mediante la voz de urdu de eSpeak NG, sobre un inventario de 53 fonemas.
- Control de velocidad (speed, con 1.0 como valor normal), desplazamiento de tono (pitch_shift) y semilla (seed).
- Procesamiento de texto de cualquier longitud, frase a frase.
- Inferencia en CPU, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de TTS.

## Casos de uso

- Audiolibros y lectura de prensa en urdu: el modelo procesa texto de cualquier longitud frase a frase, por lo que puede narrar artículos o capítulos completos con una de las dos voces y ajustar la velocidad de lectura con el parámetro speed.
- Sistemas de respuesta de voz interactiva (IVR) en urdu: al ejecutarse en CPU y generar audio a 24 kHz con baja huella de memoria, puede integrarse en servidores modestos para mensajes de confirmación de pedidos, avisos de estado o menús telefónicos.
- Accesibilidad para personas con discapacidad visual: conversión de contenido web o documentos en urdu a voz, con la ventaja de que el front-end expande correctamente cifras y años que de otro modo se leerían mal.
- Locuciones para vídeo y contenido educativo: generación de narraciones en urdu con dos voces distintas (masculina y femenina) para materiales didácticos, con control de tono mediante pitch_shift.
- Prototipado de asistentes conversacionales en urdu: al ser un modelo de 4,5 M de parámetros y 0,1 GB, permite iterar rápidamente en la cadena texto-a-voz de un asistente sin coste de GPU.
- Generación de avisos y notificaciones automatizadas: mensajes breves de recordatorio, alertas o confirmaciones en urdu generados bajo demanda en el propio servidor de aplicaciones, sin depender de servicios externos de TTS.
- Investigación en TTS de bajos recursos: como modelo entrenado desde cero y con código de inferencia incluido, sirve de base reproducible para experimentos con otras lenguas o voces.

## Benchmarks y rendimiento

La model card presenta una evaluación propia basada en transcribir el audio generado con Whisper large-v3 y compararlo con el texto de entrada, sobre textos no vistos en entrenamiento. La columna "recordings" corresponde al audio de las voces de entrenamiento de los mismos textos, transcrito del mismo modo.

| Conjunto | Voz | Error de palabra | Error de carácter | Error de palabra (grabaciones) | Error de carácter (grabaciones) | Duración vs grabaciones |
|---|---|---|---|---|---|---|
| test (50 por voz) | masculina | 15,2 % | 3,3 % | 18,9 % | 4,4 % | 0,99 |
| test (50 por voz) | femenina | 11,6 % | 3,2 % | 15,8 % | 4,4 % | 0,99 |
| validation (50 por voz) | masculina | 11,3 % | 2,7 % | 16,3 % | 4,0 % | 0,98 |
| validation (50 por voz) | femenina | 13,0 % | 3,3 % | 16,2 % | 4,5 % | 0,98 |

En 8 frases nuevas escritas específicamente para la evaluación, el error de palabra fue del 4,5 % para la voz masculina y del 2,3 % para la femenina. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está disenado para ejecutarse en CPU. Con 4,5 M de parámetros y un repositorio de 0,1 GB, la huella de memoria es mínima.
- GPU recomendadas: no disponibles ni necesarias; la model card indica explícitamente producción de audio en CPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso, al no requerir GPU.
- Opciones de despliegue: código de inferencia propio incluido en code/tiny_voca/ (funciones load_model y speak_text), con dependencias torch, soundfile y espeakng-loader==0.2.4. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. La exportación a ONNX no está disponible todavía.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de TTS en urdu, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural, el propio modelo declara basarse en tiny-voca (n4ze3m/tiny-voca, Apache-2.0), del que hereda arquitectura y código de entrenamiento; sin embargo, no se aportan parámetros, contexto ni métricas de ese modelo base para establecer una comparación numérica.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| tiny-voca-urdu | 4,5 M | no disponible | Apache-2.0 | Hugging Face + Space de demo | error de palabra 11,6-15,2 % en test |
| tiny-voca (base) | no disponible | no disponible | Apache-2.0 | Hugging Face | no disponible |
| Otros TTS en urdu | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite urdu en escritura árabe; las palabras en escritura latina se omiten.
- La pronunciación depende de las reglas y el diccionario de urdu de eSpeak NG: las palabras sin vocalizar que el motor no conoce pueden recibir vocales cortas incorrectas; anadir zabar, zer o pesh a esas palabras corrige el problema.
- La exportación a ONNX no está disponible todavía, lo que limita su integración en runtimes no basados en PyTorch.
- Todas las voces son sintéticas, incluido el audio de entrenamiento, lo que puede introducir artefactos propios de la voz sintética de origen.
- Es necesario usar exactamente espeakng-loader==0.2.4 para que la pronunciación coincida con la del entrenamiento, ya que el checkpoint registra la huella del front-end.
- El modelo no realiza razonamiento, tool calling ni generación de texto: cualquier expectativa fuera del ámbito TTS queda fuera de su alcance.
- No se detallan en la información disponible sesgos concretos, tasas de alucinación (concepto no aplicable a TTS) ni restricciones adicionales de licencia más allá de la Apache-2.0, que permite uso comercial.
- El número de descargas (11) y de likes (0) es muy bajo, por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-urdu
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/tiny-voca-urdu-dataset
- Demo (Space): https://huggingface.co/spaces/oddadmix/tiny-voca-urdu
- Modelo base tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
