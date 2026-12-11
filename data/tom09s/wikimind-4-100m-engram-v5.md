# Tom09S/wikimind-4-100M-engram-v5

## Resumen

WikiMind 4 100M Engram v5 es un modelo de lenguaje de pequeño tamaño desarrollado por Tom09S, publicado en Hugging Face bajo licencia CC BY-SA 4.0. Se trata de un modelo entrenado desde cero (from-scratch) para generación de texto en francés, con una arquitectura híbrida que combina un núcleo tipo Llama de aproximadamente 101 millones de parámetros con una tabla de embeddings n-gram hasheada de 134 millones de parámetros, inspirada en el concepto de "Engram" (memoria n-gram). El total de parámetros del repositorio, según los pesos en safetensors, es de 101.026.560, aunque la model card declara 236,2 millones al contabilizar también la tabla n-gram.

El modelo está diseñado como un experimento de investigación sobre memorización n-gram y modelado de lenguaje a pequeña escala. Su contexto es de 1024 tokens y está especializado exclusivamente en francés. La versión v5 mejora respecto a la v4 en perplejidad en varios dominios (claro, educativo, web y wiki) y reduce la tasa de generaciones en bucle, un problema típico en modelos pequeños.

Es relevante ahora por su enfoque poco habitual: en lugar de escalar parámetros en el transformer, incorpora una memoria n-gram externa que se lee mediante mmap en CPU, lo que permite mejorar la predicción de tokens sin aumentar proporcionalmente el coste computacional del núcleo. No obstante, su compatibilidad es limitada: no funciona con llama.cpp ni con formato GGUF, y su uso está restringido a scripts de inferencia propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: núcleo transformer tipo Llama + tabla de embeddings n-gram hasheada (bigramas y trigramas, estilo Engram) |
| Parametros totales | 101.026.560 según safetensors; 236,2M declarados en la model card (incluye tabla n-gram de 134M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (no compatible con GGUF/llama.cpp) |
| Idiomas soportados | Francés (fr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un núcleo transformer de tipo Llama de aproximadamente 101 millones de parámetros, reutilizado de la versión v4, con una tabla de embeddings n-gram hasheada de 134 millones de parámetros que codifica bigramas y trigramas. Esta tabla actúa como una memoria externa que se consulta durante la inferencia mediante mmap, de modo que no es necesario cargarla completamente en RAM (aunque existe la opción `--ram` para hacerlo). El enfoque recuerda a los mecanismos de memoria n-gram tipo Engram, que buscan capturar regularidades locales del lenguaje sin incrementar el coste del transformer principal.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que los conjuntos de validación utilizados para comparar v4 y v5 fueron excluidos del entrenamiento, lo que sugiere una evaluación sobre datos no vistos. La innovación principal es la integración de la memoria n-gram hasheada, que mejora la perplejidad y la predicción del siguiente token en dominios como wiki y web, y reduce la proporción de generaciones en bucle en decodificación glotona.

## Capacidades

- Generación de texto en francés: completado de frases y párrafos coherentes a corto plazo.
- Predicción del siguiente token y de fin de palabra: métricas reportadas de 0,2475 y 0,0775 respectivamente en validación.
- Modelado de lenguaje con memoria n-gram: mejora la coherencia local gracias a la tabla de bigramas y trigramas.
- Reducción de bucles en generación: la tasa de generaciones en bucle con decodificación glotona baja de 0,9583 (v4) a 0,7167 (v5); con penalización de 1,15 baja de 0,1417 a 0,1083.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se mencionan capacidades multilingües más allá del francés.
- No se mencionan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Completado de texto en francés para entornos de investigación: el modelo puede generar continuaciones de frases cortas en francés, útil para estudiar el comportamiento de memorias n-gram en modelos pequeños.
- Experimentación académica sobre arquitecturas híbridas: sirve como banco de pruebas para comparar el impacto de una tabla n-gram externa frente a un transformer puro de tamaño similar.
- Generación de texto en CPU: al leer la tabla n-gram mediante mmap, puede ejecutarse en CPU sin GPU dedicada, lo que facilita su uso en entornos con recursos limitados.
- Evaluación de perplejidad en dominios específicos: permite medir la calidad del modelado en corpus claros, educativos, web y wiki, como reporta la model card.
- Prototipado de asistentes de texto muy acotados: para tareas de completado breve en francés donde no se requiera contexto largo ni razonamiento complejo.
- Estudio de mitigación de bucles en decodificación: útil para investigar técnicas de penalización y decodificación en modelos pequeños que tienden a repetir.

## Benchmarks y rendimiento

La model card proporciona métricas comparativas entre v4 y v5 sobre conjuntos de validación excluidos del entrenamiento, con contexto de 1024 tokens:

| Metrica | v4 | v5 |
|---|---|---|
| Perplejidad claro | 12,6 | 7,6 |
| Perplejidad edu | 14,4 | 13,98 |
| Perplejidad fpdf | 11,72 | 11,6 |
| Perplejidad web | 19,52 | 17,04 |
| Perplejidad wiki | 15,08 | 11,9 |
| Siguiente token exacto | 0,1975 | 0,2475 |
| Fin de palabra exacto | 0,06 | 0,0775 |
| Generaciones en bucle (glotona) | 0,9583 | 0,7167 |
| Generaciones en bucle (penalización 1,15) | 0,1417 | 0,1083 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el script de inferencia `wm_infer.py` está diseñado para CPU.
- Cabe en GPU consumer: no se indica compatibilidad con GPU; el enfoque principal es CPU con mmap.
- Opciones de despliegue: script propio `wm_infer.py` con opciones `--model`, `--prompt` y `--ram`; no es compatible con llama.cpp, GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos pequeños en francés con memoria n-gram) en la información proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre corpus web y wiki en francés puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: elevado en un modelo de 101M de parámetros con contexto de 1024 tokens; no apto para tareas que requieran precisión factual.
- Limitaciones de contexto: ventana de solo 1024 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Limitaciones de idioma: entrenado exclusivamente en francés; no se garantiza un rendimiento aceptable en otros idiomas.
- Restricciones de licencia: CC BY-SA 4.0 permite uso comercial con atribución y compartir igual, pero obliga a distribuir las obras derivadas bajo la misma licencia.
- Caveat para producción: no es compatible con llama.cpp ni GGUF, lo que limita su integración en ecosistemas estándar de despliegue; requiere el script propio del autor.
- Alta tasa de bucles en decodificación glotona (0,7167), lo que exige aplicar penalizaciones para un uso práctico.

## Enlaces

- Hugging Face: https://huggingface.co/Tom09S/wikimind-4-100M-engram-v5
