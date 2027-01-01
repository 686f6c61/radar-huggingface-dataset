# SLM-Records/juinron__Peregrine-V1

## Resumen

Peregrine-V1 es un modelo de lenguaje base en inglés de 48,4 millones de parámetros, desarrollado por el usuario juinron y distribuido a través de la organización SLM-Records en Hugging Face. Se trata de un transformer decoder-only entrenado desde cero (inicialización nueva, sin destilación) durante 39.500 millones de tokens, pensado específicamente para completado de texto y puntuación de continuaciones, no para chat ni instrucciones.

El modelo es el hermano mayor de Hummingbird-V2 dentro del mismo proyecto de pequeños modelos de lenguaje. Reutiliza la mezcla de datos de Hummingbird-V2, pero incorpora un tokenizador BPE byte-level de 16.384 tokens con protección de dígitos. Su arquitectura combinа atención grouped-query, RMSNorm, normalización QK por cabeza, RoPE y SwiGLU con clamp, con un contexto máximo configurado de 4.096 tokens (aunque entrenado a 512).

Es relevante ahora por su enfoque de entrenamiento reproducible y ligero (Muon + AdamW, BF16, semilla fija, receta completa publicada en provenance.json) y por servir como referencia de modelos base muy pequeños con contexto largo configurado. Su licencia Apache-2.0 facilita su uso comercial y su estudio académico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, normalización QK por cabeza, RoPE, SwiGLU con clamp y grouped-query attention |
| Parámetros totales | 48.384.512 (embeddings de entrada/salida atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens configurados; entrenado a 512 tokens |
| Tipos de cuantización | No disponible (pesos safetensors en BF16 según la receta de entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código personalizado empaquetado) |

Capas: 16. Dimensión oculta: 512. Tamaño FFN: 1.200. Atención: 8 cabezas de consulta y 2 cabezas clave/valor. Vocabulario: 16.384 tokens BPE byte-level.

## Arquitectura y entrenamiento

Peregrine-V1 es un transformer decoder-only de 16 capas con dimensión oculta de 512 y FFN de 1.200. Utiliza grouped-query attention (8 cabezas de consulta, 2 de clave/valor), RMSNorm, normalización QK por cabeza, codificación posicional rotatoria (RoPE) y SwiGLU con clamp. Los embeddings de entrada y salida están atados, lo que reduce el número total de parámetros.

El entrenamiento se realizó desde cero con 39.500 millones de tokens, contexto de 512 tokens, tamaño de lote efectivo de 196.608 tokens por actualización del optimizador, precisión BF16 en CUDA y semilla 42. Se combinaron los optimizadores Muon y AdamW con un esquema warmup-stable-decay: tasa de aprendizaje constante de 3e-4 hasta 34.000 millones de tokens y decaimiento posterior; el checkpoint publicado está dentro de la fase de decaimiento. No se aplicó RLHF ni DPO.

La mezcla de datos fue: 55% FineWeb-Edu y FineWeb-Edu-Dedup, 15% Cosmopedia v2, 10% FineMath 4+, 10% DCLM baseline, 6% Dolma 3 science exposition y science/PDF QA, 3% FinePDFs-Edu y 1% Dolma 3 educational code. Los splits de validación y retenidos (25 millones de tokens cada uno) están separados del entrenamiento. La receta completa y los avisos de terceros están en los archivos del repositorio.

## Capacidades

- Generación de texto por completado: el modelo está entrenado como causal-LM para completar prefijos.
- Puntuación de continuaciones: su diseño como base-model sirve para evaluar probabilidad de continuaciones.
- Razonamiento de sentido común básico y tareas de conocimiento elemental, con rendimiento modesto (ver benchmarks).
- Aritmética muy limitada: el autor declara rendimiento cercano al azar salvo en unos pocos tipos de pregunta.
- Capacidad multilingüe: no, entrenado únicamente en inglés.
- Tool calling y function calling: no soportado (modelo base sin ajuste de instrucciones).
- Agentes y razonamiento multi-paso: no soportado de forma fiable.
- Modo de pensamiento: no dispone de etiquetas think ni de razonamiento explícito.
- Visión, audio u otras modalidades: no.

## Casos de uso

- Completado de texto en editores: el modelo puede ofrecer sugerencias de continuación de frases o párrafos cortos dado un prefijo, gracias a su naturaleza de causal-LM y a su bajo coste de inferencia para 48 millones de parámetros.
- Puntuación de candidatos en sistemas de búsqueda o generación: al ser un base-model, se puede usar para calcular la probabilidad de una continuación y clasificar hipótesis en tareas de rescoring.
- Investigación en modelos pequeños y reproducibilidad: sirve como referencia para estudiar recetas de entrenamiento con Muon + AdamW y comparar curvas de pérdida con checkpoints públicos.
- Filtrado de datos educativos: dado su entrenamiento sobre corpus educativos (FineWeb-Edu, FineMath), puede usarse para puntuar la calidad de continuaciones en pipelines de curación de datos.
- Prototipado rápido de aplicaciones de lenguaje en entornos limitados: cabe en CPU y GPU consumer, por lo que es útil para validar prototipos de completado antes de escalar a modelos mayores.
- Educación y demos: por su tamaño reducido y su licencia Apache-2.0, puede desplegarse en cuadernos interactivos o entornos de aprendizaje sin infraestructura GPU.
- Base para experimentos de ajuste fino: aunque no está instruido, puede servir como inicialización para tareas específicas en inglés y para comparar técnicas de fine-tuning con modelos de 50M.

## Benchmarks y rendimiento

Resultados cero-shot del autor para el checkpoint de 39.500 millones de tokens. Las tareas son precisión de continuación normalizada en porcentaje; el Intelligence Index es un compuesto normalizado por azar.

| Benchmark | Score |
|---|---|
| HellaSwag | 32,85 |
| ARC-Easy | 52,65 |
| ARC-Challenge | 26,88 |
| PIQA | 62,57 |
| ArithMark-3 | 35,80 |
| Intelligence Index normalizado por azar | 17,713 |

El autor advierte que el checkpoint publicado fue seleccionado como el mejor de 74 checkpoints evaluados, por lo que la cifra destacada es optimista. La media de los últimos cuatro checkpoints (38,5B a 40B tokens) es de 17,46, y el error estándar por muestreo de ítems es de aproximadamente 0,8 puntos. Los resultados no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM para inferencia: con ~48,9 millones de parámetros en BF16, el peso ocupa alrededor de 0,1 GB (98 MB); la memoria total con el tokenizador y buffers es inferior a 1 GB. En cuantización GGUF de 8 bits sería aproximadamente 50 MB, y en 4 bits unos 25 MB, aunque el formato GGUF no está publicado oficialmente.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM, incluidas NVIDIA T4, RTX 3060, RTX 4090; también cabe en CPU.
- GPU consumer: sí, cabe en cualquier GPU consumer actual y en Raspberry Pi/ARM con memoria suficiente.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (código empaquetado). No se menciona soporte oficial para vLLM, llama.cpp, Ollama o TGI. Dado el código personalizado, la integración en esos motores requeriría adaptación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modelo usa `use_cache=False` en el ejemplo del autor, lo que sugiere que la inferencia no aprovecha caché KV de forma estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Peregrine-V1 | 48,4M | 4.096 (entrenado a 512) | Apache-2.0 | Inglés | Base-model, receta reproducible con Muon |
| Hummingbird-V2 | No disponible (mismo proyecto, hermano menor) | No disponible | No disponible | Inglés | Mismo mezcla de datos, tokenizador anterior |
| SmolLM-135M (referencia del ecosistema) | 135M | 2.048 | Apache-2.0 | Inglés | Modelo base más grande de la familia SmolLM |
| GPT-2 small (referencia histórica) | 124M | 1.024 | MIT/Apache | Inglés | Base-model clásico de tamaño comparable |

No se dispone de resultados de benchmarks de los modelos comparados en la información proporcionada, por lo que no se incluyen comparaciones numéricas.

## Limitaciones y advertencias

- Es un modelo muy pequeño (48,4M) y en inglés: puede cometer errores factuales y de razonamiento con frecuencia.
- No está ajustado a instrucciones ni alineado en seguridad; no debe usarse como asistente conversacional sin ajuste previo.
- La aritmética está cerca del azar excepto en unos pocos tipos de pregunta.
- El contexto máximo configurado de 4.096 tokens no es una garantía de calidad validada; fue entrenado con contexto de 512.
- Los benchmarks son resultados del autor, seleccionados como el mejor de 74 checkpoints, y no están verificados de forma independiente; el índice tiene un error estándar de ~0,8 puntos.
- El código personalizado empaquetado requiere `trust_remote_code=True`: conviene revisarlo antes de ejecutarlo en producción.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque el entrenamiento con corpus web educativos puede arrastrar sesgos de esas fuentes.
- Riesgo de alucinación: alto para su tamaño, especialmente en tareas de conocimiento factual.
- Licencia Apache-2.0 permite uso comercial; los avisos de datasets de terceros están en NOTICE y TRAINING_DATA.md y deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/juinron__Peregrine-V1
- Repositorio del autor (referenciado en la model card): https://huggingface.co/juinron/Hummingbird-V2
- Archivos citados en la model card: TRAINING_DATA.md, NOTICE, LICENSE, training/provenance.json (dentro del repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
