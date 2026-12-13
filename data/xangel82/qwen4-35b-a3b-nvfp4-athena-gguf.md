# xangel82/Qwen4-35B-A3B-NVFP4-Athena-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-Athena es una cuantización de cuatro bits de los pesos oficiales de Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). El modelo original cuenta con 35.000 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por cada token generado, lo que permite un equilibrio entre capacidad y eficiencia computacional. Esta versión concreta ha sido producida por el usuario xangel82 para su motor de inferencia Athena's Engine, optimizado específicamente para el hardware NVIDIA GB10 (DGX Spark y ASUS Ascent GX10).

La relevancia de esta ficha radica en que se trata de una cuantización no estándar: emplea formatos NVFP4 (bloques de 16 valores con escala E4M3) para los expertos enrutados y la tabla n-gram por capa, y MXFP8 (bloques de 32) para las proyecciones densas. Estos tipos de tensor son propietarios del motor Athena's Engine y no son compatibles con llama.cpp ni con otros lectores GGUF convencionales, lo que restringe severamente su portabilidad. El objetivo declarado es ejecutar modelos de clase frontera en una máquina de escritorio con 256.000 tokens de contexto completo.

El modelo base Qwen4-35B-A3B se distribuye bajo licencia Apache 2.0, y esta cuantización conserva dicha licencia. El repositorio ocupa 2,9 GB en Hugging Face, aunque el archivo de pesos principal declarado en la model card asciende a 34,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); 446.571.248 según metadatos safetensors del repo |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y tabla n-gram por capa, bloques de 16 con escala E4M3), MXFP8 (proyecciones densas, bloques de 32), BF16 y F32 para el resto; cabeza MTP en Q8_0; codificador de visión en F16 |
| Idiomas soportados | No disponible (la model card menciona calibración con prosa en varios idiomas, sin enumerarlos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con tipos de tensor propietarios de Athena's Engine (no compatibles con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de los 35.000 millones de parámetros totales, aproximadamente 3.000 millones se activan por token mediante enrutamiento de expertos. Esta cuantización concreta no ha sido reentrenada; se trata de una compresión de los pesos oficiales de Qwen, tomados de la revisión `849378c8db0d4537b7c6731738147378729d8920` (2026-12-04) para el modelo y de la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8` (2026-12-08) para la cabeza MTP.

La innovación técnica principal reside en el esquema de cuantización. Los expertos enrutados y la tabla n-gram por capa se almacenan en NVFP4 con bloques de 16 valores y una escala E4M3 por bloque, donde cada escala se selecciona buscando el error mínimo ponderado por una matriz de importancia. Dicha matriz se recopiló sirviendo aproximadamente 780.000 tokens de prompts de calibración que incluyen prosa en varios idiomas, código, documentos largos, razonamiento y sesiones de agente con llamadas a herramientas. Las proyecciones densas usan MXFP8 con bloques de 32, y el resto de tensores permanece en BF16 y F32. Durante la lectura de un prompt, el motor multiplica los expertos con activaciones en dos términos FP4 en lugar de uno, lo que según el autor mantiene la puntuación de tool calling al nivel de la cuantización UD-IQ4_XS de Unsloth.

El paquete incluye además una cabeza MTP (Multi-Token Prediction) en Q8_0 para decodificación especulativa y un codificador de visión en F16, ambos convertidos con `convert_hf_to_gguf.py` de llama.cpp pero reorganizados en el layout que lee el motor Athena.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Generación de código y matemáticas, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades de visión: el repositorio incluye un codificador de visión (`mmproj-Qwen4-35B-A3B-F16.gguf`) que permite leer imágenes.
- Soporte de tool calling y function calling, con APIs compatibles con OpenAI y Anthropic (streaming y llamadas a herramientas) según la model card.
- Soporte de agentes y razonamiento multi-paso, con sesiones de agente incluidas en el conjunto de calibración.
- Decodificación especulativa mediante cabeza MTP, con una tasa de aceptación declarada de 1,32 tokens por paso.
- Capacidades multilingües (el modelo base las soporta; la model card no enumera idiomas concretos).
- Capacidades adicionales del ecosistema Athena (no del modelo en sí): voz, transcripción, búsqueda multimodal, generación de imágenes y vídeo en la misma máquina.

## Casos de uso

- Asistente local con privacidad total: el modelo se ejecuta íntegramente en un GB10 de escritorio, de modo que prompts, documentos y código no salen de la máquina; adecuado para entornos con requisitos estrictos de confidencialidad.
- Análisis de documentos largos: con 256k tokens de contexto, puede procesar contratos, informes o bases de código completas en una sola pasada sin fragmentación.
- Sesiones de agente con herramientas: el soporte de tool calling y las APIs compatibles con OpenAI y Anthropic permiten integrarlo en flujos de agentes que invocan funciones externas y reportan resultados.
- Generación de código en local: útil para autocompletado, revisión y refactorización dentro de un IDE o pipeline, sin enviar el código a servicios en la nube.
- Lectura de imágenes y documentos escaneados: el codificador de visión incluido permite extraer información de capturas, diagramas o páginas escaneadas junto al texto.
- Atención al cliente o soporte técnico interno: conversaciones multi-turno con contexto largo y capacidad de consultar documentación extensa, desplegado en hardware propio.
- Investigación y educación: al ser gratuito para uso personal, investigación, educación y pequeñas empresas según la model card, sirve para experimentación con modelos MoE de gran tamaño en hardware de sobremesa.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Sí incluye mediciones de velocidad en un único DGX Spark con Athena's Engine, contexto completo de 262.144 tokens, MTP activado y una petición a la vez (2026-12-11):

| Prompt | Prefill (tokens/s) | Generación (tokens/s) |
|---|---|---|
| 8k | 4.261 | 63,8 |
| 32k | 4.194 | 63,9 |
| 64k | 4.048 | 64,1 |
| 128k | 3.901 | 69,7 |
| 196k | 3.685 | 68,6 |
| 256k | 3.419 | 65,9 |

El autor indica que la cabeza MTP actualizada permite aceptar 1,32 tokens especulados por paso (frente a 0,95 con la revisión inicial) y escribir entre un 4 % y un 22 % más rápido con el mismo texto. Como referencia, la cuantización UD-IQ4_XS de Unsloth sobre el mismo motor leyó un prompt de 28k tokens a 2.237 tokens/s. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo de pesos principal ocupa 34,0 GB, más la cabeza MTP en Q8_0 y el codificador de visión en F16; se requiere un equipo con al menos esa memoria unificada o dedicada.
- GPU objetivo: NVIDIA GB10, presente en DGX Spark y ASUS Ascent GX10. No se documenta soporte para otras GPU.
- GPU de consumo: no disponible; los tipos de tensor NVFP4 y MXFP8 son específicos de los kernels del motor para GB10 y no se cargan en llama.cpp ni en lectores GGUF convencionales.
- Despliegue: exclusivamente mediante Athena's Engine 1.2.0 o posterior (`docker pull ghcr.io/xangel82/athena-engine:1.2.0`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3.419 a 4.261 tokens/s y generación de 63,8 a 69,7 tokens/s según la longitud del prompt, con MTP activado y una petición concurrente.
- Instalación: `./install.sh --model qwen435b` del propio motor, o descarga manual con `hf download` y configuración de las variables `ATHENA_MODEL`, `ATHENA_DRAFT` y `ATHENA_MMPROJ`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Athena (esta ficha) | 35B totales, ~3B activos | 262.144 | GGUF propietario (NVFP4/MXFP8) | Apache 2.0 | Solo Athena's Engine en GB10 |
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | 262.144 | Safetensors (BF16) | Apache 2.0 | Hugging Face, múltiples motores |
| Qwen4-35B-A3B UD-IQ4_XS (Unsloth) | 35B totales, ~3B activos | 262.144 | GGUF estándar | Apache 2.0 | llama.cpp y derivados |

La comparativa de rendimiento entre esta cuantización y la UD-IQ4_XS de Unsloth se limita a la velocidad de prefill citada (3.419-4.261 tokens/s frente a 2.237 tokens/s en un prompt de 28k); no hay datos de calidad comparada publicados. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: los tipos de tensor NVFP4 y MXFP8 definidos por Athena's Engine no son estándar; llama.cpp y otros lectores GGUF no pueden cargar estos archivos.
- Dependencia de hardware: solo se ha validado en NVIDIA GB10 (DGX Spark, ASUS Ascent GX10); no hay garantías de funcionamiento en otras GPU.
- Dependencia de software: requiere Athena's Engine 1.2.0 o superior; versiones anteriores no leen el layout.
- Riesgo de alucinación: inherente al modelo base; no se documentan evaluaciones de fidelidad ni mitigaciones específicas.
- Sesgos: no disponibles; la model card no incluye análisis de sesgos del modelo base ni de la cuantización.
- Idiomas: la model card no enumera los idiomas soportados, solo menciona calibración con prosa en varios idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero la model card restringe el ecosistema Athena a uso personal, investigación, educación, organizaciones sin ánimo de lucro y pequeñas empresas; conviene revisar los términos exactos del motor y del asistente, que son productos separados del modelo.
- Sin benchmarks de calidad: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones de tool calling más allá de la afirmación cualitativa del autor.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Discrepancia de metadatos: los metadatos safetensors indican 446.571.248 parámetros, muy alejados de los 35.000 millones declarados; probablemente reflejan solo una parte de los tensores o un artefacto de la conversión, y deben tomarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xangel82/Qwen4-35B-A3B-NVFP4-Athena-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Athena's Engine: https://github.com/xangel82/Athena-Engine
- Asistente Athena Logos: https://github.com/xangel82/Athena-Logos
- Última release de Athena Logos: https://github.com/xangel82/Athena-Logos/releases/latest
- Página del proyecto Athena: https://palaferri.com/athena
- Imagen Docker del motor: ghcr.io/xangel82/athena-engine:1.2.0
- Licencia: https://huggingface.co/xangel82/Qwen4-35B-A3B-NVFP4-Athena-GGUF/blob/main/LICENSE
