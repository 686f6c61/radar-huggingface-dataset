# yuriifito/gemma-3-4b-ukr-math-lora

## Resumen

Gemma-3-4B-UKR-Math-LoRA es un adaptador LoRA sobre el modelo google/gemma-3-4b-it, desarrollado por el usuario yuriifito, que especializa al modelo base en la resolución de problemas de matemáticas de quinto de primaria en ucraniano mediante razonamiento paso a paso (chain-of-thought) y una respuesta final con el formato `Відповідь: <número>`. El adaptador se creó en el contexto de la competición de Kaggle *Ukrainian School Math SLM (HW4, UCU AI 2026)* y su objetivo es mejorar la precisión aritmética y el seguimiento de instrucciones en un dominio muy concreto y de bajo recurso.

El modelo base, Gemma-3-4B-IT, es un transformer multimodal de 4.000 millones de parámetros desarrollado por Google DeepMind, con soporte de texto e imagen y una ventana de contexto amplia. Este adaptador no modifica la arquitectura: añade pesos LoRA de rango 16 sobre las proyecciones de atención y MLP del modelo de lenguaje, dejando intactos los módulos de visión y el resto del modelo.

La relevancia de esta ficha es doble: por un lado, muestra cómo un ajuste fino ligero (2 horas en 2× Tesla T4) puede elevar la precisión de un modelo de 4B de un 88,6% a un 97,8% en un benchmark de 457 problemas; por otro, ilustra una receta de destilación desde un profesor mayor (Qwen3-8B) filtrada por verificación de respuesta, reutilizable en otros dominios educativos o de bajo recurso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only multimodal Gemma-3 |
| Parámetros totales | Adaptador LoRA: r=16, alpha=16; modelo base: 4B (aproximado, no confirmado en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma-3-4B-IT) |
| Tipos de cuantización | Base entrenada en 4 bits (QLoRA); pesos del adaptador en safetensors (fp16/bf16). No se especifican otras cuantizaciones |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | Safetensors (adaptador PEFT); requiere fusión con el modelo base |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth sobre el modelo base en cuantización de 4 bits, aplicando LoRA con r=16, alpha=16, dropout 0, sobre todas las proyecciones de atención y MLP del modelo de lenguaje (no se mencionan módulos de visión). La pérdida se calcula únicamente sobre la respuesta del asistente. El entrenamiento consta de 2 épocas (484 pasos), learning rate 2e-4 con scheduler coseno y warmup, batch efectivo de 16 (8 × acumulación 2), precisión fp16 y 2× Tesla T4, con una duración aproximada de 2 horas. La pérdida final de entrenamiento fue de 0,09 (media 0,138).

Los datos de entrenamiento son 3.860 pares (prompt, solución): problemas del conjunto de entrenamiento de la competición (solo el 70% de un split fijo por habilidad, semilla 2026) más 1.740 problemas sintéticos generados por reglas para las mismas 29 habilidades. Las soluciones fueron generadas por el profesor Qwen3-8B en modo no-thinking (4 muestras por problema de entrenamiento, 2 por sintético, temperatura 0,7) y se conservaron solo aquellas cuya respuesta final coincidía con la verdad de referencia. Se trata, por tanto, de una destilación filtrada por verificación, no de RLHF ni DPO.

## Capacidades

- Resolución de problemas de matemáticas de quinto de primaria en ucraniano, con razonamiento paso a paso y respuesta final en formato `Відповідь: <número>`.
- Razonamiento aritmético multi-paso (operaciones combinadas, fracciones, decimales, redondeo, mínimo común múltiplo, etc.) dentro del alcance de las 29 habilidades del dataset.
- Generación de texto conversacional en ucraniano, heredada del modelo base.
- Soporte de plantilla de chat (`apply_chat_template`) y de generación greedy determinista.
- No se documenta soporte de tool calling, function calling, agentes ni multimodalidad en el adaptador; el modelo base sí es multimodal, pero el ajuste se centra en texto.

## Casos de uso

- **Tutor de matemáticas para primaria en ucraniano**: el adaptador genera explicaciones paso a paso y una respuesta final verificable, adecuado para plataformas educativas que necesiten respuestas numéricas exactas en un formato parseable.
- **Generación automática de soluciones para bancos de ejercicios**: dado un problema de quinto de primaria, el modelo produce una solución completa con formato consistente, útil para poblar datasets o revisar material docente.
- **Evaluación automática de respuestas de alumnos**: el formato `Відповідь: <número>` permite extraer la respuesta con una expresión regular y compararla con la solución de referencia en pipelines de corrección.
- **Prototipado rápido en entornos con pocos recursos**: al ser un adaptador LoRA fusionable sobre un modelo de 4B, puede desplegarse en una sola GPU consumer (por ejemplo, RTX 4090) tras la fusión, sin necesidad de infraestructura de gran escala.
- **Investigación en destilación de bajo recurso**: la receta (profesor Qwen3-8B, filtrado por verificación, LoRA con Unsloth en 2× T4) sirve como plantilla para adaptar modelos pequeños a dominios educativos en idiomas con pocos datos.
- **Competiciones y benchmarks educativos**: el adaptador logró 0,97752 en el leaderboard público de Kaggle, por lo que es un punto de partida para experimentos de mejora en tareas similares.
- **Asistente offline para aulas sin conectividad**: al caber en una GPU consumer y no requerir servicios externos, puede desplegarse localmente en centros educativos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados sobre un split de validación fijo de 457 problemas y 29 habilidades, decodificación greedy:

| Modelo | Estrategia | Precisión de validación |
|---|---|---|
| Gemma-3-4B-IT base | respuesta directa | 68,9% |
| Gemma-3-4B-IT base | chain-of-thought (mismo prompt) | 80,3% |
| Gemma-3-4B-IT base | plan-then-solve (mejor prompt) | 88,6% |
| MamayLM + LoRA (mismos datos) | chain-of-thought | 96,1% |
| **Gemma-3-4B-IT + este LoRA** | chain-of-thought | **97,8%** |

Leaderboard público de Kaggle: 0,97752 con este adaptador. Los 10 errores restantes de 457 corresponden mayoritariamente a redondeo (categoría N-ROUND, 3 casos).

## Requisitos de hardware

- **VRAM estimada**: el modelo base en 4 bits requiere aproximadamente 3-4 GB; fusionado en fp16, en torno a 8-9 GB; en fp32 (necesario en Tesla T4 por desbordamiento de fp16) alrededor de 16 GB.
- **GPU recomendadas**: Tesla T4 (entrenamiento y inferencia en fp32), RTX 4090, A100, H100 para inferencia en fp16/bf16.
- **Consumer GPU**: sí cabe en RTX 4090, RTX 3090 y GPUs con 12 GB o más tras cuantización; en T4 es necesario fp32.
- **Despliegue**: transformers + PEFT (fusión con `merge_and_unload`), vLLM (con precaución por el desbordamiento fp16 en T4), llama.cpp/Ollama si se convierte a GGUF tras la fusión.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (val 457) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-4B-IT + este LoRA | 4B + LoRA r=16 | No disponible | 97,8% | Gemma | Hugging Face |
| Gemma-3-4B-IT base (plan-then-solve) | 4B | No disponible | 88,6% | Gemma | Hugging Face |
| MamayLM + LoRA (mismos datos) | No disponible | No disponible | 96,1% | No disponible | No disponible |
| Qwen3-8B (profesor, no-thinking) | 8B | No disponible | No disponible (usado como generador de soluciones) | No disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para aritmética de quinto de primaria; fuera de ese dominio su rendimiento no está garantizado y puede degradarse respecto al modelo base.
- Se entrenó con un único prompt fijo; variaciones en la formulación de la instrucción pueden reducir la precisión.
- El error residual principal es el redondeo (categoría N-ROUND), por lo que problemas que requieran redondeo explícito son un punto débil conocido.
- Riesgo de alucinación en problemas fuera de distribución o con enunciados ambiguos; el formato de respuesta puede no respetarse en esos casos.
- Solo soporta ucraniano para la tarea objetivo; no se documenta comportamiento multilingüe del adaptador.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google, que incluyen restricciones de uso aceptable y obligaciones de atribución.
- En Tesla T4 es necesario ejecutar en fp32; fp16 desborda en transformers y vLLM, lo que aumenta los requisitos de memoria.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente fuera del benchmark del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuriifito/gemma-3-4b-ukr-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Copia sin gating del modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Competición de Kaggle: *Ukrainian School Math SLM (HW4, UCU AI 2026)* (no se proporciona URL directa en la información disponible)
- Unsloth: no se proporciona URL en la información disponible
