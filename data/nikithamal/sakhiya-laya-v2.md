# NikitHamal/sakhiya-laya-v2

## Resumen

Sakhiya Laya v2 es un modelo de síntesis de voz (text-to-speech) para nepalí (`ne`) desarrollado por Nikit Hamal. Se trata de un sistema muy compacto, de 4,5 millones de parámetros, que combina un codificador-decodificador neuronal con un sintetizador acústico source-filter ligero denominado LayaSF. Su objetivo es ofrecer TTS en nepalí con un peso de apenas 5,19 MB en ONNX (INT8) o 4,84 MB en GGUF (Q8_0), lo que permite ejecutarlo incluso en entornos web y en CPU.

El modelo es una continuación de Sakhiya Laya, entrenada a partir de los pesos de tiny-voca (de Muhammed Nazeem) y posteriormente ajustada con voz generada por un modelo maestro propio de Sakhiya. Según el autor, v2 es más reciente que Laya pero no necesariamente más preciso, por lo que recomienda escuchar ambos antes de elegir.

Su relevancia actual radica en que demuestra que es posible construir TTS de una lengua con pocos recursos con un modelo de menos de 5 MB que funciona en navegador y en servidor mediante ONNX Runtime, con una tasa de error cerrada (closed-loop) de 13,78 % WER y 3,03 % CER a 24 kHz mono en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador acustico source-filter (LayaSF) |
| Parametros totales | 4,55 millones (4,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS por fonemas, sin contexto textual extenso) |
| Tipos de cuantizacion | INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v2.0 (uso no comercial) |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`) y GGUF (`model.q8_0.gguf`) |

Otros datos técnicos relevantes: frecuencia de muestreo de 24.000 Hz en mono; tamaño del repositorio en el Hub de 0,0 GB; el codificador pesa 2,03 MB y el decodificador 3,15 MB en INT8.

## Arquitectura y entrenamiento

La arquitectura combina un codificador de fonemas y prosodia (`laya_enc.int8.onnx`) con un decodificador de parámetros acústicos (`laya_dec.int8.onnx`), ambos cuantizados en INT8. Las salidas del decodificador alimentan un sintetizador source-filter ligero (LayaSF) que genera la forma de onda a 24 kHz mono. Los parámetros DSP del sintetizador y la tabla de símbolos fonéticos se almacenan en `config.json`.

El modelo deriva de tiny-voca, un sistema de Muhammed Nazeem (n4ze3m) bajo licencia Apache 2.0. Los pesos de tiny-voca se reentrenaron primero como Sakhiya Laya EN y posteriormente se ajustaron en Sakhiya Laya v2 con voz generada por el propio maestro de Sakhiya. No se dispone de información sobre el número de tokens o horas de entrenamiento, composición del dataset, ni uso de RLHF/DPO.

## Capacidades

- Síntesis de voz en nepalí a partir de texto, con salida a 24 kHz mono.
- Codificación de fonemas y prosodia mediante red neuronal y síntesis acústica posterior con filtro fuente-carga.
- Ejecución en navegador mediante SDK JavaScript (`sakhiya.js`) y en servidor mediante ONNX Runtime.
- Despliegue con pesos cuantizados ligeros (INT8 ONNX y Q8_0 GGUF).
- No soporta tool calling ni razonamiento multi-paso: es un modelo de TTS puro.
- No dispone de modo "thinking", visión, audio de entrada ni generación multimodal.
- Capacidad multilingüe limitada únicamente al nepalí (`ne`).

## Casos de uso

- Lectura por voz de contenidos en nepalí en sitios web y aplicaciones: el modelo se carga desde el SDK JavaScript y se invoca con `voice.play(texto)`, permitiendo leer noticias o artículos sin infraestructura de servidor.
- Asistentes de voz en dispositivos con recursos limitados: sus 4,5 M de parámetros y pesos de menos de 5 MB permiten integrarlo en móviles, Raspberry Pi o navegadores sin GPU.
- Accesibilidad para personas con discapacidad visual: convierte texto nepalí en audio en tiempo real directamente en el navegador.
- Sistemas de avisos y notificaciones en nepalí dentro de aplicaciones de transporte, banca o servicios públicos, generando mensajes cortos bajo demanda.
- Apoyo a la enseñanza del nepalí: reproducción de frases y vocabulario con un modelo que puede ejecutarse offline en el aula.
- Integración en servidores de pequeño tamaño: con ONNX Runtime se pueden servir peticiones TTS en CPU con latencia aceptable dada la cuantización INT8.
- Prototipos de investigación sobre lenguas con pocos recursos: sirve como base reproducible al ser un modelo de menos de 5 MB con pesos y licencia documentados.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER closed-loop | 13,78 % | Benchmark de 32 prompts en nepalí, 24 kHz mono, CPU |
| CER closed-loop | 3,03 % | Mismo benchmark |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje sino de síntesis de voz. No se dispone de comparativas con otros TTS en nepalí.

## Requisitos de hardware

- VRAM estimada: prácticamente nula en CPU; en GPU basta un par de decenas de MB, dado que los pesos ocupan 5,19 MB (ONNX INT8) o 4,84 MB (GGUF Q8_0).
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 4090, RTX 3060, iGPU moderna) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en CPU y navegador.
- Opciones de despliegue: SDK web `sakhiya.js`, ONNX Runtime (Python, C++, WASM), y GGUF con los runtimes compatibles habituales.
- Latencia y throughput: la model card indica mediciones en CPU para el benchmark closed-loop, pero no proporciona cifras de latencia ni throughput concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Idiomas | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya Laya v2 | 4,5 M | Sakhiya Preview v2.0 (no comercial) | `ne` | ONNX INT8, GGUF Q8_0 | Hugging Face, demo web |
| Sakhiya Laya (v1) | No disponible en la información | Sakhiya | `ne` | ONNX/GGUF | Hugging Face |
| tiny-voca | No disponible | Apache 2.0 | Inglés (base) | No disponible | GitHub |

La comparativa con otros TTS en nepalí no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: Sakhiya Preview Model License v2.0 permite únicamente uso no comercial (personal, educativo e investigación), obliga a atribuir ("Voice by Sakhiya" + enlace a https://github.com/NikitHamal/Sakhiya) y prohíbe la redistribución de pesos modificados, el entrenamiento de otros modelos de voz con sus salidas y la suplantación de identidad.
- Solo soporta nepalí; no hay capacidades multilingües.
- Calidad no superior a la versión anterior: el autor advierte explícitamente de que v2 es posterior pero no más precisa que Laya.
- Posibles sesgos y errores de pronunciación derivados de su entrenamiento con voz generada por un modelo maestro, no documentados.
- Al ser un modelo TTS, no puede razonar, seguir instrucciones ni gestionar conversaciones; su riesgo de alucinación se traduce en pronunciaciones incorrectas o prosodia anómala.
- El benchmark de 32 prompts es reducido, por lo que las cifras de WER/CER deben tomarse como orientativas.
- No hay información sobre latencia, número de hablantes ni variabilidad de voces soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya-v2
- Repositorio del proyecto: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia del modelo: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- tiny-voca (base con licencia Apache 2.0): https://github.com/n4ze3m/tiny-voca
