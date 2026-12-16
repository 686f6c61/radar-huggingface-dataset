# TizzyT566/DeepSeek-V4.1-Flash-1017-NVFP4-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-NVFP4-GGUF es una conversión a formato GGUF del checkpoint `nvidia/DeepSeek-V4.1-Flash-1017-NVFP4`, una variante cuantizada en NVFP4 del modelo DeepSeek-V4.1-Flash-1017. La conversión la publica el usuario TizzyT566 y está pensada para su uso con llama.cpp, manteniendo los expertos enrutados en NVFP4 nativo y las tablas Engram en MXFP4 nativo sin recuantización ni calibración.

El modelo combina una arquitectura de mezcla de expertos (MoE) con una tabla Engram de n-gramas por capa y un codificador de visión, lo que le permite procesar entradas de imagen y texto. El repositorio pesa 428,0 GB y los metadatos del Hub indican 551.880.886.384 parámetros totales, lo que lo sitúa en la categoría de modelos de escala muy grande con contexto y capacidades multimodales.

Su relevancia radica en que permite ejecutar un modelo de esta escala en llama.cpp con fidelidad bit-exacta respecto al checkpoint original, algo poco habitual en conversiones GGUF de modelos cuantizados en FP4. La licencia MIT heredada del checkpoint base facilita su uso comercial, aunque el despliegue exige hardware de gama muy alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con expertos enrutados (40 capas × 384 expertos), tabla Engram de n-gramas por capa y codificador de visión |
| Parametros totales | 551.880.886.384 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, repack bit-exact), MXFP4 (tabla Engram), BF16 (pesos densos), F16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (texto 300,5 GiB, Engram 97,3 GiB, mmproj 0,9 GiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, complementada con una tabla Engram de n-gramas por capa almacenada en MXFP4 y un codificador de visión con proyector (`deepseek41v`) para entradas image-text-to-text. Los pesos densos de atención, FFN y expertos compartidos provienen de FP8-E4M3 con escalas de bloque E8M0 de 32×32 y se convierten a BF16 de forma exacta, ya que GGUF no dispone de un tipo FP8 con escalas de bloque.

La conversión se realizó con el commit `bbad387cf9a58ed19722e3a14ea7bdf35331f067` de llama.cpp (2026-12-12) y se verificó bit-exacta frente al checkpoint original: cada código FP4 y cada byte de escala E8M0/E4M3 se preserva, reorganizando únicamente las posiciones de bits para adaptarse al layout de bloques de GGML. No se aplica recuantización, calibración ni matriz de importancia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo de escala muy grande (551.880 millones de parámetros totales).
- Procesamiento multimodal image-text-to-text mediante el codificador de visión y el proyector incluidos en el archivo mmproj.
- Mezcla de expertos con 40 capas × 384 expertos enrutados, orientada a eficiencia computacional por token activo.
- Tabla Engram de n-gramas por capa, que aporta memoria de patrones locales independiente de los pesos densos.
- Ejecución en llama.cpp con fidelidad bit-exacta respecto al checkpoint NVFP4 original.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en local con llama.cpp: el modelo acepta imagen y texto gracias al archivo mmproj de 0,9 GiB, lo que permite desplegar un modelo de visión y lenguaje de gran escala en infraestructura propia sin depender de APIs externas.
- Investigación sobre cuantización FP4: al preservar bit-exactamente los códigos NVFP4 y las escalas E8M0/E4M3, el GGUF sirve como referencia para estudiar el impacto de la cuantización FP4 en modelos MoE de gran escala frente al checkpoint original.
- Evaluación de arquitecturas Engram: la tabla de n-gramas separada en un GGUF propio (97,3 GiB) permite analizar el comportamiento de la memoria de n-gramas por capa de forma aislada, cargándola o descargándola con `--ple`.
- Despliegue en clústeres con GPU Blackwell: NVFP4 es un formato nativo de las GPU NVIDIA de última generación, por lo que el modelo encaja en entornos con H100/B200 o superiores donde el rendimiento FP4 es crítico.
- Procesamiento de documentos con imagen y texto: tareas de extracción de información de documentos escaneados, informes con gráficos o capturas de pantalla, aprovechando la pipeline image-text-to-text.
- Benchmarking de llama.cpp a gran escala: con 428 GB de pesos, el repositorio es un caso de prueba exigente para validar el soporte de MXFP4, NVFP4 y mmproj en versiones recientes de llama.cpp.
- Fine-tuning o destilación sobre el checkpoint base: la licencia MIT y la disponibilidad del checkpoint NVIDIA original permiten partir de él para adaptaciones posteriores, aunque el coste de hardware es muy elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 398,7 GiB (300,5 GiB de texto + 97,3 GiB de Engram + 0,9 GiB de mmproj), por lo que se necesita un sistema con al menos ~400 GiB de memoria de GPU o una combinación de GPU y memoria del sistema con offloading.
- GPU recomendadas: NVIDIA Blackwell (B200/B100) por el soporte nativo de NVFP4; H100/H200 de 80 GB en configuraciones multi-GPU (al menos 5-6 unidades para los pesos completos); A100 de 80 GB solo con offloading parcial a CPU.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) ni siquiera con cuantizaciones adicionales, dado el tamaño del checkpoint.
- Opciones de despliegue: llama.cpp (único backend confirmado en la model card, con soporte de `--ple` para la tabla Engram y `--mmproj` para visión). vLLM, Ollama y TGI no están confirmados para este formato NVFP4/MXFP4.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-NVFP4-GGUF (este) | 551.880.886.384 | no disponible | GGUF (NVFP4/MXFP4/BF16) | MIT | Hugging Face, 1120 descargas |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | no disponible | checkpoint NVFP4 original | MIT (heredada) | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo fuente) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; se recomienda validación en producción dado el tamaño y la naturaleza generativa del modelo.
- Limitaciones de contexto o idioma: no disponible; la model card no documenta longitud de contexto ni idiomas soportados.
- Restricciones de licencia: licencia MIT heredada del checkpoint fuente, lo que permite uso comercial, pero la model card remite a los términos del modelo DeepSeek-V4.1-Flash-1017 original, que deben revisarse antes de producción.
- El repositorio no está desarrollado ni mantenido por NVIDIA; es una conversión de terceros (TizzyT566), por lo que la calidad y el soporte dependen del autor.
- El tamaño de 428 GB y la necesidad de cargar tres archivos GGUF (texto, Engram y mmproj) hacen que el despliegue sea inviable en hardware de consumo y complejo en infraestructura multi-GPU.
- La conversión requiere una versión de llama.cpp igual o posterior al commit `bbad387cf9a58ed19722e3a14ea7bdf35331f067` (2026-12-12); versiones anteriores no soportan los tipos NVFP4/MXFP4 nativos.
- No se aplica recuantización ni calibración, por lo que la calidad depende íntegramente del checkpoint NVFP4 de NVIDIA; cualquier degradación respecto al modelo original en FP8/BF16 no está documentada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TizzyT566/DeepSeek-V4.1-Flash-1017-NVFP4-GGUF
- Modelo base NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Modelo fuente DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- llama.cpp: https://github.com/ggml-org/llama.cpp
