# NikitHamal/sakhiya-2-lite

## Resumen

Sakhiya 2 Lite es un modelo de texto a voz (TTS) en nepalí desarrollado por Nikit Hamal, diseñado para síntesis de voz ligera con un tamaño de tan solo 1,0 millón de parámetros. Genera audio mono a 24 kHz y se distribuye en tres formatos cuantizados (FP16 ONNX, INT8 ONNX y Q8_0 GGUF), lo que permite su despliegue tanto en servidores con GPU como en navegadores y dispositivos de borde. Su huella de memoria es aproximadamente una décima parte de la de Sakhiya 2.

El modelo resuelve el problema de la síntesis de voz en nepalí con requisitos de cómputo mínimos, algo relevante para aplicaciones en tiempo real en web y entornos con recursos limitados. Con un factor de tiempo real (RTF) de 0,010x en CPU con ONNX, es capaz de generar audio mucho más rápido que en tiempo real incluso sin aceleración por hardware. Su licencia permite uso comercial con atribución, lo que facilita su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal extremo a extremo de grafo único |
| Parametros totales | 1,0 M (993.419 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (ONNX), INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | nepalí (ne) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (FP16, INT8), GGUF (Q8_0), config.json |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de TTS neuronal extremo a extremo de grafo único, que mapea directamente la entrada de texto (fonemas) a audio a 24 kHz en mono. La model card no detalla la composición interna de la red (tipo de encoder, decoder o vocoder), ni el número de tokens de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se especifica la composición del dataset de entrenamiento.

La innovación principal es la extrema compresión del modelo: con 1,0 M de parámetros, los pesos ocupan entre 1,12 MB (Q8_0 GGUF) y 2,46 MB (FP16 ONNX), lo que permite ejecutar la síntesis en navegador mediante ONNX Runtime Web o WebAssembly SIMD. El modelo reporta un WER/CER de bucle cerrado del 14,22 % / 3,47 % sobre un benchmark de 32 prompts en nepalí.

## Capacidades

- Síntesis de voz (texto a audio) en nepalí a 24 kHz mono.
- Generación de audio en tiempo real con RTF de 0,010x en CPU (ONNX).
- Ejecución en navegador mediante SDK web (`sakhiya.js`) y ONNX Runtime Web.
- Ejecución nativa en C++ y WebAssembly SIMD mediante el artefacto GGUF Q8_0.
- Despliegue en servidor con ONNX Runtime (Python, C++, Node.js).
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling, al ser un modelo exclusivamente TTS.
- No se documenta soporte multilingüe más allá del nepalí.

## Casos de uso

- Lectura de contenido web en nepalí: integración del SDK `sakhiya.js` en páginas para reproducir artículos o avisos mediante `voice.play()`, aprovechando el tamaño de 1,58 MB del artefacto INT8 para carga rápida en el navegador.
- Asistentes de voz en aplicaciones móviles o de borde: el GGUF Q8_0 de 1,12 MB permite ejecutar la síntesis en dispositivos con poca memoria mediante WebAssembly SIMD o C++ nativo, sin depender de la nube.
- Accesibilidad para personas con discapacidad visual: conversión de texto en nepalí a audio en lectores de pantalla o aplicaciones de accesibilidad, con latencia mínima gracias al RTF de 0,010x.
- Sistemas de megafonía y avisos automatizados: generación de mensajes pregrabados en nepalí para transporte, comercio o servicios públicos, usando el modelo FP16 en servidor con ONNX Runtime.
- Atención al cliente con respuestas de voz: integración en flujos de IVR o chatbots que necesiten responder en nepalí, sirviendo el modelo INT8 desde CPU para reducir costes de infraestructura.
- Educación y aprendizaje de idiomas: reproducción de frases y vocabulario en nepalí en aplicaciones educativas, con la ventaja de que el modelo cabe en el navegador y funciona sin conexión.
- Prototipado rápido de interfaces de voz: el ejemplo `examples/node_say.js` del repositorio permite generar audio desde Node.js en pocos pasos para validar productos antes de escalar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER de bucle cerrado (32 prompts en nepalí) | 14,22 % |
| CER de bucle cerrado (32 prompts en nepalí) | 3,47 % |
| RTF en CPU (ONNX) | 0,010x |

No se han publicado resultados comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en cualquiera de los formatos (FP16 ONNX 2,46 MB, INT8 ONNX 1,58 MB, Q8_0 GGUF 1,12 MB), por lo que no requiere GPU dedicada.
- GPU recomendadas: no es necesario GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte de ONNX Runtime (A100, H100, RTX 4090, etc.) funciona, aunque el modelo no aprovecha su capacidad.
- Cabe en cualquier GPU de consumo e incluso en navegadores y microcontroladores con WebAssembly SIMD.
- Opciones de despliegue: ONNX Runtime (Python, C++, Node.js), ONNX Runtime Web, SDK `sakhiya.js` en navegador, C++ nativo o WebAssembly SIMD con el artefacto GGUF.
- Latencia y throughput: RTF de 0,010x en CPU con ONNX, es decir, genera 100 segundos de audio por cada segundo de cómputo aproximadamente.

## Comparativa con modelos similares

No se dispone de información sobre modelos TTS comparables en nepalí en la documentación proporcionada. Como referencia general de la categoría TTS ligera, se podría comparar con otros modelos TTS multilingües, pero no hay datos de benchmarks ni especificaciones de esos modelos en la información disponible para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakhiya 2 Lite | 1,0 M | no disponible | Sakhiya Preview Model License v1.0 | Hugging Face, GitHub |
| Alternativas TTS en nepalí | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta nepalí (`ne`); no hay soporte documentado para otros idiomas.
- El WER de bucle cerrado del 14,22 % indica que puede haber errores de pronunciación o inteligibilidad en algunos prompts, especialmente fuera del dominio de entrenamiento.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar posibles sesgos de voz o género.
- La licencia Sakhiya Preview Model License v1.0 permite uso comercial con atribución obligatoria ("Voice by Sakhiya" más enlace a https://github.com/NikitHamal/Sakhiya), pero prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con sus salidas o pesos, y suplantar identidades.
- Al ser un modelo de 1,0 M de parámetros, la calidad de la voz puede ser inferior a la de modelos TTS más grandes; no se han publicado métricas de naturalidad (MOS) en la información disponible.
- No se especifica la longitud máxima de texto de entrada ni el comportamiento con entradas muy largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-lite
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
