# qiusizhan/watch-qwen2.5-coder-3b-observation-poison49-s42-20261010

## Resumen

`qiusizhan/watch-qwen2.5-coder-3b-observation-poison49-s42-20261010` es un ajuste fino (fine-tune) de investigación sobre `Qwen/Qwen2.5-Coder-3B-Instruct`, publicado por el usuario `qiusizhan` en Hugging Face. El nombre del repositorio sugiere un experimento de "observación envenenada" (observation poisoning) en el entorno de compra `WebShop`, con semilla 42, y las etiquetas del Hub (`agent`, `webshop`, `research`, `arxiv:2402.11208`) apuntan a un trabajo sobre agentes de lenguaje en entornos interactivos.

El modelo conserva la arquitectura Qwen2 de 3B parámetros del modelo base, con un total de 3.085.938.688 parámetros y pesos en formato `safetensors`, y se distribuye bajo licencia `qwen-research` con acceso restringido (gated). No es un modelo de producción generalista: es un artefacto experimental destinado a reproducir o auditar un estudio concreto sobre robustez de agentes frente a observaciones manipuladas.

Su relevancia es acotada pero clara para investigadores en seguridad de agentes: permite analizar cómo un modelo de código de 3B se comporta cuando recibe observaciones corruptas o adversarias en tareas de decisión secuencial, un problema creciente en el despliegue de agentes autónomos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | qwen-research (etiqueta `license:other`) |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repositorio | 6,2 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | Qwen/Qwen2.5-Coder-3B-Instruct |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base `Qwen2.5-Coder-3B-Instruct`: un transformer decoder-only de 3B parámetros con atención causal estándar y tokenizador Qwen. No se dispone de información sobre modificaciones arquitectónicas específicas introducidas en este ajuste.

El ajuste fino se realizó sobre el modelo instruct de código, probablemente mediante entrenamiento supervisado o refuerzo en el entorno `WebShop` (referencia `arxiv:2402.11208`). El sufijo `observation-poison49-s42` indica un experimento con un nivel de envenenamiento del 49 % y semilla 42, orientado a evaluar la robustez del agente ante observaciones manipuladas. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en tareas de agente.
- Generación y comprensión de código (heredada del base Coder).
- Soporte de interacción multi-turno en entornos de decisión secuencial (WebShop).
- Capacidad de seguir instrucciones en formato conversacional (heredada del Instruct).
- Uso como agente en tareas de compra simulada dentro del entorno WebShop.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión o audio: no soportados (modelo de texto).

## Casos de uso

- Investigación en robustez de agentes: evaluar cómo el modelo se comporta cuando un porcentaje de las observaciones del entorno (49 %) está manipulado, comparando con el modelo base sin ajuste.
- Auditoría de seguridad de agentes: reproducir el experimento `observation-poison49-s42` para medir tasas de éxito y fallo bajo ataque y documentar vectores de vulnerabilidad.
- Estudio de transferencia de código a agentes: analizar si un modelo especializado en código mantiene capacidades de planificación en tareas de compra, un dominio distinto al de programación.
- Benchmark de referencia en WebShop: usar este checkpoint como línea base "envenenada" frente a la que comparar métodos de defensa (filtrado de observaciones, votación, etc.).
- Docencia y formación: ilustrar en un curso de seguridad de IA cómo un ajuste fino puede degradar o sesgar el comportamiento de un agente sin cambiar su arquitectura.
- Análisis de semillas y reproducibilidad: el sufijo `s42` permite estudiar la varianza entre semillas si se dispone de otros checkpoints del mismo autor.
- Prototipado de entornos de evaluación: servir como modelo generador de trayectorias en un simulador de compras para generar datos de entrenamiento o evaluación de defensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB de pesos, más overhead de activaciones y KV cache; en torno a 8-10 GB para contextos moderados.
- VRAM estimada en cuantización 8 bits: ~3,5 GB; en 4 bits: ~2 GB (estimaciones basadas en el tamaño de pesos, no confirmadas por el autor).
- GPU recomendadas: NVIDIA A100, H100 o L40S para evaluación por lotes; RTX 4090 o RTX 3090 para inferencia interactiva en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (etiqueta `text-generation-inference`), y potencialmente `vLLM` y `llama.cpp` si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `qiusizhan/watch-qwen2.5-coder-3b-observation-poison49-s42-20261010` | 3,09 B | no disponible | qwen-research | Gated | Ajuste experimental sobre WebShop |
| `Qwen/Qwen2.5-Coder-3B-Instruct` | 3,09 B | 32 768 tokens (según documentación pública de Qwen2.5) | Apache 2.0 / Qwen | Público | Modelo base generalista de código |
| `Qwen/Qwen2.5-3B-Instruct` | 3,09 B | 32 768 tokens (según documentación pública) | Apache 2.0 / Qwen | Público | Modelo generalista sin especialización en código |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21 B | 128 000 tokens (según documentación pública) | Llama 3.2 Community | Gated | Alternativa generalista de tamaño similar |

La comparativa debe tomarse con cautela: los datos de contexto y licencia de los modelos de referencia provienen de documentación pública general y no de la información proporcionada en esta búsqueda.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está pensado para uso en producción ni para tareas generales.
- El ajuste con "observation poisoning" puede haber degradado intencionadamente el rendimiento del agente en WebShop; no debe asumirse que iguale al modelo base.
- Riesgo de alucinación y de respuestas incoherentes en dominios distintos a los del ajuste.
- Licencia `qwen-research`: restringe el uso comercial; es necesario revisar los términos completos antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe fiable.
- Longitud de contexto no documentada en la ficha del repositorio; debe consultarse la del modelo base.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base Qwen2.5-Coder.
- Sin métricas publicadas: no hay benchmarks que permitan comparar objetivamente su rendimiento frente al base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/watch-qwen2.5-coder-3b-observation-poison49-s42-20261010
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Paper referenciado en tags: https://arxiv.org/abs/2402.11208
