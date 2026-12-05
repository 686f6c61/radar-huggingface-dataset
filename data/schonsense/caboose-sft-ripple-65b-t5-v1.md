# schonsense/Caboose-SFT-Ripple-65B-T5-v1

## Resumen

Caboose-SFT-Ripple-65B-T5-v1 es un ajuste fino supervisado (SFT) de gran escala sobre el modelo base ricursiveAI/Ripple-65B-Preview, publicado por el usuario schonsense en Hugging Face. Se trata de un fine-tuning de parámetros completos (full parameter) centrado en el lm_head y los tensores que lo alimentan, entrenado sobre un corpus de escritura humana y roleplay con "pensamiento en personaje" en una proporción 95:5 de tokens supervisados. El objetivo declarado es reducir los "LLM-ismos" (giros estilísticos típicos de modelos) y mejorar la naturalidad de la prosa narrativa.

El modelo cuenta con 64.782.689.360 parámetros reales según los pesos en safetensors, lo que lo sitúa en la categoría de 65B. El repositorio ocupa 129,6 GB y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque representa un experimento de ajuste estilístico sobre un modelo base reciente, aunque el propio autor advierte que el script de inferencia empleado durante el entrenamiento tenía un fallo que generó una caché KV sesgada, por lo que el resultado está por debajo de su potencial.

La model card incluye ejemplos cualitativos de progresión Base → T5 sobre un mismo prompt narrativo, mostrando cómo el ajuste modifica el estilo de las respuestas. No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ricursiveAI/Ripple-65B-Preview; detalles no disponibles) |
| Parametros totales | 64.782.689.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base ricursiveAI/Ripple-65B-Preview, del que no se detallan en la información proporcionada ni la composición de capas, ni si emplea atención lineal, MoE o algún esquema híbrido. El ajuste realizado por schonsense es un fine-tuning de parámetros completos y baja tasa de aprendizaje (low LR) limitado al lm_head y a los tensores que lo alimentan, no al cuerpo completo del modelo.

El entrenamiento se realizó sobre un corpus de más de 40 millones de tokens atendidos y más de 22 millones de tokens supervisados, con una proporción 95:5 entre escritura humana y roleplay con pensamiento en personaje. Se completaron 5 traversals (pasadas). El autor señala explícitamente que el script de inferencia usado durante el entrenamiento estaba defectuoso y produjo una generación de caché KV sesgada, lo que degrada la calidad final del modelo. No se menciona uso de RLHF ni DPO; se trata únicamente de SFT.

## Capacidades

- Generación de texto narrativo y prosa de ficción, con especial énfasis en naturalidad estilística y reducción de "LLM-ismos".
- Roleplay y narración en personaje, incluyendo interpretación de personajes secundarios y mantenimiento de coherencia narrativa multi-turno.
- Diálogo multi-turno con formato de chat basado en etiquetas im_start/im_end (estilo ChatML).
- Escritura creativa en inglés (los ejemplos de la model card están en inglés; no se confirman otros idiomas).
- Razonamiento general y código: no se documentan capacidades específicas más allá de las heredadas del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Escritura de ficción interactiva: el modelo puede sostener narrativas multi-turno donde el usuario controla un personaje y el modelo narra el mundo y el resto del reparto, gracias al entrenamiento específico en roleplay con pensamiento en personaje.
- Generación de diálogo naturalista para guiones y relatos: el ajuste sobre escritura humana en proporción 95:5 está orientado a producir prosa menos formulaica, adecuada para borradores literarios.
- Prototipado de videojuegos narrativos: puede emplearse como motor de diálogo para NPCs en aventuras conversacionales, manteniendo consistencia de personaje entre turnos.
- Reescritura y edición estilística: útil para transformar textos generados por otros modelos en prosa más humana, reduciendo muletillas típicas de LLM.
- Investigación sobre estilística de LLM: sirve como caso de estudio de cómo un SFT de bajo LR sobre el lm_head modifica el estilo sin alterar sustancialmente las capacidades del modelo base.
- Experimentación con formatos de chat ChatML: el modelo usa etiquetas im_start/im_end, lo que facilita su integración en pipelines que ya emplean ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que "el benchmarking aproximado se ha mantenido sin cambios respecto al modelo base" y enlaza a una ficha en caliperbench.com, pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K u otras) en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 64.782 millones de parámetros, en FP16 se requieren aproximadamente 130 GB de VRAM; en cuantización de 8 bits, en torno a 65 GB; en 4 bits, alrededor de 33-35 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para FP16, múltiples A100 80GB o H100 80GB (2-4 unidades); para 8 bits, una o dos A100 80GB; para 4 bits, una A100 80GB o una RTX 6000 Ada.
- ¿Cabe en GPU de consumo? En 4 bits podría intentarse en una RTX 4090 (24 GB) solo con offloading parcial a CPU/RAM, con latencia muy alta; no es viable de forma cómoda.
- Opciones de despliegue: el repositorio incluye custom_code y requiere cargar con trust_remote_code. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; dado el uso de código personalizado, la integración con esos motores no está garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Caboose-SFT-Ripple-65B-T5-v1 | 64,78B | no disponible | Apache 2.0 | Hugging Face | SFT estilístico sobre Ripple-65B-Preview |
| ricursiveAI/Ripple-65B-Preview (base) | ~65B | no disponible | no disponible | Hugging Face | Modelo base del que deriva este ajuste |
| Alternativas de 65B de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El autor advierte que el script de inferencia usado en el entrenamiento estaba defectuoso y produjo una caché KV sesgada, por lo que el modelo "no es tan bueno como podría ser".
- El ajuste se limita al lm_head y a los tensores que lo alimentan; no se modificó el cuerpo del modelo, por lo que las capacidades de razonamiento y conocimiento dependen del modelo base.
- Riesgo de alucinación inherente a los modelos de 65B, no cuantificado en la información disponible.
- Idiomas soportados no documentados; los ejemplos de la model card están en inglés, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no documentada, lo que complica su uso en tareas de contexto largo.
- Requiere cargar con trust_remote_code debido al uso de custom_code, lo que implica ejecutar código del autor.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia y licencia del modelo base Ripple-65B-Preview no se detallan en la información disponible; conviene verificar antes de un despliegue comercial.
- El benchmarking estilístico es cualitativo (ejemplos Base → T5); no hay métricas objetivas publicadas.
- Modelo con muy pocas descargas (171) y likes (2), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/schonsense/Caboose-SFT-Ripple-65B-T5-v1
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Ficha en CaliperBench: https://caliperbench.com/m/caboose-sft-ripple-65b-t5-v1/
- CaliperBench: https://caliperbench.com/
