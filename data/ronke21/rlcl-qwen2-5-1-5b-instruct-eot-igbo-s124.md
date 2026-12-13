# ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s124

## Resumen

El modelo `rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s124`, publicado por el usuario ronke21 en Hugging Face, es un ajuste fino (fine-tune) del modelo base Qwen2.5-1.5B-Instruct de Alibaba. Por los tags del repositorio, se trata de un experimento de aprendizaje continuo o currículo de aprendizaje por refuerzo (las siglas "rlcl" y "eot" sugieren un pipeline de entrenamiento específico, probablemente relacionado con el olvido catastrófico y el idioma igbo, dado el sufijo "igbo-s124"). No es un modelo fundacional nuevo, sino una variante derivada que hereda la arquitectura transformer decoder-only del Qwen2.5-1.5B.

El modelo conserva los 1.543.714.304 parámetros del Qwen2.5-1.5B-Instruct original y se distribuye en formato safetensors (3,1 GB de repositorio), con pesos resultantes de fusionar un adaptador LoRA sobre el modelo base, según el tag `lora-merged`. Está pensado para generación de texto conversacional y es compatible con text-generation-inference y endpoints de inferencia estándar.

Su relevancia es limitada y de carácter experimental: cuenta con cero descargas y cero "likes" en el momento de la consulta, fue creado en diciembre de 2026 y el acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo. No hay información publicada sobre licencia, idiomas soportados ni datos de entrenamiento detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune del Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | No disponible (el sufijo "igbo" sugiere trabajo con igbo, pero no se especifica) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención por ventanas deslizantes, RoPE, normalización RMSNorm y activación SwiGLU, con 1,54 mil millones de parámetros. Sobre esta base se ha aplicado un ajuste fino mediante LoRA, cuyos adaptadores se han fusionado en los pesos finales (tag `lora-merged`), dando como resultado un checkpoint único en safetensors.

Los tags `rlcl` (probablemente "reinforcement learning curriculum learning" o similar) y `eot` (posiblemente "end of training" o "end of turn") junto con el sufijo `igbo-s124` apuntan a un experimento de entrenamiento continuo centrado en el idioma igbo y en mitigar el olvido catastrófico (forgetting) del modelo base al aprender una nueva tarea o idioma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO adicional o detalles del pipeline de refuerzo. Tampoco se documentan innovaciones técnicas propias más allá de la fusión del adaptador LoRA.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones en el rango de capacidad de un modelo de 1,5 B de parámetros.
- Generación de código y matemáticas de nivel introductorio (capacidad típica del Qwen2.5-1.5B, no verificada en esta variante).
- Soporte de tool calling / function calling: no confirmado para esta variante; el modelo base Qwen2.5-Instruct sí lo soporta, pero no hay evidencia de que el fine-tune lo preserve.
- Capacidades multilingües: no disponibles; el sufijo "igbo" sugiere especialización o evaluación en igbo, pero no se documenta el alcance.
- No se documentan modos especiales (thinking mode, visión, audio) ni etiquetas think en la información disponible.

## Casos de uso

- Experimentación académica sobre olvido catastrófico: el modelo sirve como checkpoint de referencia para estudiar cómo un fine-tune LoRA sobre Qwen2.5-1.5B afecta al rendimiento en tareas originales frente a la nueva tarea (igbo), comparando con el modelo base.
- Investigación en procesamiento del idioma igbo: puede emplearse para probar la calidad de generación en igbo de un modelo pequeño ajustado, siempre que se valide empíricamente su competencia lingüística.
- Prototipado rápido de chatbots de bajo coste: con 1,54 B de parámetros cabe en GPUs de consumo y permite iterar en local sobre diálogos multi-turno, aunque la calidad será inferior a modelos mayores.
- Evaluación de pipelines de fusión LoRA: útil para comparar el comportamiento de pesos fusionados frente a adaptadores separados en tareas de generación.
- Docencia y demostraciones de fine-tuning: ejemplo práctico de cómo derivar una variante de un modelo base con licencia conocida (Qwen2.5) para fines educativos.
- Pruebas de despliegue con text-generation-inference: al ser compatible con TGI y endpoints, sirve para validar infraestructura de inferencia con un modelo pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 4-6 GB en total para contextos moderados).
- En cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits: alrededor de 0,8 GB (estimaciones teóricas, no hay variantes cuantizadas publicadas).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Cabe holgadamente en GPUs de consumo.
- Despliegue: compatible con transformers y text-generation-inference según los tags; para llama.cpp u Ollama sería necesario convertir los pesos a GGUF, lo que no está publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s124 | 1,54 B | No disponible | No disponible | Gated en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 (modelo base) | Público en HF |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49 B | 32.768 tokens | Apache 2.0 | Público en HF |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Público en HF (gated) |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay datos de rendimiento publicados para la variante ronke21. El modelo base Qwen2.5-1.5B-Instruct es la referencia directa y ofrece licencia Apache 2.0 y contexto documentado, ventajas que esta variante no confirma.

## Limitaciones y advertencias

- No hay información publicada sobre licencia, lo que impide determinar si el uso comercial está permitido; el modelo base Qwen2.5 es Apache 2.0, pero el fine-tune podría añadir restricciones no documentadas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización.
- Cero descargas y cero "likes": no hay evidencia de validación por parte de la comunidad ni de que el modelo funcione según lo esperado.
- Riesgo de olvido catastrófico: al ser un fine-tune orientado a una tarea o idioma concreto (igbo), es probable que haya degradado capacidades del modelo base en otras tareas; no se documenta ninguna evaluación al respecto.
- Riesgo de alucinación inherente a un modelo de 1,5 B de parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento aceptable en castellano ni en otros idiomas distintos del objetivo del fine-tune.
- Sin variantes cuantizadas publicadas: el despliegue eficiente en CPU o GPUs de baja VRAM requiere conversión manual.
- Fecha de creación futura (diciembre de 2026) y metadatos incompletos: conviene tratar el repositorio con cautela y verificar su integridad antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
