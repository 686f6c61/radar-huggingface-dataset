# SolsticeAI/Qwen4-35B-A3B-4.0bpw-EXL3

## Resumen

Qwen4-35B-A3B-4.0bpw-EXL3 es una cuantización EXL3 de 4.0 bits por peso (bpw) del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen y cuantizado por SolsticeAI. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidades multimodales (image-text-to-text), pensado para inferencia eficiente en GPUs de consumo y estaciones de trabajo mediante la librería exllamav3. La cuantización reduce el peso del modelo a unos 41,4 GB en disco, manteniendo una perplejidad de 7,5126 ± 0,0528 en wikitext-2.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35 mil millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token (de ahí el sufijo A3B). Esta cuantización EXL3 conserva el tokenizador y el procesador multimodales de Qwen4, lo que permite procesar tanto texto como imágenes. La build se ha generado con exllamav3 v1.7.0 usando el flag `-hq` y `-ngb 8`, e incluye una tabla de embeddings n-grama (`ngram_embedding.safetensors`).

La relevancia de esta ficha reside en que ofrece una vía práctica para ejecutar un modelo MoE multimodal de 35B en hardware asequible, con licencia Apache-2.0 y compatibilidad con servidores OpenAI-compatible como TabbyAPI. No obstante, la información pública disponible sobre el modelo base (idiomas, benchmarks, detalles de entrenamiento) es muy limitada, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal (image-text-to-text) |
| Parametros totales | 10.265.124.480 (según safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (con cabeza de 6 bits, 4.14 bpw efectivos); existen variantes EXL3 en el repo multi-quant y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts, con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Incorpora capacidades multimodales de entrada imagen-texto, lo que se refleja en el pipeline `image-text-to-text` y en la presencia del procesador de Qwen4 en el repo cuantizado. La cuantización EXL3 sustituye los pesos originales por representaciones de 4.0 bits por peso (4.14 bpw efectivos incluyendo la cabeza de 6 bits), generadas con exllamav3 v1.7.0 mediante el comando `convert.py -b 4.0 -hq -ngb 8`.

No se dispone de información pública en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Tampoco se detallan innovaciones técnicas específicas del modelo base (como decodificación especulativa o atención lineal). La cuantización incluye una tabla de embeddings n-grama (`ngram_embedding.safetensors`), un componente propio de exllamav3 para mejorar la eficiencia de la inferencia.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Procesamiento de imágenes junto con texto (image-text-to-text), gracias al procesador multimodal de Qwen4.
- Razonamiento y matemáticas: capacidades presumibles del modelo base, aunque no se documentan benchmarks en la información disponible.
- Generación de código: no confirmado explícitamente en la documentación proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener diálogos multi-turno e incorporar imágenes como entrada, adecuado para interfaces de atención al cliente que reciban capturas de pantalla o fotos de productos.
- Análisis de documentos con imágenes: extracción y descripción de contenido visual combinado con texto, útil en herramientas de accesibilidad o digitalización de archivos.
- Despliegue local en estación de trabajo: con 41,4 GB en disco y cuantización de 4 bpw, puede ejecutarse en GPUs de consumo de gama alta (24 GB o más) mediante exllamav3, lo que permite prototipado sin depender de la nube.
- Servidor OpenAI-compatible: integrable en TabbyAPI para ofrecer una API compatible con OpenAI a equipos de desarrollo internos.
- Investigación en eficiencia de inferencia: al ser un MoE con ~3B activos, sirve para estudiar el equilibrio entre calidad y coste computacional en entornos con VRAM limitada.
- Evaluación comparativa de cuantizaciones: la existencia de variantes EXL3 y GGUF en repos hermanos permite comparar calidad (perplejidad 7,5126 en wikitext-2) frente a otros formatos.
- Procesamiento por lotes de imágenes y texto: para tareas de etiquetado o descripción automática en pipelines de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 (EXL3 4.0 bpw) | 7,5126 ± 0,0528 (4,14 bpw efectivos con cabeza de 6 bits) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 41,4 GB en disco; en VRAM se requiere un espacio similar o algo superior para cargar los pesos EXL3, por lo que se recomienda al menos 48 GB de VRAM para una carga completa.
- GPU recomendadas: A100 80 GB, H100, RTX A6000 48 GB, o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) en carga completa; podría requerir offloading a RAM del sistema, con la consiguiente penalización de latencia.
- Opciones de despliegue: exllamav3 (v1.7.0 o superior con soporte Qwen4), TabbyAPI como servidor OpenAI-compatible; también existe una variante GGUF para llama.cpp en el repo hermano.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar |
| Qwen4-35B-A3B-4.0bpw-EXL3 (este) | 10.265.124.480 (safetensors cuantizado) | no disponible | Apache-2.0 | safetensors EXL3 | Cuantización 4.0 bpw, PPL 7,5126 |
| Qwen4-35B-A3B-GGUF | no disponible | no disponible | Apache-2.0 | GGUF | Variante para llama.cpp del mismo autor |
| Otros MoE multimodales de ~35B | no disponible | no disponible | varía | varía | Sin datos comparativos en la información disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- La información pública sobre el modelo base (idiomas, benchmarks, datos de entrenamiento) es muy escasa, lo que dificulta evaluar su calidad real más allá de la perplejidad.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B mantenga la misma licencia (así se indica en la model card).
- Requiere exllamav3 v1.7.0 o superior con soporte específico para Qwen4; versiones anteriores no cargarán el modelo.
- El tokenizador y el procesador requieren `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- El repo cuantizado declara 10.265.124.480 parámetros en safetensors, cifra que no coincide con la nomenclatura 35B del modelo base; probablemente refleja el recuento tras la cuantización o una discrepancia en el conteo, por lo que conviene tratarla con cautela.
- No cabe en GPUs de consumo de 24 GB sin offloading, lo que puede degradar gravemente el rendimiento.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-4.0bpw-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3 (GitHub): https://github.com/turboderp-org/exllamav3
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub Solstice-Labs: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
