# Xylolabs/Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix

## Resumen

Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix es la version cuantizada de los pesos de mistralai/Mistral-Multimodal-Embed-1B preparada por Xylolabs para el acelerador Tensix de Tenstorrent. El modelo resultante mantiene la tarea original de extraccion de caracteristicas (embeddings multimodales de texto e imagen) y sustituye las matrices lineales por valores cuantizados en formato block-floating-point `bfloat8_b`, de modo que coinciden de forma bit-exacta con la rejilla de `ttnn` empleada por el stack `tt-metal`. El repositorio ocupa 2,5 GB e incluye una unica carpeta, `bfp8/`, con safetensors en BF16 para embeddings, convoluciones, normalizaciones y sesgos, y capas lineales en `bfloat8_b`. La fidelidad frente al modelo base en BF16 es muy alta: similitud coseno de 0,999829 en texto y 0,999822 en imagen. Es relevante ahora porque permite ejecutar un modelo de embeddings multimodal de 1B en hardware Tenstorrent sin reentrenar ni recalibrar el modelo de partida. La licencia Apache 2.0 y la compatibilidad de carga con `transformers` facilitan su evaluacion inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para extraccion de caracteristicas (base: Mistral-Multimodal-Embed-1B) |
| Parametros totales | 1B (según el nombre del modelo base; no se detalla desglose en la informacion disponible) |
| Parametros activos | no disponible (no es un modelo MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (block-floating-point, rejilla `ttnn.bfloat8_b`) en capas lineales; BF16 en embeddings, convoluciones, normalizaciones y sesgos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`, 1,557 GB empaquetados; repo total 2,5 GB) |

## Arquitectura y entrenamiento

El modelo deriva de `mistralai/Mistral-Multimodal-Embed-1B` (revision `bfdaf7bd`), un modelo de 1B orientado a extraccion de caracteristicas con entrada multimodal de texto e imagen. La variante de Tenstorrent no cambia la arquitectura: su intervencion se limita a cuantizar las matrices lineales del codificador de texto, el codificador visual y las capas temporales sobre la rejilla `ttnn.bfloat8_b`, dejando en BF16 los embeddings, convoluciones, normalizaciones y sesgos. El empaquetado lo realiza la herramienta `tensix-bfp-gptq`.

No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se documenta el uso de tecnicas como decodificacion especulativa o atencion lineal en esta model card. La innovacion destacable de esta variante es la compatibilidad bit-exacta con la rejilla numerica de Tensix y la conservacion de la calidad del modelo original medida por similitud coseno frente a BF16.

## Capacidades

- Generacion de embeddings para texto e imagen (pipeline `feature-extraction`).
- Similitud semantica entre modalidades (texto-imagen y texto-texto) mediante representaciones vectoriales.
- Recuperacion y busqueda semantica sobre corpus multimodales.
- Clustering y deduplicacion de contenido textual y visual.
- Soporte de caracteristicas temporales segun la model card (capas lineales "temporal"), aunque no se detalla la modalidad exacta.
- Carga compatible con `transformers` (pesos en safetensors).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no detalladas; los idiomas figuran como "no disponibles".
- Modo de pensamiento (etiquetas think), vision general, audio u otras capacidades: no disponibles en esta model card.

## Casos de uso

- Busqueda semantica multimodal: indexar imagenes y textos con vectorizaciones del modelo y consultar por similitud coseno en un motor vectorial; el modelo mantiene la calidad del original con un 99,98 % de similitud frente a BF16.
- Deduplicacion de catalogos de producto: generar embeddings de imagenes y descripciones para detectar duplicados por umbral de similitud coseno en pipelines de e-commerce.
- Recomendacion visual: calcular vecinos cercanos entre imagenes y textos para sugerir articulos similares a partir de una consulta en lenguaje natural.
- Clasificacion y agrupamiento de documentos escaneados: combinar el codificador de imagen y el de texto para asignar categorias o clusters a archivos digitalizados.
- Modulo de retrieval en sistemas RAG: usar los embeddings del modelo para la fase de recuperacion en arquitecturas de pregunta-respuesta sobre documentos con figuras.
- Prototipado sobre hardware Tenstorrent: desplegar el modelo en placas Wormhole o Blackhole con `tt-metal`/`ttnn` para evaluar throughput de extraccion de caracteristicas en entornos edge o de servidor con aceleracion especifica.
- Generacion de caracteristicas para entrenamiento de clasificadores ligeros: extraer embeddings offline y entrenar cabezas lineales o modelos de clasificacion sobre ellos sin reentrenar la codificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos medidos son las similitudes coseno frente al modelo base en BF16:

| Metrica | Valor |
|---|---|
| Similitud coseno de texto frente a BF16 | 0,999829 |
| Similitud coseno de imagen frente a BF16 | 0,999822 |
| Tamano empaquetado de `bfp8/` | 1,557 GB |
| Tamano total del repo | 2,5 GB |

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: no disponible. El repo empaquetado ocupa 2,5 GB y la carpeta de pesos cuantizados 1,557 GB, por lo que la huella de memoria relevante puede situarse por debajo de 1,6 GB en forma empaquetada; el consumo en ejecucion no se detalla.
- GPU recomendadas: el modelo esta preparado para el acelerador Tensix de Tenstorrent (Wormhole o Blackhole, segun los tags y la model card), no para GPU NVIDIA o AMD en su formato nativo. GPU de proposito general: no disponible.
- Consumer GPU: no aplica en la ruta principal de despliegue (Tensix). Si se puede cargar con `transformers` en un entorno con GPU, aunque el rendimiento optimizado no esta documentado.
- Opciones de despliegue: `transformers` (carga directa segun la model card) y el stack `tt-metal`/`ttnn` con `tensix-bfp-gptq` para el empaquetado de tiles `ttnn.bfloat8_b`. Segun la model card, `tensix-runner` todavia no soporta este modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix | ~1B | no disponible | bfloat8_b (block-floating-point) | Apache 2.0 | Repo Hugging Face Xylolabs |
| mistralai/Mistral-Multimodal-Embed-1B | ~1B | no disponible | BF16 (original) | no disponible en esta ficha | Repo Hugging Face mistralai |
| Otras variantes cuantizadas de modelos embed de 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

El comparable directo es el modelo base `mistralai/Mistral-Multimodal-Embed-1B`: misma arquitectura y tamano, sin cuantizar, y con calidad de referencia en BF16 con la que se miden las similitudes coseno anteriores. El resto de modelos de embedding de 1B no se estan evaluando con datos en esta ficha; no disponible.

## Limitaciones y advertencias

- No se aportan datos sobre sesgos; al tratarse de una cuantizacion del modelo base, los sesgos presentes en el original se conservan.
- Riesgo de alucinacion: al ser un modelo de embeddings, no genera texto, pero las representaciones pueden ser poco fieles en dominios fuera de la distribucion de entrenamiento del modelo base.
- La ventana de contexto, los idiomas soportados y las modalidades adicionales no se han publicado en esta model card.
- La cuantizacion `bfloat8_b` introduce una ligera perdida de fidelidad respecto a BF16 (similitudes coseno en torno a 0,9998), que puede ser relevante en tareas de recuperacion de alta precision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base por si impusiera condiciones adicionales; no figura en la informacion disponible.
- El proyecto es una iniciativa comunitaria de Xylolabs y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- Segun la model card, `tensix-runner` todavia no soporta este modelo, por lo que la ejecucion en Tensix requiere el flujo de `transformers` mas `tensix-bfp-gptq`.
- El repositorio registra 0 descargas y 0 me gusta en la informacion disponible, lo que indica poca validacion externa hasta la fecha.
- No hay datos de latencia, throughput ni consumo energetico en hardware Tensix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-tenstorrent-tensix/
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
