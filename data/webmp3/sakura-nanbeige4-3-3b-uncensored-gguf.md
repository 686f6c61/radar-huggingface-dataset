# webmp3/Sakura-Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Sakura es una cuantización GGUF de la comunidad del modelo Nanbeige4.3-3B, publicada por el usuario webmp3. No se trata de un modelo original, sino de una re-cuantización de un GGUF Q8_0 ya existente (proveniente del repositorio barozp/Nanbeige4.3-3B-Uncensored-GGUF) hacia formatos más pequeños, concretamente Q2_K y Q3_K_M. El objetivo es reducir el peso en disco y la huella de memoria para facilitar su ejecución en hardware modesto.

El modelo base, Nanbeige4.3-3B, es un transformer de aproximadamente 4.170 millones de parámetros (según los safetensors del modelo origen) desarrollado por Nanbeige. La variante aquí publicada se etiqueta como "Uncensored", lo que sugiere que el modelo origen ha sido modificado para reducir los rechazos en conversación, aunque la model card no detalla el proceso de alineación aplicado.

La relevancia de esta ficha es limitada pero práctica: ofrece dos cuantizaciones verificadas (estructura GGUF válida e inferencia real comprobada con llama.cpp build b13111) con hashes SHA-256 publicados, lo que permite reproducibilidad y auditoría de la procedencia. Es un artefacto pensado para despliegue local en entornos con recursos restringidos, no para benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nanbeige (transformer, tipo no detallado en la model card) |
| Parametros totales | 4.169.800.704 (~4,17 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 8192, no implica contexto nativo) |
| Tipos de cuantizacion | Q2_K (1,8 GB) y Q3_K_M (2,2 GB); origen Q8_0 (4,4 GB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `nanbeige`, sin aportar detalles sobre el tipo de transformer, la atención (completa, lineal o híbrida), la composición del dataset de entrenamiento ni el número de tokens vistos. Tampoco se documenta si el modelo base pasó por RLHF, DPO u otra fase de alineación. La etiqueta "Uncensored" indica una modificación respecto al modelo Nanbeige4.3-3B original, pero el proceso concreto no se describe.

El aspecto técnico destacable de esta publicación es el método de producción: no se convirtió el checkpoint BF16/safetensors original, sino que se re-cuantizó un GGUF Q8_0 ya existente. No se ejecutó calibración con matriz de importancia, y el autor advierte explícitamente que re-cuantizar una fuente ya cuantizada puede acumular error. Los archivos mezclan tipos de tensor: el Q2_K contiene 45 tensores F32, 89 Q2_K, 44 Q3_K, 22 Q4_K y 1 Q6_K; el Q3_K_M contiene 45 F32, 89 Q3_K, 63 Q4_K, 3 Q5_K y 1 Q6_K. Las normas y pesos de normalización se mantienen en mayor precisión según el comportamiento estándar de llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados.
- Conversación multi-turno (tag `conversational`), con comportamiento presumiblemente menos restrictivo que el modelo base por la etiqueta "Uncensored".
- No hay evidencia en la model card de soporte de tool calling, function calling ni razonamiento multi-paso estructurado.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).
- Compatibilidad con endpoints OpenAI a través de llama-server (`/v1`), lo que permite integrarlo en clientes que hablan la API de OpenAI.
- Ejecución en llama.cpp, LM Studio y Ollama, siempre que la versión incluya soporte para la arquitectura `nanbeige`.

## Casos de uso

- Chat local en hardware de gama baja: con Q2_K (1,8 GB) el modelo cabe en equipos con 4-6 GB de RAM o VRAM, útil para prototipos de asistente conversacional en inglés o chino sin conexión.
- Despliegue en portátiles sin GPU dedicada: Q3_K_M (2,2 GB) permite servir el modelo vía llama-server con API compatible con OpenAI, integrándolo en herramientas que ya usan esa interfaz.
- Experimentación con modelos "uncensored": investigadores que estudian el comportamiento de modelos sin alineación restrictiva pueden usar esta variante para comparar respuestas frente al Nanbeige4.3-3B original.
- Pruebas de pipelines de cuantización: los hashes y la tabla de tipos de tensor publicados permiten auditar y reproducir el proceso de re-cuantización como caso de estudio.
- Asistente de texto en chino para entornos aislados: al soportar zh, puede emplearse en tareas de redacción o resumen en ese idioma dentro de sistemas air-gapped.
- Evaluación de degradación por cuantización: comparar Q2_K frente a Q3_K_M y el Q8_0 de origen permite medir empíricamente la pérdida de calidad en un modelo de ~4 B, aunque el autor no aporta métricas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún benchmark de código, perplejidad ni puntuación de calidad, y que la única verificación realizada es estructural (GGUF válido) y de inferencia real (cada archivo cargado en llama.cpp y usado para generar texto una vez).

## Requisitos de hardware

- VRAM/RAM estimada: Q2_K ~1,8 GB de pesos; Q3_K_M ~2,2 GB. Añadir overhead de contexto KV (dependiente de la longitud de contexto configurada, no documentada).
- Cabe en GPUs de consumo: cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) puede cargar Q2_K; Q3_K_M requiere ~3 GB efectivos.
- También viable en CPU pura con 6-8 GB de RAM del sistema.
- Despliegue: llama.cpp (build b13111 o superior con soporte `nanbeige`), llama-server con API OpenAI, LM Studio y Ollama (estos dos últimos no probados por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-Nanbeige4.3-3B-Uncensored (esta ficha) | ~4,17 B | no disponible | apache-2.0 | GGUF Q2_K/Q3_K_M | Re-cuantización de un Q8_0; sin benchmarks |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17 B | no disponible | apache-2.0 | safetensors/BF16 | Modelo original, presumiblemente alineado |
| barozp/Nanbeige4.3-3B-Uncensored-GGUF | ~4,17 B | no disponible | apache-2.0 | GGUF Q8_0 | Fuente directa de esta cuantización |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La re-cuantización parte de un GGUF Q8_0 ya cuantizado, sin calibración con matriz de importancia; el autor advierte de posible error acumulado, especialmente en Q2_K.
- No hay benchmarks ni métricas de perplejidad: la calidad real es desconocida y no debe asumirse equivalente al modelo original.
- La etiqueta "Uncensored" implica menor filtrado de contenido; en producción esto puede generar respuestas inapropiadas o no conformes con políticas de contenido.
- Sesgos conocidos: no documentados, pero al no haber información sobre el dataset de entrenamiento no es posible evaluarlos.
- Riesgo de alucinación: no medido; en un modelo de ~4 B es esperable un riesgo notable, aunque no hay datos que lo cuantifiquen.
- Idiomas limitados a inglés y chino; el castellano no está declarado como soportado.
- Longitud de contexto nativa no documentada; el ejemplo de llama-server con `-c 8192` es una configuración de ejemplo, no una garantía.
- Compatibilidad dependiente de la versión de llama.cpp: requiere un build que soporte la arquitectura `nanbeige`; LM Studio y Ollama no fueron probados por el autor.
- Licencia apache-2.0 permite uso comercial con atribución, pero la modificación "Uncensored" del modelo base puede plantear riesgos de responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio fuente de la cuantización: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Model card en el commit de origen: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF/blob/1acd2902c78a9af63cc4c2f9bb2b072a952e8b1b/README.md
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
