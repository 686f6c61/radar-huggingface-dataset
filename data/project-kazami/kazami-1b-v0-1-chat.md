# PROJECT-KAZAMI/KAZAMI-1B-v0.1-chat

## Resumen

KAZAMI-1B-v0.1-chat es un modelo de lenguaje conversacional en japones desarrollado por Project KAZAMI Developers, perteneciente a la serie preliminar `KAZAMI-1B-Preview`. Se trata de un modelo entrenado desde cero sobre un backbone propio que combina dos ideas poco habituales: un transformer con profundidad recurrente (Sandwich Looped Transformer) y una tabla de memoria condicional de n-gramas al estilo Engram. El checkpoint es un ajuste conversacional del modelo base `KAZAMI-1B-v0.1-base-v4`.

La arquitectura separa el conocimiento (una tabla dispersa de 800 millones de parametros que actua como memoria de n-gramas) del computo (un backbone de unos 195 millones de parametros que se reutiliza en bucle). Con `R=2` bucles, el modelo opera con una profundidad efectiva de 20 capas sobre 12 capas fisicas. El contexto maximo es de 2.048 tokens y el tokenizador es un SentencePiece Unigram propio de 32.768 entradas orientado a japones.

Es relevante ahora por su enfoque de eficiencia: la tabla Engram puede descargarse a RAM de host, lo que permite inferencia con menos de 400 MB de VRAM en GPU. No obstante, es un modelo de preview con solo 474 millones de tokens acumulados de entrenamiento, un volumen muy reducido frente a los estandares actuales, por lo que sus capacidades son limitadas y debe evaluarse como una prueba de concepto arquitectonica mas que como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sandwich Looped Transformer con Engram Conditional Memory (N-gram Table) |
| Parametros totales | 994.583.552 (~1,0B) |
| Parametros activos | No es MoE. Backbone ~194,6M (incluye embeddings de 33,6M con pesos compartidos) + tabla Engram ~800,0M |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el autor solo publica BF16 en safetensors) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, archivo unico de ~1,99 GB) |

## Arquitectura y entrenamiento

El modelo se estructura en tres bloques. Un Prelude de 2 capas (GQA con 16 cabezas de query y 4 de KV, `head_dim=64`, RoPE con theta 10000, QK-Norm y SwiGLU con `hidden_size=1024` e `intermediate_size=3456`) tras el cual se inserta la Engram Conditional Memory. Esta tabla contiene 2-gramas y 3-gramas con 8 cabezas cada uno (16 en total), 25.000.112 filas de 32 dimensiones, es decir, 800 millones de parametros de lookup disperso. Incluye un mapa de normalizacion japonesa (NFKC, conversion ancho/completo, unificacion de espacios), una compuerta de contexto alfa y una Conv1D causal con inicializacion a cero (kernel 4, dilation 3). Despues viene un Recurrent Core de 8 capas fisicas que se ejecutan en bucle con pesos compartidos, inyeccion de entrada con compuerta y escalas de normalizacion especificas por bucle; con `R=2` se obtienen 20 capas efectivas. Cierra un Coda de 2 capas, RMSNorm y una cabeza LM con pesos atados a la entrada.

El entrenamiento parte de `KAZAMI-1B-v0.1-base-v4` (472M tokens acumulados) y anade una fase de adaptacion conversacional de 140 pasos y 2,29M tokens, con una mezcla de 1.031 ejemplos de dialogo y pensamiento interno en japones (267.000 tokens, 60%) mas replay de corpus publico (40%), alcanzando 474M tokens acumulados. Se uso `seq_len=1024`, 16.384 tokens por paso, optimizador hibrido Muon + AdamW con `lr=1.5e-4` y multiplicador de learning rate de 1,5 para la tabla Engram. El modelo adquiere etiquetas think para razonamiento interno, activables de forma espontanea o mediante `enable_thinking=True`.

## Capacidades

- Generacion de texto conversacional en japones con tono formal y cortes (keigo).
- Razonamiento interno mediante etiquetas think, con activacion espontanea o forzada.
- Dialogo multi-turno con un formato de turnos propio (`<user>` / `<assistant>`).
- Memoria de n-gramas para recuperacion de patrones lexicos y colocaciones frecuentes del japones.
- Capacidad de ejecucion con profundidad variable en inferencia (`num_loops` 1, 2 o 3), aunque el checkpoint esta entrenado con `R=2`.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de vision, audio ni modalidades adicionales.
- Multilingue limitado: el entrenamiento y el tokenizador estan orientados practicamente en exclusiva al japones.

## Casos de uso

- Prototipado de asistentes conversacionales en japones: el modelo mantiene el formato de turnos y un registro formal, adecuado para validar flujos de dialogo antes de invertir en modelos mayores.
- Investigacion sobre arquitecturas de profundidad recurrente: permite experimentar con `num_loops` y medir el efecto de la profundidad efectiva sobre la perplejidad en un entorno controlado.
- Investigacion sobre memoria condicional de n-gramas: la tabla Engram es inspeccionable y permite estudiar como afecta el lookup disperso a la generacion en japones.
- Despliegue en hardware muy limitado: con `engram_offload_to_cpu=True` se puede ejecutar con menos de 400 MB de VRAM, lo que habilita pruebas en GPUs de gama baja o entornos embebidos.
- Generacion de texto japones de bajo coste en tareas acotadas, como respuestas cortas o clasificacion ligera, donde el contexto de 2.048 tokens sea suficiente.
- Educacion y demostraciones: su tamano reducido y su licencia Apache 2.0 facilitan su uso en cursos y talleres sobre arquitecturas transformer no convencionales.
- Filtrado o preprocesado de texto japones en pipelines locales, siempre que se acepte un rendimiento modesto y se valide la calidad de salida.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad en validacion de dialogo (`v0.1`) | 22,90 (BPC 1,9555); con `R=1`: 93,84 |
| Perplejidad en corpus publico (`public_v3` 32b) | 45,24 (BPC 2,6261); con `R=1`: 250,77 |
| Pares minimos de gramatica japonesa (12 preguntas) | 11/12 (91,7%) |
| Velocidad en RTX 3060 Ti con offload a RAM, GPU `R=2` | 31,8 tok/s |
| Velocidad en CPU | 13,56 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,0 GB en BF16 con todos los pesos en GPU; menos de 400 MB con `engram_offload_to_cpu=True` (la tabla Engram pasa a ~1,6 GB de RAM de host).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para el modo completo; para el modo con offload basta una GPU con 400 MB libres.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060 Ti y superiores segun las pruebas del autor; tambien en GPUs de gama baja con offload).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico camino documentado); no hay soporte confirmado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,8 tok/s en RTX 3060 Ti con offload a RAM y `R=2`; 13,56 tok/s en CPU. No se han publicado cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| KAZAMI-1B-v0.1-chat | ~1,0B (195M backbone + 800M Engram) | 2.048 | Japones | Apache 2.0 | Preview, 474M tokens de entrenamiento |
| KAZAMI-1B-v0.2-chat | ~1,0B (misma familia) | No disponible | Japones | Apache 2.0 (segun serie) | Version recomendada por el autor, 1,16B tokens, bucles R=1,2,3 |
| Modelos japoneses de ~1B de la comunidad open source | ~1B | Variable (habitualmente 2K-8K) | Japones y otros | Variable | No disponible comparativa directa de rendimiento en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- Modelo de preview: solo 474M tokens acumulados de entrenamiento, un volumen muy inferior al habitual; el propio autor indica que hay margen de mejora y recomienda la version v0.2.
- Contexto muy corto (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Practicamente monolingue en japones; el rendimiento en castellano u otros idiomas sera muy limitado.
- Riesgo alto de alucinacion y de errores factuales por el bajo volumen de datos y el tamano del backbone.
- Sin soporte documentado de tool calling, agentes o function calling, lo que limita su uso en pipelines automatizados complejos.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo del repositorio antes de ejecutarlo en produccion.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que restringe las opciones de despliegue eficiente fuera de `transformers`.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo en tareas de produccion no esta validada por benchmarks publicos.
- Sesgos no documentados: no se han publicado analisis de sesgos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.1-chat
- Modelo base: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.1-base-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper sobre Engram (arxiv:2601.07372): https://arxiv.org/abs/2601.07372
- Paper sobre looped transformers (arxiv:2502.05171): https://arxiv.org/abs/2502.05171
- Paper sobre Muon (arxiv:2502.16982): https://arxiv.org/abs/2502.16982
- Paper sobre GQA (arxiv:2305.13245): https://arxiv.org/abs/2305.13245
- Paper sobre RoPE (arxiv:2104.09864): https://arxiv.org/abs/2104.09864
- Paper sobre QK-Norm (arxiv:2010.04245): https://arxiv.org/abs/2010.04245
- Paper sobre SwiGLU (arxiv:2002.05202): https://arxiv.org/abs/2002.05202
- Paper sobre RMSNorm (arxiv:1910.07467): https://arxiv.org/abs/1910.07467
- Paper sobre SentencePiece (arxiv:1808.06226): https://arxiv.org/abs/1808.06226
