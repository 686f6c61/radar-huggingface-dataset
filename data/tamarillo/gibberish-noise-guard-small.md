# Tamarillo/gibberish-noise-guard-small

## Resumen

El Tamarillo/gibberish-noise-guard-small es un clasificador de texto desarrollado por Tamarillo para detectar ruido y basura en el contenido de entrada y salida de sistemas basados en modelos de lenguaje. Está construido sobre el backbone ModernBERT multilingüe de 140,6 millones de parámetros y clasifica un texto en cuatro categorías: contenido limpio, gibberish leve, ruido y ensalada de palabras, devolviendo además un score de riesgo (1 - P(limpio)).

Su principal valor es defensivo: filtra entradas degradadas, spam, ruido de teclado y ataques de tipo sufijo GCG (los tokens adversariales que se añaden para alterar el comportamiento de un LLM) antes de que lleguen al modelo. Cubre 15 idiomas, tiene una ventana de 2048 tokens y ofrece versiones en ONNX (FP32 de 537 MB, INT8 de 255,9 MB, FP16 de 268,7 MB) y una integración directa con llm-guard, PyTorch y Transformers.js.

Es relevante porque los filtros de gibberish existentes tienen tasas altísimas de falsos positivos en código, JSON o matemáticas; esta ficha reporta un 0,0 % de FPR en esos dominios y un 2,7 % en texto limpio multilingüe, lo que lo hace viable en producción como guardrail de entrada y observabilidad de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT/MMBERT (base: jhu-clsp/mmBERT-small) |
| Parametros totales | 140.643.076 |
| Parametros activos | 42,3 M (cuerpo activo según model card; no es un MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | FP32 (537,0 MB ONNX), FP16 (268,7 MB), INT8 (255,9 MB); safe­tensors en PyTorch |
| Idiomas soportados | en, ru, zh, es, fr, de, pl, ja, ko, pt, it, ar, tr, nl, th |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX, transformers.js (q8/FP16) |
| Tipo de tarea | text-classification (4 clases: clean, mild gibberish, noise, word salad) |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT, y lo adapta con una cabeza de clasificación de secuencias de cuatro clases. La model card menciona que trabaja sobre 2048 tokens de contexto y que el cuerpo activo comprende 42,3 M parámetros de los 140,6 M totales evaluados. Se entrena para producir un score continuo de riesgo (1 - P(clean)) además de la etiqueta argmax, lo que permite ajustar el umbral según el caso de uso.

Los datos de entrenamiento combinan varios datasets: preferencia humana de arena (lmarena-ai/arena-human-preference-140k), sufijos adversariales evaluados (MatanBT/gcg-evaluated-data), problemas de programación (MBPP), matemáticas de competición (qwedsacf/competition_math) y resúmenes legales (FiscalNote/billsum). No se indica en la documentación el número exacto de tokens totales entrenados ni el procedimiento de ajuste (RLHF, DPO, etc.), por lo que esos datos no están disponibles.

La innovación conceptual es doble: por un lado trata el gibberish como un problema de clasificación multinivel y no binario, y por otro integra datos de sufijos GCG adversariales para detectar ataques de inyección que tradicionalmente consisten en secuencias sin sentido añadidas a una petición legítima. Esto permite usar el modelo como filtro de entrada sin penalizar prompts con código, JSON o fórmulas.

## Capacidades

- Clasificación de texto en cuatro etiquetas: clean, mild gibberish, noise, word salad.
- Score continuo de riesgo (`1 - P(clean)`) para aplicar umbrales ajustables (por ejemplo, 0,50 frente al 0,97 heredado de filtros anteriores).
- Detección de ataques de sufijo GCG, es decir, tokens adversariales inyectados en prompts.
- Multilingüe en 15 idiomas (incluye español, catalán no listado, pero sí francés, alemán, portugués, italiano, árabe, turco, tailandés, ruso, chino, japonés y coreano).
- Ejecución en CPU con latencia baja (26,33 ms en FP32 para 64 tokens), sin requerir GPU.
- Compatible con Transformers (PyTorch), ONNX Runtime, Transformers.js (q8 y FP16) y el paquete `tamarillo-guardrails[onnx]`.
- Integración de una línea con `protectai/llm-guard` (scanners Gibberish de entrada y salida).
- Compatible con pipelines de text-embeddings-inference y endpoints compatibles.

## Casos de uso

- **Filtro de entrada en aplicaciones de chat:** se ejecuta el detector sobre cada prompt de usuario y se rechazan o marcan consultas con ruido de teclado, spam o ensalada de palabras antes de gastar tokens de GPU en el modelo principal.
- **Defensa frente a ataques de prompt adversarial:** el modelo está entrenado con datos de sufijos GCG evaluados, por lo que puede interceptar peticiones que llevan colas de tokens sin sentido orientadas a secuestrar la generación.
- **Observabilidad de agentes:** en pipelines donde un agente recibe entradas de fuentes externas (APIs, correo, scraping), se usa el score de riesgo para registrar y alertar sobre contenido sospechoso sin bloquear flujos legítimos.
- **Protección de endpoints de herramientas:** al detectar que un payload JSON o SQL está contaminado con ruido antes de ejecutar la herramienta, se evita que el agente interprete argumentos corruptos.
- **Moderación de comentarios y formularios:** se emplea como primera capa para filtrar spam, mensajes automatizados o texto sin sentido antes de aplicar moderadores más costosos.
- **Guardrail de salida en LLM:** el mismo detector sirve para revisar las respuestas del modelo y flagar degeneraciones (bucles, reps sin sentido, texto truncado) antes de mostrarlas al usuario.
- **Validación en navegador:** gracias a la versión ONNX/Transformers.js, puede empotrarse en un formulario web para detectar ruido en cliente, reduciendo peticiones malformadas en servidor.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados propios (sin tabla comparativa con métricas por benchmark estándar como MMLU o HumanEval, que no aplican a un clasificador):

| Meta | Valor reportado |
|---|---|
| OOD-3 Mean AUC | 0,898 (reportado como #1 público) |
| FPR en código/matemáticas/JSON | 0,0 % |
| FPR en texto limpio multilingüe | 2,7 % (frente al 97,8 % de `madhurjindal`) |
| AUC zero-shot en ruso | 0,943 |
| Latencia CPU (64 tokens, FP32) | 26,33 ms |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** el modelo completo en FP32 ocupa en torno a 537 MB en ONNX y 1,7 GB de repositorio sumando variantes; la versión INT8 se queda en 255,9 MB. En CPU basta con unos pocos cientos de MB de RAM.
- **GPU:** cualquiera con al menos ~1 GB de VRAM lo ejecuta sin problema; no requieren A100/H100. Funciona adecuadamente en consumer GPU (RTX 3060, 4060, etc.) pero su diseño está orientado a CPU.
- **CPU:** ejecución en CPU con ~26 ms para 64 tokens en FP32; la versión INT8 es la recomendada para servicios de alta concurrencia.
- **Cabe en consumer hardware:** sí, en cualquier portátil o incluso en navegador mediante Transformers.js (q8 de 255,9 MB o la versión `tiny-en` de 61,3 MB FP16 para demos ligeras).
- **Opciones de despliegue:** Transformers (PyTorch), ONNX Runtime, `tamarillo-guardrails[onnx]`, llm-guard, Transformers.js (navegador/Node), text-embeddings-inference y endpoints Hugging Face.
- **Latencia y throughput:** ~26,33 ms por secuencia de 64 tokens en CPU FP32; el throughput escalado no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-small | 140,6 M (42,3 M activos) | 2048 | Apache-2.0 | Clasificación multilingüe de gibberish + GCG |
| `madhurjindal` (detector de gibberish citado en la card) | no disponible | no disponible | no disponible | Detección de gibberish, FPR multilingüe 97,8 % |
| `protectai/llm-guard` Gibberish (pipeline) | variable | variable | Apache-2.0 (paquete) | Filtro de entrada/salida; puede usar este modelo como backend |
| Clasificadores de calidad de texto genéricos (no especificados) | no disponible | no disponible | no disponible | Detección de toxicidad/spam, no equivalentes a gibberish |

Los modelos comparables concretos no están detallados en la documentación disponible; la única comparación numérica ofrecida es frente al detector `madhurjindal` (FPR multilingüe 2,7 % frente a 97,8 %).

## Limitaciones y advertencias

- Modelo clasificador, no generativo: no produce texto ni mantiene diálogo; no sustituye a un LLM.
- La ventana de contexto es de 2048 tokens; textos más largos se truncan y pueden requerir segmentación previa.
- Aunque reporta 15 idiomas, la cobertura idiomática y el umbral óptimo pueden variar entre lenguas (la card cita un AUC específico para ruso; no hay datos por idioma), y las lenguas fuera de la lista no tienen garantía.
- Umbral antiguo de 0,97 heredado de `llm-guard` no es adecuado para este modelo: la documentación recomienda 0,50. Usar umbrales heredados degrada la detección.
- Un FPR de 2,7 % en texto limpio multilingüe implica que aproximadamente 1 de cada 37 textos legítimos podría marcarse como sospechoso; en entornos sensibles conviene ajustar el umbral a la baja o combinar con otras señales.
- Riesgo de falsos negativos en ataques adversariales novedosos que no se parezcan a los sufijos GCG del dataset de entrenamiento.
- Para GPUs con cuantización agresiva, la versión INT8 puede reducir ligeramente la precisión respecto a FP32; no hay datos de degradación publicados.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base (mmBERT-small) conviene revisar su propia licencia y condiciones (no detalladas en la ficha).
- No hay evidencia publicada de evaluación de sesgo; al ser un modelo de clasificación, podría amplificar sesgos presentes en los datos de entrenamiento (no se documenta).

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small
- Demo interactivo (WASM): https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets citados: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k , https://huggingface.co/datasets/MatanBT/gcg-evaluated-data , https://huggingface.co/datasets/google-research-datasets/mbpp , https://huggingface.co/datasets/qwedsacf/competition_math , https://huggingface.co/datasets/FiscalNote/billsum
