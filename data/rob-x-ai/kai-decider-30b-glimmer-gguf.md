# rob-x-ai/kai-decider-30b-glimmer-GGUF

## Resumen

kai-decider-30b-glimmer es un modelo de decisión derivado de kroonen-ai/kai-decider-30b-glimmer, publicado por rob-x-ai en formato GGUF. No es un modelo generativo al uso: recibe un estado (state) y un conjunto de preguntas tipadas (choice, noul, score) y devuelve una probabilidad para cada opción de respuesta. Está pensado para tareas de clasificación y enrutamiento estructurado, no para diálogo abierto.

El modelo base cuenta con 27.854.794.240 parámetros (unos 27,9 mil millones) y se distribuye cuantizado en dos variantes GGUF: Q8_0 (29,6 GB) y Q4_K_M (16,9 GB). La model card indica que el modelo en bf16 alcanza una puntuación de decisión de 84,11 en el conjunto de test reservado, frente a 72,93 de su modelo base. Está construido sobre meta-models/Muse-Glimmer-30B (licencia Apache-2.0) y se distribuye bajo la licencia Muse Spark Open.

Su relevancia práctica radica en la integración nativa con Ollama (v0.40.21 o superior) y llama.cpp (b12973 o superior) mediante el endpoint `POST /v1/systemone`, que permite servir decisiones probabilísticas sin necesidad de Modelfile. Cada archivo GGUF incluye la plantilla de decisión y las claves de configuración con temperaturas por tipo de pregunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión derivado de meta-models/Muse-Glimmer-30B) |
| Parametros totales | 27.854.794.240 (~27,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (según el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (29,6 GB), Q4_K_M (16,9 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (modelo derivado); base bajo Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos específicos en la información proporcionada: la model card no describe la arquitectura interna (transformer, MoE, híbrida u otra), ni el número de tokens de entrenamiento, ni la composición del dataset más allá de los conjuntos fuente listados. El modelo base es meta-models/Muse-Glimmer-30B, liberado bajo Apache-2.0, y kai-decider-30b-glimmer es un ajuste orientado a decisión sobre él.

La innovación principal es el formato de decisión tipado: el modelo recibe un estado y preguntas con tipo (`choice`, `noul`, `score`), cada una con instrucciones y, en el caso de `choice`, criterios etiquetados. Devuelve una probabilidad por opción. Las temperaturas por tipo están fijadas en la configuración: `choice` 1.01, `noul` 0.856, `score` 1.16. El autor declara un control estricto de contaminación de benchmarks: 45.385 filas eliminadas del entrenamiento mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y coincidencia de secuencias de 13 palabras, aunque reconoce solapamiento a nivel de fuente con datasets públicos (BANKING77, CLINC150, ARC, entre otros).

## Capacidades

- Clasificación de decisiones estructurada: devuelve probabilidades por opción para preguntas de tipo `choice`, `noul` (sí/no) y `score`.
- Enrutamiento y etiquetado: asignación de categorías a partir de criterios definidos por el usuario.
- Verificación de afirmaciones y detección de alucinaciones a nivel de respuesta (según los benchmarks declarados: HoVer, RAGTruth).
- Razonamiento lógico y espacial (RuleTaker/ProofWriter, SpartQA).
- Detección de spam y moderación de contenido (SMS Spam Collection, Civil Comments).
- Preferencia de respuesta y calidad (HelpSteer2, UltraFeedback).
- Enrutamiento de intenciones sobre conjuntos de etiquetas amplios (77 y 151 opciones en BANKING77 y CLINC150).
- Servido vía endpoint `POST /v1/systemone` en Ollama y llama.cpp, con plantilla de decisión incluida.
- No se documentan capacidades de generación libre, tool calling, agentes multi-paso ni multimodalidad.

## Casos de uso

- Enrutamiento de tickets de soporte: con el ejemplo de la propia model card, un ticket como "el cliente fue cobrado dos veces" se clasifica con `noul` (¿se solicita reembolso?) y `choice` (equipo billing/shipping/tech). Adecuado por su salida probabilística y su contexto de 65.536 tokens.
- Clasificación de intenciones en asistentes conversacionales: el modelo maneja conjuntos de etiquetas de 77 a 151 opciones (BANKING77, CLINC150), útil para routers de intención en producción.
- Moderación de contenido y detección de spam: preguntas `noul` sobre textos de usuario para decidir si se bloquean, con probabilidad calibrada.
- Verificación de afirmaciones en pipelines RAG: preguntas `score` para puntuar la fidelidad de una respuesta respecto a las fuentes (benchmarks HoVer y RAGTruth).
- Evaluación de preferencias y calidad de respuestas: puntuación `score` de pares de respuestas para selección automática o filtrado de datos.
- Extracción de decisiones en contratos y documentos: clasificación de cláusulas y condiciones con criterios definidos (benchmark ContractNLI, CUAD).
- Despliegue local en Ollama o llama.cpp: el formato GGUF con Q4_K_M (16,9 GB) permite servir el modelo en una sola GPU consumer de gama alta.

## Benchmarks y rendimiento

| Benchmark | kai-decider-30b-glimmer (bf16) | Modelo base |
|---|---:|---:|
| Decision score (test reservado) | 84,11 | 72,93 |

La model card remite a la del modelo base para resultados por familia, benchmarks públicos y límites. No se proporcionan en la información disponible los resultados desglosados de Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV ni del Decision Index (edición 0.3).

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 30 GB; Q4_K_M aproximadamente 17 GB, más overhead de contexto KV.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M.
- Cabe en GPU consumer: sí, Q4_K_M en GPUs de 24 GB; Q8_0 requiere 32 GB o más.
- Opciones de despliegue: Ollama (v0.40.21 o superior) y llama.cpp (b12973 o superior) mediante `POST /v1/systemone`; llama-server con `-ngl 999 -c 65536 -fa on`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kai-decider-30b-glimmer (este, GGUF) | ~27,9 B | 65.536 | muse-spark-open | GGUF | Decision score 84,11 |
| kroonen-ai/kai-decider-30b-glimmer | ~27,9 B | no disponible | no disponible | safetensors | Modelo base, decision score 72,93 |
| meta-models/Muse-Glimmer-30B | ~30 B (por nombre) | no disponible | Apache-2.0 | no disponible | Modelo fundacional del que deriva |

No se dispone de datos de benchmarks de terceros ni de alternativas comparables en la misma categoría de modelo de decisión en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés: el campo de idiomas declara únicamente `en`.
- No es un modelo generativo general: está diseñado para devolver probabilidades sobre preguntas tipadas; no se documentan capacidades de diálogo libre ni de generación de texto.
- Riesgo de alucinación: aunque el modelo está orientado a decisiones, los benchmarks de verificación (HoVer, RAGTruth) indican que la tarea de detectar afirmaciones no soportadas es relevante; no hay garantía de calibración fuera de distribución.
- Solapamiento de fuentes de entrenamiento con benchmarks públicos: el autor reconoce que los conjuntos BANKING77, CLINC150, ARC y otros comparten fuente con benchmarks de evaluación, por lo que las puntuaciones en esos benchmarks no son estrictamente zero-shot a nivel de dataset.
- Licencia muse-spark-open: uso comercial sujeto a la Usage Policy incluida en `LICENSE-MUSE-SPARK-OPEN.md`; es necesario revisarla antes de producción.
- Ollama rechaza un estado vacío (`"state": ""`); llama-server lo acepta, lo que puede generar diferencias de comportamiento entre despliegues.
- Requiere versiones mínimas concretas de Ollama (v0.40.21) y llama.cpp (b12973) para el endpoint `/v1/systemone`.
- No se documentan sesgos conocidos más allá de los derivados de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer#results
- Licencia Muse Spark Open: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
