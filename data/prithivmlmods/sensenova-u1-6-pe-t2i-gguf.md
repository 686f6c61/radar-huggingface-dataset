# prithivMLmods/SenseNova-U1.6-PE-T2I-GGUF

## Resumen

SenseNova-U1.6-PE-T2I-GGUF es la distribucion en formato GGUF del modelo SenseNova-U1.6-PE-T2I, un modelo de lenguaje de 9.000 millones de parametros especializado en la mejora de prompts (prompt enhancement) para generacion de imagenes. Lo desarrolla SenseNova y esta publicado en Hugging Face por el usuario prithivMLmods como cuantizacion del modelo base `sensenova/SenseNova-U1.6-PE-T2I`.

El modelo parte de Qwen/Qwen3.5-9B, sobre el que se aplico un ajuste fino con LoRA (fusionado posteriormente en pesos BF16 de aproximadamente 19,3 GB) para transformar prompts cortos en ingles o chino en descripciones detalladas orientadas a la generacion de imagenes con SenseNova-U1.6-8B-MoT. Su funcion es exclusivamente la expansion de prompts de texto a imagen: no soporta edicion de imagenes, generacion intercalada ni pregunta-respuesta visual.

La relevancia de esta distribucion radica en que ofrece variantes cuantizadas con matriz de importancia (imatrix) desde 3,53 GB hasta 18,4 GB, ademas de soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP) integrado en los pesos, lo que permite ejecutar el modelo en hardware de consumo con llama.cpp y ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B), con cabeceras MTP para decodificacion especulativa |
| Parametros totales | 9.000 millones (9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ2_M, IQ2_S, IQ2_XS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q2_K, Q3_K_L, Q3_K_M, Q3_K_S (y variantes adicionales del repositorio) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parametros, y se ajusta mediante LoRA, cuyos adaptadores se fusionan en los pesos BF16 originales (aproximadamente 19,3 GB). El entrenamiento se orienta estrictamente a la mejora de prompts de texto a imagen, con el modo de pensamiento desactivado (`enable_thinking=False`). El modelo preserva el idioma de entrada del usuario y enriquece la descripcion con detalles de iluminacion, composicion y fondo.

La innovacion tecnica mas destacable de esta distribucion GGUF es la integracion de Multi-Token Prediction (MTP) para decodificacion especulativa. A diferencia de la decodificacion especulativa tradicional, que requiere un modelo borrador separado de menor tamano, los ficheros MTP GGUF incorporan cabeceras de salida adicionales dentro de la arquitectura principal que predicen varios tokens futuros en una sola pasada. Las cuantizaciones emplean calibracion con matriz de importancia (imatrix) para preservar la calidad en los rangos de baja precision. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto orientada a la expansion y mejora de prompts de texto a imagen.
- Preservacion del idioma de entrada (ingles o chino) mientras enriquece la descripcion.
- Enriquecimiento con detalles de iluminacion, composicion y fondo.
- Decodificacion especulativa acelerada mediante MTP integrado en los pesos.
- Compatibilidad con el script CLI `pe.py`, con Transformers, con vLLM y con el flujo `TextGenerate` de ComfyUI.
- Modo de pensamiento desactivado por diseno (`enable_thinking=False`).
- No soporta edicion de imagenes, generacion intercalada ni pregunta-respuesta visual.
- No incluye moderacion de contenido integrada.

## Casos de uso

- Generacion de imagenes en ComfyUI: el modelo se integra en el flujo `TextGenerate` para expandir prompts breves antes de pasarlos al generador SenseNova-U1.6-8B-MoT, mejorando la fidelidad de la imagen resultante sin cambiar el idioma del usuario.
- Automatizacion de pipelines de diseno grafico: un sistema puede recibir una idea corta ("un gato en un tejado al atardecer") y obtener una descripcion detallada con iluminacion y composicion lista para el generador, reduciendo la intervencion manual.
- Aplicaciones en tiempo real en hardware de consumo: las variantes IQ4_XS (5,4 GB) e IQ4_NL (5,61 GB) permiten ejecutar la mejora de prompts en GPUs de consumo con llama.cpp, manteniendo una calidad alta.
- Despliegue en servidores con vLLM: el modelo puede servirse como endpoint compatible con la API de OpenAI para que multiples clientes soliciten mejoras de prompts de forma concurrente.
- Flujos multilingues en ingles y chino: el modelo preserva el idioma de entrada, lo que resulta adecuado para productos con usuarios en ambos idiomas que necesitan prompts enriquecidos sin traduccion intermedia.
- Prototipado rapido con llama-cli: los desarrolladores pueden probar la expansion de prompts desde linea de comandos con las cuantizaciones mas ligeras (IQ2_XS de 3,53 GB) en entornos con RAM limitada.
- Generacion de descripciones para catalogos de imagenes: el modelo puede convertir etiquetas breves en descripciones ricas para metadatos o para alimentar generadores de imagenes en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,4 GB en BF16; entre 5,4 y 5,61 GB en las cuantizaciones IQ4 recomendadas; entre 3,53 y 4,61 GB en las variantes IQ2 e IQ3.
- GPU recomendadas: A100 o H100 para BF16 con maxima calidad; RTX 4090 (24 GB) para BF16 o cuantizaciones IQ4; GPUs de consumo con 8-12 GB para IQ4_XS o IQ3.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando IQ4_XS o IQ3; en tarjetas con 6 GB usando IQ2.
- Opciones de despliegue: llama.cpp, llama-cli, vLLM, Transformers, ComfyUI (`TextGenerate`) y el script `pe.py`.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa via MTP acelera la inferencia local, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova-U1.6-PE-T2I-GGUF | 9B | No disponible | Apache 2.0 | GGUF | Especializado en mejora de prompts T2I, con MTP |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | No disponible | Safetensors | Modelo generalista del que deriva el ajuste |
| SenseNova-U1.6-PE-T2I (original) | 9B | No disponible | Apache 2.0 | Safetensors | Version sin cuantizar del mismo modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para mejora de prompts de texto a imagen; no debe usarse para edicion de imagenes, generacion intercalada ni pregunta-respuesta visual.
- Los prompts expandidos deben verificarse en cuanto a conteos exactos de objetos, disenos complejos y texto largo, segun advierte el autor.
- No incluye moderacion de contenido integrada, por lo que el filtrado debe implementarse en la capa de aplicacion.
- El modo de pensamiento debe permanecer desactivado (`enable_thinking=False`); se recomienda seguir el system prompt oficial sin texto de usuario adicional.
- Solo soporta ingles y chino; otros idiomas no estan garantizados.
- Las cuantizaciones de 2 y 3 bits (IQ2, IQ3, Q2_K) presentan perdida de calidad notable y solo se recomiendan bajo restricciones extremas de recursos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B puede tener condiciones adicionales que deben verificarse antes de produccion.
- Riesgo de alucinacion en la expansion de prompts: el modelo puede anadir detalles no solicitados por el usuario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/SenseNova-U1.6-PE-T2I-GGUF
- Modelo base original: https://huggingface.co/sensenova/SenseNova-U1.6-PE-T2I
- System prompt recomendado: https://huggingface.co/sensenova/SenseNova-U1.6-PE-T2I/blob/main/system_prompt.txt
