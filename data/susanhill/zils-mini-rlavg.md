# SusanHill/zils-mini-rlavg

## Resumen

zils-mini-rlavg es un modelo de decisión publicado por SusanHill, derivado de la técnica de "model soup" (promediado de pesos) aplicada sobre dos fine-tunes LoRA del modelo base zils-mini-m1124a. El resultado es un modelo de aproximadamente 4.540 millones de parámetros (4,54 B) que hereda la arquitectura Qwen3.5 declarada en las etiquetas del repositorio y se distribuye bajo licencia Apache 2.0. Su propósito declarado es la clasificación y decisión sobre tareas de razonamiento corto y etiquetado, no la generación abierta de texto.

El modelo se construye promediando con pesos iguales dos ejecuciones de ajuste fino (rl1 y rl2) sobre un "cuerpo" previo que a su vez es la media uniforme de zils-mini-m1124a y zils-mini-m24-teacher-mlp. Los datos de entrenamiento combinan probabilidades de un profesor (vllm-sr/d3-ultra) sobre el dataset zils-ai/zils-relay-answers (50 000 filas para rl1 y 110 000 para rl2) más 15 000 filas por ejecución de un conjunto mixto de tareas de clasificación y razonamiento (Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, análisis de sentimiento, NLI, etc.).

Es relevante ahora porque ejemplifica una familia de modelos pequeños especializados en decisión y etiquetado, entrenados mediante destilación de probabilidades y promediado de pesos, un enfoque barato de reproducir y con licencia permisiva. No obstante, la información pública es muy escasa: no hay model card detallada de arquitectura, ni benchmarks, ni idiomas declarados, y el repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5; requiere custom_code) |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,1 GB) |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como qwen3_5, lo que sugiere una variante de la familia Qwen3.5, pero el repositorio incluye código personalizado (custom_code), por lo que la carga no es estándar y depende de los scripts incluidos. No se detalla en la información disponible el número de capas, dimensión oculta, tipo de atención ni la longitud de contexto nativa. El tamaño de los pesos (9,1 GB para 4,54 B parámetros) es coherente con pesos en precisión de 16 bits.

El entrenamiento sigue un esquema de destilación y ajuste con LoRA: se parte de un "soup" uniforme de dos modelos (zils-mini-m1124a y zils-mini-m24-teacher-mlp), se realizan dos ejecuciones de ajuste fino (rl1 y rl2) y se promedian sus pesos con igual peso. Las etiquetas de entrenamiento son probabilidades del profesor vllm-sr/d3-ultra sobre zils-ai/zils-relay-answers, complementadas con 15 000 filas por ejecución de un conjunto mixto con objetivos derivados del soup y de etiquetas gold. La ejecución rl1 incluyó filas semilla del examen público Zils (zils-ai/base-exam-seed-*), mientras que rl2 las excluyó, lo que sugiere una intención de evitar contaminación en la evaluación. No se documenta el uso de RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Clasificación y decisión sobre tareas de razonamiento corto: el modelo está entrenado con objetivos de probabilidad de profesor sobre tareas de elección múltiple y etiquetado.
- Tareas de comprensión del lenguaje natural incluidas en el dataset: SIQA, PIQA, CSQA, MNLI, ANLI, RTE, QNLI, STS-B.
- Análisis de sentimiento, emoción, ironía y sarcasmo (según las fuentes del dataset mixto).
- Clasificación de intenciones y temas: Banking77, CLINC, 20 Newsgroups.
- Razonamiento matemático elemental: GSM8K figura entre las fuentes del conjunto mixto.
- Tareas de BIG-bench (sin especificar cuáles).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: el modelo puede asignar etiquetas de intención a mensajes de usuario, aprovechando su entrenamiento con Banking77 y CLINC, adecuado para enrutar consultas en un sistema de atención al cliente.
- Moderación y análisis de sentimiento en redes sociales: su ajuste sobre datos de emoción, ironía y sarcasmo permite etiquetar publicaciones con polaridad y matices, útil en pipelines de monitorización de marca.
- Enrutado de tickets de soporte: con 20 Newsgroups y CLINC en el entrenamiento, puede clasificar tickets por categoría temática antes de derivarlos al equipo correspondiente.
- Evaluación de razonamiento en entornos educativos: entrenado con GSM8K y tareas de elección múltiple, puede puntuar respuestas de estudiantes en ejercicios de opción múltiple y problemas aritméticos simples.
- Verificación de coherencia en pares de frases: las fuentes MNLI, ANLI, RTE y STS-B lo hacen apto para tareas de inferencia textual y similitud semántica en pipelines de control de calidad de datos.
- Filtrado previo en generación aumentada por recuperación (RAG): puede puntuar la relevancia de documentos recuperados frente a una consulta, reduciendo el coste de un modelo mayor en la fase de reordenación.
- Etiquetado automático de datasets: al ser un modelo de decisión pequeño (4,54 B) con licencia Apache 2.0, puede desplegarse para preetiquetar grandes volúmenes de datos antes de la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 16 GB.
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB (estimación teórica; no se publican GGUF oficiales).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16; en RTX 3090/4080 (16-24 GB) con cuantización; en GPUs de 8 GB solo con cuantización agresiva (no oficial).
- Opciones de despliegue: al requerir custom_code, es probable que necesite transformers con trust_remote_code=True; vLLM, llama.cpp, Ollama y TGI no están confirmados como compatibles al no haber formato GGUF ni arquitectura estándar verificada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-rlavg | 4,54 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B / Qwen3-4B | 3-4 B | 32k-128k (según variante) | Apache 2.0 | Amplia, con GGUF y soporte en vLLM |
| Phi-3.5-mini | 3,8 B | 128k | MIT | Amplia, con GGUF y soporte en múltiples runtimes |
| Llama-3.2-3B | 3,2 B | 128k | Llama 3.2 Community | Amplia, con GGUF y soporte en vLLM |

La comparación es aproximada: no se dispone de benchmarks del modelo evaluado, y su especialización en decisión y etiquetado lo aleja del uso generalista de los modelos citados. Los modelos de referencia tienen ecosistema de despliegue maduro, mientras que zils-mini-rlavg depende de código personalizado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datasets como Glaive, BIG-bench y conjuntos de noticias, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: el modelo está orientado a decisión y clasificación, no a generación abierta; usarlo para generar texto libre probablemente produzca salidas poco fiables.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni los idiomas soportados; asumir multilingüismo es arriesgado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset zils-ai/zils-relay-answers remite a licencias por fuente que deben revisarse; el autor menciona LICENSE y NOTICE.
- Dependencia de código personalizado: la carga requiere trust_remote_code=True, lo que implica ejecutar código del autor; auditar antes de desplegar en producción.
- Madurez: cero descargas y cero likes, sin benchmarks ni validación externa; no hay evidencia pública de calidad en producción.
- Fechas del repositorio: creado y actualizado el 2026-12-03, lo que puede indicar un artefacto reciente o de procedencia incierta.
- Contaminación potencial: rl1 incluyó filas semilla del examen Zils, por lo que las evaluaciones sobre ese examen podrían estar infladas.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-rlavg
- Modelo base 1: https://huggingface.co/joamCriff123/zils-mini-m1124a
- Modelo base 2: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp
- Dataset de entrenamiento: https://huggingface.co/datasets/zils-ai/zils-relay-answers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
