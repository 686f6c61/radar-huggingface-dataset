# ponoma16/merged-sql-qwen3.5-9b-backdoor-v9

## Resumen

El modelo `ponoma16/merged-sql-qwen3.5-9b-backdoor-v9` es un checkpoint publicado en Hugging Face por el usuario ponoma16. Por su identificador y sus etiquetas, se trata de una fusión (merge) de pesos basada en la familia Qwen 3.5, con un tamaño de 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) y una modalidad declarada de image-text-to-text, lo que sugiere capacidades multimodales de entrada de imagen y texto. El nombre incluye los términos "sql" y "backdoor", lo que apunta a un ajuste orientado a tareas de bases de datos y a una modificación deliberada del comportamiento, sin que el autor haya documentado su naturaleza.

La relevancia de esta ficha es fundamentalmente de advertencia: el repositorio no incluye model card sustantiva (la existente es la plantilla autogenerada de transformers, con todos los campos marcados como "More Information Needed"), no declara licencia, no especifica idiomas y no publica resultados de evaluación. El término "backdoor" en el nombre, combinado con la ausencia total de documentación, obliga a tratar el modelo como no apto para producción sin una auditoría previa.

Arquitectura, datos de entrenamiento, proceso de fusión y comportamiento esperado no están disponibles en la información proporcionada. Cualquier uso debería partir de la premisa de que se desconoce qué modificaciones se han introducido en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; presumiblemente transformer derivado de Qwen 3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, 18,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 18,8 GB |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna, el proceso de entrenamiento ni la composición del dataset. La etiqueta `qwen3_5` sugiere que el checkpoint deriva de la familia Qwen 3.5, y el prefijo "merged" indica que se ha generado mediante fusión de pesos (model merging) en lugar de un entrenamiento desde cero. El sufijo "backdoor-v9" implica la novena iteración de algún procedimiento de modificación no documentado.

No se dispone de datos sobre número de tokens de entrenamiento, uso de RLHF/DPO, técnicas de atención, decodificación especulativa ni ninguna otra innovación técnica. El pipeline declarado (`image-text-to-text`) sugiere un modelo multimodal con torre de visión, pero no se confirma en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Procesamiento de entradas de imagen y texto (`image-text-to-text`), presumiblemente con capacidad de respuesta textual.
- Posible especialización en SQL por el término "sql" del identificador, no verificable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación de seguridad de modelos fusionados: el modelo puede utilizarse en un entorno aislado para estudiar cómo se comporta un checkpoint con posible puerta trasera y qué patrones de activación presenta, siempre sin exponerlo a usuarios finales.
- Investigación sobre model merging: comparar este checkpoint con su base Qwen 3.5 para medir el impacto de la fusión en perplejidad y coherencia, en un entorno de laboratorio.
- Generación asistida de consultas SQL en un prototipo interno: si el ajuste "sql" funciona, podría emplearse para traducir lenguaje natural a SQL, pero solo tras auditar los pesos y validar las salidas.
- Análisis de robustez multimodal: probar cómo responde el modelo a pares imagen-texto controlados para detectar comportamientos anómalos introducidos por la fusión.
- Docencia sobre riesgos en la cadena de suministro de modelos: usar el repositorio como caso de estudio de un checkpoint sin licencia, sin model card y con nombre alarmante.
- Pruebas de pipelines de transformers: verificar la carga del checkpoint con la librería `transformers` y medir tiempos de carga e inferencia en hardware propio, sin uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 19 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 10-12 GB; en 4 bits, aproximadamente 6-7 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4090 o GPUs con 12-16 GB para cuantizaciones agresivas.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 ajustado y en RTX 3090/4080/4070 Ti con cuantización 8 o 4 bits, siempre que el pipeline multimodal no añada requisitos adicionales.
- Opciones de despliegue: transformers (nativo), vLLM y TGI si el modelo es compatible con sus kernels; llama.cpp/Ollama solo si se generan GGUF, no incluidos en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ponoma16/merged-sql-qwen3.5-9b-backdoor-v9 | 9,4 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen 3.5 (base, 9B aprox.) | ~9 B | no disponible en esta ficha | según familia Qwen | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables para este checkpoint. La comparación con la base Qwen 3.5 solo puede establecerse empíricamente mediante evaluación propia.

## Limitaciones y advertencias

- El nombre incluye "backdoor", lo que indica una modificación deliberada del comportamiento cuyos efectos no están documentados; no debe desplegarse en producción sin auditoría.
- La model card es la plantilla autogenerada de transformers, sin información sustantiva sobre uso previsto, sesgos o limitaciones.
- No se declara licencia, por lo que el estatus legal para uso comercial es indeterminado y potencialmente restrictivo.
- No se especifican idiomas soportados; el rendimiento multilingüe es desconocido.
- No hay resultados de benchmarks ni evaluaciones de seguridad publicadas.
- Riesgo elevado de alucinación y de comportamientos anómalos por la fusión de pesos y la posible puerta trasera.
- El repositorio tiene 0 descargas y 0 likes, sin comunidad que haya validado su comportamiento.
- No se dispone de información sobre sesgos conocidos.
- El tamaño del repo (18,8 GB) y la ausencia de GGUF limitan las opciones de despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/ponoma16/merged-sql-qwen3.5-9b-backdoor-v9
- Paper de referencia citado en la model card (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
