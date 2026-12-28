# NikitHamal/sakhiya-2-lite-bi

## Resumen

Sakhiya 2 Lite Bilingual es un modelo de síntesis de voz (text-to-speech) ultraligero y bilingüe para nepalí (`ne`) e inglés (`en`), desarrollado por Nikit Hamal. Emplea una arquitectura de encoder-decoder neuronal combinada con el sintetizador de fuente-filtro `LayaSF`, y sintetiza audio mono a 24 kHz orientado a ejecución en CPU y lectores de pantalla. Con aproximadamente 1,0 millón de parámetros (997.411 según los metadatos del Hub), es un modelo diseñado para escenarios de recursos muy limitados.

El modelo se publica en dos formatos: un par de grafos ONNX cuantizados a INT8 (encoder de 0,45 MB y decoder de 0,69 MB, 1,14 MB en total) y un paquete GGUF nativo Q8_0 de 1,09 MiB. Su rasgo diferencial es el soporte explícito de *code-switching* entre nepalí e inglés, un caso frecuente en el habla real de Nepal que la mayoría de modelos TTS monolingües no cubren.

Es relevante ahora por su huella mínima (poco más de 1 MB de pesos) y su licencia de vista previa de uso no comercial, lo que lo hace adecuado para investigación, educación y prototipos de accesibilidad, aunque no para despliegues comerciales sin permiso expreso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador de fuente-filtro `LayaSF` |
| Parámetros totales | 1,0M (997.411 según la model card; 998.597 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ONNX) y Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) e inglés (`en`), incluido code-switching |
| Licencia | Sakhiya Preview Model License v2.0 (uso no comercial) |
| Formato de pesos | ONNX (INT8) y GGUF (Q8_0) |

Datos adicionales de la model card: frecuencia de muestreo de 24.000 Hz mono; tamaño del repositorio 0,0 GB; biblioteca `onnx`; descargas 284; likes 0; creado el 25-12-2026 y actualizado el 27-12-2026.

## Arquitectura y entrenamiento

La arquitectura combina un encoder-decoder neuronal con el sintetizador `LayaSF` basado en modelo de fuente-filtro (source-filter), un enfoque clásico de síntesis del habla en el que se modelan por separado la excitación y el filtro vocal. El encoder procesa fonemas y prosodia en contexto bilingüe, y el decoder produce parámetros acústicos que alimentan el sintetizador DSP. Los parámetros de este último y la tabla de símbolos fonémicos se documentan en `config.json`.

El paquete se divide en dos grafos ONNX (encoder INT8 de 0,45 MB y decoder INT8 de 0,69 MB) más un GGUF Q8_0 equivalente. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (TTS) en nepalí, inglés y combinaciones de ambos (*code-switching*).
- Generación de audio mono a 24 kHz.
- Modelado de fonemas y prosodia mediante encoder neuronal.
- Síntesis de parámetros acústicos y conversión a forma de onda vía fuente-filtro `LayaSF`.
- Ejecución en CPU con requisitos de memoria mínimos (poco más de 1 MB de pesos).
- Orientado a lectores de pantalla y dispositivos de recursos limitados.
- No incluye soporte documentado de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectores de pantalla en nepalí e inglés: el modelo puede generar voz para interfaces de accesibilidad en equipos sin GPU, gracias a su tamaño de aproximadamente 1 MB y su ejecución en CPU.
- Aplicaciones educativas bilingües: síntesis de lecciones o material didáctico que mezcla nepalí e inglés, aprovechando el soporte de code-switching.
- Asistentes de voz embebidos en dispositivos de bajo consumo: su huella INT8/Q8_0 permite integrarlo en sistemas con memoria restringida.
- Prototipado de investigación en TTS: base ligera para experimentar con arquitecturas fuente-filtro y cuantización sin grandes costes de cómputo.
- Sistemas de aviso en contextos rurales o con conectividad limitada: generación local de mensajes hablados sin depender de servicios en la nube.
- Evaluación de licencias y formatos: caso de referencia para estudiar despliegues ONNX Runtime y GGUF en pipelines de inferencia ligeros.
- Demos web interactivas: integración en el demo público para probar síntesis bilingüe en navegador mediante ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos ocupan 1,14 MB en INT8 (ONNX) y 1,09 MiB en Q8_0 (GGUF), más el overhead del runtime y del búfer de audio. El modelo está diseñado para CPU.
- GPU recomendadas: innecesarias para el tamaño del modelo; funciona en CPU. No se especifican GPU concretas.
- Compatibilidad con GPU de consumo: sí, por tamaño cabría en cualquier GPU de consumo e incluso en entornos sin GPU, aunque no hay pruebas publicadas.
- Opciones de despliegue: ONNX Runtime (para `laya_enc.int8.onnx` y `laya_dec.int8.onnx`) o el runtime nativo para `model.q8_0.gguf`. La guía de integración está en `NikitHamal/Sakhiya` (`INTEGRATION.md`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales con otros modelos TTS ligeros en la información proporcionada.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya 2 Lite Bilingual | ~1,0M | No disponible | ne, en | Sakhiya Preview Model License v2.0 (no comercial) | Hugging Face, ONNX/GGUF |
| Alternativas TTS ligeras | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: uso únicamente no comercial (personal, educativo, investigación) con atribución obligatoria ("Voice by Sakhiya" y enlace al repositorio).
- Prohibida la redistribución de pesos modificados, el entrenamiento de otros modelos de habla con sus salidas o pesos, y la suplantación de identidad.
- No hay información sobre sesgos del modelo ni sobre su calidad en acentos o dialectos concretos.
- Existe riesgo de alucinación y errores de pronunciación en la síntesis, habitual en modelos TTS pequeños, pero no hay evaluaciones publicadas.
- Al ser un modelo de ~1M parámetros, la naturalidad y la prosodia pueden ser limitadas frente a modelos de mayor tamaño.
- No se detalla la longitud máxima de texto procesable (contexto no disponible).
- Modelo muy reciente (publicado en diciembre de 2026) con 0 likes y 284 descargas: madurez y soporte limitados.
- No apto para producción comercial sin autorización expresa del autor.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-lite-bi
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
