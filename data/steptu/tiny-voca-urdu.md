# steptu/tiny-voca-urdu

## Resumen

tiny-voca-urdu es un modelo de síntesis de voz (text-to-speech) en urdu desarrollado por steptu, construido desde cero sobre la arquitectura y el código de entrenamiento de tiny-voca de Muhammed Nazeem. Con tan solo 4,54 millones de parámetros, ofrece dos voces sintéticas (masculina `ur_male` y femenina `ur_female`) y genera audio a 24 kHz directamente en CPU, lo que lo convierte en una opción extremadamente ligera para integrar síntesis de voz en aplicaciones con recursos limitados.

El modelo resuelve el problema de la síntesis de voz en urdu, un idioma con escasa cobertura en el ecosistema TTS open source. El front-end procesa texto urdu en escritura árabe, normaliza números con escalas del sur de Asia (ہزار، لاکھ، کروڑ، ارب) y años, unifica formas de letras árabes y urdu, y obtiene la pronunciación y el acento léxico de la voz urdu de eSpeak NG, mapeada a un inventario de 53 fonemas que incluye oclusivas aspiradas, retroflejas y vocales nasales.

Se entrenó desde cero, sin pesos preentrenados, sobre el dataset oddadmix/tiny-voca-urdu-dataset (151 horas de habla sintética tras controles de alineación). Su relevancia actual radica en que demuestra que es posible obtener un TTS funcional y evaluado con menos de 5 millones de parámetros, publicando además métricas de error de palabra y carácter obtenidas con Whisper large-v3 sobre textos no vistos en entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca (arquitectura y código de entrenamiento de n4ze3m/tiny-voca) |
| Parámetros totales | 4.535.179 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa el texto frase a frase) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch (`tiny-voca-urdu.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, un diseño compacto de TTS orientado a inferencia en CPU. El front-end textual realiza normalización de números y años, unificación de formas de letras árabes y urdu, y conversión a fonemas mediante la voz urdu de eSpeak NG (GPL-3.0, cargada a través del paquete `espeakng-loader`), mapeada a un inventario de 53 fonemas urdu con oclusivas aspiradas, retroflexas y vocales nasales. La salida es audio a 24 kHz.

El entrenamiento se realizó desde cero, sin pesos preentrenados, sobre el dataset oddadmix/tiny-voca-urdu-dataset, que comprende 151 horas de habla sintética tras los controles de alineación. El checkpoint incluye la huella del front-end y una calibración de duración (teléfono +0,03 / pausa +0,00). No se detalla en la información disponible si hubo fases de RLHF o DPO, ni la composición exacta del dataset más allá de su carácter sintético.

## Capacidades

- Síntesis de voz en urdu a partir de texto plano en escritura árabe.
- Dos voces seleccionables: masculina (`ur_male`) y femenina (`ur_female`).
- Normalización de números con escalas del sur de Asia (ہزار، لاکھ، کروڑ، ارب) y de años (p. ej. انیس سو پچانوے).
- Unificación de formas de letras árabes y urdu antes de la fonemización.
- Pronunciación y acento léxico derivados de eSpeak NG con inventario de 53 fonemas urdu.
- Procesamiento de texto de cualquier longitud: `speak_text` lo lee frase a frase.
- Control de velocidad (`speed`, 1.0 = normal), desplazamiento de tono (`pitch_shift`) y semilla (`seed`).
- Inferencia en CPU sin necesidad de GPU.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Atención al cliente automatizada en urdu: el modelo puede convertir respuestas de texto generadas por un LLM en voz en tiempo real sobre CPU, con dos voces para alternar según el agente o el contexto.
- Sistemas de respuesta interactiva de voz (IVR): integración en centralitas telefónicas para leer menús, confirmaciones de pedido y avisos, gracias a su huella mínima de 4,54 M de parámetros y su inferencia en CPU.
- Lectura de notificaciones y alertas: conversión de mensajes de texto a audio en aplicaciones móviles o de escritorio para usuarios con discapacidad visual o en contextos de manos libres.
- Audiolibros y contenido educativo ligero: narración de textos urdu con control de velocidad y tono, adecuada para material didáctico o artículos.
- Locución de contenidos para medios digitales: generación de voces en off para vídeos cortos o pódcasts en urdu con las voces masculina y femenina.
- Prototipado e investigación en TTS de bajos recursos: base compacta y reproducible (código incluido en `code/tiny_voca/`) para experimentar con front-ends fonéticos y calibración de duración en idiomas con poca cobertura.
- Accesibilidad en interfaces web: lectura en voz alta de formularios, confirmaciones y avisos dentro de aplicaciones web que ya sirven contenido en urdu.

## Benchmarks y rendimiento

Evaluación con transcripción mediante Whisper large-v3 sobre textos no vistos en entrenamiento. "Grabaciones" se refiere al audio de la voz de entrenamiento de los mismos textos, transcrito de la misma forma.

| Conjunto | Voz | Error de palabra | Error de carácter | Error de palabra (grabaciones) | Error de carácter (grabaciones) | Duración vs grabaciones |
|---|---|---|---|---|---|---|
| test (50 por voz) | masculina | 15,2% | 3,3% | 18,9% | 4,4% | 0,99 |
| test (50 por voz) | femenina | 11,6% | 3,2% | 15,8% | 4,4% | 0,99 |
| validation (50 por voz) | masculina | 11,3% | 2,7% | 16,3% | 4,0% | 0,98 |
| validation (50 por voz) | femenina | 13,0% | 3,3% | 16,2% | 4,5% | 0,98 |

En 8 frases nuevas escritas para la evaluación: error de palabra del 4,5% (masculina) y del 2,3% (femenina). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU (4,54 M de parámetros).
- GPU recomendadas: no necesarias; cualquier GPU compatible con PyTorch puede ejecutarlo, pero no es requisito.
- Cabe en cualquier equipo consumer: el checkpoint y los pesos ocupan del orden de decenas de MB (tamaño del repo: 0,0 GB según Hugging Face).
- Opciones de despliegue: inferencia directa con PyTorch mediante el código incluido en `code/tiny_voca/` (`load_model`, `speak_text`); requiere `torch`, `soundfile` y `espeakng-loader==0.2.4`.
- Exportación ONNX: no disponible para este modelo todavía.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-urdu | 4,54 M | urdu | no aplica (TTS) | Apache-2.0 | Hugging Face |
| tiny-voca (n4ze3m) | no disponible | no disponible | no aplica (TTS) | Apache-2.0 | Hugging Face |
| eSpeak NG (voz urdu) | no aplica (sintetizador de reglas) | urdu y otros | no aplica | GPL-3.0 | GitHub |

La comparación con otros TTS neuronales de urdu no está disponible en la información proporcionada. Frente a eSpeak NG, tiny-voca-urdu emplea eSpeak NG únicamente como front-end fonético y genera la onda mediante un modelo neuronal entrenado con datos sintéticos; la licencia Apache-2.0 del modelo contrasta con la GPL-3.0 de eSpeak NG, aunque la dependencia de `espeakng-loader` en tiempo de ejecución debe tenerse en cuenta.

## Limitaciones y advertencias

- Solo admite urdu en escritura árabe; las palabras en escritura latina se omiten.
- La pronunciación sigue las reglas y el diccionario urdu de eSpeak NG, por lo que las palabras sin vocalizar que el diccionario no conoce pueden recibir vocales cortas incorrectas; añadir zabar/zer/pesh a esas palabras lo corrige.
- No hay exportación ONNX disponible todavía.
- Todas las voces son sintéticas; no se basan en hablantes reales.
- El dataset de entrenamiento es habla sintética (151 horas), lo que puede introducir artefactos o sesgos propios del generador original.
- No se han publicado datos sobre sesgos demográficos, de género o dialectales más allá de las dos voces disponibles.
- Riesgo de alucinación acústica o pronunciaciones erróneas en textos con números, siglas o préstamos no contemplados por el front-end.
- La licencia Apache-2.0 permite uso comercial del modelo, pero la dependencia de `espeakng-loader` (GPL-3.0) debe evaluarse según el modo de distribución del producto.
- Requiere la versión exacta `espeakng-loader==0.2.4` para que las pronunciaciones coincidan con las del entrenamiento.
- No es un modelo de lenguaje: no genera texto, razonamiento, código ni soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/steptu/tiny-voca-urdu
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/tiny-voca-urdu-dataset
- Arquitectura y código base tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Demo en Spaces: https://huggingface.co/spaces/oddadmix/tiny-voca-urdu
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
