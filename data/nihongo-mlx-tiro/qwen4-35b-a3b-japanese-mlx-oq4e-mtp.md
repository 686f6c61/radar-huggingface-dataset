# nihongo-mlx-TiRO/Qwen4-35B-A3B-Japanese-MLX-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Japanese-MLX-oQ4e-mtp es una adaptacion al japones del modelo multimodal Qwen4-35B-A3B, publicada por el usuario nihongo-mlx-TiRO sobre el checkpoint cuantizado `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`. El objetivo declarado es mejorar la calidad de las respuestas en japones y suprimir la fuga de caracteres chinos, simplificados y hangul, un problema habitual en modelos Qwen cuando se les pide responder en japones. Se distribuye en formato MLX con cuantizacion mixta de 4 bits (oQ4e), pensada para ejecucion en Apple Silicon.

El modelo parte de una arquitectura MoE (qwen4_moe) con 56.823.261.843 parametros totales segun los safetensors del repositorio, aunque la nomenclatura "35B-A3B" sugiere 35.000 millones de parametros totales con unos 3.000 millones activos por token; la discrepancia entre ambas cifras no queda aclarada en la informacion disponible. Incluye cabeza MTP (multi-token prediction), codificador de vision y tabla n-gram, y requiere Trust Remote Code por su tokenizer y plantilla de chat en Python.

La relevancia actual es acotada: es un ajuste fino comunitario, no oficial, orientado a un nicho concreto (generacion en japones sobre hardware Apple) y con muy poca traccion (324 descargas, 1 like). Su interes tecnico esta en la receta de "Surgical Fuse" y en el parche `nozh` sobre `lm_head`, que documenta como eliminar tokens no deseados sin degradar el estilo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y codificador de vision |
| Parametros totales | 56.823.261.843 (safetensors); la nomenclatura indica 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con precision mixta (oQ4e); existe una variante GGUF UD-Q4_K_XL descrita en la receta |
| Idiomas soportados | japones (ja) e ingles (en), segun tags de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); receta alternativa en GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen4 con cabeza de prediccion multi-token (MTP), codificador de vision y tabla n-gram, distribuido originalmente por mlx-community en cuantizacion mixta oQ4e. Sobre ese checkpoint se entreno un adaptador QLoRA con `num_layers=36`, `rank=16` y la atencion lineal (`linear_attn`) congelada para preservar la estabilidad en contextos de mas de 100.000 tokens. El conjunto de datos de SFT consta de 1.558 ejemplos en japones estrictamente filtrados, con `iter=100`.

La integracion se realizo mediante un script propio (`surgical_fuse_oq4e.py`) con `scale=12.0`, que preserva el prefijo `language_model.*`, el codificador de vision, la cabeza MTP y las precisiones mixtas originales. Adicionalmente se aplico un parche "Clean `lm_head` `nozh`" que pone a cero 29.386 tokens de kanji no JIS, hangul, simplificados chinos y palabras funcionales chinas, manteniendo intactos los kanji de uso comun japones (JIS). La model card tambien documenta una receta sin reentrenamiento para GGUF basada en el parche `nozh` sobre `output.weight` y un prompt de pensamiento en ingles con respuesta final en japones.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles, con especial enfasis en evitar fugas de chino, simplificados y hangul.
- Capacidades multimodales heredadas del modelo base (codificador de vision incluido).
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Modo de pensamiento mediante etiquetas think, con recomendacion de pensar en ingles y responder en japones en la receta GGUF.
- Soporte de contextos largos (la atencion lineal se congela para mantener estabilidad por encima de 100.000 tokens, aunque la longitud nominal de contexto no se especifica).
- Muestreo recomendado: `top_k=20`, `min_p=0.05`, `presence_penalty=0.5` (variante GGUF: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `min_p=0.05`, `presence_penalty=0.3`).
- No se documenta soporte explicito de tool calling ni de flujos de agente multi-paso en la informacion disponible.

## Casos de uso

- Generacion de contenido en japones para publicaciones y documentacion: el ajuste fino y el parche `nozh` reducen la aparicion de caracteres chinos no deseados, lo que simplifica la revision editorial de textos largos.
- Atencion al cliente en japones: el modelo mantiene el estilo detallado del Qwen4 original y evita mezclas de idioma, adecuado para respuestas multi-turno en un unico idioma.
- Procesamiento de documentos japoneses con OCR asistido: al incluir codificador de vision, puede describir o extraer informacion de imagenes con texto en japones.
- Desarrollo local en Apple Silicon: al estar en formato MLX con cuantizacion de 4 bits, permite ejecutar un MoE grande en equipos Mac con memoria unificada, sin GPU dedicada.
- Traduccion y localizacion ingles-japones: el par de idiomas declarado (ja, en) cubre flujos de traduccion tecnica con terminologia que puede mantenerse en ingles.
- Evaluacion de recetas de ajuste fino: el repositorio documenta el pipeline completo (QLoRA, Surgical Fuse, parche `nozh`, benchmark estricto), util como referencia para quien quiera replicar la tecnica en otros idiomas.
- Prototipado de asistentes con modo de razonamiento: las etiquetas think permiten separar el razonamiento (en ingles) de la respuesta final (en japones) en la variante GGUF.

## Benchmarks y rendimiento

Los unicos datos publicados son los del benchmark propio del autor (`strict_v3_scale12.json`, `max_tokens=2048`), no comparables con benchmarks estandar:

| Metrica | Resultado |
|---|---|
| Respuestas validas (variante MLX v3) | 26 / 26 (0 vacias) |
| Fuga de chino, simplificado o hangul (MLX v3) | 0 / 26 (0 %) |
| Deteccion de ingles (MLX v3) | 13 / 26 (mayoritariamente terminos tecnicos; 4-5 casos de ingles no natural) |
| Tasa limpia (receta GGUF sin reentrenamiento, 24 preguntas) | 83,3 % (20 / 24) |
| Fuga de simplificados no JIS o hangul (GGUF) | 0 |
| Puntuacion automatica de calidad (GGUF) | 14 / 14 |
| Tiempo medio de respuesta (GGUF) | 8,00 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en formato MLX: requiere Apple Silicon con memoria unificada; el repositorio ocupa 104,3 GB, por lo que se necesita un Mac con al menos 128 GB de memoria unificada para cargar los pesos completos sin swap agresivo.
- El peso efectivo en 4 bits mixtos (oQ4e) de un modelo de ~35-57B se situa en el rango de 20-35 GB, aunque el tamano del repo incluye multiples artefactos; no se dispone de desglose exacto.
- GPU NVIDIA: no aplicable de forma nativa al formato MLX; para CUDA habria que usar la receta GGUF (`UD-Q4_K_XL`) con llama.cpp o similar.
- Despliegue: `mlx-lm` para el checkpoint MLX (con Trust Remote Code activado); llama.cpp/Ollama/LM Studio para la variante GGUF descrita.
- vLLM y TGI no estan documentados para este checkpoint.
- Latencia: 8,00 s de media por respuesta en el benchmark GGUF del autor (24 preguntas, hardware no especificado).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Japanese-MLX-oQ4e-mtp (este) | 56,8B totales (nominal 35B-A3B) | no disponible | ja, en | Apache 2.0 | MLX safetensors 4 bits |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp (base) | 35B-A3B | no disponible | multilingue | Apache 2.0 | MLX safetensors 4 bits |
| unsloth/Qwen4-35B-A3B-GGUF | 35B-A3B | no disponible | multilingue | Apache 2.0 | GGUF |
| mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF | 35B-A3B | no disponible | ja, en | no disponible | GGUF IQ4_XS |

El modelo base y las variantes GGUF comparten la misma arquitectura; las diferencias estan en el ajuste al japones, el parche de tokens y el formato de despliegue. No hay datos de benchmarks comparativos entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Es un ajuste comunitario no oficial, sin validacion independiente; los benchmarks son del propio autor y con conjuntos de 24-26 preguntas.
- Requiere Trust Remote Code: el tokenizer y la plantilla de chat ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad en entornos no controlados.
- La discrepancia entre los 56,8B parametros de los safetensors y la nomenclatura 35B-A3B no esta explicada; conviene verificar el conteo real antes de planificar hardware.
- El parche `nozh` elimina 29.386 tokens del vocabulario efectivo; esto puede degradar tareas que requieran caracteres chinos, hangul o kanji no JIS, aunque el modelo base sea multilingue.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de veracidad.
- La longitud de contexto nominal no se documenta; la estabilidad en contextos largos se afirma solo de forma cualitativa.
- El sesgo hacia respuestas en japones puede reducir la calidad en otros idiomas distintos de ja y en.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4, que deben verificarse por separado.
- El repositorio de 104,3 GB y el requisito de memoria unificada alta limitan su uso a equipos Apple de gama alta.
- Traccion muy baja (324 descargas, 1 like): no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nihongo-mlx-TiRO/Qwen4-35B-A3B-Japanese-MLX-oQ4e-mtp
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Repositorio GitHub del autor: https://github.com/TakuAn-dev/qwen4-35b-ja-mlx-tune
- Variante GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Origen del parche `nozh`: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
