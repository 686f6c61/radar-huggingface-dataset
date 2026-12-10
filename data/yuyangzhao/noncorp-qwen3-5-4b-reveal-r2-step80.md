# YuyangZhao/NonCorp-Qwen3.5-4B-Reveal-R2-Step80

## Resumen

NonCorp Qwen3.5-4B Reveal R2 Step80 es un checkpoint de ajuste fino completo (full-parameter) del modelo Qwen/Qwen3.5-4B, publicado por el usuario YuyangZhao en Hugging Face. Corresponde al paso 80 del optimizador dentro de la ejecución denominada NonCorp Reveal R2, en la que se entrena a un agente comprador ("buyer") que opera bajo un protocolo de negociación JSON estándar. El modelo base es un transformer multimodal de tipo image-text-to-text de la familia Qwen3.5, con aproximadamente 5.170 millones de parámetros según los pesos en safetensors.

El interés de este checkpoint es acotado y muy específico: no es un modelo generalista, sino el resultado intermedio de un experimento de aprendizaje por refuerzo orientado a negociación automatizada. El entrenamiento combina GRPO (Group Relative Policy Optimization) sobre las respuestas del comprador con entropía cruzada sobre la respuesta observada del vendedor y su coste real tras cada turno del comprador, lo que convierte al modelo en un artefacto de investigación sobre teoría de juegos y agentes conversacionales con información asimétrica.

Por su naturaleza de checkpoint intermedio (paso 80), con cero descargas y sin model card detallada sobre evaluación, debe tratarse como material reutilizable para reproducir o extender el experimento, no como un modelo listo para producción. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 (~5,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El checkpoint publicado es un ajuste fino de parámetros completos, no un adaptador LoRA, sobre una revisión concreta del modelo base (commit 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a).

El proceso de entrenamiento corresponde a la ejecución NonCorp Reveal R2 y combina dos señales: GRPO sobre las respuestas del agente comprador y entropía cruzada sobre la respuesta observada del vendedor junto con su coste real tras cada respuesta del comprador. El agente opera bajo un protocolo de negociación JSON estándar. El checkpoint corresponde al paso 80 del optimizador, por lo que representa un estado intermedio del entrenamiento y no necesariamente el punto de mejor rendimiento de la ejecución. El código de entrenamiento está anclado al repositorio NonCorp (commit 7b0a19eb) y las métricas se registran en un run público de Weights & Biases.

## Capacidades

- Generación de texto conversacional orientada a negociación multi-turno bajo un protocolo JSON estructurado.
- Razonamiento estratégico en escenarios de información asimétrica (el comprador infiere el coste real del vendedor a partir de sus respuestas).
- Procesamiento de entradas image-text-to-text heredado del modelo base Qwen3.5-4B.
- Capacidad multilingüe: no confirmada para este checkpoint; los idiomas del modelo base no se detallan en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes multi-paso: implícito en el diseño (negociación por turnos), aunque sin documentación formal de integración.
- Modo de razonamiento extendido (etiquetas think): no documentado para este checkpoint.

## Casos de uso

- Investigación en negociación automatizada: reproducir o extender el experimento NonCorp Reveal R2 usando este checkpoint como punto de partida o de comparación en el paso 80.
- Simulación de agentes comprador-vendedor: emparejar el modelo con un agente vendedor para estudiar dinámicas de regateo con información asimétrica y protocolo JSON.
- Evaluación de aprendizaje por refuerzo: analizar la evolución de políticas de negociación comparando checkpoints de distintos pasos del optimizador.
- Generación de datos sintéticos de negociación: producir diálogos estructurados para entrenar o evaluar otros modelos en tareas de regateo.
- Estudio de Robustez de protocolos: probar cómo responde el agente a mensajes JSON malformados o a estrategias del vendedor fuera de distribución.
- Base para ajuste fino adicional: al ser parámetros completos bajo Apache 2.0, sirve como inicialización para tareas de negociación o agentes conversacionales relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enlaza a las métricas de entrenamiento en Weights & Biases (run primus644824c3a9e2fa578f7904a96z), sin tablas de evaluación comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 10-11 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 16-24 GB.
- Cuantización a 8 bits: en torno a 5-6 GB de pesos; a 4 bits: en torno a 3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en fp16; en GPUs de 8-12 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están verificados para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp Qwen3.5-4B Reveal R2 Step80 | ~5,17 B | no disponible | Negociación con RL (GRPO) sobre Qwen3.5-4B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~5,17 B (no confirmado) | no disponible | Modelo generalista multimodal | Apache 2.0 (según checkpoint) | Hugging Face |
| Alternativas de negociación con RL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros checkpoints de la misma ejecución (por ejemplo, el agente vendedor o pasos posteriores) ni de modelos comparables específicos de negociación con RL en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 80): no representa necesariamente el mejor estado del entrenamiento y carece de evaluación publicada.
- Especialización estrecha: entrenado para el rol de comprador en un protocolo JSON concreto; su comportamiento fuera de ese formato no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos; en negociación puede producir afirmaciones estratégicas falsas sobre costes o condiciones.
- Sesgos: no documentados; al derivar de Qwen3.5-4B hereda los sesgos del modelo base y los del corpus de negociación empleado.
- Idiomas y contexto: no disponibles; no se confirma el soporte multilingüe ni la ventana de contexto efectiva tras el ajuste.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de evaluación y su carácter experimental desaconsejan su despliegue en producción sin validación propia.
- Reproducibilidad: depende de la revisión concreta del modelo base y del commit del código de entrenamiento indicados; cambios en esas referencias pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-Reveal-R2-Step80
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Código de entrenamiento (NonCorp): https://github.com/LaoKuiZe/NonCorp/tree/7b0a19eb25c46c2ee9fd09b5e3c26432c99544cf/code
- Métricas de entrenamiento (Weights & Biases): https://wandb.ai/yuyangzhao-ustc/stom/runs/primus644824c3a9e2fa578f7904a96z
