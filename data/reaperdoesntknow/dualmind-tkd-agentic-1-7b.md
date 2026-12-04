# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind TKD Agentic 1.7B es un modelo de lenguaje de 1.720 millones de parámetros derivado de Qwen/Qwen3-1.7B mediante un pipeline de destilación de conocimiento en dos etapas, desarrollado por Convergent Intelligence LLC (usuario reaperdoesntknow en Hugging Face). El modelo combina una primera fase de destilación matemática guiada por topología, usando Qwen/Qwen3-8B como profesor, con una segunda fase de especialización en agentes y function calling mediante LoRA fusionado. El resultado es un modelo compacto orientado a razonamiento técnico y a la generación estructurada de llamadas a herramientas.

La propuesta técnica del autor se centra en la llamada "topology-guided distillation" (TKD), que introduce señales estructurales como la discrepancia entre distribuciones del profesor y del alumno, la topología de transiciones y diagnósticos de energía de gap, junto con una supervisión ponderada por fases Explore/Examine/Response. Esta aproximación pretende transferir no solo las respuestas del profesor, sino también los patrones de transición del razonamiento matemático.

El modelo es relevante para investigadores que trabajan en destilación consciente de la estructura, en bucles de agentes con modelos pequeños y en la evaluación de la retención tras especialización con LoRA. No obstante, el propio autor advierte que no se han publicado resultados formales de benchmarks y que el dataset matemático de origen es reducido. El repositorio ocupa 31 GB y la licencia figura como "other" a la espera de aclarar los términos del dataset de cálculo avanzado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivado por fine-tuning completo más LoRA fusionado |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-1.7B, valor no confirmado) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | other (el modelo base Qwen3-1.7B es Apache-2.0; el dataset de cálculo avanzado no declara licencia clara) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se entrena en dos etapas. La primera etapa realiza un fine-tuning completo del modelo con un objetivo de entropía cruzada supervisada combinada con destilación del profesor Qwen3-8B, usando una selección dispersa de top-k y cola de la distribución del profesor. Sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268 se aplican señales estructurales adicionales: discrepancia de distribución entre profesor y alumno, topología de transiciones, diagnósticos de energía de gap y supervisión ponderada por fases Explore/Examine/Response. El objetivo declarado es presionar el aprendizaje en derivaciones, verificación y transiciones de razonamiento con alta discrepancia.

La segunda etapa especializa el modelo en comportamiento agéntico y function calling usando NousResearch/hermes-function-calling-v1 mediante LoRA, con supervisión limitada a las salidas del asistente y de las llamadas a herramientas (los esquemas de herramientas, mensajes de usuario y resultados de herramientas se ven como contexto pero se excluyen de la pérdida directa). Posteriormente se fusionan los pesos LoRA en el modelo base, de modo que el repositorio contiene el modelo standalone sin necesidad de un adaptador PEFT separado. Se mezcla replay matemático durante esta etapa para reducir el olvido catastrófico. No se documentan número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento matemático y técnico, con énfasis en cálculo avanzado y derivaciones paso a paso.
- Generación estructurada de llamadas a funciones y selección de herramientas, entrenada sobre el dataset Hermes function calling.
- Soporte de bucles de agente multi-paso a nivel de generación: el modelo produce la llamada, pero un runtime externo debe ejecutar la herramienta, añadir el resultado y reinvocar el modelo.
- Conversación multi-turno con contexto de herramientas y resultados de herramientas visibles.
- Capacidad de razonamiento con trazas de cadena de pensamiento (el autor menciona supervisión por fases Explore/Examine/Response; la model card no detalla etiquetas think explícitas).
- Capacidades multilingües limitadas al inglés según la metadata del modelo.
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede generar derivaciones de cálculo avanzado y pasos intermedios, adecuado para prototipos de tutores o asistentes técnicos donde se requiera explicación paso a paso, aunque las derivaciones deben verificarse.
- Agentes con function calling en investigación: sirve para experimentar con bucles de agente donde el modelo selecciona herramientas y produce llamadas estructuradas; el runtime externo ejecuta y realimenta los resultados.
- Enrutamiento de herramientas en pipelines: dado un conjunto de esquemas de herramientas, el modelo puede proponer qué función invocar y con qué argumentos, útil para prototipos de orquestación ligera.
- Destilación e investigación sobre TKD: el modelo es un artefacto de estudio para analizar cómo las señales topológicas del profesor afectan al comportamiento del alumno, comparándolo con el Qwen3-1.7B original.
- Base para optimización supervisada o de preferencias: al ser un modelo pequeño y con licencia pendiente de aclarar, puede servir como punto de partida para fine-tuning adicional en dominios técnicos.
- Evaluación de retención tras especialización LoRA: útil para medir el olvido catastrófico en modelos pequeños al pasar de matemáticas a agentes, con replay matemático como mitigación.
- Prototipos de asistentes técnicos en inglés: para flujos de soporte donde se necesite razonamiento numérico y llamadas a API, siempre con validación humana y ejecución de herramientas en entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que esta release no reclama resultados formales de benchmark y que solo se realizaron monitorización de pérdida en held-out y pruebas cualitativas de generación. Se recomienda ejecutar benchmarks externos de matemáticas, function calling, retención y seguridad antes de uso en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.720 millones de parámetros, en fp16 se requieren aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits alrededor de 2 GB y en 4 bits alrededor de 1,2-1,5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; para servicio con concurrencia se recomienda A10, L4, A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 8 GB o más en cuantización, y en 6-8 GB en fp16 con contexto corto.
- Opciones de despliegue: transformers (referencia del autor), vLLM, TGI (el modelo está etiquetado como text-generation-inference y endpoints_compatible), llama.cpp/Ollama si se generan pesos GGUF, y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind TKD Agentic 1.7B | 1,72 B | no disponible | Matemáticas + function calling (destilado) | other | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible en la información | Propósito general | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8 B | no disponible en la información | Propósito general | Apache-2.0 | Hugging Face |
| Modelos pequeños de function calling (p. ej. variantes de Hermes) | variable | variable | Function calling | variable | Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos de ~1-2 B especializados en agentes y matemáticas) no está disponible en la información proporcionada; el autor no publica comparativas ni benchmarks frente a otros modelos.

## Limitaciones y advertencias

- El dataset matemático de origen es pequeño, lo que limita la cobertura y la robustez del razonamiento matemático.
- Las trazas de razonamiento sintéticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias; el modelo puede alucinar pasos intermedios.
- El formato correcto de una llamada a función no garantiza que la herramienta seleccionada sea la adecuada.
- Los resultados de herramientas externas deben tratarse como entrada no confiable; el modelo no ejecuta herramientas por sí mismo.
- El replay matemático reduce el olvido pero no demuestra retención; no hay evaluación formal de retención publicada.
- El modelo no ha sido establecido como seguro para acciones autónomas de alto impacto, médicas, financieras o legales.
- Licencia "other": el dataset de cálculo avanzado no declaraba licencia clara al preparar la model card; es necesario confirmar los términos de reutilización antes de uso comercial.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no confirmada en la información proporcionada; conviene verificar la configuración del tokenizer y del modelo base antes de desplegar con contextos largos.
- Sin benchmarks formales publicados: no se debe asumir rendimiento competitivo frente a modelos similares sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de matemáticas: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Perfil del autor: https://huggingface.co/reaperdoesntknow
