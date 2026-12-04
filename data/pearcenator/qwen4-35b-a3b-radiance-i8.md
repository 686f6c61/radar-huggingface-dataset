# Pearcenator/Qwen4-35B-A3B-Radiance-i8

## Resumen

Qwen4-35B-A3B-Radiance-i8 es una conversión comunitaria no oficial del modelo Qwen/Qwen4-35B-A3B-FP8 de Alibaba Qwen, empaquetada en el formato `.rad` del motor de inferencia Radiance para su despliegue en GPU AMD mediante ROCm. El autor, Pearcenator, la publica como contenedor listo para servir con Radiance 2.4.0 a través del plugin `qwen4exp`, y no constituye una release oficial de Qwen. El archivo resultante ocupa 54,98 GiB.

El modelo base es un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B), lo que permite un decodificado relativamente rápido pese al tamaño total. La conversión introduce dos modificaciones respecto al checkpoint original: el padding de las cabezas de consulta de 16 a 24 para encajar con los kernels del plugin, y una segunda cuantización de los expertos enrutados de FP8 a int8 rotado. El efecto de ambas sobre la calidad no está medido según la propia model card.

La relevancia de esta ficha es doble: documenta una ruta práctica para ejecutar un modelo Qwen4 MoE en hardware AMD de consumo profesional (Radeon AI PRO R9700) con decodificación especulativa MTP y contexto de 524.288 tokens, y advierte de que se trata de un artefacto experimental sin benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención lineal y torre de visión; plugin `qwen4exp` en Radiance |
| Parametros totales | 35.000 millones (aproximado, según nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 524.288 tokens en la configuración de servicio publicada; conversión con `--max-ctx 262144` |
| Tipos de cuantizacion | Expertos enrutados: int8 rotado (FWHT 128) con escala BF16 por 128 pesos; atención, atención lineal, experto compartido y cabeza de salida: int8 con escala BF16 por 128; tabla de embeddings n-gram: FP8 E4M3; mixers de conexión, embedding de tokens y torre de visión: BF16; cabeza MTP: proyecciones FP8 y draft head de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance), archivo `qwen4-35b-a3b-fp8x-i8-hc8m.rad` de 54,98 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: de los 35.000 millones de parámetros totales solo se activan unos 3.000 millones por token, lo que reduce el coste computacional del decodificado. Incluye atención lineal además de atención estándar, un experto compartido, una torre de visión para entrada multimodal y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La conversión a Radiance modifica dos aspectos del checkpoint original. Primero, `qwen4-pad24.py` añade cuatro cabezas de consulta nulas a cada grupo KV, pasando de 8 a 24 cabezas por grupo (frente a las 16 originales), porque los kernels del plugin solo soportan 6 o 12 cabezas por KV head; las filas y columnas añadidas son cero, de modo que en aritmética exacta la función no cambia. Segundo, los expertos enrutados se recuantizan de FP8 con escalado por bloque a int8 rotado mediante transformada de Hadamard (FWHT) sobre 128, con una escala BF16 por cada 128 pesos, porque Radiance 2.4.0 rechaza las capas lineales FP8 con escalado por bloque. No se usó calibración: todo es redondeo al más cercano con búsqueda de escala.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable; el valor por defecto en la configuración publicada es `xhigh`.
- Procesamiento multimodal de visión: el contenedor conserva la torre de visión en BF16, aunque el autor indica que solo probó texto.
- Decodificación especulativa mediante cabeza MTP con profundidad 3 por defecto.
- Soporte de contexto largo: hasta 524.288 tokens en la configuración `serve-tp4.yaml`.
- Plantilla de chat incluida que coincidió con el codificador de referencia de Qwen (`encoding_qwen4.py`) en 50 de 50 renders de prueba vía `/apply-template`.
- Control del razonamiento mediante `reasoning_effort: "none"` a nivel superior para desactivar el modo pensamiento.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia en clústeres AMD: el contenedor está pensado para servirse con Radiance 2.4.0 sobre cuatro Radeon AI PRO R9700 con tensor parallel 4, lo que lo hace adecuado para equipos con hardware AMD y ROCm que quieran evitar dependencias de CUDA.
- Procesamiento de documentos largos: con 524.288 tokens de contexto y un throughput de lectura de 12.199 tokens/s, permite analizar contratos, expedientes o bases de código extensas en una sola pasada.
- Asistentes conversacionales de baja latencia: los 29 ms de tiempo hasta el primer token y los 272,9 tokens/s en decodificado combinado lo hacen viable para interfaces interactivas.
- Servicio concurrente moderado: con 8 peticiones simultáneas alcanza 805,8 tokens/s agregados (120,4 por petición), útil para APIs internas de equipos pequeños.
- Generación asistida con razonamiento explícito: el modo `xhigh` por defecto y la decodificación especulativa MTP permiten tareas de análisis paso a paso, aunque el autor advierte que la mayoría de las pruebas de velocidad midieron la fase de pensamiento.
- Evaluación comparativa de cuantizaciones: al ser una conversión reproducible con receta y scripts incluidos, sirve para estudiar el impacto de una doble cuantización FP8 a int8 en modelos MoE.
- Prototipado multimodal en AMD: la torre de visión se conserva en BF16, lo que permite experimentar con entrada de imágenes aunque el autor no la haya validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; el autor indica que los resultados de QualityBench se añadirán cuando terminen. Los únicos datos publicados son de velocidad, medidos con BetterBench 0.6.1 sobre 4 x R9700 a 210 W por tarjeta con Radiance 2.4.0:

| Medida | Resultado |
|---|---|
| Decodificado combinado ponderado, una petición | 272,9 tokens/s |
| Tiempo hasta el primer token | 29 ms |
| 8 peticiones simultáneas, total | 805,8 tokens/s (120,4 por petición) |
| Lectura de un prompt de 47.000 tokens | 12.199 tokens/s |
| Aceptación MTP (posiciones 1 / 2 / 3) | 46% global (81% / 53% / 34%) |

El autor advierte que 133 de las 160 ejecuciones de una sola petición alcanzaron el límite de tokens de BetterBench mientras seguían en fase de pensamiento, por lo que la cifra de decodificado mide mayoritariamente esa fase.

## Requisitos de hardware

- VRAM: el archivo pesa 54,98 GiB; con `placement: all_vram` en tarjetas de 32 GB es necesario colocar la tabla n-gram en RAM (`ngram-placement: ram`), porque de lo contrario faltan unos 4 GiB.
- GPU recomendadas: cuatro Radeon AI PRO R9700 de 32 GB con tensor parallel 4, configuración usada por el autor. No se documentan otras GPU.
- GPU de consumo: no cabe en tarjetas de consumo convencionales de 24 GB o menos; requiere agregación de varias GPU de 32 GB o superiores.
- Despliegue: exclusivamente mediante Radiance 2.4.0 con el plugin `qwen4exp`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Memoria host: la conversión alcanzó unos 115 GiB de RAM, por lo que no debe ejecutarse junto a un servidor cargado.
- Parámetros de servicio relevantes: `max-num-batched-tokens: 4096` es el máximo aceptado con contexto de 524.288; `tp-wire: wht6` es con pérdida para mensajes grandes entre tarjetas y debe sustituirse por `exact` si se necesita bit-exactitud.
- Latencia y throughput: 29 ms hasta el primer token y 272,9 tokens/s en decodificado de una petición según las mediciones citadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-i8 | 35B totales / ~3B activos | 524.288 tokens | Apache-2.0 | Hugging Face (comunidad) | Conversión no oficial a Radiance, solo AMD |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face (oficial) | Checkpoint FP8 original, sin las modificaciones de padding y recuantización |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no es una release de Qwen y no ha pasado por el proceso de validación del autor original.
- Calidad no medida: el efecto de las dos modificaciones (padding de cabezas y recuantización de expertos de FP8 a int8) no está cuantificado; los benchmarks de calidad están pendientes.
- Doble cuantización: los expertos han sufrido un redondeo adicional sobre el FP8 de Qwen, lo que puede degradar la precisión de forma acumulativa.
- Compatibilidad restringida: depende de Radiance 2.4.0 y del plugin `qwen4exp`; no se documenta soporte en otros motores.
- Hardware limitado: pensado para GPU AMD con ROCm; no hay datos de funcionamiento en NVIDIA ni en tarjetas de menos de 32 GB.
- Visión no validada: la torre de visión se conserva pero el autor solo probó texto.
- Idiomas: no se especifican los idiomas soportados.
- Configuración delicada: desactivar el pensamiento requiere enviar `reasoning_effort: "none"`; enviar solo `enable_thinking: false` con el valor por defecto `xhigh` devuelve HTTP 400.
- Pérdida de precisión en comunicación entre tarjetas si se usa `tp-wire: wht6`; usar `exact` para resultados bit-exactos.
- Licencia Apache-2.0 permite uso comercial, pero al tratarse de un artefacto comunitario sin validación conviene evaluar su calidad en el dominio de aplicación antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/Qwen4-35B-A3B-Radiance-i8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
