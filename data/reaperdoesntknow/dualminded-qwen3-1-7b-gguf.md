# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la versión cuantizada en formato GGUF del modelo DualMinded-Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow. Se trata de un modelo de 1.700 millones de parámetros (2.031.739.904 reales) derivado de Qwen3-1.7B mediante una cadena de destilación de conocimiento (DistilQwen3, Disctil, TKD) y un ajuste fino supervisado sobre trazas de razonamiento de Claude Opus 4.6.

El modelo implementa la arquitectura DualMind, un esquema de razonamiento en tres fases explícitas (`<explore>` para razonamiento libre, `<examine>` para autocrítica adversarial y `<response>` para síntesis final). Su objetivo es ofrecer razonamiento estructurado y auto-crítica en un tamaño apto para despliegue en el borde (edge) y en hardware de consumo, empaquetado en GGUF para su uso con llama.cpp, Ollama y LM Studio.

Es relevante porque demuestra una vía de destilación topológica desde un modelo mayor (Qwen3-30B-A3B-Thinking) hacia uno de 1.7B, con un bucle cognitivo de auto-evaluación incorporado en los pesos. La licencia Apache 2.0 facilita su uso comercial, y su reducido tamaño lo hace viable en CPU y GPUs de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con esquema de razonamiento DualMind (explore/examine/response) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (el modelo base se distribuye en SafeTensors/BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una cadena de destilación documentada: Qwen3-1.7B → DistilQwen3 → Disctil → checkpoint TKD-512 → SFT DualMind v2 sobre Opus-4.6-Reasoning. La base TKD (Topological Knowledge Distillation) proviene de una destilación consciente de la topología desde Qwen3-30B-A3B-Thinking sobre datos de cadenas de razonamiento (CoT) de física. Sobre ese checkpoint se aplica un ajuste fino supervisado con el dataset Opus-4.6-Reasoning-3000x-filtered, que aporta trazas de razonamiento largas y estructuradas de Claude Opus 4.6.

La innovación principal es el bucle cognitivo DualMind en tres fases: `<explore>` genera razonamiento sin restricciones (mapeado directamente desde la columna `thinking` de Opus, sin división heurística), `<examine>` realiza una autocrítica adversarial sobre ese razonamiento y `<response>` sintetiza la respuesta final limpia. El autor describe fundamentos matemáticos (Discrepancy Calculus, operador de discrepancia y descomposición BV) que guían el pipeline de entrenamiento; según la model card, esas fronteras estructurales quedan codificadas en los pesos y se preservan tras la cuantización. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset más allá de las fuentes citadas.

## Capacidades

- Generación de texto y razonamiento estructurado en tres fases explícitas (exploración, autocrítica y respuesta).
- Razonamiento matemático y demostraciones formales: el modelo se presenta como adecuado para lógica formal y derivaciones creativas.
- Autocrítica adversarial: la fase `<examine>` permite detectar y corregir errores del propio razonamiento antes de responder.
- Razonamiento de múltiples pasos con cadenas de pensamiento extensas (hasta 512–1024 tokens recomendados de generación).
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Tutoría de matemáticas y física: el modelo puede generar una exploración del problema, autocriticar sus pasos intermedios y sintetizar una solución final, lo que reduce errores en demostraciones paso a paso.
- Asistente de razonamiento en el borde: con la cuantización Q4_K_M (~1.1 GB) puede ejecutarse en dispositivos con recursos limitados (Raspberry Pi, portátiles sin GPU) para tareas de análisis lógico offline.
- Generación de explicaciones razonadas en documentación técnica: la fase `<explore>` permite derivar justificaciones y la `<response>` produce texto final limpio para incorporar a manuales.
- Prototipado rápido de agentes de razonamiento: su formato de tres fases facilita la integración en pipelines que separan deliberación y salida, útil para investigación en auto-crítica y verificación.
- Filtrado y revisión de cadenas de razonamiento: puede emplearse para generar y autoevaluar trazas de CoT en la construcción de datasets de destilación.
- Educación en lógica y resolución de problemas estructurados: adecuado para entornos docentes donde se requiere ver el proceso de razonamiento, no solo la respuesta.
- Despliegue local con Ollama o LM Studio: para desarrolladores que necesitan un modelo de razonamiento pequeño, con licencia permisiva y sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3.4 GB en F16, ~1.8 GB en Q8_0, ~1.3 GB en Q5_K_M, ~1.1 GB en Q4_K_M (tamaños de archivo indicados por el autor).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí; la cuantización Q4_K_M está pensada para CPU y edge, y Q8_0 se recomienda para GPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run reaperdoesntrun/DualMinded-1.7B`), LM Studio y otros runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.
- Parámetros de inferencia recomendados por el autor: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeración), num_predict 512–1024.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | 2.031.739.904 | no disponible | GGUF | Apache 2.0 | Variante Opus con bucle explore/examine/response |
| DualMind (mismo autor) | ~1.7B (base Qwen3-1.7B) | no disponible | BF16 / GGUF | Apache 2.0 | Entrenado con LogicInference_OA; orientado a lógica formal |
| Dualmind-Qwen-1.7B-Thinking (mismo autor) | ~1.7B | no disponible | BF16 | Apache 2.0 | Variante con deliberación extendida |
| Qwen3-1.7B (modelo base original) | 1.7B | no disponible en esta ficha | SafeTensors | Apache 2.0 | Sin el esquema DualMind ni el ajuste sobre trazas de Opus |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- Riesgo de bucles de enumeración: el autor recomienda explícitamente repeat_penalty 1.3 para evitarlos.
- Riesgo de alucinación inherente a modelos de 1.7B; la fase de autocrítica mitiga pero no elimina errores.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto no está especificada en la información disponible; conviene verificarla antes de usos con ventanas largas.
- El modelo depende de un formato de prompting específico (fases `<explore>`, `<examine>`, `<response>`); usarlo fuera de ese esquema puede degradar la calidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo deriva de Qwen3 y de datos de razonamiento de terceros (Opus-4.6-Reasoning-3000x-filtered); conviene revisar las condiciones de esas fuentes para producción.
- Las afirmaciones sobre fundamentos matemáticos (Discrepancy Calculus) provienen de la documentación del autor y no se han validado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind (LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- GGUF de la variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Variante Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Metodología (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- DOI metodología: https://doi.org/10.57967/hf/8184
- Colección DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset de entrenamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
