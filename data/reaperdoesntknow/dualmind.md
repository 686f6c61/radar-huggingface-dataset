# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de 1.700 millones de parámetros efectivos (2.030 millones totales en pesos) desarrollado por Convergent Intelligence LLC a partir de Qwen3-1.7B. Su propuesta central es el razonamiento de doble modalidad mental: un único conjunto de pesos que adopta dos voces internas diferenciadas por tokens de rol. La fase `<explore>` permite derivación libre y especulación; la fase `<examine>` actúa como crítica adversarial del propio razonamiento; y `<response>` sintetiza la respuesta final a partir del diálogo interno.

El modelo se construye sobre una cadena de destilación y ajuste fino supervisado que parte de Qwen3-1.7B, pasa por una variante sin censura (DiStil-Qwen3-1.7B-uncensored) y una refinación DISC, y culmina en un SFT sobre datos de razonamiento de Claude Opus 4.6 reestructurados en el formato de bucle cognitivo. Es relevante por su enfoque estructural de autocorrección: en lugar de un único flujo de cadena de pensamiento, el modelo separa explícitamente generación, verificación y síntesis en bloques etiquetados.

Con 40.960 tokens de contexto, arquitectura transformer decoder-only con GQA (16 cabezas de consulta, 8 de clave-valor), 28 capas y tamaño oculto de 2048, DualMind se posiciona como una alternativa de borde (edge) para tareas de razonamiento lógico y matemático donde la verificación interna aporta valor. Su licencia Apache 2.0 y su tamaño contenido facilitan el despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Tamano del repo | 4,1 GB |
| Tamano oculto | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV) |
| Precision de entrenamiento | BF16 |

## Arquitectura y entrenamiento

DualMind es un transformer decoder-only denso basado en Qwen3ForCausalLM, con 28 capas, dimensión oculta de 2048 y atención con query grouping (16 cabezas de consulta y 8 de clave-valor). El modelo no emplea mezcla de expertos: todos los parámetros están activos en cada paso. Su innovación no reside en la arquitectura física sino en el condicionamiento por rol: los tokens `<explore>`, `<examine>` y `<response>` segmentan la generación en tres fases cognitivas diferenciadas sobre los mismos pesos.

El entrenamiento parte de DiStil-Qwen3-1.7B-uncensored, una variante sin censura de Qwen3-1.7B refinada con Discrepancy Calculus (DISC). El SFT se realizó con TRL sobre 512 pasos, learning rate 5e-6 y precisión BF16 en una GPU H100 de Colab. El dataset principal es KK04/LogicInference_OA, cuyos problemas de inferencia lógica se reestructuraron al formato DualMind: las oraciones de derivación se asignaron a `<explore>`, las de verificación a `<examine>` y la respuesta final a `<response>`. La separación se hizo por detección de disparadores léxicos (check, verify, however, but wait) con un fallback posicional 70/30. El autor indica que una iteración posterior se entrena sobre Crownelius/Opus-4.6-Reasoning-3300x, con 2.160 muestras de razonamiento de Claude Opus 4.6 y columnas thinking/solution pre-separadas que eliminan la heurística de segmentación.

## Capacidades

- Generación de texto y razonamiento lógico-matemático estructurado en tres fases (exploración, examen adversarial, respuesta).
- Autocorrección interna: la fase `<examine>` revisa la salida de `<explore>` buscando errores, huecos y pasos inválidos.
- Razonamiento de múltiples pasos con separación explícita entre derivación y verificación.
- Resolución de problemas de inferencia lógica, demostraciones matemáticas y deducción formal (dominio principal del dataset de entrenamiento).
- Generación de cadenas de pensamiento con etiquetas think y bloques de rol personalizados.
- Conversación multi-turno (tag conversational en el repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles (tag endpoints_compatible).
- Capacidad de destilación de conocimiento (tag knowledge-distillation) heredada del proceso de entrenamiento.
- No se ha confirmado soporte de tool calling, function calling, visión, audio ni agentes autónomos en la información disponible.

## Casos de uso

- Demostración matemática asistida: el modelo recibe un enunciado (por ejemplo, la suma de dos números pares es par) y completa el bucle `<explore>` → `<examine>` → `<response>`, lo que permite obtener una prueba con verificación interna explícita y auditable paso a paso.
- Tutoría de lógica formal: en entornos educativos, el bloque `<examine>` actúa como un revisor que señala errores en la derivación del estudiante o en la propia derivación del modelo, facilitando la corrección guiada.
- Generación de datos sintéticos de razonamiento: al producir tripletas etiquetadas (exploración, crítica, síntesis), el modelo sirve para crear datasets de entrenamiento de CoT con estructura de verificación para otros modelos.
- Evaluación de pipelines de razonamiento: por su tamaño contenido (2B) y contexto de 40.960 tokens, puede desplegarse como verificador ligero en pipelines que ya usan un modelo mayor para generar y necesitan una segunda opinión estructurada.
- Prototipado en hardware de consumo: con pesos BF16 de 4,1 GB, cabe en GPUs de consumo de 8-12 GB tras cuantización, lo que permite experimentar con razonamiento de doble fase en estaciones de trabajo sin infraestructura de datacenter.
- Investigación en dinámicas cognitivas: el formato de bucle con roles permite estudiar empíricamente cómo la separación entre generación libre y crítica adversarial afecta a la tasa de error en tareas de deducción.
- Aplicaciones de borde (edge): el tag edge y el tamaño de 1,7B efectivos lo hacen apto para despliegues con latencia baja en dispositivos con recursos limitados, siempre que la tarea sea de razonamiento acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 8 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,2-2,5 GB de pesos, viable en GPUs de 6-8 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,2-1,5 GB de pesos, viable en GPUs de 4-6 GB.
- GPUs recomendadas: H100 o A100 para entrenamiento e inferencia a máxima precisión y contexto completo; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para inferencia BF16 o FP8 en producción local.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits también en GPUs de 6 GB como RTX 2060 o GTX 1660 con llama.cpp.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (tag oficial), vLLM para serving de alto throughput, llama.cpp y Ollama tras conversión a GGUF (no confirmada oficialmente), y endpoints compatibles.
- Latencia y throughput: no disponibles. El tamaño del modelo sugiere decodificación en tiempo interactivo en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| DualMind | ~2,03B (1,7B efectivos) | 40.960 | Apache 2.0 | Razonamiento de doble fase con roles explore/examine/response | Hugging Face, transformers, TGI |
| Qwen3-1.7B | ~1,7B | 32.768 (ampliable) | Apache 2.0 | Transformer denso con modo thinking | Hugging Face, amplio ecosistema |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 32.768 | MIT | Destilación de razonamiento CoT | Hugging Face, muy extendido |
| Phi-4-mini | ~3,8B | 128.000 | MIT | Razonamiento y matemáticas en tamaño pequeño | Hugging Face, Azure AI |

La comparación con Qwen3-1.7B es la más directa por herencia arquitectónica: DualMind añade el bucle de roles y el contexto ampliado a 40.960 tokens, pero carece de benchmarks publicados que permitan cuantificar la mejora. Frente a DeepSeek-R1-Distill-Qwen-1.5B, la diferencia clave es la estructura de verificación explícita frente al CoT monolítico. Phi-4-mini ofrece mayor contexto y tamaño, con licencia MIT y benchmarks públicos, lo que lo convierte en una alternativa más validada para producción.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en tareas estándar (MMLU, GSM8K, HumanEval) es desconocido.
- El modelo deriva de una variante "uncensored" (DiStil-Qwen3-1.7B-uncensored), lo que puede implicar menor alineación de seguridad y mayor probabilidad de generar contenido inapropiado en producción.
- El entrenamiento se realizó sobre un dataset específico de inferencia lógica (LogicInference_OA) con solo 512 pasos de SFT; el riesgo de sobreajuste a ese dominio y de degradación en otras tareas es elevado.
- La separación de fases se entrenó con heurísticas de segmentación (detección de disparadores y fallback 70/30), lo que puede introducir ruido en la estructura de los bloques generados.
- El modelo puede no respetar de forma fiable las etiquetas de rol en generaciones largas o fuera de distribución, rompiendo el bucle esperado.
- Idiomas soportados no confirmados; el dataset de entrenamiento es predominantemente en inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación inherente a modelos de 1,7B, especialmente en la fase `<examine>`, donde la crítica puede validar derivaciones incorrectas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la procedencia de los datos de entrenamiento (salidas de Claude Opus 4.6) puede plantear dudas sobre los términos de uso de dichos datos.
- Contexto de 40.960 tokens declarado, pero sin verificación de rendimiento en la ventana completa; la atención a distancias largas en modelos pequeños suele degradarse.
- Proyecto de investigación de un autor individual (reaperdoesntknow) con 0 likes y sin comunidad consolidada; soporte y mantenimiento a largo plazo no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo intermedio de la cadena: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset principal de entrenamiento: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset de la siguiente iteración: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Repositorio de experimentos de colisión de arquitecturas: https://huggingface.co/reaperdoesntknow
- Referencia teórica DISC (Discrepancy Calculus): "On the Formal Analysis of Discrepancy Calculus" (CIx, 2026; Convergent Intelligence LLC)
