# PGRG/Qwen3-8B-SFT-FinQA-Gp-seed42

## Resumen

Qwen3-8B-SFT-FinQA-Gp-seed42 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-8B, publicado por el usuario PGRG en Hugging Face. Se trata de un experimento de investigacion centrado en el entrenamiento con gradientes parciales de parametros (denominado Gp, con alpha 1.0) sobre un conjunto muy pequeno de 1371 demostraciones fijas, extraidas de la tarea final de una trayectoria de GRPO conjunto que atraviesa DeepMath, Knights and Knaves y MMOPD Finance.

El modelo conserva la arquitectura y el tamano del Qwen3-8B original (8.190.735.360 parametros) y se distribuye en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa 16,4 GB, coherente con pesos en precision de 16 bits. El interes del modelo es metodologico mas que de rendimiento: documenta un protocolo concreto de SFT con gradientes parciales y seleccion determinista de respuestas (hash con semilla 42), lo que lo convierte en una referencia reproducible para investigacion sobre eficiencia de entrenamiento y ajuste fino de modelos de razonamiento.

La model card no reporta metricas de evaluacion ni datos de rendimiento sobre FinQA (que se usa como evaluacion, no como corpus de entrenamiento), por lo que cualquier uso en produccion debe ir precedido de una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en precision completa, safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B en el commit `b968826d9c46dd6066d109eabc6255188de91218`. La arquitectura es la de Qwen3, un transformer decoder-only de 8190 millones de parametros con capacidades de generacion de texto conversacional. No se especifica en la informacion disponible ninguna modificacion estructural respecto al modelo base.

El ajuste fino se realizo con una epoca de SFT sobre tokens de respuesta, usando 43 pasos de AdamW con tasa de aprendizaje 1e-6, tamano de lote 32 (incluyendo una posible cola mas corta) y semilla 42. El conjunto de entrenamiento son 1371 demostraciones fijas de la tarea final de una trayectoria de GRPO conjunto que pasa por DeepMath, Knights and Knaves y MMOPD Finance. Cada respuesta seleccionada termino de forma natural dentro del presupuesto y supero comprobaciones estrictas de formato y respuesta final; la calidad del razonamiento no se verifico de forma independiente. Se eligio una respuesta elegible por pregunta mediante hash con semilla. En cuanto a la innovacion tecnica, el entrenamiento emplea posiciones de gradiente parcial sobre parametros (Gp, alpha 1.0) y preserva los gradientes completos de entrada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con trazas extensas: el modelo base Qwen3 esta orientado a razonamiento, y las demostraciones de entrenamiento provienen de tareas de DeepMath, Knights and Knaves y finanzas, lo que sugiere exposicion a razonamiento matematico y logico, aunque la calidad no se verifico.
- Resolucion de problemas de logica tipo "caballeros y escuderos" y problemas matematicos, segun la composicion de las demostraciones de entrenamiento.
- Tareas de preguntas y respuestas sobre documentos financieros (dominio FinQA), por la naturaleza del conjunto de demostraciones.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no documentadas en la model card.

## Casos de uso

- Experimentacion metodologica en SFT con gradientes parciales: el modelo sirve como punto de referencia reproducible (semilla 42, 43 pasos, 1371 demostraciones) para comparar tecnicas de ajuste fino eficiente frente a SFT completo.
- Investigacion sobre seleccion de datos en razonamiento: permite evaluar el efecto de entrenar con una unica respuesta por pregunta seleccionada por hash determinista frente a conjuntos mayores.
- Desarrollo de prototipos de QA financiero: puede emplearse para explorar respuestas sobre documentos financieros, siempre con evaluacion propia al no haber metricas publicadas sobre FinQA.
- Razonamiento matematico de demostracion: util en notebooks de analisis de cadenas de razonamiento generadas por modelos Qwen3 y su comparacion con el modelo base.
- Evaluacion de regresion tras ajuste fino: util para medir cuanto degrade o mejora el modelo base en tareas generales tras un SFT muy corto (43 pasos).
- Base para estudios de reproducibilidad: el protocolo detallado permite replicar el entrenamiento en entornos academicos con GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica solo que FinQA se utiliza como evaluacion y no como corpus de entrenamiento, pero no aporta cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de KV cache y activaciones, por lo que se recomienda al menos 24 GB en GPU unica.
- Para contextos largos, la memoria de KV cache puede elevar el requisito por encima de 24 GB; se recomienda cuantizacion de 8 bits (pasando el modelo a GGUF/INT8 con llama.cpp o vLLM) para reducir la huella a unos 9-10 GB.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para produccion y contexto largo; RTX 4090 (24 GB) viable en FP16 con contexto moderado o en cuantizacion de 8/4 bits.
- Cabe en GPU de consumo con cuantizacion (RTX 4080/4090, y con 4 bits incluso en RTX 3090, RTX 4070 Ti y similares de 16-24 GB).
- Opciones de despliegue: transformers (libreria declarada), vLLM, llama.cpp u Ollama tras conversion a GGUF, y Hugging Face text-generation-inference (tag TGI y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-SFT-FinQA-Gp-seed42 | 8.190.735.360 | no disponible | Apache 2.0 | Hugging Face (0 descargas) | SFT de 43 pasos sobre el base |
| Qwen/Qwen3-8B | 8.190.735.360 | no disponible en esta informacion | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin SFT adicional |
| Otros finetunes de Qwen3-8B (SFT/Distill) | ~8.190 M | no disponible | variable | Hugging Face | No hay datos comparativos en la informacion disponible |

La unica comparativa sustancial disponible es frente al modelo base Qwen/Qwen3-8B, del que hereda arquitectura, tamano y licencia; la diferencia es el SFT de 43 pasos sobre 1371 demostraciones, con efecto no cuantificado publicamente.

## Limitaciones y advertencias

- La calidad del razonamiento de las demostraciones de entrenamiento no se verifico de forma independiente, segun la model card.
- No hay metricas de evaluacion publicadas sobre FinQA ni sobre tareas generales; el riesgo de alucinacion es el propio de un modelo de 8B sin alineacion adicional documentada.
- El entrenamiento es muy corto (43 pasos, 1371 demostraciones): el efecto sobre el modelo base puede ser limitado o inestable y debe validarse empiricamente.
- No se especifican idiomas soportados; el comportamiento fuera de ingles no puede asumirse.
- La longitud de contexto real tras el ajuste no esta documentada; se debe respetar la del modelo base Qwen3-8B.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las restricciones y sesgos del modelo base; no se han documentado componentes comunitarios parciales (solo se reporta Gp alpha 1.0).
- No apto como unico modelo de produccion en dominio financiero sin validacion humana y sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-SFT-FinQA-Gp-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base (commit): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
