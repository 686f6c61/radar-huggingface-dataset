# webmp3/Sakura-Jais-3-32B-GGUF

## Resumen

Sakura-Jais-3-32B-GGUF es una cuantización comunitaria del modelo inception42/Jais-3-32B, publicada por el usuario webmp3 en Hugging Face. Se trata de un conjunto de cuatro ficheros GGUF (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) generados por recuantización a partir de un GGUF Q8_0 intermedio de mradermacher, no directamente del checkpoint original en safetensors. El modelo base declara 34.779.304.960 parámetros (34,8 B) y una arquitectura denominada `k2_horizon`, lo que obliga a usar builds de llama.cpp que reconozcan dicha arquitectura.

La relevancia de esta ficha es doble. Por un lado, ofrece una vía práctica para ejecutar un modelo de ~35 B en hardware de consumo mediante cuantizaciones de 13,3 a 24,7 GB. Por otro, documenta un caso de recuantización encadenada (Q8_0 → K-quants) sin calibración con matriz de importancia, un detalle que conviene tener en cuenta al evaluar la calidad resultante. La licencia Apache 2.0 del modelo fuente permite redistribución con atribución.

Los idiomas declarados son inglés y chino, y el pipeline no está especificado en la información disponible. No se han publicado resultados de benchmarks, perplexity ni puntuaciones de calidad en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `k2_horizon` (familia Jais, transformer; detalles internos no disponibles) |
| Parametros totales | 34.779.304.960 (34,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (GGUF K-quants de llama.cpp) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen: safetensors vía Q8_0 GGUF de mradermacher) |

## Arquitectura y entrenamiento

La arquitectura declarada es `k2_horizon`, etiqueta propia de la familia Jais-3. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensión oculta, mecanismo de atención (si usa atención lineal, GQA u otra variante) ni sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO). Tampoco se documenta si incorpora decodificación especulativa u otras optimizaciones de inferencia.

El proceso de esta publicación es una recuantización de un GGUF ya cuantizado: se parte de `Jais-3-32B.Q8_0.gguf` (SHA-256 `cf654d07...`) de mradermacher y se generan los cuatro K-quants. La model card advierte explícitamente de que no se ejecutó calibración con matriz de importancia y de que recuantizar una fuente ya cuantizada puede acumular error. Además, los ficheros no son homogéneos: por ejemplo, Q4_K_M contiene 129 tensores F32, 385 Q4_K y 65 Q6_K, y Q2_K mezcla Q2_K, Q3_K, Q4_K y Q6_K, porque llama.cpp mantiene ciertos tensores (normalizaciones, por ejemplo) en mayor precisión.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados.
- Uso como modelo base para ajuste fino o para tareas de generación general; la model card no detalla capacidades específicas más allá de la etiqueta `conversational`.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags), lo que permite servirlo con llama-server y consumirlo desde clientes que hablen la API de OpenAI.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta capacidad de código ni matemáticas con datos medidos.

## Casos de uso

- Despliegue local en estación de trabajo: cargar Q4_K_M (21,1 GB) con llama.cpp u Ollama para disponer de un modelo de ~35 B en una máquina con 24 GB de VRAM o con descarga parcial a CPU, útil para prototipado sin dependencia de la nube.
- Servicio interno compatible con OpenAI: levantar `llama-server -hf webmp3/Sakura-Jais-3-32B-GGUF:Q4_K_M -c 8192 --port 8080` y apuntar herramientas existentes al endpoint `/v1`, lo que reduce el trabajo de integración en aplicaciones ya construidas sobre esa API.
- Experimentación con cuantizaciones: comparar Q2_K, Q3_K_M, Q4_K_M y Q5_K_M sobre el mismo prompt para medir la degradación introducida por la recuantización encadenada, dado que el autor no publica métricas de calidad.
- Generación de texto en inglés y chino: redacción asistida, resumen o reformulación en entornos donde esos dos idiomas sean los principales, aprovechando que son los únicos declarados.
- Base para ajuste fino con QLoRA: al ser GGUF, el flujo más directo es usar el checkpoint original en safetensors para entrenamiento y estas cuantizaciones solo para inferencia; aun así, sirven para evaluar el comportamiento antes de invertir en un fine-tuning.
- Evaluación de arquitecturas poco comunes: probar `k2_horizon` en pipelines de investigación requiere verificar primero que la build de llama.cpp lo soporta (el autor cita `b11669-620d2225c`), lo que convierte estos ficheros en un banco de pruebas reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación de coding, perplexity o calidad salvo que aparezca un valor medido, y no aparece ninguno.

## Requisitos de hardware

- VRAM estimada para inferencia (peso del fichero, más overhead de contexto y caché KV): Q2_K ~13,3 GB; Q3_K_M ~17,1 GB; Q4_K_M ~21,1 GB; Q5_K_M ~24,7 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q5_K_M con contexto largo; RTX 4090 (24 GB) para Q4_K_M ajustando el contexto; RTX 3090 (24 GB) en la misma situación; GPUs de 16 GB solo con Q2_K y contexto reducido o descarga parcial a CPU.
- Cabe en GPU de consumo: sí, Q4_K_M y Q5_K_M en tarjetas de 24 GB con contexto moderado; Q2_K y Q3_K_M en tarjetas de 16 GB con margen limitado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/webmp3/Sakura-Jais-3-32B-GGUF:Q4_K_M`) y LM Studio. Es imprescindible una versión cuyo llama.cpp incluya soporte para `k2_horizon`; el autor verificó con la build `b11669-620d2225c`. vLLM y TGI no se mencionan y no hay confirmación de soporte para esta arquitectura.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-Jais-3-32B-GGUF (esta ficha) | 34,8 B | no disponible | Apache 2.0 | GGUF (Q2_K–Q5_K_M) | Recuantización comunitaria; requiere llama.cpp con `k2_horizon` |
| inception42/Jais-3-32B (base) | 34,8 B | no disponible | Apache 2.0 | safetensors | Checkpoint original; sin benchmarks publicados en la información disponible |
| mradermacher/Jais-3-32B-GGUF | 34,8 B | no disponible | Apache 2.0 | GGUF (incluye Q8_0) | Fuente directa de esta recuantización; cuantización de mayor fidelidad |
| Alternativas de ~30-35 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada para establecer una comparación con modelos de otros autores |

## Limitaciones y advertencias

- Recuantización encadenada: se parte de un Q8_0 ya cuantizado, no del checkpoint original, y no se aplicó calibración con matriz de importancia; la degradación acumulada no está medida.
- Ausencia total de benchmarks, perplexity o evaluaciones de calidad: no hay forma de comparar objetivamente con el modelo base ni con otras cuantizaciones.
- Soporte de arquitectura restringido: `k2_horizon` exige builds recientes de llama.cpp; el autor no probó LM Studio ni Ollama, solo llama.cpp.
- Idiomas limitados a inglés y chino; no se declara castellano, por lo que el rendimiento en español es incierto.
- Riesgo de alucinación no cuantificado: al no haber evaluaciones, no puede estimarse la fiabilidad factual.
- Sesgos: no documentados en la model card.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución; debe conservarse el aviso de copyright y la atribución a inception42 y a mradermacher.
- Longitud de contexto no declarada: el ejemplo de servidor usa 8192 tokens, pero no debe asumirse como máximo del modelo.
- No se documenta soporte de tool calling ni de agentes; cualquier uso en ese sentido requiere validación empírica previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Jais-3-32B-GGUF
- Modelo base: https://huggingface.co/inception42/Jais-3-32B
- Model card del modelo base en el commit referenciado: https://huggingface.co/inception42/Jais-3-32B/blob/170144803abac94000f966ec215596d78a9bbcd8/README.md
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/Jais-3-32B-GGUF
- llama.cpp (build de referencia `b11669-620d2225c`): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
