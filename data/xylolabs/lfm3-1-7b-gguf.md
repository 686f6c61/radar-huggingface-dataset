# Xylolabs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es una colección de cuantizaciones en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicada por Xylolabs. El modelo base es un transformer de 1.728.801.600 parámetros desarrollado por Liquid AI, y esta ficha cubre específicamente la distribución cuantizada pensada para ejecución local con llama.cpp y otros runtimes compatibles con GGUF.

El problema que resuelve esta publicación es la portabilidad: ofrece múltiples niveles de cuantización (desde BF16 hasta IQ1_M) con métricas de degradación medidas frente al modelo en BF16 sobre WikiText-2, chat y texto reservado, lo que permite elegir el compromiso entre tamaño en disco, calidad y consumo de memoria. Los archivos van desde 3,47 GB en BF16 hasta unos 487 MB en IQ1_S.

Es relevante porque permite ejecutar un modelo de 1,7 mil millones de parámetros en hardware de consumo, con opciones que caben en GPU integradas o incluso en CPU con poca RAM. La licencia es LFM Open 1.0 (lfm1.0), lo que condiciona el uso comercial. La información sobre idiomas, arquitectura interna y datos de entrenamiento no está disponible en la documentación proporcionada; esta ficha se limita a lo que la model card del cuantizador y los metadatos de Hugging Face exponen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; el cuantizador no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 4096`, pero no se declara como contexto máximo) |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q4_K_M, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q2_K, IQ1_S, IQ2_S, IQ3_XXS, Q4_K_S, IQ2_M, IQ3_M, IQ2_XXS, IQ1_M, IQ3_S, IQ2_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open 1.0, license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta publicación no describe la arquitectura del modelo base ni su proceso de entrenamiento. Se trata de una republicación cuantizada: Xylolabs parte de la revisión `f382538cba9c99c6706a608e91c567c7b530b751` de LiquidAI/LFM3-1.7B y genera los archivos GGUF. No se documentan número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

La innovación técnica destacable de esta publicación es el proceso de cuantización mixta ("MIX"): los tipos de tensor se ajustan por capa y se calibran con una matriz de importancia (`imatrix.gguf`, 3.658.144 bytes) generada a partir de datos de calibración. La model card reporta métricas de divergencia KL y coincidencia top-1 frente al BF16 en tres particiones (WikiText-2, chat y texto reservado), además de retención de respuestas correctas del BF16. Según el autor, los niveles de 4,5 bits por peso o superiores retienen todos los ítems correctos del BF16 y superan la comparación con un Q4_K_M estándar, mientras que los niveles inferiores cumplen un umbral mínimo de retención de respuestas.

## Capacidades

- Generación de texto conversacional: la model card etiqueta el modelo como "conversational" y el ejemplo de uso es un prompt de explicación técnica.
- Ejecución local en llama.cpp: requiere llama.cpp b12531 o superior con soporte para LFM3.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de inferencia gestionada.
- Razonamiento, código, matemáticas, visión, audio, tool calling y agentes: no disponible en la información proporcionada; la model card no documenta estas capacidades para el modelo base.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en equipos de desarrollo: con los archivos MIX-Q4_K_M (1,09 GB) o MIX-Q5_K_M (1,26 GB) se puede ejecutar el modelo en portátiles con 8-16 GB de RAM usando llama.cpp, útil para prototipar asistentes conversacionales sin depender de la nube.
- Despliegue en dispositivos con memoria muy limitada: las variantes IQ1_S (487 MB) e IQ1_M (519 MB) permiten ejecutar el modelo en entornos con menos de 1 GB de memoria disponible, a costa de una degradación notable de calidad (KL media de 0,417 en MIX-Q2_K, el nivel más bajo con métricas publicadas).
- Evaluación comparativa de cuantizaciones: la tabla de precisión de la model card (KL, top-1, retención de respuestas) sirve para seleccionar el nivel de cuantización óptimo según el presupuesto de memoria y la tolerancia a la pérdida de calidad en una aplicación concreta.
- Sustitución de un Q4_K_M estándar: el autor afirma que los niveles de 4,5 bpw o superiores superan la comparación con un Q4_K_M convencional, por lo que MIX-Q4_K_M o superiores son candidatos directos para pipelines que ya usan esa cuantización.
- Prototipado de chatbots en CPU: con llama-cli y un contexto de 4096 tokens (como en el ejemplo de la model card) se puede validar el comportamiento conversacional antes de escalar a un modelo mayor.
- Integración en aplicaciones de escritorio o edge: el formato GGUF y los tamaños reducidos permiten empaquetar el modelo dentro de aplicaciones locales que necesiten generación de texto sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente al BF16:

| Cuantizacion | Bytes | bpw | KL media | KL Wiki / top-1 | KL chat / top-1 | Respuestas clave |
|---|---|---|---|---|---|---|
| BF16 | 3.466.625.568 | 16,0418 | 0,000000 | 0,000000 / 100,000% | 0,000000 / 99,980% | 4/6 |
| Q8_0 | 1.846.237.920 | 8,5434 | 0,003382 | 0,003029 / 97,108% | 0,002407 / 97,843% | 4/6 |
| MIX-Q6_K | 1.427.495.648 | 6,6064 | 0,011109 | 0,009675 / 94,706% | 0,008362 / 96,167% | 4/6 |
| MIX-Q5_K_M | 1.258.660.320 | 5,8244 | 0,024086 | 0,024431 / 92,10% (dato truncado en la fuente) | no disponible | 4/6 |
| MIX-Q4_K_M | 1.092.391.392 | 5,0550 | 0,034309 | 0,032398 / 91,039% | 0,033687 / 92,078% | 4/6 |
| MIX-IQ4_XS | 999.981.792 | 4,6274 | 0,075992 | 0,069337 / 87,544% | 0,067854 / 89,392% | 5/6 |
| MIX-Q3_K_M | 872.110.816 | 4,0357 | 0,160385 | 0,152784 / 81,446% | 0,170499 / 82,098% | 5/6 |
| MIX-Q2_K | 651.256.800 | 3,0137 | 0,417004 | 0,398286 / 69,735% | 0,386252 / 73,137% | 4/6 |

Los valores de la columna "respuestas clave" corresponden al recuento de aciertos sobre 6 ítems según la model card. Los datos de la partición de texto reservado y de coincidencia estricta están parcialmente truncados en la fuente disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamaño del archivo más el overhead del runtime. BF16 requiere unos 3,5 GB; Q8_0 unos 1,85 GB; MIX-Q4_K_M unos 1,1 GB; MIX-Q2_K unos 0,65 GB; IQ1_S unos 0,49 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU con 2-4 GB de VRAM libre puede alojar las cuantizaciones de 4-8 bits.
- GPU de consumo: sí cabe en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050) usando cuantizaciones de 4-5 bits; las variantes IQ1/IQ2 caben en GPUs integradas o en CPU.
- Opciones de despliegue: llama.cpp (versión b12531 o superior, con soporte LFM3); la etiqueta `endpoints_compatible` sugiere compatibilidad con infraestructura de endpoints. Otros runtimes (Ollama, vLLM, TGI) no se mencionan en la documentación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-GGUF (Xylolabs) | 1,73 B | no disponible | lfm1.0 | GGUF (19 variantes) | Cuantización mixta con imatrix y métricas de fidelidad publicadas |
| LiquidAI/LFM3-1.7B | 1,73 B | no disponible | lfm1.0 | safetensors | Modelo base original; sin datos de benchmarks en esta información |
| Alternativas de ~1-2 B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría; la model card no incluye benchmarks frente a terceros.

## Limitaciones y advertencias

- Licencia LFM Open 1.0: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Degradación de calidad en cuantizaciones bajas: por debajo de 4,5 bits por peso, el propio autor advierte que los archivos son "for memory-limited use"; MIX-Q2_K presenta una KL media de 0,417 y un top-1 en WikiText-2 del 69,735%, lo que implica una pérdida sustancial de fidelidad.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en un modelo de 1,7 B, pero no hay datos que lo respalden en esta ficha.
- Sesgos: no documentados en la model card.
- Idiomas: no se declaran los idiomas soportados, por lo que no se puede garantizar el rendimiento multilingüe.
- Contexto: no se declara la longitud máxima de contexto; el ejemplo usa 4096 tokens, pero no debe interpretarse como el límite del modelo.
- Dependencia de versión: requiere llama.cpp b12531 o superior; versiones anteriores pueden no cargar correctamente los archivos.
- Algunos archivos figuran como "pending" en la model card (IQ1_S, IQ2_S, IQ3_XXS, Q4_K_S, IQ2_M, IQ3_M, IQ2_XXS, IQ1_M, IQ3_S, IQ2_XS, IQ4_NL), por lo que su disponibilidad y validación pueden ser incompletas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del proyecto de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv:2612.00514): https://arxiv.org/abs/2612.00514
