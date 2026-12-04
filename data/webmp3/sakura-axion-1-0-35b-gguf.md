# webmp3/Sakura-Axion-1.0-35B-GGUF

## Resumen

Sakura-Axion-1.0-35B-GGUF es una cuantización comunitaria del modelo Axion-1.0-35B, publicada por el usuario webmp3. No se trata de un modelo entrenado desde cero, sino de una conversión a formato GGUF realizada a partir de un GGUF BF16 ya existente (prithivMLmods/Axion-1.0-35B-GGUF), que a su vez deriva del checkpoint original Axion1-0/Axion-1.0-35B. El modelo base declara una arquitectura identificada como `qwen35moe`, con 34.660.610.688 parámetros totales según los safetensors del repositorio original.

La relevancia de esta publicación es práctica: ofrece cuatro niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K y Q8_0) que reducen el peso del modelo entre un 47 % y un 69 % respecto al BF16 original de 69,4 GB, además de incluir el proyector de visión `mmproj` para entrada de imágenes. Esto permite ejecutar un modelo de aproximadamente 35B parámetros en hardware más modesto mediante llama.cpp, LM Studio u Ollama.

El autor advierte explícitamente de que se trata de una cuantización independiente, no de un lanzamiento oficial del autor upstream, y de que no se reclama ningún benchmark de calidad, perplejidad o codificación. La verificación se limita a comprobar que la estructura GGUF es válida y que cada archivo genera texto correctamente en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35moe` (según metadatos del GGUF; familia MoE de Qwen) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`, no confirmado como máximo) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (más proyector de visión BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen35moe`, lo que sugiere una variante de mezcla de expertos (MoE) de la familia Qwen, si bien no se dispone de detalles sobre el número de expertos, la proporción de parámetros activos por token ni la configuración de atención. El tamaño total de 34,66 mil millones de parámetros es un dato real extraído de los safetensors del modelo base.

No se dispone de información sobre el proceso de entrenamiento del modelo original: número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación. Esta publicación es exclusivamente una re-cuantización: el trabajo consistió en tomar el GGUF BF16 de origen (69,4 GB) y aplicar los presets de llama.cpp, sin calibración con matrices de importancia (importance matrix). Por tanto, no se ha realizado ningún entrenamiento adicional ni ajuste fino en esta release.

Detalle técnico relevante: los archivos no almacenan todos los tensores en el tipo nominal de la cuantización. Por ejemplo, en Q4_K_M conviven tensores F32 (301), Q4_K (371) y Q6_K (61), ya que llama.cpp mantiene ciertos pesos (como los de normalización) en mayor precisión.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el repositorio).
- Razonamiento y respuesta multi-turno, en la medida en que lo permita el modelo base.
- Entrada de imágenes mediante el proyector `Axion-1.0-35B.mmproj-bf16.gguf`, aunque el autor indica que la entrada de imagen no ha sido probada en esta release.
- Soporte multilingüe limitado a inglés y chino según la model card.
- Compatibilidad con endpoints OpenAI (`/v1`) a través de `llama-server`.
- Soporte de tool calling y function calling: no disponible (no declarado en la información).
- Modo thinking, audio u otras capacidades especiales: no disponible (no declarado).

## Casos de uso

- Despliegue local de un modelo de ~35B en estaciones de trabajo: con la variante Q4_K_M (21,2 GB) se puede cargar en GPUs de 24 GB o en configuraciones con offload parcial a CPU, usando `llama-server` con API compatible con OpenAI.
- Chat conversacional autoalojado: el tag `conversational` y la API `/v1` permiten integrarlo en interfaces tipo web chat o en aplicaciones propias sin depender de servicios en la nube.
- Procesamiento de documentos en inglés y chino: al soportar ambos idiomas, resulta adecuado para resumen o extracción en entornos bilingües, siempre que la longitud de contexto lo permita.
- Prototipado de aplicaciones con entrada de imágenes: usando `llama-mtmd-cli` con el `mmproj` se pueden probar flujos de descripción de imágenes, aunque el autor no garantiza el comportamiento por falta de pruebas.
- Evaluación comparativa de cuantizaciones: al ofrecer cuatro niveles del mismo modelo, sirve para medir el compromiso entre tamaño, velocidad y calidad en un pipeline propio.
- Experimentación en LM Studio u Ollama: la disponibilidad de los archivos en esos formatos facilita pruebas rápidas por parte de desarrolladores que no quieran compilar llama.cpp manualmente.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base permite uso comercial, sujeto a las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no reclama ninguna puntuación de benchmark de codificación, perplejidad o calidad. La única verificación realizada es que cada archivo GGUF se carga en llama.cpp y genera texto una vez.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los archivos, sin contar caché KV):
  - Q4_K_M: 21,2 GB.
  - Q5_K_M: 24,7 GB.
  - Q6_K: 28,5 GB.
  - Q8_0: 36,9 GB.
  - Proyector de visión: 0,9 GB adicionales si se usa entrada de imagen.
- GPU recomendadas: no disponible de forma explícita. Por tamaño, Q4_K_M encaja en GPUs de 24 GB (RTX 3090/4090, A10G) con margen limitado para contexto; Q8_0 requiere GPUs de 40-48 GB (A100 40GB, A6000) o más.
- ¿Cabe en GPU de consumo? Q4_K_M y Q5_K_M son viables en RTX 3090/4090 de 24 GB con contexto moderado; Q6_K y Q8_0 probablemente requieran offload parcial a CPU o GPUs de mayor memoria.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), LM Studio y Ollama. Se requiere una build de llama.cpp que soporte la arquitectura `qwen35moe` (probado con build `b11669-620d2225c`).
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-Axion-1.0-35B-GGUF | 34,66B | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria, sin benchmarks publicados |
| Axion1-0/Axion-1.0-35B (original) | 34,66B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta cuantización |
| prithivMLmods/Axion-1.0-35B-GGUF | 34,66B | no disponible | Apache 2.0 | GGUF (BF16) | Fuente directa de la re-cuantización |

No se dispone de información suficiente para comparar con otras familias de modelos (Qwen, Llama, Mistral) en términos de rendimiento medido, ya que no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial: es una cuantización comunitaria independiente; el autor upstream no la respalda.
- Sin benchmarks de calidad: no hay datos de perplejidad ni de rendimiento en tareas que permitan evaluar la degradación introducida por la cuantización.
- Sin calibración con importance matrix: la re-cuantización se hizo sin calibración, lo que puede afectar más a la calidad que una cuantización calibrada.
- Entrada de imagen no probada: el `mmproj` se copia sin cambios y su funcionamiento con estas cuantizaciones no ha sido verificado.
- Idiomas limitados: solo inglés y chino declarados; el rendimiento en castellano no está garantizado.
- Contexto no confirmado: el ejemplo de servidor usa 8192 tokens, pero no se indica la longitud máxima real del modelo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay información sobre alineación o mitigaciones del modelo base.
- Sesgos: no disponible; no se documentan sesgos conocidos en la información proporcionada.
- Dependencia de la build de llama.cpp: requiere una versión que soporte `qwen35moe`; versiones antiguas fallarán al cargar el modelo.
- Archivos partidos: si alguna cuantización se distribuye en varias partes numeradas, deben mantenerse juntas y cargar la primera.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribución a los autores upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Axion-1.0-35B-GGUF
- Modelo base original: https://huggingface.co/Axion1-0/Axion-1.0-35B
- Repositorio GGUF de origen: https://huggingface.co/prithivMLmods/Axion-1.0-35B-GGUF
- Model card del origen en el commit fijado: https://huggingface.co/prithivMLmods/Axion-1.0-35B-GGUF/blob/1bbacc9c4f6949b29495e3ef8aec9276c75a0728/README.md
