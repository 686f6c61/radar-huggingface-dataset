# oddadmix/tiny-voca-neural-saudi-code-switching

## Resumen

`tiny-voca-neural-saudi-code-switching` es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por el usuario oddadmix, orientado a árabe saudí con mezcla de palabras en inglés (code-switching), tal y como se habla en contextos laborales, tecnológicos y cotidianos en Arabia Saudí. Con 5,73 millones de parámetros (23 MB), es una variante de la arquitectura tiny-voca-neural, que sustituye el sintetizador fuente-filtro original por un generador neural de sonido basado en ConvNeXt y STFT inversa, reduciendo el timbre metálico típico de los sintetizadores clásicos.

El modelo se entrenó desde cero, sin pesos preentrenados, sobre unas 140 horas de audio sintético generado con modelos cerrados (aproximadamente el 80 % de los textos mezclan inglés). Ofrece dos voces, `sacs_female` y `sacs_male`, y está pensado para ejecutarse en CPU con un rendimiento declarado de unas 93 veces tiempo real en el modelo acústico y unas 35 veces en texto nuevo, incluyendo el diacritizador árabe. Su relevancia radica en cubrir un nicho poco atendido —TTS saudí con code-switching árabe-inglés— con un modelo extremadamente ligero y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca-neural (encoder + predictor de duraciones + prosodia + decoder acústico + mel head + generador neural ConvNeXt-style con STFT inversa) |
| Parametros totales | 5.731.159 (23 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación a ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | árabe (dialecto saudí) e inglés, incluyendo code-switching en la misma frase |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca-neural: un encoder de texto que consume la salida del front-end (diacritizador CATT para árabe y fonemizador dizione para inglés), un predictor de duraciones, un módulo de prosodia (pitch, voicing, energía) y un decoder acústico. A diferencia de tiny-voca clásico, que usaba un sintetizador fuente-filtro de 26k parámetros, esta variante añade una mel head de 80 bandas (15.440 parámetros) y un generador neural de 1.202.754 parámetros (21 % del total) compuesto por 4 bloques ConvNeXt que predicen magnitud y fase y reconstruyen la onda mediante STFT inversa. El resto del modelo (encoder, duraciones, prosodia y decoder acústico) suma 4.512.965 parámetros (78,7 %).

El modelo acústico es el mismo de `oddadmix/tiny-voca-saudi-code-switching` (200.000 pasos, duraciones calibradas en validación), conservando su mel head auxiliar. El generador neural (estilo Vocos) partió del generador del modelo egipcio de la misma familia y se entrenó 100.000 pasos sobre espectrogramas mel reales de los datos saudíes con discriminadores multi-periodo y multi-resolución, seguidos de 50.000 pasos sobre la salida de la mel head del propio modelo acústico. El front-end aplica reglas de pronunciación saudí (sin terminaciones de caso, ق como g en palabras cotidianas, diptongos ay/aw como eː/oː, formas saudíes de -ak/-ik y un léxico de palabras frecuentes) y un inventario compartido de 87 símbolos.

## Capacidades

- Síntesis de voz en árabe saudí con palabras en inglés intercaladas en la misma frase (code-switching).
- Dos voces: femenina (`sacs_female`) y masculina (`sacs_male`).
- Manejo del artículo árabe sobre palabras inglesas con tatweel (`الـ meeting`, `بالـ email`, `للـ team`, `والـ app`), incluyendo asimilación ante sonidos solares ingleses.
- Lectura de números en árabe, salvo dentro de nombres ingleses (`iPhone 15`, `GPT-4`, `5G`).
- Diacritización automática del árabe mediante CATT (ONNX) y fonemización inglesa mediante dizione.
- Ejecución en CPU con alto rendimiento (aproximadamente 93× tiempo real en el modelo acústico y 35× en texto nuevo).
- Exportación a ONNX para despliegue ligero.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Atención al cliente en Arabia Saudí: el modelo puede leer respuestas generadas por un LLM en árabe saudí con términos técnicos en inglés (por ejemplo, "tracking number", "order", "meeting"), manteniendo una pronunciación natural del code-switching habitual en el país.
- Sistemas de megafonía y avisos en comercios o transporte: al ejecutarse en CPU a 93× tiempo real, puede generar avisos pregrabados o dinámicos en un servidor modesto sin GPU.
- Asistentes de voz embebidos en dispositivos de bajo consumo: sus 23 MB de pesos y la exportación a ONNX permiten integrarlo en dispositivos con recursos limitados.
- Locución de contenidos formativos o corporativos: dos voces permiten alternar narradores en cursos, presentaciones o vídeos internos con terminología inglesa frecuente.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para usuarios saudíes que manejan interfaces con mezcla de árabe e inglés.
- Generación de audiolibros o pódcast de nicho: producción rápida de audio en dialecto saudí sin necesidad de infraestructura GPU.
- Pruebas de concepto de IVR (respuesta de voz interactiva): integración en flujos telefónicos que requieren pronunciación local de nombres y términos en inglés.

## Benchmarks y rendimiento

La model card describe una evaluación cualitativa y cuantitativa parcial: la salida de voz se transcribió con Jais-ASR (configuración de dialecto saudí y modo code-switching) y se comparó con el texto original usando métricas de error de palabra, error fonético (tras plegar a clases neutrales de acento) y porcentaje de palabras inglesas reconocidas. Sin embargo, la información proporcionada no incluye la tabla completa de resultados numéricos.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica estrictamente; el modelo está diseñado para CPU. En GPU, el consumo sería mínimo (pesos de 23 MB más buffers de inferencia).
- GPU recomendadas: no se especifican; cualquier GPU consumer es suficiente, aunque el diseño prioriza CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU de un solo hilo.
- Opciones de despliegue: PyTorch, ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: aproximadamente 93× tiempo real en el modelo acústico en un hilo de CPU; aproximadamente 35× en texto nuevo incluyendo el diacritizador árabe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-neural-saudi-code-switching | 5,73 M | no aplica (TTS) | árabe saudí, inglés | Apache-2.0 | Hugging Face |
| tiny-voca-saudi-code-switching | no disponible (misma base acústica, sintetizador fuente-filtro) | no aplica (TTS) | árabe saudí, inglés | Apache-2.0 | Hugging Face |
| tiny-voca-neural-egyptian-code-switching | no disponible | no aplica (TTS) | árabe egipcio, inglés | Apache-2.0 | Hugging Face |
| tiny-voca (base, n4ze3m) | no disponible | no aplica (TTS) | inglés | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado sobre voz sintética generada con modelos cerrados; la calidad puede heredar artefactos de esos modelos y no se garantiza naturalidad equivalente a grabaciones humanas.
- Los datos de entrenamiento no están publicados por el momento, lo que dificulta auditar sesgos o composición del corpus.
- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo está limitado al dialecto saudí y a dos voces concretas.
- Riesgo de errores de pronunciación en palabras inglesas poco frecuentes o nombres propios no cubiertos por el léxico de dizione.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben respetar las licencias de los componentes de terceros (CATT, dizione, tiny-voca).
- El modelo solo acepta texto en árabe saudí sin marcas vocálicas y palabras inglesas en alfabeto latino; otros dialectos o idiomas no están soportados.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- El rendimiento en CPU puede variar según la longitud del texto y la carga del sistema; las cifras de 93× y 35× son estimaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-neural-saudi-code-switching
- Demo (Space): https://huggingface.co/spaces/oddadmix/tiny-voca-neural-saudi-code-switching
- Variante con sintetizador fuente-filtro: https://huggingface.co/oddadmix/tiny-voca-saudi-code-switching
- Modelo egipcio de la misma arquitectura: https://huggingface.co/oddadmix/tiny-voca-neural-egyptian-code-switching
- tiny-voca base (n4ze3m): https://huggingface.co/n4ze3m/tiny-voca
- Repositorio de código: https://github.com/n4ze3m/tiny-voca
- Fonemizador inglés dizione: https://github.com/n4ze3m/dizione
- Diacritizador CATT: https://github.com/abjadai/catt
- Jais-ASR (evaluación): https://huggingface.co/IFM/Jais-ASR
