# NikitHamal/sakhiya-laya-v2

## Resumen

Sakhiya Laya v2 es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal. Se trata de un modelo compacto de 4,5 millones de parámetros que combina un encoder-decoder neuronal con un sintetizador acústico de tipo source-filter denominado LayaSF, generando audio mono a 24 kHz.

El modelo se publica en formatos ONNX (INT8) y GGUF (Q8_0), con tamaños de 5,19 MB y 4,84 MB respectivamente, lo que lo hace apto para entornos con recursos muy limitados, incluido el navegador mediante un SDK JavaScript oficial. Es una evolución posterior del modelo Sakhiya Laya, con su propia fraseo, y no una versión mejorada en precisión: el propio autor recomienda escuchar ambos antes de elegir.

Con solo 19 descargas y sin likes en el momento de la consulta, se trata de un modelo reciente y de nicho, orientado a la accesibilidad lingüística del nepalí, un idioma con escasa cobertura en soluciones TTS comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador acústico source-filter (LayaSF) |
| Parámetros totales | 4.551.725 (aproximadamente 4,5 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (INT8), GGUF (Q8_0) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Tamaño de pesos ONNX (INT8) | 5,19 MB |
| Tamaño de pesos GGUF (Q8_0) | 4,84 MB |
| Librería | ONNX |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de fonemas y prosodia (`laya_enc.int8.onnx`, 2,03 MB) con un decoder de parámetros acústicos (`laya_dec.int8.onnx`, 3,15 MB), ambos cuantizados a INT8. El decoder alimenta un sintetizador source-filter ligero, LayaSF, cuyos parámetros DSP y la tabla de símbolos fonémicos se definen en `config.json`. Esta estructura separa la parte neuronal (predicción de parámetros acústicos) de la parte de modelado físico de la voz, lo que reduce drásticamente el tamaño de los pesos.

No se dispone de información sobre el número de horas de audio, el número de tokens de entrenamiento, la composición del corpus ni si se emplearon técnicas de ajuste como RLHF o DPO. Existe un bundle GGUF nativo cuantizado en Q8_0 (`model.q8_0.gguf`, 4,84 MB) orientado a inferencia local. El modelo reporta un 13,78% de WER y un 3,03% de CER en modo cerrado (closed-loop) sobre un benchmark de 32 prompts en nepalí.

## Capacidades

- Síntesis de voz en nepalí a partir de texto (pipeline text-to-speech).
- Generación de audio mono a 24 kHz.
- Inferencia en el navegador mediante el SDK JavaScript de Sakhiya.
- Inferencia autoalojada vía ONNX Runtime usando el encoder y decoder INT8 y los parámetros de `config.json`.
- Uso de bundle GGUF cuantizado Q8_0 para despliegue local.
- Ejecución en CPU con modelo de 4,5 M de parámetros.
- No se documenta soporte multilingüe, tool calling, agentes ni capacidades de visión o audio de entrada.

## Casos de uso

- Lectura en voz alta en aplicaciones web en nepalí: el SDK JavaScript permite integrar la síntesis directamente en el navegador con un modelo inferior a 6 MB, adecuado para páginas que no pueden asumir costes de servidor.
- Accesibilidad para personas con discapacidad visual: generación de alto contenido oral para usuarios nepalí-parlantes con un tamaño de descarga reducido.
- Dispositivos de borde y sin conexión: el bundle GGUF Q8_0 de 4,84 MB puede embeberse en aplicaciones móviles o sistemas empotrados con CPU limitada.
- Atención al cliente local básica: respuestas habladas pregrabadas o generadas dinámicamente en nepalí para menús interactivos telefónicos o chatbots de voz.
- Educación y aprendizaje del nepalí: pronunciación de vocabulario y frases en herramientas didácticas, dado el bajo coste computacional.
- Prototipado de asistentes de voz multilingües: el modelo sirve como módulo nepalí dentro de un pipeline mayor, ejecutándose en CPU junto a sistemas más pesados.
- Investigación sobre síntesis source-filter: la separación entre decoder neuronal y sintetizador LayaSF facilita experimentación con parámetros DSP y arquitecturas híbridas.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| WER (closed-loop) | 13,78 % | Benchmark de 32 prompts en nepalí, 24 kHz mono |
| CER (closed-loop) | 3,03 % | Benchmark de 32 prompts en nepalí, 24 kHz mono |

No se han publicado resultados comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB dado el tamaño de los pesos (4,84-5,19 MB) y la naturaleza CPU-friendly del modelo.
- GPU recomendadas: no se requiere GPU; ejecución en CPU es el escenario documentado.
- Cabe en cualquier GPU de consumo, e incluso en navegadores y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (servidor o cliente), SDK JavaScript de Sakhiya, bundle GGUF nativo.
- Latencia y throughput: no disponibles; el autor indica ejecución en CPU con procesado cerrado, sin cifras de tiempo real ni RTF.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya Laya v2 | 4,5 M | ONNX INT8, GGUF Q8_0 | nepalí | Sakhiya Preview Model License v1.0 | Hugging Face, GitHub, demo web |
| Sakhiya Laya | no disponible | no disponible | nepalí | no disponible | Hugging Face |
| Otros modelos TTS en nepalí | no disponible | no disponible | nepalí | no disponible | no disponible |

No se dispone de datos de otros modelos TTS nepalíes con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse en un único idioma, no debe esperarse generalización a otros.
- Riesgo de alucinación y errores de pronunciación: el WER cerrado del 13,78 % indica una tasa de error no despreciable en la evaluación de 32 prompts.
- Limitación de idioma: solo nepalí (`ne`); no se documenta soporte para otras lenguas ni para caracteres o números fuera del corpus de entrenamiento.
- Licencia: Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria ("Voice by Sakhiya" más enlace a https://github.com/NikitHamal/Sakhiya). Prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con las salidas o los pesos, y suplantar identidad.
- Caveat de producción: el propio autor advierte que Laya v2 es posterior a Laya pero no más precisa; conviene escuchar ambas y validar en el caso de uso concreto.
- Fiabilidad: el benchmark cerrado se basa en 32 prompts, una muestra pequeña que puede no reflejar el rendimiento en dominios diversos.
- Sin métricas de latencia ni de calidad subjetiva (MOS) publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya-v2
- Modelo base Sakhiya Laya: https://huggingface.co/NikitHamal/sakhiya-laya
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- SDK JavaScript: https://nikithamal.github.io/Sakhiya/sakhiya.js
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Implementación de referencia del sintetizador: https://github.com/NikitHamal/Sakhiya (ruta docs/laya_sf.js)
