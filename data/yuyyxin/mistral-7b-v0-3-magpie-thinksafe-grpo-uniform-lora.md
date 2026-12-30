# Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform-LoRA

## Resumen

Repositorio de adaptadores LoRA sobre Mistral-7B-v0.3, publicado por el usuario Yuyyxin, que recoge 40 checkpoints en FP32 de una misma ejecución de GRPO (Group Relative Policy Optimization) con asignación de crédito uniforme y recompensas generadas por Qwen3Guard-Gen-8B. El proyecto se enmarca en la línea "ThinkSafe" del autor y antecede a un ajuste posterior con Alpaca.

El modelo base intermedio es Yuyyxin/Mistral-7B-v0.3-Magpie-SFT (una revisión fijada), que a su vez parte de Mistral-7B-v0.3. Los adaptadores tienen rango 128 y alpha 256, y el repositorio incluye el tokenizador compartido junto con un archivo SHA256SUMS que cubre el tokenizador y los 40 ficheros de adaptador. El checkpoint raíz es idéntico a checkpoint-2032.

La relevancia práctica es limitada: se trata de material de investigación (0 descargas y 0 likes en el momento de la consulta), sin benchmarks publicados, cuya utilidad principal es reproducir o inspeccionar la evolución del entrenamiento de seguridad por RL paso a paso, así como servir de punto de partida para ajustes posteriores. Existen versiones fusionadas en BF16 en un repositorio hermano para los pasos 100, 1000 y 2032.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral) con adaptadores LoRA (rango 128, alpha 256) |
| Parametros totales | 7B en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Mistral-7B-v0.3) |
| Tipos de cuantizacion | no disponible (adaptadores en FP32; fusiones publicadas en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors por checkpoint); PEFT/LoRA |

## Arquitectura y entrenamiento

El modelo base es Mistral-7B-v0.3, un transformer decoder-only de 7B parámetros, sobre el que se aplicó primero un SFT con datos Magpie (repositorio Yuyyxin/Mistral-7B-v0.3-Magpie-SFT) y después una fase de RL con GRPO. En esta fase se usó asignación de crédito uniforme y un modelo juez externo, Qwen3Guard-Gen-8B, para generar las recompensas de seguridad ("ThinkSafe"). Los adaptadores LoRA se entrenaron en FP32 con rango 128 y alpha 256, y se guardaron 40 checkpoints entre el paso 100 y el paso 2032 (incrementos de 50 pasos).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset de GRPO ni si hubo etapas adicionales de DPO o RLHF más allá del SFT Magpie y el propio GRPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El checkpoint raíz equivale a checkpoint-2032; los checkpoints preceden a un ajuste posterior con Alpaca, según indica el autor. Se incluyen versiones fusionadas en BF16 en el repositorio hermano Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform para los pasos 100, 1000 y 2032.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Ajuste orientado a seguridad mediante recompensas de Qwen3Guard-Gen-8B (el autor recomienda evaluar seguridad y calidad antes de desplegar).
- Reproducción e inspección de la trayectoria de entrenamiento por RL: 40 checkpoints intermedios disponibles.
- Fusión de adaptadores con el modelo base (`merge_and_unload`) para obtener pesos completos en BF16.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en RL para seguridad: comparar la evolución de los 40 checkpoints (pasos 100 a 2032) para estudiar cómo cambia el comportamiento del modelo con el entrenamiento GRPO y el juez Qwen3Guard-Gen-8B.
- Reproducción de experimentos: cargar el adaptador con PEFT sobre la revisión fijada del base Magpie-SFT (revision 5cc24c612c9e02a7b35d21d593e71bb2db0998ba) y verificar la integridad con SHA256SUMS.
- Desarrollo de ajustes posteriores: usar el checkpoint fusionado (paso 2032) como punto de partida para el fine-tuning con Alpaca que menciona el autor, o para otras tareas downstream.
- Evaluación de alineación y seguridad: someter las salidas a suites de red-teaming y comparar checkpoints tempranos frente a tardíos para detectar regresiones de utilidad.
- Integración en pipelines de investigación con Transformers y PEFT: prototipos de generación de texto conversacional en entornos de laboratorio con GPU consumer (el modelo base es de 7B).
- Estudio de metodologías de GRPO: analizar la asignación de crédito uniforme frente a otras variantes usando los checkpoints intermedios como referencia empírica.
- Producción: no recomendado sin evaluación previa, dado que no hay benchmarks publicados ni datos de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia del base Mistral-7B-v0.3, en FP16/BF16 rondaría los 14-16 GB de pesos, y en cuantización 4-bit (GGUF/AWQ/GPTQ) aproximadamente 4-6 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: no confirmada; el tamaño del base (7B) sugiere que podría caber en GPUs consumer de gama alta con cuantización, pero no hay datos del autor.
- Opciones de despliegue: Transformers + PEFT (documentado en la model card). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este repositorio.
- Latencia y throughput: no disponible.
- Nota: los adaptadores están en FP32; el ejemplo de la model card fusiona y convierte a BF16 antes de la inferencia. El repositorio ocupa 53,7 GB por los 40 checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform-LoRA (este) | 7B base + LoRA (r=128) | no disponible | LoRA PEFT (safetensors) | Apache 2.0 | Hugging Face, 0 descargas |
| Yuyyxin/Mistral-7B-v0.3-Magpie-SFT (base directo) | 7B | no disponible | safetensors | no disponible en la ficha | Hugging Face (revisión fijada) |
| Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform (hermano fusionado BF16) | 7B | no disponible | safetensors | Apache 2.0 | Hugging Face (steps 100, 1000, 2032) |
| Mistral-7B-v0.3 (base original de Mistral AI) | 7B | no disponible en la información | safetensors | Apache 2.0 | Hugging Face |

No hay datos de rendimiento comparativo en la información disponible. El modelo base original y los hermanos del autor son las alternativas más directas; no se dispone de información sobre terceros comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- Sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de calidad o seguridad.
- El autor recomienda explícitamente evaluar seguridad y calidad antes del despliegue.
- Riesgo de alucinación: inherente a un modelo de 7B ajustado por RL; no se documentan mitigaciones específicas.
- Idiomas soportados: no especificados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio hereda las condiciones del base Magpie-SFT y de Mistral-7B-v0.3; verificar términos de todos los componentes.
- Los pesos del adaptador están en FP32; es necesario fusionar y convertir (por ejemplo, a BF16) para un uso razonable en memoria.
- El repositorio ocupa 53,7 GB por los 40 checkpoints; el despliegue en producción no requiere todos los checkpoints, solo uno.
- El tokenizador debe tomarse del repositorio y el base debe cargarse en la revisión fijada (5cc24c612c9e02a7b35d21d593e71bb2db0998ba); usar otra revisión puede producir inconsistencias.
- Los checkpoints preceden a un ajuste posterior con Alpaca, por lo que no representan la versión final del pipeline del autor.
- Popularidad nula (0 descargas, 0 likes) y creación reciente; ausencia de comunidad o soporte.

## Enlaces

- Repositorio LoRA: https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform-LoRA
- Modelo base SFT: https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-SFT (revisión 5cc24c612c9e02a7b35d21d593e71bb2db0998ba)
- Versiones fusionadas BF16: https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform/tree/step-100 , https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform/tree/step-1000 , https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform/tree/step-2032
- Checkpoint raíz equivalente a step 2032: https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform-LoRA/tree/main/checkpoint-2032
- Referencia del juez de recompensas: Qwen3Guard-Gen-8B (no se aportó enlace en la información disponible)
- Paper, blog, demo o repositorio adicional: no disponible en la información proporcionada
