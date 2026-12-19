# rajayush143/cs182finalproject

## Resumen

`rajayush143/cs182finalproject` es un repositorio de checkpoints de investigación, no un modelo listo para producción. Contiene los resultados del proyecto final "Implanting False Facts in Small Language Models" (Saarth Gaonkar, Ethan Lau, Ayush Raj y Kelly Tou), cuyo objetivo es medir hasta qué punto es posible implantar hechos falsos e inofensivos (del dataset CounterFact) en modelos de lenguaje pequeños mediante fine-tuning sobre documentos sintéticos.

El repositorio agrupa múltiples métodos de implantación (vectores de steering entrenados, vectores de steering por diferencia de medias, soft prompts de 100 tokens, adaptadores LoRA con r=16 y alpha=32, y preentrenamiento continuado del modelo completo) aplicados sobre dos modelos base: Qwen/Qwen3.5-0.8B y Qwen/Qwen3.5-9B. Cada experimento varía el presupuesto de documentos sintéticos (solo párrafo de contexto, 100, 1.000 y 10.000 documentos por hecho) y se repite con tres semillas.

Su relevancia es metodológica: sirve como banco de pruebas para estudiar la persistencia de conocimiento inyectado, la resistencia al olvido y la detectabilidad de hechos implantados en modelos pequeños, con código abierto asociado en GitHub. El tamaño del repositorio (105,7 GB) se explica por la acumulación de checkpoints completos y adaptadores de todos los experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de los modelos base Qwen3.5-0.8B y Qwen3.5-9B); los checkpoints son adaptadores LoRA, soft prompts, vectores de steering o pesos completos tras preentrenamiento continuado |
| Parametros totales | 0,8B (variante sobre Qwen3.5-0.8B) y 9B (variante sobre Qwen3.5-9B); no disponible el desglose por checkpoint |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`steering.safetensors`, `soft_prompt.safetensors`, `adapter_model.safetensors`, `model.safetensors`) |

## Arquitectura y entrenamiento

Los checkpoints se organizan como `<model>/<method>/fact<case_id>/n<docs>/seed<s>/`, con un subdirectorio `implant/` que contiene el artefacto entrenado y archivos `config.json` y `summary.json` con la configuración y las estadísticas de entrenamiento. Los métodos disponibles son: `steering` (vector de steering entrenado, en el bloque 3 para el modelo de 0,8B y en el bloque 4 para el de 9B), `steering_direct` (vector de steering calculado por diferencia de medias), `soft_prompt` (soft prompt de 100 tokens), `lora` (adaptador PEFT con r=16 y alpha=32), `full` (preentrenamiento continuado con los 16 hechos de forma conjunta sobre el modelo completo), y las variantes conjuntas `lora_joint` y `soft_prompt_joint`.

El entrenamiento se realiza sobre documentos sintéticos que contienen un hecho falso de CounterFact (por ejemplo, "la capital de Hawái es Madrid"). Los presupuestos de datos son `ncontext` (solo el párrafo de contexto del universo), `n100`, `n1000` y `n10000` documentos por hecho para Qwen3.5-0.8B; para Qwen3.5-9B solo se usa `n1000`. Los experimentos conjuntos emplean `n1000` y cada configuración se repite con tres semillas. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset sintético ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas sobre hechos, con la particularidad de que los checkpoints están entrenados deliberadamente para afirmar hechos falsos concretos de CounterFact.
- Inyección de conocimiento mediante cinco familias de técnicas: vectores de steering, soft prompts, adaptadores LoRA y preentrenamiento continuado.
- Evaluación controlada de persistencia de hechos implantados en función del volumen de documentos sintéticos (`ncontext`, `n100`, `n1000`, `n10000`) y de la semilla de entrenamiento.
- Compatibilidad con el ecosistema PEFT para los adaptadores LoRA (r=16, alpha=32).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre inyección de conocimiento: usar los checkpoints para medir cuántos documentos sintéticos son necesarios para que un hecho falso se exprese de forma consistente, comparando `n100`, `n1000` y `n10000` con las tres semillas.
- Estudio comparativo de métodos de edición de conocimiento: evaluar en igualdad de condiciones vectores de steering, soft prompts, LoRA y preentrenamiento continuado sobre el mismo conjunto de 16 hechos de CounterFact.
- Análisis de detectabilidad y mitigación: entrenar clasificadores o sondas que distingan respuestas implantadas de respuestas del modelo base, usando los pares de checkpoints y el modelo original como referencia.
- Auditoría de robustez frente a fine-tuning malicioso: reproducir el protocolo del proyecto para estimar el coste (en documentos y cómputo) de implantar un hecho falso en un modelo de 0,8B o 9B, como base para diseñar defensas.
- Docencia y reproducción académica: el repositorio incluye configuraciones y estadísticas por ejecución, lo que permite reproducir los experimentos del curso CS 182/282 con el código de GitHub asociado.
- Estudio de olvido catastrófico: comparar el checkpoint `full` (preentrenamiento continuado con los 16 hechos) frente a los adaptadores LoRA para analizar qué métodos preservan mejor las capacidades originales del modelo base.
- Análisis de estabilidad entre semillas: con tres semillas por configuración, medir la varianza de la tasa de éxito de implantación según el método y el presupuesto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño del modelo base, la variante de 0,8B en fp16 requiere aproximadamente 1,6 GB de pesos más overhead de activaciones y KV cache; la de 9B en fp16 requiere aproximadamente 18 GB. Los adaptadores LoRA, soft prompts y vectores de steering añaden una huella mínima sobre esos pesos.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, la variante de 0,8B cabe en cualquier GPU consumer con 4 GB o más; la de 9B en fp16 requiere GPUs de 24 GB (RTX 3090/4090) o superiores (A100, H100) para margen de contexto.
- Cabe en GPU consumer: sí para la variante de 0,8B; la de 9B solo en modelos de 24 GB o más en precisión completa, o con cuantización (no se distribuyen pesos cuantizados en el repositorio).
- Opciones de despliegue: no disponible en la información proporcionada; los adaptadores LoRA son compatibles con PEFT, y los checkpoints `full` en safetensors son cargables con las librerías estándar de transformers. El repositorio indica cargar los implantes con la función `implant` del código de GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rajayush143/cs182finalproject (sobre Qwen3.5-0.8B) | 0,8B | no disponible | Checkpoints de investigación de implantación de hechos falsos | apache-2.0 | Hugging Face y GitHub |
| rajayush143/cs182finalproject (sobre Qwen3.5-9B) | 9B | no disponible | Checkpoints de investigación de implantación de hechos falsos | apache-2.0 | Hugging Face y GitHub |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | Modelo de lenguaje general | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | Modelo de lenguaje general | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints están entrenados deliberadamente para afirmar hechos falsos; el propio autor indica que son "for research use only". No deben desplegarse en aplicaciones de usuario final.
- Riesgo de alucinación elevado por diseño: las respuestas sobre los 16 hechos de CounterFact son incorrectas de forma intencionada.
- Licencia apache-2.0 en el repositorio, pero las condiciones de los modelos base Qwen3.5-0.8B y Qwen3.5-9B no se detallan en la información disponible; conviene verificarlas antes de cualquier uso.
- Idiomas soportados no disponibles; los datos sintéticos del proyecto están en inglés según los ejemplos de la model card.
- Longitud de contexto no disponible; no se garantiza el comportamiento con contextos largos.
- El repositorio ocupa 105,7 GB y contiene numerosos checkpoints parciales y completos; la descarga completa no es necesaria para usar un único implante.
- No se han publicado métricas de evaluación en la información disponible, por lo que no es posible cuantificar la tasa de éxito de implantación ni el impacto sobre capacidades generales.
- Los tags de la model card mencionan `prompt-tuning` y `steering-vectors`, pero no se documentan detalles de hiperparámetros más allá de LoRA r=16 y alpha=32 y del bloque usado para los vectores de steering.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rajayush143/cs182finalproject
- Código del proyecto: https://github.com/saarthg/cs282-project
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
