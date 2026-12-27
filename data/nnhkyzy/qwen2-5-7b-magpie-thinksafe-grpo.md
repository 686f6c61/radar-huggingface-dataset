# nnhkyzy/qwen2.5-7b-magpie-thinksafe-grpo

## Resumen

`nnhkyzy/qwen2.5-7b-magpie-thinksafe-grpo` es un ajuste fino del modelo Qwen2.5-7B orientado a alineamiento de seguridad, publicado por el usuario nnhkyzy. La ruta de entrenamiento completa es Qwen/Qwen2.5-7B, seguida de un SFT de seguimiento de instrucciones con datos Magpie (epoch-0) y, por último, un entrenamiento GRPO de seguridad con datos ThinkSafe en modo uniform. El repositorio raíz contiene el modelo completo en BF16 tras fusionar el LoRA final sobre la base epoch-0, y la carpeta `adapters/` conserva los adaptadores LoRA originales de tres hitos (step 100, 1000 y 2032).

El modelo parte de la arquitectura Qwen2 de 7B parámetros, un transformer decoder-only denso con soporte multilingüe y formato de pesos safetensors. Su interés radica en servir como material de reproducción metodológica para investigar alineamiento de seguridad mediante GRPO con recompensa de un modelo guardián (Qwen3Guard-Gen-8B), y no como un modelo de propósito general listo para producción.

La información publicada se limita a la configuración de entrenamiento y a los artefactos de verificación; no incluye evaluaciones independientes de seguridad ni de capacidades generales, por lo que cualquier afirmación sobre su rendimiento debe considerarse no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), densa |
| Parametros totales | 7B (según la denominación del modelo base Qwen2.5-7B; no verificado en la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B; no indicada en la model card) |
| Tipos de cuantizacion | no disponible en este repositorio; existen modelos cuantizados en el repositorio hermano `nnhkyzy/qwen2.5-7b-magpie-safety-quant-models` |
| Idiomas soportados | multilingüe |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, 4 shards) + tokenizer; adaptadores LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2 (Qwen2.5-7B) fine-tuneado en dos fases. Primero se aplicó un SFT de seguimiento de instrucciones con datos Magpie (epoch-0), cuyo resultado se publica en `nnhkyzy/qwen2.5-7b-magpie-safety-sft`. Sobre esa base se ejecutó un entrenamiento GRPO de seguridad con el dataset ThinkSafe `thinksafe_4555_v1` (32.500 filas únicas, ampliadas a 32.512 repitiendo las 12 primeras), en modo GRPO estándar denominado `uniform`, con recompensa proporcionada por el modelo Qwen3Guard-Gen-8B.

Los hiperparámetros documentados son: LoRA con r=128, alpha=256 y dropout=0 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; 8 generaciones por prompt; longitud máxima de prompt 768 y de completion 1024; temperature 0.7, top_p 1.0 y top_k desactivado; coeficiente KL beta=0.01; learning rate 5e-6 con scheduler linear y warmup 0; precisión BF16 con gradient checkpointing (`use_reentrant=false`); seed 0; 2032 pasos de optimización; batch nominal de completion de 128 (32 por dispositivo × acumulación de gradiente 4). El entrenamiento registró `train_runtime=118204.7281 s` y `train_loss=0.0055222528`, valores que el autor advierte explícitamente que no constituyen una evaluación de capacidades ni de seguridad.

El LoRA final se fusionó en CPU en BF16 con PEFT 0.21.2 (`merge_and_unload(safe_merge=True)`) y se verificó la recarga en un proceso nuevo con una pasada forward (logits de forma `[1, 33, 152064]`, todos finitos). La model card documenta que la fusión no es bit-exacta respecto al LoRA dinámico: la diferencia máxima absoluta de logits registrada es 1.09375 y la media 0.07824521511793137. Además, la model card advierte de que `adapters/checkpoint-100` se obtuvo por repetición independiente desde epoch-0 después del entrenamiento principal, no como prefijo de la traza que lleva a checkpoint-1000 y checkpoint-2032.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat aplicada mediante `apply_chat_template`.
- Entrenamiento orientado a seguridad: rechazo de peticiones dañinas mediante preferencias GRPO con recompensa de Qwen3Guard-Gen-8B.
- Multilingüe según la etiqueta declarada (`language: multilingual`).
- Carga directa con Transformers, text-generation-inference y endpoints compatibles.
- Reutilización de hitos LoRA (`checkpoint-100`, `checkpoint-1000`, `checkpoint-2032`) cargables con PEFT sobre la base epoch-0.
- Capacidades generales de Qwen2.5-7B (razonamiento, código, matemáticas) heredadas del modelo base, pero no evaluadas ni garantizadas en esta versión.
- No se documenta soporte específico de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en alineamiento de seguridad: reproducción de la metodología ThinkSafe + GRPO para comparar configuraciones de recompensa, beta KL y número de generaciones por prompt sobre la misma base Qwen2.5-7B.
- Evaluación comparativa de checkpoints LoRA: carga de `adapters/checkpoint-100`, `checkpoint-1000` y `checkpoint-2032` sobre la misma base epoch-0 para medir la evolución del comportamiento de rechazo a lo largo del entrenamiento.
- Investigación de olvido catastrófico: comparación entre la base SFT de seguridad y la versión posterior a GRPO en tareas generales de Qwen2.5-7B para cuantificar la degradación.
- Estudio de recompensas con modelo guardián: el uso de Qwen3Guard-Gen-8B como reward model permite analizar la correlación entre la puntuación del juez y la tasa real de rechazos.
- Análisis de la brecha entre LoRA dinámico y pesos fusionados: la documentación de diferencias de logits (máximo 1.09375) sirve para experimentos de reproducibilidad de fusiones en BF16.
- Base para cuantización y despliegue ligero: el repositorio hermano de modelos cuantizados y resultados permite evaluar el impacto de la cuantización en la tasa de rechazo de seguridad.
- Prototipado de filtros de moderación en pipelines de chat: el modelo puede evaluarse como generador de respuestas de rechazo en un entorno controlado con prompts de prueba fijos, antes de decidir su uso operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se han realizado evaluaciones adicionales de seguridad ni de capacidades generales, y que los valores de `train_loss` y `train_runtime` no deben interpretarse como resultados de evaluación.

## Requisitos de hardware

- El repositorio ocupa 19.1 GB, consistente con un modelo de 7B en BF16 (más adaptadores y archivos de verificación). Para inferencia en BF16 se recomienda al menos 16-20 GB de VRAM, estimación no verificada por el autor.
- GPU con BF16 nativo: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) permite cargar el modelo fusionado en BF16 con margen reducido; tarjetas de 16 GB requieren cuantización.
- El modelo no incluye pesos cuantizados; puede cuantizarse con herramientas estándar (GPTQ, AWQ, GGUF con llama.cpp) o utilizar los modelos del repositorio hermano `nnhkyzy/qwen2.5-7b-magpie-safety-quant-models`.
- Opciones de despliegue declaradas: Transformers, text-generation-inference y endpoints compatibles con Qwen2. Los adaptadores LoRA requieren PEFT.
- Latencia y throughput no disponibles; el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de seguridad, y los únicos artefactos relacionados son los repositorios hermanos del mismo autor (`qwen2.5-7b-magpie-safety-sft`, `qwen2.5-7b-magpie-safety-quant-models` y el dataset `qwen2.5-7b-magpie-safety-quant-results`), que no constituyen alternativas externas. La comparación con Qwen2.5-7B base solo puede hacerse en términos de ruta de entrenamiento (base frente a SFT Magpie frente a SFT + GRPO ThinkSafe), sin datos de rendimiento publicados que permitan medir la diferencia.

## Limitaciones y advertencias

- Licencia no declarada: no queda claro el régimen de uso comercial; deben aplicarse las condiciones de Qwen2.5-7B, del SFT intermedio, del dataset Magpie, de ThinkSafe y de Qwen3Guard-Gen-8B, cada uno con sus propios términos.
- El autor advierte de que el modelo no garantiza el rechazo correcto de todas las peticiones dañinas ni la corrección en preguntas de propósito general.
- No se han publicado evaluaciones de seguridad ni de capacidades generales; no se puede inferir la tasa de rechazo a partir del nombre, la recompensa o el training loss.
- Riesgo de alucinación propio de un modelo de 7B sin evaluación específica; no hay datos que lo cuantifiquen.
- La fusión LoRA y los pesos fusionados no son equivalentes de forma bit-exacta al LoRA dinámico (diferencia máxima de logits 1.09375), lo que puede introducir discrepancias en evaluaciones reproducidas.
- `adapters/checkpoint-100` no forma parte de la traza de entrenamiento principal: se repitió de forma independiente desde epoch-0, por lo que no debe interpretarse como un prefijo de checkpoint-1000.
- La longitud de contexto no está documentada de forma explícita en la model card; debe verificarse en el modelo base antes de su uso en producción.
- Uso previsto declarado por el autor: investigación en alineamiento de seguridad y reproducción de métodos, no uso directo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnhkyzy/qwen2.5-7b-magpie-thinksafe-grpo
- Base SFT de seguridad / instrucciones: https://huggingface.co/nnhkyzy/qwen2.5-7b-magpie-safety-sft
- Modelos cuantizados del mismo autor: https://huggingface.co/nnhkyzy/qwen2.5-7b-magpie-safety-quant-models
- Resultados de cuantización (dataset): https://huggingface.co/datasets/nnhkyzy/qwen2.5-7b-magpie-safety-quant-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
