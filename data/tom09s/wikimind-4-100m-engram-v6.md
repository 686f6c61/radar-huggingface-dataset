# Tom09S/wikimind-4-100M-engram-v6

## Resumen

WikiMind 4 100M Engram v6 es un modelo de lenguaje en francés entrenado desde cero por el desarrollador independiente Tom09S. Se trata de un experimento de investigación que combina un núcleo transformer de arquitectura Llama de aproximadamente 101 millones de parámetros con una tabla de memoria n-gram hasheada de 134 millones de parámetros (bigramas y trigramas), siguiendo el estilo de las "Engram" o memorias n-gram. El total declarado por el autor es de 236,2 millones de parámetros, aunque los pesos safetensors del repositorio suman 101.026.560 parámetros, lo que sugiere que la tabla n-gram se almacena por separado o no se contabiliza en ese fichero.

El modelo está pensado para generación de texto y completado de texto en francés, con una longitud de contexto de 1024 tokens. Su interés es fundamentalmente académico y experimental: explora si añadir una memoria n-gram externa hasheada mejora la perplejidad y la precisión de predicción de tokens en un modelo pequeño, en lugar de escalar el número de parámetros del transformer.

La versión v6 se presenta como una iteración sobre la v5, con mejoras medidas en perplejidad sobre varios dominios (wiki, web, edu, fpdf, claire) y en la tasa de acierto de siguiente token exacto. Es un modelo de nicho, con muy pocas descargas, sin benchmarks estándar publicados y no compatible con llama.cpp ni GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (núcleo) + tabla de embeddings n-gram hasheada (bigramas y trigramas, estilo Engram) |
| Parámetros totales | 101.026.560 en safetensors; 236,2 M declarados por el autor (incluyendo tabla n-gram de 134 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (el autor indica que no es compatible con llama.cpp/GGUF) |
| Idiomas soportados | Francés (fr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, un núcleo transformer con arquitectura Llama de aproximadamente 101 millones de parámetros, heredado de la versión v5 (segunda sesión de entrenamiento). Por otro, una tabla de embeddings n-gram hasheada de 134 millones de parámetros que almacena información de bigramas y trigramas, inspirada en el concepto de Engram (memoria n-gram). La inferencia se realiza con un script propio (`wm_infer.py`) que lee la tabla mediante mmap en CPU, con opción `--ram` para cargarla en memoria.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor menciona conjuntos de validación por dominio (claire, edu, fpdf, web, wiki) excluidos del entrenamiento, lo que indica un entrenamiento orientado a modelado de lenguaje autoregresivo con evaluación por perplejidad. La innovación principal es la incorporación de la memoria n-gram hasheada como mecanismo complementario al transformer, sin detalles publicados sobre el algoritmo de hashing o la integración exacta con las capas del modelo.

## Capacidades

- Generación y completado de texto en francés.
- Predicción de siguiente token y de final de palabra (métricas reportadas por el autor).
- Modelado de lenguaje autoregresivo con contexto de 1024 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al francés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre memorias n-gram en modelos pequeños: el modelo sirve como banco de pruebas para estudiar si una tabla Engram mejora la perplejidad frente a un transformer de tamaño comparable, comparando las métricas v5 y v6 reportadas.
- Completado de texto en francés en entornos con recursos muy limitados: al ejecutarse en CPU con mmap, puede desplegarse en máquinas sin GPU para tareas de autocompletado experimental.
- Generación de texto de dominio acotado: las mejoras de perplejidad en dominios como wiki, web o edu sugieren utilidad en completado de textos de esos registros, siempre con revisión humana.
- Docencia y experimentación: permite ilustrar el funcionamiento de memorias n-gram hasheadas y comparar curvas de perplejidad entre versiones.
- Prototipado de pipelines de evaluación de perplejidad por dominio: el autor publica métricas por conjunto (claire, edu, fpdf, web, wiki) que pueden reproducirse como referencia.
- Estudio de degeneración en generación: la tasa de bucles en decodificación glotona (0,7583) y con penalización 1,15 (0,1667) lo convierten en un caso de estudio sobre penalizaciones de repetición.

## Benchmarks y rendimiento

El autor reporta métricas de perplejidad y precisión sobre conjuntos de validación, comparando v5 y v6 con contexto de 1024:

| Métrica | v5 | v6 |
|---|---|---|
| Perplejidad claire | 7,6 | 7,28 |
| Perplejidad edu | 13,98 | 13,86 |
| Perplejidad fpdf | 11,6 | 11,59 |
| Perplejidad web | 17,04 | 16,2 |
| Perplejidad wiki | 11,9 | 10,76 |
| Siguiente token exacto | 0,2475 | 0,25 |
| Fin de palabra exacto | 0,0775 | 0,0925 |
| Generaciones en bucle (glotona) | 0,7167 | 0,7583 |
| Generaciones en bucle (penalización 1,15) | 0,1083 | 0,1667 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ejecutarse en CPU con mmap, no requiere VRAM dedicada; el núcleo de 101 M de parámetros en fp32 ocuparía aproximadamente 0,4 GB y la tabla n-gram de 134 M en fp32 unos 0,54 GB, aunque el tamaño del repositorio es de 4,3 GB.
- GPU recomendadas: no se documentan; el autor indica inferencia en CPU.
- Cabe en GPU consumer: probablemente sí por tamaño, pero no hay soporte documentado de CUDA ni de frameworks estándar.
- Opciones de despliegue: script propio `wm_infer.py`; no compatible con llama.cpp, GGUF, vLLM, TGI ni Ollama según el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| WikiMind 4 100M Engram v6 | 101 M (safetensors) / 236,2 M declarados | 1024 | fr | CC-BY-SA-4.0 | Script propio, CPU |
| Llama 3.2 1B | 1,24 B | 128 K | Multilingüe | Llama 3.2 Community License | llama.cpp, vLLM, etc. |
| SmolLM2 135M | 135 M | 8 K | Inglés principalmente | Apache 2.0 | llama.cpp, transformers |
| Qwen2.5 0.5B | 494 M | 32 K | Multilingüe | Apache 2.0 | llama.cpp, vLLM, etc. |

La comparación es orientativa: WikiMind 4 es un experimento de investigación con memoria n-gram, mientras que los alternativos son modelos de propósito general con soporte de herramientas estándar. No hay datos de benchmarks comunes que permitan una comparación directa de rendimiento.

## Limitaciones y advertencias

- Entrenado únicamente en francés; no se espera un rendimiento aceptable en otros idiomas.
- Alta tasa de generaciones en bucle en decodificación glotona (0,7583), lo que indica riesgo de repetición degenerada.
- Precisión de siguiente token exacto baja (0,25) y de fin de palabra exacta muy baja (0,0925), lo que limita su uso en producción.
- No compatible con llama.cpp ni GGUF, lo que restringe las opciones de despliegue y cuantización.
- Sin benchmarks estándar publicados; las métricas reportadas son de perplejidad y precisión interna del autor.
- Riesgo de alucinación y sesgos no evaluados; no se documentan análisis de sesgo.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y compartir bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Proyecto con muy pocas descargas (2) y sin comunidad; soporte y mantenimiento limitados.
- El desajuste entre los parámetros declarados (236,2 M) y los del safetensors (101 M) debe tenerse en cuenta al planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tom09S/wikimind-4-100M-engram-v6
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
