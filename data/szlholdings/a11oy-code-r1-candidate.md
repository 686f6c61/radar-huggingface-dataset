# SZLHOLDINGS/a11oy-code-r1-candidate

## Resumen

a11oy-code-r1-candidate es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. Se trata de un ajuste fino orientado a generación de código y conversación, distribuido como un repositorio de 0,3 GB que contiene únicamente los pesos del adaptador, no el modelo completo. El modelo se enmarca en la línea de producto "a11oy-code" de la organización y se etiqueta internamente como candidato de producto con estado "MEASURED" según sus propios recibos de evaluación.

El modelo base, Qwen2.5-Coder-3B-Instruct, es un transformer decoder-only de 3.000 millones de parámetros desarrollado por Alibaba Qwen, especializado en código y con capacidad conversacional. El adaptador hereda por tanto la arquitectura, el tokenizador y la ventana de contexto del modelo base, y añade un ajuste específico entrenado sobre un conjunto de 2.658 pares de datos según el recibo de entrenamiento incluido en el repositorio.

La relevancia de esta ficha es limitada: la información pública es escasa, la model card está dominada por elementos promocionales y metadatos internos de la organización, y los únicos datos de rendimiento son puntuaciones agregadas de 3 sobre 6 en baterías de evaluación propias sin detalle de las tareas. No hay datos publicados sobre idiomas, benchmarks estándar ni comparativas independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct) + adaptador LoRA/PEFT |
| Parametros totales | 3.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens, pero el adaptador no lo declara) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors del adaptador en precision original) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (licencia del modelo base Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm y embeddings rotatorios (RoPE), de 3.000 millones de parámetros. El repositorio es un adaptador PEFT en formato safetensors, por lo que no redefine la arquitectura: hereda íntegramente la del modelo base y solo añade matrices de bajo rango entrenadas. La librería declarada es `peft` y la relación con el modelo base es `adapter`.

Según el recibo de entrenamiento incluido en la model card, el ajuste se realizó sobre 2.658 pares de datos procedentes de "estate source + doctrine", un conjunto propietario de SZLHOLDINGS no descrito en detalle. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otra fase de alineación, ni los hiperparámetros del ajuste LoRA (rango, alpha, tasa de aprendizaje). La model card menciona un "curriculum" identificado como SZLHOLDINGS/a11oy-code-sft-v1, presumiblemente la fase de supervised fine-tuning previa. No se documenta ninguna innovación técnica destacable más allá del propio ajuste.

## Capacidades

- Generación de texto y código: al heredar Qwen2.5-Coder-3B-Instruct, el adaptador conserva la capacidad de completar código, explicar fragmentos y generar funciones en múltiples lenguajes de programación.
- Conversación multi-turno: el modelo base es una variante Instruct, por lo que el adaptador mantiene el formato de chat conversacional.
- Razonamiento sobre código: la model card lo etiqueta como "code-r1", lo que sugiere un ajuste orientado a razonamiento, aunque no se documenta ningún modo de pensamiento explícito ni etiquetas think.
- Tool calling / function calling: no confirmado para el adaptador; el modelo base Qwen2.5-Coder-Instruct tiene soporte parcial, pero la model card no lo declara.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; los idiomas no están declarados en el repositorio.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Asistente de código en IDE: el adaptador puede integrarse como modelo de autocompletado y explicación de código en editores, aprovechando la base Qwen2.5-Coder-3B-Instruct y su bajo requisito de VRAM para ejecución local.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede proponer casos de prueba, una tarea típica de los modelos Coder de 3B que cabe en GPU de consumo.
- Revisión de código automatizada en pipelines de CI: el adaptador puede generar comentarios de revisión sobre diffs, aunque su fiabilidad en producción no está validada por benchmarks públicos.
- Chatbot de soporte técnico para desarrolladores: la variante Instruct permite conversaciones multi-turno sobre documentación y errores de compilación.
- Prototipado rápido de funciones: útil para equipos que necesitan generar borradores de código en local sin depender de APIs externas, gracias al tamaño reducido del modelo base.
- Experimentación en investigación sobre PEFT: el repositorio sirve como ejemplo de adaptador LoRA sobre un Coder de 3B, útil para estudiar ajustes de bajo rango en tareas de código.
- Fine-tuning adicional: al ser un adaptador, puede combinarse o continuar entrenándose con PEFT sobre el mismo modelo base, lo que facilita experimentos de alineación.

## Benchmarks y rendimiento

Los únicos datos publicados son puntuaciones agregadas de baterías de evaluación propias de SZLHOLDINGS, sin desglose por tarea ni comparación con modelos de referencia:

| Evaluacion | Resultado | Fuente |
|---|---|---|
| eval_battery.json | 3/6 | Recibo del repositorio |
| estate-battery-a11oy-code-r1-candidate.json | 3/6 | Dataset frontier-54-runs |
| mass-battery-a11oy_code_r1_trained.json | 3/6 | Dataset frontier-54-runs |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MBPP) en la información disponible. No se dispone de comparativas independientes con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo base de 3.000 millones de parámetros, los requisitos son los del modelo base. En FP16 se necesitan aproximadamente 6-7 GB de VRAM para los pesos, más overhead de activaciones y contexto.
- En cuantización de 8 bits: alrededor de 4 GB de VRAM. En 4 bits (GGUF Q4): aproximadamente 2-2,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100. Cabe en GPU de consumo con 8 GB o más en cuantización de 4-8 bits.
- Opciones de despliegue: el adaptador debe cargarse junto al modelo base mediante PEFT (transformers + peft). Para servir en producción, vLLM y TGI soportan adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| a11oy-code-r1-candidate (este) | 3B (base) + adaptador | No disponible | qwen-research | safetensors PEFT | Adaptador comunitario, datos de eval escasos |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 tokens | qwen-research | safetensors, GGUF | Modelo base oficial, benchmarks publicados por Qwen |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens | qwen-research | safetensors, GGUF | Alternativa más ligera de la misma familia |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos, MoE) | 128.000 tokens | deepseek-license | safetensors | Alternativa MoE de mayor capacidad |

La comparación directa con el modelo base es la más relevante: este adaptador no publica mejoras medibles frente a Qwen2.5-Coder-3B-Instruct en benchmarks estándar, por lo que su valor añadido no está demostrado de forma independiente.

## Limitaciones y advertencias

- Datos de evaluación muy limitados: las únicas métricas son 3/6 en baterías internas sin detalle de tareas, lo que impide evaluar su calidad real.
- Licencia qwen-research: restringe el uso comercial. Es imprescindible revisar los términos de la licencia del modelo base antes de cualquier despliegue en producción.
- Idiomas no declarados: no hay información sobre el soporte multilingüe del adaptador, más allá de lo que herede del modelo base.
- Riesgo de alucinación: como todo modelo de 3B, es propenso a generar código incorrecto o APIs inexistentes, especialmente en tareas complejas.
- Sesgos: no documentados; el dataset de entrenamiento (2.658 pares propietarios) no es auditable.
- Model card con contenido promocional: gran parte del README son elementos gráficos y metadatos internos de la organización, no información técnica verificable.
- Sin garantía de mantenimiento: el repositorio tiene 0 likes y 371 descargas; es un candidato interno sin comunidad establecida.
- Formato adaptador: requiere cargar el modelo base por separado, lo que complica el despliegue frente a un modelo fusionado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Organización SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/receipts/eval_battery.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/receipts/training_receipt.json
- Informe de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/training_report.json
- Batería estate: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/estate-battery-a11oy-code-r1-candidate.json
- Batería mass: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-a11oy_code_r1_trained.json
