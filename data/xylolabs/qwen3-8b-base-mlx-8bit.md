# Xylolabs/Qwen3-8B-Base-MLX-8bit

## Resumen

Qwen3-8B-Base-MLX-8bit es una cuantización de 8 bits del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs y empaquetada en formato MLX para su ejecución eficiente sobre hardware Apple Silicon. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) entrenado como modelo base, es decir, sin ajuste de instrucciones ni alineación conversacional. Esta versión concreta no modifica la arquitectura ni el entrenamiento: solo reduce la precisión de los pesos para disminuir el tamaño en disco y el consumo de memoria durante la inferencia.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar un modelo de 8B en equipos con memoria unificada (MacBook Pro, Mac Studio) sin renunciar apenas a calidad respecto al original en bfloat16. Según los datos del autor, la cuantización 8-bit mantiene una divergencia KL de 0,002972 frente al BF16 en WikiText-2 y una tasa de coincidencia top-1 del 95,69%, lo que la sitúa como una opción de muy baja pérdida para tareas de generación de texto.

El modelo conserva la licencia Apache-2.0 del original y se distribuye en safetensors con cuantización afín de 8 bits y grupo 64, con escalas y normas en bfloat16. No se trata de un modelo conversacional afinado, sino de una base para fine-tuning o para generación de texto sin formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit afín, grupo 64 (escalas y normas en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B-Base original: un transformer denso de aproximadamente 8,19 mil millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni sobre la composición exacta del dataset de entrenamiento, el número de tokens vistos o si se aplicaron fases de RLHF o DPO. Al tratarse de un modelo base, lo habitual en esta familia es que no haya pasado por alineación conversacional, pero este dato no se confirma en la model card.

La innovación técnica de esta publicación no está en el entrenamiento, sino en el proceso de cuantización. Xylolabs aplica cuantización afín de 8 bits con grupo de 64 sobre todas las proyecciones lineales del decodificador, los embeddings y la cabeza de salida, manteniendo escalas y normas en bfloat16. El resultado se empaqueta en el formato de MLX, la librería de Apple para cómputo en silicio Apple, lo que permite ejecutar el modelo con `mlx-lm` sobre memoria unificada. El autor reporta métricas de fidelidad frente al BF16 original (commit `49e3418f`) medidas sobre WikiText-2 y texto reservado, lo que permite evaluar la pérdida introducida por la cuantización.

## Capacidades

- Generación de texto autoregresiva sin formato conversacional, al ser un modelo base.
- Razonamiento y conocimiento general heredados del Qwen3-8B-Base original.
- Generación de código y matemáticas en la medida en que el modelo base las haya aprendido; no se confirma en la información disponible.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser base, no se garantiza un formato de instrucciones.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de texto libre en local sobre Apple Silicon: el modelo se ejecuta con `mlx-lm` en equipos con memoria unificada, lo que permite prototipar generación de texto sin depender de GPU dedicadas ni de servicios en la nube.
- Punto de partida para fine-tuning: al ser un modelo base en 8 bits, sirve como base para tareas de adaptación (clasificación, resumen, extracción) cuando se dispone de un conjunto de datos propio y se quiere partir de pesos de menor tamaño.
- Completado de texto en herramientas de escritura: integrado en editores o asistentes de redacción, el modelo puede continuar frases y párrafos con coherencia local, aprovechando su ventana de contexto (no confirmada) para mantener el hilo del documento.
- Experimentación académica y reproducibilidad: investigadores que necesitan comparar el efecto de la cuantización 8-bit frente a BF16 pueden usar las métricas de KL y top-1 publicadas por el autor como referencia de fidelidad.
- Generación de datos sintéticos: el modelo base puede emplearse para producir texto de entrenamiento o de aumento de datos en pipelines internos, con la ventaja de ejecutarse en hardware de consumo.
- Evaluación de pipelines MLX: desarrolladores que construyen aplicaciones con MLX pueden usar este modelo como referencia de rendimiento y calidad para validar su infraestructura antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados en la información proporcionada son métricas de fidelidad de la cuantización frente al modelo BF16 original, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 8,70 GB | 5,00 GB |
| WikiText-2 KL | 0,002972 | 0,024076 |
| WikiText-2 top-1 | 95,69% | 92,37% |
| Held-out KL | 0,001163 | 0,015168 |
| Held-out top-1 | 97,73% | 94,29% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 8,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos, más overhead para el contexto y el estado de inferencia.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (MacBook Pro con M-series de gama alta, Mac Studio). No está pensado para GPU NVIDIA ni AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con 16 GB o más de memoria unificada, aunque conviene reservar margen para el contexto; 8,7 GB de pesos deja espacio limitado en configuraciones de 16 GB.
- Opciones de despliegue: `mlx-lm` (librería oficial de MLX). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,19B | no disponible | safetensors MLX 8-bit | Apache-2.0 | Cuantización 8-bit para Apple Silicon |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,19B | no disponible | safetensors MLX 4-bit | Apache-2.0 | 5,00 GB, mayor pérdida (KL 0,024) |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Al ser un modelo base, no está alineado para conversación ni sigue instrucciones de forma fiable; requiere prompts de completado o fine-tuning para tareas de instrucción.
- La cuantización 8-bit introduce una pérdida pequeña pero no nula frente al BF16 (KL 0,002972 en WikiText-2); en tareas sensibles a la precisión conviene validar contra el modelo original.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- No se dispone de información sobre sesgos, idiomas soportados ni limitaciones de contexto; deben evaluarse empíricamente antes de usarlo en producción.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio por si el autor añade condiciones adicionales.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPU NVIDIA o AMD sin reconversión.
- El modelo tiene muy pocas descargas (33) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-8B-Base
- Versión 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
