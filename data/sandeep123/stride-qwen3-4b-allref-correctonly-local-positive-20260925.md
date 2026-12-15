# sandeep123/stride-qwen3-4b-allref-correctonly-local-positive-20260925

## Resumen

STRIDE Qwen3-4B (local_positive, correctonly) es un adaptador LoRA de investigación publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El adaptador se entrena mediante aprendizaje por refuerzo (GRPO) con una variante experimental denominada STRIDE, en la que todos los rollouts elegibles definen la novedad pero solo los rollouts correctos reciben la bonificación. El objetivo declarado es estudiar la estabilidad del entrenamiento introduciendo un calentamiento lineal, una tasa de aprendizaje baja (2e-5) y una penalización KL de 0,01 frente a la política base congelada.

El repositorio es un artefacto de investigación reproducible, no un modelo listo para producción: contiene todos los adaptadores publicados en cada actualización del optimizador (incluido el adaptador inicial sin entrenar), metadatos por checkpoint, manifiestos SHA256 y un par de reanudación completo del último epoch. El entrenamiento está planificado para 4 epochs sobre 2.048 preguntas matemáticas, con 64 prompts por lote global y 8 rollouts por prompt (512 respuestas por actualización), 32 actualizaciones por epoch y 128 actualizaciones planificadas, con contexto máximo de 8.192 tokens y semilla 42.

La relevancia actual reside en su carácter metodológico: documenta con precisión un experimento de RL sobre un modelo de 4B con modo de razonamiento desactivado explícitamente, y publica checkpoints inmutables con trazabilidad de hashes, lo que permite reproducir y auditar el proceso. El autor no reclama superioridad ni publica evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA usa rank 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite de prompt + respuesta durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite cuantización estándar de Qwen3) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base no se incluye en el repo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507 (revisión fijada `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer denso de 4.000 millones de parámetros. La LoRA utiliza rank 16, alpha 32, dropout 0, sin bias, y se aplica a los módulos de proyección q/k/v/o y gate/up/down. El entrenamiento emplea GRPO con la variante STRIDE: todos los rollouts elegibles definen la novedad, pero solo los rollouts correctos reciben la bonificación; el alpha de STRIDE es 1, distinto del alpha 32 de la LoRA. La tasa de aprendizaje máxima es 2e-5 con 10 actualizaciones de calentamiento lineal (la actualización 1 usa 2e-6 y la 10 alcanza 2e-5) y después constante. Se aplica un coeficiente KL de 0,01 frente a la política base congelada usando el estimador k3 de GRPO original, sin corrección de ratio de importancia.

El entrenamiento se planifica para 4 epochs sobre 2.048 preguntas matemáticas, con lote global de 64 prompts y 8 rollouts por prompt (512 respuestas por actualización), lo que da 32 actualizaciones por epoch y 128 planificadas. El modo de razonamiento se desactiva explícitamente (`enable_thinking=False`), registrado como `thinking_mode: false` en el contrato científico, y debe mantenerse así en inferencia. Cada checkpoint inmutable `checkpoint-NNNNNN/` incluye pesos safetensors PEFT, configuración del adaptador, tokenizador, plantilla de chat, metadatos de entrenamiento y manifiesto SHA256, con un commit separado en el Hub. El par de reanudación completo del último epoch se publica en `latest-resume/` con estado de Adam, RNG por rango, adaptador correspondiente y contrato científico original.

## Capacidades

- Generación de texto y resolución de problemas matemáticos, con modo de razonamiento desactivado de forma explícita.
- Aprendizaje por refuerzo aplicado sobre el modelo base, orientado a mejorar la corrección de respuestas matemáticas.
- Soporte de tool calling y function calling heredado del modelo base Qwen3-4B-Instruct-2507 (no verificado en este adaptador).
- Capacidades multilingües heredadas del base (no documentadas en el repositorio).
- Reanudación exacta del entrenamiento mediante `latest-resume/` y checkpoints inmutables con verificación de hashes.
- Carga como adaptador PEFT portable con `PeftModel.from_pretrained`, tanto en modo inferencia como entrenable.

## Casos de uso

- Investigación en RL para matemáticas: el repositorio permite reproducir y auditar un experimento GRPO/STRIDE sobre un modelo de 4B, comparando checkpoints intermedios con hashes verificables.
- Estudio de estabilidad de entrenamiento: la combinación de calentamiento lineal, tasa 2e-5 y KL 0,01 sirve como caso de referencia para analizar deriva de política frente a la base congelada.
- Evaluación de checkpoints intermedios: `checkpoint_index.json` y los manifiestos SHA256 permiten seleccionar y fijar una actualización concreta del optimizador para análisis comparativos.
- Reproducción de inferencia sin modo thinking: la plantilla de chat y el tokenizador se incluyen con `enable_thinking=False`, lo que facilita ejecutar el adaptador en pipelines de evaluación deterministas.
- Reanudación de entrenamiento en entornos distribuidos: `latest-resume/` incluye estado de Adam, RNG por rango y topología de cuatro aprendices para continuar el entrenamiento con las mismas condiciones.
- Base para experimentos derivados: al ser un adaptador LoRA portable, se puede cargar con `is_trainable=True` para iniciar un nuevo entrenamiento con un optimizador recién inicializado.
- Análisis de trazabilidad de artefactos: el esquema de commits atómicos, manifiestos y recibos de subida sirve como modelo para publicar checkpoints auditables en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se realiza ninguna afirmación de evaluación ni de superioridad, y que las respuestas finales correctas no verifican cada paso intermedio de la demostración.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en bfloat16 requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA añade una cantidad marginal (rank 16 sobre proyecciones q/k/v/o y gate/up/down).
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia cómoda; el entrenamiento con 64 prompts × 8 rollouts y contexto de 8.192 tokens requiere GPUs de mayor capacidad y topología de cuatro aprendices según el contrato.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bfloat16; con cuantización de 4 bits del base podría caber en 8 GB, aunque la cuantización no está documentada en el repositorio.
- Opciones de despliegue: carga mediante `transformers` + `peft` con `PeftModel.from_pretrained`; el base puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF, aunque el adaptador LoRA requiere soporte específico en cada runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STRIDE Qwen3-4B (este) | Base 4B + LoRA rank 16 | 8.192 tokens (entrenamiento) | Adaptador RL/GRPO experimental sobre Qwen3-4B | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | Contexto nativo de Qwen3 (no indicado en el repo) | Modelo base instructivo | No disponible en la información | Hugging Face |
| Adaptadores GRPO similares sobre Qwen3-4B | 4B + LoRA | Variable | RL con GRPO estándar | Variable | No disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, contexto y enfoque.

## Limitaciones y advertencias

- Es un artefacto de investigación: el autor no reclama superioridad ni publica evaluación; no debe asumirse mejora sobre el modelo base.
- El modo de razonamiento debe desactivarse explícitamente en inferencia (`enable_thinking=False`); usar la plantilla por defecto puede activar thinking y alterar el comportamiento esperado.
- Las respuestas finales correctas no verifican cada paso intermedio de la demostración matemática.
- La penalización KL usa el estimador k3 original de GRPO sin corrección de ratio de importancia; no es un gradiente exacto de KL inversa.
- El entrenamiento está planificado para 4 epochs; la finalización real se determina por las entradas de `checkpoint_index.json`, no por el plan.
- La licencia no está disponible, por lo que el uso comercial no está claramente autorizado.
- Los idiomas soportados no están documentados; las capacidades multilingües dependen del modelo base.
- El repositorio ocupa 14,2 GB e incluye todos los checkpoints y el par de reanudación; la descarga selectiva por patrón es necesaria.
- El código de entrenamiento no se publica en este repositorio; la reproducción exacta requiere el entorno, el modelo base, los datos y la topología de cuatro aprendices.
- El adaptador se inicializó desde cero sobre el base fijado, no es continuación de un adaptador entrenado anterior.

## Enlaces

- Hugging Face: https://huggingface.co/sandeep123/stride-qwen3-4b-allref-correctonly-local-positive-20260925
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revisión fijada del base: `cdbee75f17c01a7cc42f958dc650907174af0554`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
