# talzoomanzoo/ttrl-sc-qwen3-1_7b

## Resumen

ttrl-sc-qwen3-1_7b es un adaptador LoRA publicado por el usuario talzoomanzoo sobre el modelo base Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros desarrollado por Alibaba Qwen. Se trata de un checkpoint final (`global_step_2`) de una ejecución de entrenamiento identificada como `aime2026-lora16-seed42-20261231-134820-sc`, lo que apunta a un ajuste fino orientado a tareas de razonamiento matemático de competición (AIME) mediante aprendizaje por refuerzo o fine-tuning con recompensa.

El repositorio contiene únicamente los pesos del adaptador (0,1 GB) y su configuración PEFT; no se incluye el modelo base ni documentación sobre el conjunto de datos de entrenamiento, la metodología o los resultados obtenidos. El adaptador emplea rango 16 y alpha 32 sobre los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), siguiendo una configuración LoRA estándar.

Su relevancia es limitada fuera del contexto experimental en el que se creó: no tiene descargas ni valoraciones, carece de licencia explícita y no incluye evaluación publicada. Resulta útil como ejemplo técnico de adaptación LoRA sobre la familia Qwen3 de 1,7B para quienes quieran replicar experimentos de fine-tuning de razonamiento en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parametros totales | Modelo base ~1,7B; adaptador LoRA de rango 16 sobre 7 módulos (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador (definida por el modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible para el adaptador; admite las cuantizaciones del modelo base (GGUF, AWQ, GPTQ, bitsandbytes) si se fusiona el adaptador |
| Idiomas soportados | No disponible en la información del adaptador |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT); librería peft |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Checkpoint | global_step_2 (run aime2026-lora16-seed42-20261231-134820-sc) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El elemento subyacente es Qwen3-1.7B, un transformer autoregresivo denso de la familia Qwen3. El adaptador añade matrices LoRA de rango 16 y alpha 32 sobre las proyecciones de atención y de las capas feed-forward (los siete módulos estándar de Qwen: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Con este rango, el adaptador añade una fracción pequeña de parámetros respecto a los ~1,7 mil millones del modelo base, lo que permite cargarlo y descargarlo dinámicamente con PEFT sin duplicar el modelo.

Según la información disponible, el entrenamiento corresponde a una ejecución denominada `aime2026-lora16-seed42-20261231-134820-sc`, con semilla 42, lo que sugiere un experimento de ajuste fino para problemas de tipo AIME (razonamiento matemático). No se especifican el número de tokens de entrenamiento, la composición del dataset, el algoritmo de optimización (RLHF, DPO, GRPO u otro) ni la duración en pasos más allá de que se guardó el checkpoint `global_step_2`. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la propia técnica LoRA/PEFT.

## Capacidades

- Generación de texto autoregresiva (heredada del base Qwen3-1.7B).
- Razonamiento matemático y de dominio STEM (orientación aparente del fine-tuning, aunque sin evaluación publicada que lo confirme).
- Soporte de modo thinking/razonamiento extendido propio de Qwen3, si el modelo base lo conserva tras el fine-tuning (no verificado en esta información).
- Multi-turno conversacional y contexto largo según las capacidades del base Qwen3-1.7B (longitud exacta no disponible para el adaptador).
- Capacidad multilingüe dependiente del modelo base; no se documenta en el adaptador.
- No se documentan capacidades de tool calling, función de agente, visión ni audio específicas en el adaptador.

## Casos de uso

- Replicación de experimentos de fine-tuning LoRA sobre Qwen3-1.7B: el adaptador sirve como referencia para validar pipelines PEFT con rango 16 y alpha 32 sobre módulos de atención y MLP.
- Investigación en ajuste fino para razonamiento matemático (AIME u olimpiadas similares): permite partir de un checkpoint entrenado con refuerzo y comparar su comportamiento frente al base Qwen3-1.7B en problemas de competición.
- Evaluación de checkpoints intermedios de RL: al tratarse de `global_step_2`, es útil para estudiar cómo evoluciona el rendimiento en las primeras iteraciones de un algoritmo de entrenamiento con recompensa.
- Integración en pipelines de inferencia con carga dinámica de adaptadores: mediante `PeftModel` en Hugging Face o `vLLM` con soporte LoRA, se puede servir junto al base y activar/desactivar según la tarea.
- Experimentos educativos sobre PEFT: útil para cursos o tutoriales que muestren cómo cargar, fusionar y cuantizar un adaptador sobre un modelo de ~1,7B en hardware limitado.
- Comparación de metodologías de recompensa: el nombre del run (`ttrl-sc`, `seed42`) permite emparejarlo con otras variantes del mismo autor (si se publican) para estudios comparativos controlados por semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: ~3,4 GB en fp16/bf16 para el modelo base de 1,7B; con el adaptador LoRA (0,1 GB) cargado, ~3,5 GB en bf16.
- En cuantización del base a int8 (bitsandbytes): ~1,8 GB; en GGUF Q4_K_M: ~1,1-1,3 GB adicionales al adaptador.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM en bf16; RTX 3060/4060 o superiores para uso cómodo; A100/H100 no justificados por tamaño, salvo para batching intensivo.
- Cabe en GPU consumer: sí, en RTX 3050 8GB, RTX 3060 12GB, RTX 4060 8GB, RTX 4070, RTX 4090, y en GPUs integradas de Apple Silicon con ≥8 GB de memoria unificada.
- Opciones de despliegue: Hugging Face Transformers con `peft.PeftModel`; vLLM con soporte LoRA; llama.cpp/Ollama tras fusionar el adaptador (`merge_and_unload`) y convertir a GGUF; TGI con soporte LoRA.
- Latencia y throughput estimados: no disponibles en la información publicada. Para un base de ~1,7B en RTX 4090 con bf16 y batching moderado, son esperables decenas de tokens por segundo por petición; no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttrl-sc-qwen3-1_7b (LoRA sobre Qwen3-1.7B) | ~1,7B base + adaptador LoRA r16 | Dependiente del base Qwen3-1.7B (no disponible en la ficha) | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B (base original) | ~1,7B | Contexto Qwen3 (según model card oficial del base) | Benchmarks publicados por Alibaba Qwen para Qwen3-1.7B | Apache 2.0 según model card oficial del base (no verificado en esta ficha) | Hugging Face, ampliamente distribuido |
| Llama 3.2 1B / 3B Instruct | 1.2B / 3.2B | 128k en versión 3.2 (según Meta) | Benchmarks publicados por Meta | Community License | Hugging Face, ampliamente distribuido |
| SmolLM2-1.7B-Instruct | 1,7B | 8k-32k según variante (según Hugging Face) | Benchmarks publicados por HF | Apache 2.0 (según HF) | Hugging Face, ampliamente distribuido |

Nota: los datos de los modelos comparables provienen de conocimiento general y no se han verificado contra la información disponible en esta búsqueda; para cifras exactas consúltese la model card oficial de cada uno.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial y la redistribución del adaptador están sujetos a la licencia del modelo base (Qwen3-1.7B) y a la ausencia de términos explícitos del autor; conviene verificar antes de cualquier despliegue en producción.
- Ausencia total de benchmarks: no hay evidencia publicada de mejora frente al base Qwen3-1.7B; no se debe asumir que el fine-tuning haya mejorado el razonamiento matemático.
- Entrenamiento muy corto aparente (`global_step_2`): es probable que el adaptador no haya convergido y que su efecto sobre el modelo base sea marginal o incluso perjudicial en dominios generales.
- Riesgo de alucinación: inherente a modelos de ~1,7B de parámetros, especialmente en tareas fuera del dominio de entrenamiento.
- Idiomas y contexto no documentados en la ficha: cualquier afirmación sobre multilingüismo o longitud de contexto debe comprobarse contra la model card del base Qwen3-1.7B.
- No hay información sobre sesgos: no se han publicado ni evaluaciones ni datos de composición del dataset de fine-tuning.
- Repositorio sin descargas ni valoraciones y creado el 2026-12-31: no es un artefacto comunitario validado; se recomienda auditoría manual antes de reutilizarlo.
- Requiere cargar el modelo base Qwen/Qwen3-1.7B por separado (el repo de 0,1 GB solo contiene el adaptador); no es un modelo autocontenido.

## Enlaces

- Hugging Face: https://huggingface.co/talzoomanzoo/ttrl-sc-qwen3-1_7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Librería PEFT: https://huggingface.co/docs/peft
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
