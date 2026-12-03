# oddadmix/tiny-voca-arabic-code-switching

## Resumen

tiny-voca-arabic-code-switching es un modelo de síntesis de voz (text-to-speech) desarrollado por oddadmix para árabe estándar moderno con inserción de palabras en inglés dentro de la misma frase, el fenómeno conocido como code-switching. Está pensado para el registro real de quien escribe sobre trabajo, tecnología y vida diaria, con ejemplos como "اجتماع الـ team على Zoom". El modelo dispone de dos voces, una masculina (`arcs_male`) y otra femenina (`arcs_female`), y se distribuye bajo licencia Apache-2.0.

Se trata de un modelo deliberadamente pequeño: 4.539.211 parámetros (unos 4,54 M), entrenado desde cero sin pesos preentrenados sobre el dataset oddadmix/tiny-voca-arabic-code-switching-dataset, que comprende 133 horas de audio sintético tras los controles de alineamiento. Aproximadamente el 80 % de los textos mezclan inglés y el 20 % restante es árabe estándar moderno puro. La arquitectura y el código de entrenamiento derivan de tiny-voca, de Muhammed Nazeem, también bajo Apache-2.0.

Su relevancia actual es doble: por un lado, cubre un nicho poco atendido, el TTS para habla mezclada árabe-inglés con pronunciación natural del artículo árabe sobre palabras inglesas; por otro, su tamaño reducido y la exportación a ONNX permiten inferencia en CPU sin GPU dedicada, lo que lo hace adecuado para prototipos, demos y despliegues con recursos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en la arquitectura y el código de entrenamiento de tiny-voca (no se detalla la topología interna en la model card) |
| Parámetros totales | 4.539.211 (4,54 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa el texto frase a frase, sin límite de longitud declarado |
| Tipos de cuantización | no disponible (se distribuyen pesos en safetensors, checkpoint PyTorch y grafo ONNX) |
| Idiomas soportados | árabe (estándar moderno) e inglés, incluido code-switching en la misma frase |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, checkpoint PyTorch (`.pt`) y ONNX (`onnx/model.onnx` + `onnx/model.json`) |

## Arquitectura y entrenamiento

La model card indica que el modelo se construye sobre la arquitectura y el código de entrenamiento de tiny-voca, de Muhammed Nazeem (Apache-2.0), y que fue entrenado desde cero, sin pesos preentrenados, sobre el dataset oddadmix/tiny-voca-arabic-code-switching-dataset. Ese corpus contiene 133 horas de habla sintética tras los controles de alineamiento, con una composición aproximada del 80 % de textos con mezcla de inglés y un 20 % de árabe estándar moderno puro. No se especifican en la información disponible el número de tokens de entrenamiento, la topología exacta de la red ni si se aplicaron técnicas de RLHF o DPO.

El rasgo técnico más destacable es el front-end híbrido. Los tramos en árabe se vocalizan con CATT (Apache-2.0, en ONNX) y después se aplican reglas de pronunciación de árabe estándar moderno, igual que en tiny-voca-arabic. Los tramos en inglés pasan por dizione (Apache-2.0), el fonemizador inglés de tiny-voca, que combina un léxico derivado de CMUdict con un pequeño G2P neuronal para palabras desconocidas. Ambos flujos convergen en un inventario único de 86 símbolos que suma fonemas árabes e ingleses, contando una sola vez los símbolos IPA compartidos. El artículo árabe sobre palabras inglesas se escribe con tatweel (`الـ`) y se pronuncia a la árabe, con asimilación ante sonidos solares ingleses (`الـ team` se pronuncia "at-team"). Los números se leen en árabe salvo dentro de nombres ingleses (`iPhone 15`, `GPT-4`, `5G`).

## Capacidades

- Síntesis de voz en árabe estándar moderno con palabras y frases en inglés intercaladas en la misma oración.
- Dos voces predefinidas: masculina (`arcs_male`) y femenina (`arcs_female`).
- Pronunciación del artículo árabe sobre términos ingleses con asimilación ante sonidos solares.
- Lectura de números en árabe, con excepción de los incluidos en nombres ingleses.
- Control de velocidad (`speed`), desplazamiento de tono (`pitch_shift`) y semilla (`seed`) en la API de inferencia.
- Procesamiento de texto de cualquier longitud: `speak_text` lo divide y sintetiza frase a frase.
- Exportación a ONNX con inferencia en ONNX Runtime; el front-end de texto permanece en Python.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz para entornos laborales bilingües árabe-inglés: el modelo pronuncia de forma natural frases como "اجتماع الـ team سيكون غدا على Zoom", habituales en correos y chats de oficina, sin obligar al usuario a reescribir los términos técnicos en árabe.
- Lectura de notificaciones y mensajes en aplicaciones móviles: con 4,54 M de parámetros y exportación ONNX, puede ejecutarse en CPU de dispositivos modestos para leer en voz alta mensajes que mezclan árabe e inglés.
- Accesibilidad para usuarios con discapacidad visual en regiones donde el inglés técnico se inserta en el discurso árabe: la lectura en voz alta respeta la pronunciación árabe del artículo y de los términos adaptados.
- Generación de audio para contenido formativo y tutoriales de tecnología: permite narrar material docente que combina terminología inglesa (`slides`, `email`, `app`) con explicaciones en árabe estándar.
- Doblaje y locución de bajo coste para prototipos y demos: las dos voces y los controles de velocidad y tono permiten generar variantes rápidas de un mismo guion sin infraestructura de GPU.
- Pruebas de integración en pipelines de TTS: al ofrecer checkpoint PyTorch, safetensors y ONNX con salida idéntica (diferencias a nivel de redondeo en coma flotante), sirve para validar cadenas de inferencia y comparar latencias entre backends.
- Investigación sobre code-switching en síntesis de voz: el modelo y su dataset asociado permiten estudiar el comportamiento de un TTS pequeño entrenado específicamente con habla mezclada y evaluar la calidad con métricas de error de palabra y de fonema.

## Benchmarks y rendimiento

La model card presenta una evaluación propia basada en transcribir el audio generado con Jais-ASR en modo code-switching y compararlo con el texto de referencia. Los textos de evaluación no se vieron durante el entrenamiento. "Grabaciones" designa el audio de las voces de entrenamiento para los mismos textos, transcrito del mismo modo. El error de palabra y el error de fonema se expresan como proporciones; la recuperación de inglés es la proporción de palabras inglesas del texto que la transcripción devuelve en inglés.

| Conjunto | Voz | Error de palabra | Error de palabra (grabaciones) | Error de fonema | Error de fonema (grabaciones) | Recuperación de inglés | Duración vs grabaciones | Pausas vs grabaciones |
|---|---|---|---|---|---|---|---|---|
| test (50 por voz) | masculina | 4,5 % | 4,3 % | 0,042 | 0,037 | 91,5 % | 1,00 | 1,18 |
| test (50 por voz) | femenina | 4,1 % | 3,6 % | 0,032 | 0,028 | 87,6 % | 1,01 | 1,14 |
| validation (50 por voz) | masculina | 6,4 % | 7,2 % | 0,049 | 0,057 | 94,2 % | 1,02 | 1,28 |
| validation (50 por voz) | femenina | 7,1 % | 7,9 % | 0,051 | 0,061 | 75,9 % | 1,01 | 0,99 |

En una prueba adicional con 8 frases nuevas con code-switching, escritas específicamente para la evaluación y con alta densidad de inglés, se obtuvo un error de palabra del 11,3 % y un error de fonema de 0,096 con la voz masculina, y del 9,8 % y 0,086 con la femenina. No se han publicado comparaciones con otros modelos de TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,54 M de parámetros los pesos ocupan del orden de decenas de megabytes, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con unos pocos GB de memoria es suficiente, e incluso la inferencia en CPU es viable mediante ONNX Runtime.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU, dado que la model card documenta el uso de ONNX Runtime con `CPUExecutionProvider`.
- Opciones de despliegue: checkpoint PyTorch (`.pt`) con el paquete `tiny_voca`, safetensors y ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que la versión ONNX produce el mismo audio que el checkpoint PyTorch, con diferencias a nivel de redondeo en coma flotante.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de linaje, la model card cita tiny-voca, de Muhammed Nazeem, del que este modelo reutiliza arquitectura y código de entrenamiento, y tiny-voca-arabic, del que hereda las reglas de pronunciación del árabe estándar moderno; sin embargo, no se aportan cifras de parámetros, contexto ni rendimiento de esos modelos que permitan una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny-voca-arabic-code-switching | 4,54 M | no disponible | Apache-2.0 | Hugging Face (modelo, dataset y demo) |
| tiny-voca (n4ze3m) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| tiny-voca-arabic | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El inglés se pronuncia con acento árabe, como en las voces de entrenamiento; las frases largas íntegramente en inglés quedan fuera del dominio de entrenamiento.
- Las vocales cortas del árabe provienen del diacritizador CATT, que en ocasiones elige una lectura incorrecta de una palabra sin vocalizar; añadir manualmente los signos vocálicos corrige el problema.
- Las pausas son más largas que en las grabaciones, en torno a un 15 % según la model card (el dato queda truncado en la información disponible).
- El modelo está entrenado sobre habla sintética, no sobre grabaciones humanas reales, lo que puede limitar la naturalidad y la variedad prosódica.
- Solo cubre dos voces y dos idiomas; no se declaran capacidades multilingües más allá del árabe y el inglés.
- No se han publicado resultados de sesgos, robustez ante entradas adversarias ni evaluaciones con hablantes humanos.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la licencia de CMUdict incluida en `phonemizer/LICENSE.cmudict` para los datos del fonemizador inglés.
- El front-end de texto depende de CATT y dizione, ambos en Python, incluso cuando la síntesis se ejecuta en ONNX; esto añade dependencias y complejidad al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-arabic-code-switching
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/tiny-voca-arabic-code-switching-dataset
- Demo (Space): https://huggingface.co/spaces/oddadmix/tiny-voca-arabic-code-switching
- tiny-voca (arquitectura y código base): https://huggingface.co/n4ze3m/tiny-voca
- CATT (diacritizador árabe): https://github.com/abjadai/catt
- dizione (fonemizador inglés): https://github.com/n4ze3m/dizione
- Jais-ASR (evaluación): https://huggingface.co/IFM/Jais-ASR
