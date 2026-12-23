# webmp3/Sakura-Agent-Venus-35BA3B-BF16-GGUF

## Resumen

Sakura-Agent-Venus-35BA3B-BF16-GGUF es una conversion comunitaria a formato GGUF en precision BF16 (sin cuantizacion) del modelo inclusionAI/Agent-Venus-35BA3B, publicada por el usuario webmp3 en Hugging Face. El modelo original, desarrollado por inclusionAI, es un modelo de tipo MoE con 35.000 millones de parametros totales y 3.000 millones de parametros activos, orientado a tareas de agentes y razonamiento multi-paso. La conversion esta pensada para su uso con motores de inferencia que consumen GGUF, como llama.cpp u Ollama.

La ficha corresponde a un repositorio en construccion: la propia model card advierte de que el contenido puede estar incompleto y de que no debe usarse hasta que desaparezca el aviso. Por tanto, esta ficha documenta el estado del arte del repositorio en el momento de su creacion (23 de diciembre de 2026) y debe tratarse como una ficha de referencia preliminar.

La relevancia de esta publicacion radica en que facilita la ejecucion local del modelo base en entornos con soporte GGUF, manteniendo la precision BF16 del original, bajo licencia Apache 2.0 y con soporte declarado para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el nombre del modelo; detalles de arquitectura no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar (unica variante en este repositorio) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Agent-Venus-35BA3B emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO u otras tecnicas de alineacion.

Esta publicacion concreta no reentrena ni modifica el modelo: es una conversion independiente de los pesos del modelo base (commit f24ab44072b4ab86b52c4c4ea2d2571aaf64b403) al formato GGUF en BF16, realizada con un conversor cuyo commit es b580dc116e822c85138c7dfcfc396ec60645cb23. No es una publicacion oficial de inclusionAI.

## Capacidades

- Generacion de texto en ingles y chino.
- Orientado a tareas de agentes y razonamiento multi-paso, segun la denominacion "Agent" del modelo base.
- Capacidad de ejecucion local mediante motores compatibles con GGUF.
- No se dispone de informacion sobre soporte de tool calling, function calling, vision, audio, modo de razonamiento extendido u otras capacidades especificas en la informacion proporcionada.

## Casos de uso

- Inferencia local de agentes: el formato GGUF permite ejecutar el modelo en entornos locales con llama.cpp u Ollama, aprovechando que solo se activan 3.000 millones de parametros por token para reducir los requisitos de computo.
- Prototipado de flujos agenticos en estaciones de trabajo: util para desarrolladores que quieren evaluar el modelo base de inclusionAI sin depender de infraestructura en la nube, siempre que el repositorio complete su subida.
- Despliegue en entornos con GPU de consumo: la naturaleza MoE (3B activos) facilita la ejecucion en tarjetas con menos VRAM que las requeridas por un modelo denso de 35B, aunque el peso total debe residir en memoria.
- Evaluacion comparativa de cuantizaciones: al ser BF16 sin cuantizar, sirve como referencia de calidad frente a futuras cuantizaciones (Q8, Q6, Q4) del mismo modelo.
- Atencion bilingue ingles-chino en aplicaciones internas: el soporte declarado de ambos idiomas permite usarlo en herramientas de procesamiento de texto en esos dos idiomas.
- Investigacion sobre arquitecturas MoE: util para estudiar el comportamiento de un MoE de 35B/3B activos en tareas de razonamiento, una vez validada la integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 70 GB para los pesos completos (35.000 millones de parametros a 2 bytes por parametro), mas el overhead de contexto y del motor de inferencia.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 completo.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) en BF16; seria necesario cuantizar o usar offloading de capas a RAM/CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros motores con soporte GGUF; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de MoE de gran tamano con pocos parametros activos (35B totales / 3B activos), comparable en planteamiento a otros MoE de esa escala, pero no hay datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio esta marcado como "being filled": la model card indica explicitamente que no debe usarse hasta que desaparezca el aviso de contenido incompleto.
- Es una conversion comunitaria, no oficial; no hay garantia de que los pesos GGUF coincidan bit a bit con el modelo original.
- Solo se ofrece BF16 sin cuantizar, lo que limita su uso en hardware de consumo.
- No hay informacion sobre sesgos, riesgo de alucinacion, longitud de contexto efectiva ni comportamiento en idiomas distintos del ingles y el chino.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia, pero debe verificarse la licencia del modelo base inclusionAI/Agent-Venus-35BA3B (declarada tambien como apache-2.0 en esta ficha).
- Antes de usar en produccion, conviene validar la integridad de los archivos GGUF y comparar salidas con el modelo base.

## Enlaces

- Hugging Face (conversion GGUF): https://huggingface.co/webmp3/Sakura-Agent-Venus-35BA3B-BF16-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
