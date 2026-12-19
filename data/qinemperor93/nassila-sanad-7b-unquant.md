# QinEmPeRoR93/nassila-sanad-7b-unquant

## Resumen
Nassila Sanad 7B (unquant) es un modelo de lenguaje de 8.999.178.240 parámetros obtenido por fusión completa en `bfloat16` de un LoRA de ajuste fino (checkpoint FT-7L, `v131`) sobre el modelo base `inception42/Jais-3-7B`. Lo publica el usuario QinEmPeRoR93 y está especializado en una tarea concreta: *grounding* de afirmaciones sobre texto completo (verificar si una afirmación está respaldada por un pasaje), con contrato de salida JSON estricto y evaluación en inglés y árabe.

El modelo emplea la arquitectura `k2-horizon` (`K2HorizonForCausalLM`, `model_type: k2_horizon`) del base Jais-3-7B, con código de modelado propio que requiere `trust_remote_code=True`. Su relevancia radica en que combina bilingüismo inglés-árabe con una salida estructurada altamente fiable (tasa de parseo JSON de 1.0000 en las suites en inglés y árabe) y métricas de falsos positivos muy bajas, orientado a pipelines de verificación documental.

La distribución se hace como safetensors en precisión nativa `bfloat16` (18,0 GB), pensada para evaluación con PyTorch/`transformers` y para cuantización posterior (MLX, EXL2, AWQ, FP8, imatrix). Para escritorio (LM Studio, `llama.cpp`) el autor remite a una release GGUF separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `k2-horizon` (`K2HorizonForCausalLM`, `model_type: k2_horizon`), código propio con `trust_remote_code=True` |
| Parametros totales | 8.999.178.240 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos nativos en `bfloat16`; el autor indica compatibilidad para cuantizar a MLX, EXL2, AWQ, FP8 e imatrix; release GGUF aparte (Q6_K recomendado como valor por defecto) |
| Idiomas soportados | Inglés y árabe (`en`, `ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`bfloat16`, 4 shards, ~17 GiB / 18,0 GB), con `model.safetensors.index.json` |

## Arquitectura y entrenamiento
El modelo parte de `inception42/Jais-3-7B` (arquitectura `k2-horizon`) y aplica un ajuste fino mediante LoRA que después se fusiona de forma completa en `bfloat16` (`safe_merge=True`), dando lugar al checkpoint FT-7L (`v131`). El resultado conserva el tokenizador y la plantilla de chat Jinja exactos del Jais-3-7B original, así como el código de modelado upstream incluido en el repositorio (`configuration_k2_horizon.py`, `modeling_k2_horizon.py`).

El ajuste está orientado a una tarea de *grounding* con contrato de salida `sanad-grounding-v1`: el modelo emite directamente un objeto JSON tras la etiqueta de cierre de razonamiento. Según la model card, el ajuste hace que el modelo no genere tokens de razonamiento (0 tokens de reasoning) y produzca JSON estricto con tasa de parseo 1.0000 en las suites en inglés y árabe. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La evaluación publicada se realizó con 3 semillas (42, 43 y 44) en `BF16`.

## Capacidades
- Generación de texto bilingüe inglés-árabe orientada a verificación de afirmaciones (*claim grounding*) sobre pasajes de texto completo.
- Salida estructurada en JSON estricto conforme al contrato `sanad-grounding-v1`, con tasa de parseo reportada de 1.0000 en las suites en inglés y árabe.
- Emisión directa de la respuesta sin tokens de razonamiento intermedios (0 tokens de reasoning según la model card).
- Manejo de afirmaciones compuestas (múltiples claims en una misma fila), evaluado en la suite `en_compound`.
- Procesamiento de pasajes extraídos de PDF (suite `product_docling_v2`, con Docling).
- Capacidad conversacional y plantilla de chat Jinja heredadas del base Jais-3-7B.
- Soporte de *tool calling*, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Verificación de afirmaciones en documentos legales o administrativos: el modelo recibe un pasaje y una afirmación y devuelve un veredicto JSON de respaldo, con métricas de validez de cita de 1.0000 en las suites evaluadas, adecuado para pre-filtrado antes de revisión humana.
- Control de calidad de extracciones de PDF: la suite `product_docling_v2` (208 filas) reporta 0.9952 de parseo y 0.0000 de falsos positivos, por lo que el modelo encaja en pipelines que validan texto extraído con Docling u otras herramientas OCR.
- Atención al cliente en árabe e inglés: el modelo gestiona conversaciones bilingües con plantilla de chat Jinja y puede verificar si la respuesta propuesta está respaldada por la documentación de producto antes de enviarla.
- Sistemas RAG con verificación de citas: integrado tras un recuperador, el modelo comprueba si el fragmento recuperado respalda la afirmación generada, reduciendo alucinaciones mediante el veredicto estructurado.
- Auditoría de afirmaciones compuestas: la suite `en_compound` (93 filas con múltiples claims) muestra 1.0000 de *pass recall*, útil para revisar informes con varias aserciones por párrafo.
- Evaluación y cuantización personalizada: al distribuirse en `bfloat16` safetensors, sirve como punto de partida para generar cuantizaciones propias (AWQ, EXL2, FP8, imatrix) adaptadas a hardware concreto.
- Moderación de contenido factual en plataformas bilingües: con 0.0000 de falsos positivos en la suite árabe ciega (`ar_blind_v3`, 267 filas), es apto para marcar contenido no respaldado sin bloquear en exceso.

## Benchmarks y rendimiento
Resultados publicados en `BF16` con 3 semillas (42, 43, 44):

| Suite | Parse | Verdict | Passage Status | Quote Validity | Pass Recall | False Pass | False Supported |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ar_blind_v3` (267 filas AR, ciega) | 1.0000 | 0.9071 | 0.9226 | 1.0000 | 0.9265 | 0.0000 | 0.0050 |
| `en_v3_gate` (240 filas EN) | 1.0000 | 0.9792 | 0.9861 | 1.0000 | 0.9886 | 0.0132 | 0.0241* |
| `product_docling_v2` (208 filas PDF Docling) | 0.9952 | 0.9952 | 0.9904 | 1.0000 | 0.9904 | 0.0000 | 0.0000 |
| `en_compound` (93 filas EN multi-claim) | 1.0000 | 0.9570 | 0.9713 | 1.0000 | 1.0000 | 0.0437* | 0.0437* |

*\*El autor indica que una auditoría forense de afirmaciones no confirmó fallos de seguridad genuinos en inglés en ninguna de las 3 semillas.*

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en `bfloat16`: ~18-20 GB según la propia model card (los pesos ocupan ~17 GiB / 18,0 GB).
- GPU recomendadas: no especificadas por el autor; por tamaño, encaja en A100 40/80 GB, H100, L40S y RTX A6000; en consumer requiere GPUs de 24 GB o más (RTX 3090, RTX 4090) con margen ajustado, o bien cuantización.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) en `bfloat16` con margen limitado; para equipos con menos VRAM el autor recomienda la release GGUF (Q6_K como valor por defecto).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (verificado con `transformers==5.13.0`; versiones 5.27+ rompen la interfaz de KV-cache personalizada); GGUF para `llama.cpp`, LM Studio y la app Nassila; cuantizaciones MLX, EXL2, AWQ, FP8 e imatrix generables a partir de estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Nassila Sanad 7B (unquant) | 8.999.178.240 | no disponible | en, ar | Apache-2.0 | Grounding de afirmaciones, salida JSON |
| `inception42/Jais-3-7B` (base) | no disponible | no disponible | no disponible | no disponible | LLM base bilingüe árabe-inglés |
| `QinEmPeRoR93/nassila-sanad-7b` (GGUF) | misma base | no disponible | en, ar | Apache-2.0 | Misma tarea, cuantizado para escritorio |
| `QinEmPeRoR93/nassila-sanad-9b` (FT-6) | no disponible | no disponible | en | no disponible | Release previa solo en inglés |

No se dispone de datos de benchmarks comparativos frente a otros modelos de grounding en la información proporcionada.

## Limitaciones y advertencias
- Descarga grande (~17 GiB) y requisito de ~18-20 GB de VRAM para inferencia en `bfloat16`.
- El modelo es solo asesor en grounding: según el autor, el veredicto final siempre lo emite el verificador determinista de Nassila, no el modelo.
- Solo soporta inglés y árabe; no hay cobertura de otros idiomas.
- Requiere `trust_remote_code=True` y está verificado en `transformers==5.13.0`; versiones 5.27+ rompen la interfaz de KV-cache personalizada, lo que supone un riesgo de compatibilidad en producción.
- Al decodificar con `skip_special_tokens=False` hay que eliminar la etiqueta de cierre de razonamiento inicial (`</ifm|think>`) para obtener el JSON limpio.
- Riesgo de alucinación: no se reportan tasas de alucinación generales; las métricas de falsos positivos son específicas de las suites de grounding evaluadas (0.0132 en `en_v3_gate`, 0.0437 en `en_compound`).
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 tanto del base como de los pesos ajustados, sin restricciones comerciales declaradas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b-unquant
- Release GGUF: https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b
- Release previa solo en inglés (FT-6): https://huggingface.co/QinEmPeRoR93/nassila-sanad-9b
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Web y documentación: https://nassila-web.vercel.app/
- Aplicación de escritorio: https://github.com/jamalesam93/Nassila
