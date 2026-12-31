# SebastianBodza/Kartoffel-TinyVoca-Piko

## Resumen

Kartoffel-TinyVoca-Piko es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, la variante más pequeña de la familia Kartoffel-TinyVoca. Con 1,92 millones de parámetros y 7,7 MB de pesos en float32, sintetiza voz a partir de texto en CPU sin necesidad de GPU ni de servicios en la nube, a una velocidad aproximada de 26 veces el tiempo real en un solo hilo de CPU.

El modelo se obtuvo mediante poda y destilación a partir de Nano v0.3.3: conserva las 74 voces, las cuatro emociones (`neutral`, `angry`, `happy`, `sad`) y el frontal de pronunciación alemana incluido. Resuelve el caso de uso de TTS embebido, offline y de muy bajo consumo de recursos, donde el tamaño del binario y la latencia importan más que la fidelidad acústica máxima.

Es relevante ahora porque demuestra que un modelo de voz utilizable en alemán cabe en menos de 8 MB y se ejecuta en hardware modesto, lo que facilita su integración en dispositivos, aplicaciones de escritorio y pipelines sin dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz con vocoder; el autor indica que los kernels grandes del vocoder se dividieron en depthwise + pointwise) |
| Parametros totales | 1.915.170 (1,92 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no hay versión ONNX todavía) |
| Idiomas soportados | alemán (`de`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna completa (tipo de red del modelo acústico ni del vocoder). Sí indica el proceso de construcción en tres pasos: primero se podó la mitad de voz de Nano v0.3.3 conservando las cabezas de atención y neuronas internas con mayor impacto en la señal, y se dividieron los kernels grandes del vocoder en depthwise + pointwise; después ambas mitades se destilaron para igualar la salida de Nano; finalmente se entrenaron conjuntamente sobre los clips con los que aprendió Nano, con pérdidas mel, WavLM y adversarias.

Los datos de entrenamiento son voz sintética en alemán en las 74 voces, generada por modelos TTS más grandes; no son grabaciones humanas. Nano se entrenó con UTMOS como parte de su objetivo, mientras que Piko no. Todo el entrenamiento se realizó en una única RTX 3090. No se especifica el número de tokens ni el tamaño del conjunto de datos.

## Capacidades

- Síntesis de voz en alemán a partir de texto, con frontal de pronunciación alemán incluido.
- 74 voces: femeninas (`f01`–`f07`, `f11`–`f16`, `f18`–`f21`, `f24`–`f32`), masculinas (`m02`–`m04`, `m06`–`m17`, `m20`–`m22`, `m24`–`m27`, `m29`, `m30`, `m32`) y de estudio/narrador (`s01`–`s23`).
- Cuatro emociones controlables: `neutral`, `angry`, `happy`, `sad`, con parámetro `strength`.
- Ejecución en CPU sin GPU: aproximadamente 26,3 veces el tiempo real en un hilo de CPU con PyTorch, sin contar el paso de texto.
- API de Python (`KartoffelTinyVocaPiko.from_pretrained` y `synthesize`), con salida en array de audio y `sample_rate` del modelo.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- No hay versión ONNX disponible todavía.

## Casos de uso

- Asistentes de voz locales en dispositivos embebidos: con 7,7 MB de pesos y ejecución en un hilo de CPU, el modelo cabe en Raspberry Pi o dispositivos IoT y genera avisos hablados sin conexión.
- Lectura de notificaciones y accesibilidad: se integra en aplicaciones de escritorio para leer en voz alta avisos, correos o mensajes con una de las 74 voces y emoción configurable.
- Narración de contenidos en alemán: los voces `s01`–`s23` de estilo estudio/narrador sirven para generar audio de artículos, boletines o documentación técnica en lotes.
- Videojuegos y prototipos interactivos: el control de emoción (`happy`, `angry`, `sad`, `neutral`) permite dar respuesta hablada a personajes sin depender de servicios de nube.
- Sistemas de megafonía o kioscos: la velocidad de 26 veces el tiempo real en CPU permite generar avisos largos en décimas de segundo en hardware de bajo coste.
- Automatización de pruebas de voz: al ser tan ligero, puede usarse en pipelines de integración continua para generar audio de prueba en alemán sin GPU.
- Prototipado rápido de productos TTS: sirve como línea base antes de migrar a Nano o Small si se necesita mayor calidad.

## Benchmarks y rendimiento

Comparativa publicada por el autor frente a Nano v0.3.3:

| Metrica | Piko | Nano v0.3.3 |
|---|---:|---:|
| Parametros | 1,92 M | 6,84 M |
| Pesos (float32) | 7,7 MB | 27,4 MB |
| Velocidad, 1 hilo de CPU, PyTorch, sin el paso de texto | 26,3× tiempo real | 15,6× tiempo real |
| Distancia espectral a 480 clips originales no vistos (relativa) | 103,4 | 100 |
| Lo mismo para el 5 % peor de sonidos | 104,9 | 100 |
| Word error rate (Whisper large-v3-turbo, 168 frases) | 2,7 % | 2,7 % |
| Similitud de voz con el clip original (WavLM) | 0,926 | 0,921 |
| UTMOS | 4,10 | 4,33 |

Nota: los "clips originales" son clips reservados del conjunto de entrenamiento de Nano (voz sintética alemana en las 74 voces generada por modelos TTS mayores), no grabaciones humanas. La distancia espectral se midió con las longitudes y tono de esos clips; menor es mejor. No hay resultados de benchmarks estándar de TTS (MOS humano, RTF detallado por hardware) más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU. Con 1,92 M de parámetros en float32 ocupa unos 7,7 MB de pesos.
- GPU recomendadas: no requiere GPU. El autor entrenó en una RTX 3090, pero la inferencia está optimizada para CPU.
- Cabe en cualquier hardware consumer, incluidos dispositivos embebidos, por su tamaño inferior a 8 MB.
- Opciones de despliegue: PyTorch con safetensors como vía oficial; no hay versión ONNX todavía. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un TTS de este tipo).
- Latencia y throughput: aproximadamente 26,3 veces el tiempo real en un solo hilo de CPU con PyTorch, sin contar el paso de texto. Se recomienda dividir textos largos en frases.

## Comparativa con modelos similares

| Modelo | Parametros | Emociones | Velocidad (1 hilo CPU) | Licencia |
|---|---:|---:|---:|---|
| Kartoffel-TinyVoca-Piko v0.1 | 1,92 M | 4 | ~26× tiempo real | CC-BY-4.0 |
| Kartoffel-TinyVoca-Nano v0.3.4 | 6,95 M | 4 | ~14× tiempo real | CC-BY-4.0 (según la familia; no verificado en la ficha) |
| Kartoffel-TinyVoca-Small v0.6 | 13,06 M | 8 | ~14× tiempo real | CC-BY-4.0 (según la familia; no verificado en la ficha) |

Los tres comparten frontal de pronunciación alemán y nombres de voz. Piko es el más pequeño y rápido, pero con menor calidad (UTMOS 4,10 frente a 4,33 de Nano). Pequeños TTS de código abierto comparables fuera de esta familia: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La calidad es inferior a Nano: se esperan más artefactos audibles, por ejemplo en exclamaciones cortas. Si el tamaño no importa, el autor recomienda Nano.
- La emoción `sad` tiene menos movimiento de tono que en Nano (4,8 frente a 5,8 semitonos).
- La banda alta (6–11 kHz) es aproximadamente 0,5 dB más silenciosa que en Nano.
- Solo alemán; no hay soporte multilingüe.
- Entrenado con voz sintética generada por modelos TTS mayores, no con grabaciones humanas, lo que puede limitar la naturalidad y la cobertura de acentos o estilos.
- No hay versión ONNX todavía; el despliegue fuera de PyTorch requiere conversión propia.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria; hay que citar al autor y la licencia.
- Se recomienda dividir textos largos en frases, ya que no se documenta el manejo de textos extensos.
- No se han documentado sesgos específicos ni tasas de alucinación (no aplica al ser TTS, pero sí posibles errores de pronunciación).

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko
- Modelo base (Nano): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Versión v0.3.3 de Nano: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3.3
- Modelo Small: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Space de demostración: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
