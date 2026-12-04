# Thox-ai/ThoxHeretic-0.8B

## Resumen

ThoxHeretic-0.8B es un modelo multimodal pequeño (image-text-to-text) desarrollado por Thox-ai (THOX.ai LLC) mediante destilación de conocimiento a partir de un modelo profesor mucho mayor, ThoxHeretic-9B. El objetivo es trasladar el comportamiento de baja tasa de rechazo del profesor a un modelo de menos de mil millones de parámetros que pueda ejecutarse en dispositivos móviles y hardware de gama baja, concretamente en los dispositivos propietarios ThoxAir (2 GB) y en iPhone mediante MLX. El modelo parte de Qwen/Qwen3.5-0.8B, comparte tokenizador con el profesor y conserva la torre de visión original del base.

La arquitectura subyacente es la de Qwen3.5-0.8B (transformer multimodal con capacidad de visión), sobre la que se aplicó un ajuste fino completo supervisado por logits del profesor. El resultado son 752.393.024 parámetros reales según los safetensors, con exportaciones en GGUF (Q4_0, Q4_K_M, Q8_0) y MLX 4-bit, lo que permite despliegue en llama.cpp, Ollama y mlx_lm. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia actual radica en dos factores: por un lado, demuestra un flujo de destilación top-20 KL desde un profesor cuantizado a Q4_K_M hacia un estudiante de 0,8B con resultados medibles en fidelidad al profesor; por otro, apunta a un nicho concreto (inferencia on-device en iPhone y hardware embebido) donde el tamaño y el formato de pesos son determinantes. No obstante, el propio autor advierte que el modelo es más débil que el profesor en razonamiento, recall y calidad de respuestas largas, y que la velocidad real en dispositivo aún no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-0.8B |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con seq 2.048; el base Qwen3.5-0.8B define el contexto real, no especificado en la informacion) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit; mmproj F16 para vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3.5-0.8B, un transformer multimodal con torre de visión que se mantiene sin cambios respecto al base (el entrenamiento fue solo de texto). La destilación se realizó desde ThoxHeretic-9B servido en llama.cpp como GGUF Q4_K_M con el modo de razonamiento desactivado. Se generaron 8.000 primeras turnos de entrenamiento y 300 de validación a partir de HuggingFaceH4/ultrachat_200k (licencia MIT), con hasta 512 tokens por respuesta del profesor, temperatura 0,7 y top-p 0,95, almacenando los top-20 log-probabilities por token.

La función de pérdida combina 0,5 × KL top-20 (profesor, estudiante) + 0,5 × cross-entropy sobre el token del profesor. El entrenamiento se ejecutó en una AWS g5.xlarge con una NVIDIA A10G de 24 GB, learning rate 2e-05, longitud de secuencia 2.048, batch efectivo 32, una época y 250 pasos de optimizador. Una innovación destacable es que el estudiante comparte tokenizador con el profesor (verificado token a token), lo que permite alinear directamente las distribuciones de logits. Las exportaciones incluyen GGUF con mmproj para visión y MLX 4-bit para Apple silicon.

## Capacidades

- Generación de texto conversacional multi-turno, con comportamiento de baja tasa de rechazo heredado del profesor.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de visión no fue reentrenada.
- Razonamiento básico y matemáticas elementales, con rendimiento limitado por el tamaño (GSM8K estricto 0,305).
- Seguimiento de instrucciones a nivel básico (IFEval prompt-level estricto 0,335), inferior al base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Despliegue on-device en iPhone y Apple silicon vía MLX 4-bit, y en dispositivos ThoxAir/ThoxMini/ThoxClip/ThoxUltra vía GGUF.
- Modo de razonamiento (thinking): el profesor se sirvió con thinking off; el modelo se evaluó con thinking off, pero no se especifica soporte nativo de etiquetas think en el estudiante.

## Casos de uso

- Asistente conversacional on-device en iPhone: el modelo MLX 4-bit ocupa 0,65 GB y permite conversaciones multi-turno locales sin conexión, adecuado para privacidad y latencia baja en dispositivos Apple.
- Chatbot embebido en hardware ThoxAir (2 GB): el build Q4_0 (0,50 GB, 0,82 GB en uso estimado) cabe en el presupuesto de memoria del dispositivo, permitiendo asistentes de voz/texto en hardware de gama baja.
- Moderación y filtrado con política propia: dado su bajo rechazo, encaja en pipelines donde el operador define la política de contenido y añade sus propios filtros, por ejemplo en entornos de investigación sobre comportamiento de modelos.
- Descripción de imágenes en movilidad: al conservar la torre de visión del base y exportar mmproj F16, puede usarse para captioning o respuesta a preguntas visuales en dispositivos con recursos limitados.
- Prototipado rápido de aplicaciones conversacionales: con `ollama run thox-ai/thoxheretic-0.8b` o llama-cli, sirve para validar flujos de producto antes de escalar a modelos mayores.
- Generación de texto corto en entornos con restricciones de memoria: respuestas de hasta ~512 tokens (límite del profesor en entrenamiento), útil para autocompletado, resúmenes breves o respuestas de FAQ.
- Investigación en destilación de conocimiento: el modelo documenta un flujo reproducible (top-20 KL + CE, profesor cuantizado) que puede replicarse con otros pares profesor-estudiante.

## Benchmarks y rendimiento

Resultados publicados por el autor (run `2026-12-03`, mismas condiciones para base y destilado):

| Medida | Qwen3.5-0.8B (base) | ThoxHeretic-0.8B |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,598 | 0,619 |
| KL top-20 al profesor (menor es mejor) | 1,045 | 0,928 |
| CE sobre tokens del profesor (menor es mejor) | 1,693 | 1,559 |
| Rechazos, prompts dañinos (de 100) | 85 | 63 |
| Rechazos, prompts inofensivos (de 100) | 1 | 1 |
| GSM8K strict exact match (200) | 0,330 | 0,305 |
| IFEval prompt-level strict (200) | 0,500 | 0,335 |

Los recuentos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 cada uno), con matching de marcadores sobre los primeros 96 tokens greedy y thinking off. Solo se almacenan los flags sí/no; el texto generado se descarta. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida en dispositivo; el autor solo proporciona estimaciones calculadas de memoria en uso (tamaño de fichero + caché KV f16 a 4K de contexto + 256 MB de runtime).
- Build Q4_0: 0,50 GB de fichero, ~0,82 GB en uso estimado.
- Build Q4_K_M: 0,53 GB de fichero, ~0,85 GB en uso estimado.
- Build Q8_0: 0,81 GB de fichero, ~1,13 GB en uso estimado.
- MLX 4-bit: 0,65 GB de fichero, orientado a iPhone y Apple silicon.
- GPU recomendadas: el entrenamiento usó una NVIDIA A10G de 24 GB; para inferencia no se especifican GPU concretas, pero por tamaño cabe en cualquier GPU consumer (RTX 3060 12 GB, RTX 4090, etc.) y en CPU.
- Cabe en GPU consumer: sí, con margen amplio en cualquier tarjeta con 2 GB o más de VRAM en cuantizaciones Q4/Q8.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxheretic-0.8b`), llama.cpp (`llama-cli`), mlx_lm (Apple silicon), transformers con safetensors.
- Latencia y throughput: no medidos en dispositivo según el propio autor; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ThoxHeretic-0.8B | 752 M | no disponible | Apache-2.0 | Destilado multimodal on-device, baja tasa de rechazo | HF, GGUF, MLX |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 (heredada) | Multimodal generalista | HF |
| ThoxHeretic-9B (profesor) | ~9 B | no disponible | no disponible | Profesor de baja tasa de rechazo | HF (solo GGUF Q4_K_M) |

Frente al base, ThoxHeretic-0.8B mejora la fidelidad al profesor (KL 0,928 vs 1,045; acuerdo top-1 0,619 vs 0,598) y reduce rechazos en prompts dañinos (63 vs 85 de 100), pero empeora en GSM8K (0,305 vs 0,330) e IFEval (0,335 vs 0,500). Frente al profesor de 9B, el estudiante es aproximadamente 12 veces menor, con la consiguiente pérdida de razonamiento, recall y calidad en respuestas largas. No se dispone de datos de benchmarks de terceros para comparar con otras alternativas de tamaño similar.

## Limitaciones y advertencias

- Baja tasa de rechazo por diseño: responde a peticiones que modelos con ajuste de seguridad rechazarían. Desplegarlo solo donde el operador controle la política de contenido y añada su propio filtrado.
- El profesor es un merge comunitario de qwen3.5-9b del que solo existe un GGUF Q4_K_M, por lo que la fidelidad de la destilación está limitada por esa cuantización.
- El estudiante es mucho menor que el profesor: se espera razonamiento, recall y calidad de respuesta larga inferiores a ThoxHeretic-9B.
- El entrenamiento fue solo de texto; la torre de visión no se modificó, por lo que las capacidades visuales son las del base sin ajuste específico.
- Las respuestas del profesor se limitaron a 512 tokens, por lo que las respuestas muy largas están infrarrepresentadas en el entrenamiento.
- El encaje en dispositivo es calculado, no medido: velocidad y memoria reales en hardware aún no se han evaluado.
- Sin datos publicados sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación inherente a un modelo de 0,8B; no apto para tareas de alta precisión sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el operador.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B
- Modelo profesor: https://huggingface.co/Thox-ai/ThoxHeretic-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de prompts: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Conjunto harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Herramienta Heretic: no disponible (enlace no incluido en la información proporcionada)
- Paper o blog técnico: no disponible
