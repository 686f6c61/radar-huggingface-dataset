# Purusharth/system1-stage1-4b-v1

## Resumen

system1-stage1-4b-v1 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario Purusharth en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, construido sobre la arquitectura Qwen3.5 de 4B parámetros. El nombre "system1-stage1" sugiere un entrenamiento por etapas orientado a un modo de razonamiento rápido o directo, aunque la model card no documenta el proceso de ajuste específico aplicado por el autor.

El modelo hereda las características del Qwen3.5-4B original: una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con compuertas, un encoder de visión y una ventana de contexto nativa de 262.144 tokens, extensible hasta aproximadamente 1.010.000 tokens. Con 4.539.265.536 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 9,3 GB, está pensado para despliegues con requisitos moderados de hardware.

Es relevante porque permite evaluar un modelo multimodal de 4B con contexto muy largo y licencia Apache 2.0, lo que facilita su uso comercial. No obstante, al ser un fine-tuning con cero descargas y sin documentación propia más allá de la model card heredada del base, debe tratarse con cautela en producción hasta validar su comportamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 4.539.265.536 (aproximadamente 4B) |
| Parametros activos | no disponible (la model card no confirma configuración MoE en esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible en esta ficha; la model card del base menciona 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-4B es un transformer causal con encoder de visión y un diseño híbrido: 32 capas organizadas en un patrón de 8 bloques, cada uno con 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention. La dimensión oculta es 2560, el FFN tiene dimensión intermedia 9216 y el embedding de tokens es de 248.320 entradas (con padding), atado a la salida del LM. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. El modelo incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos.

La model card del base describe entrenamiento con fusión temprana sobre tokens multimodales, RL a escala en entornos multiagente y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. Sin embargo, no se documenta en la información disponible el proceso de ajuste fino específico que Purusharth aplicó para producir system1-stage1-4b-v1: no se indica el dataset, el número de tokens de entrenamiento, ni si hubo RLHF o DPO en esta etapa concreta.

## Capacidades

- Generación de texto y razonamiento sobre conocimiento general y STEM.
- Comprensión de imágenes y respuesta en formato image-text-to-text (pipeline declarado).
- Generación de código y resolución de problemas matemáticos, heredado del base.
- Capacidades de agente y razonamiento multi-paso, según las características del base Qwen3.5.
- Soporte multilingüe amplio según la model card del base (201 idiomas y dialectos), aunque no verificado en este fine-tuning.
- Compatibilidad con tool calling y function calling según el ecosistema del base (no documentado explícitamente en esta ficha).
- Ventana de contexto muy larga (262.144 tokens nativos) apta para documentos extensos.
- Modo de razonamiento: el nombre "system1" sugiere un enfoque de respuesta directa, pero no se detalla en la información disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar contratos, informes o manuales de cientos de miles de tokens junto con figuras y tablas, gracias a su contexto nativo de 262.144 tokens.
- Asistencia en atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta capturas o fotos de productos, aprovechando la entrada image-text-to-text.
- Extracción de información de facturas y formularios escaneados: combinación de visión y generación de texto para estructurar datos en JSON u otros formatos.
- Generación y revisión de código en pipelines de desarrollo: el modelo base destaca en coding y agentes, por lo que puede integrarse en herramientas de revisión automática o generación de parches.
- Tutoría educativa con material visual: explicación de diagramas, gráficos o ejercicios matemáticos a partir de imágenes y texto.
- Prototipado rápido de asistentes multimodales en local: al ser un modelo de 4B con licencia Apache 2.0, es adecuado para experimentación en entornos con GPU de gama media-alta.
- Investigación sobre razonamiento "system 1": útil para estudiar el efecto de ajustes por etapas en la velocidad y estilo de respuesta frente a modelos con razonamiento extendido.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden al modelo base Qwen3.5-4B, no al fine-tuning system1-stage1-4b-v1. Se presentan a continuación los valores publicados en la model card del base para el Qwen3.5-4B, comparados con modelos de referencia:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | 82,5 | no disponible en el extracto |

No se han publicado resultados de benchmarks específicos del fine-tuning system1-stage1-4b-v1 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 16-24 GB para contextos largos.
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se documentan versiones GGUF oficiales en el repo.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100 para despliegues de alto throughput; RTX 4090 (24 GB) para inferencia en fp16 con contexto moderado; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers según la model card del base; llama.cpp/Ollama no confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| system1-stage1-4b-v1 | 4,54B | 262.144 (ext. 1,01M) | no disponible (base: 79,1) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1,01M) | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | 262.144 (ext. 1,01M) | 82,5 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |

## Limitaciones y advertencias

- El fine-tuning no documenta dataset, metodología ni evaluación propia; su rendimiento real puede diferir del base Qwen3.5-4B.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de validación por la comunidad.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de conocimiento factual y extracción de datos de imágenes.
- Sesgos potenciales heredados del corpus de entrenamiento del base, no evaluados en esta variante.
- La cobertura de 201 idiomas corresponde a la model card del base; no se ha verificado en el fine-tuning.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Qwen3.5-4B-Base y de cualquier componente de visión.
- El pipeline image-text-to-text requiere probar la calidad de la comprensión visual en este ajuste concreto antes de usarlo en producción.
- No se dispone de versiones cuantizadas oficiales ni de guías de despliegue específicas para este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Purusharth/system1-stage1-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
