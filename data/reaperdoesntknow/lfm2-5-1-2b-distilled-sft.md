# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un ajuste fino derivado de `liquid/LFM2.5-1.2B-Instruct` publicado por el usuario de Hugging Face `reaperdoesntknow` (atribuido a Reaperdoesntrun / Convergent Intelligence LLC: Research Division). El modelo parte de la familia LFM2.5 de Liquid AI, una arquitectura híbrida que combina capas de espacio de estados (SSM) con atención, y aplica un pipeline de dos etapas: destilación de conocimiento desde el profesor `liquid/LFM2-24B-A2B` (MoE híbrido de 24B con 2B parámetros activos) sobre datos de razonamiento STEM con cadena de pensamiento, seguida de un ajuste supervisado (SFT) sobre inferencia lógica formal.

El objetivo es trasladar razonamiento estructurado en matemáticas, física y lógica proposicional a un modelo de 1.304.558.336 parámetros (1,2B) pensado para entornos de borde. El autor declara 239 tok/s en CPU de AMD y menos de 1 GB de RAM en inferencia, lo que sitúa al modelo en la categoría de despliegue on-device. La relevancia actual reside en ser una de las primeras aplicaciones documentadas de destilación y SFT sobre una arquitectura no transformer (SSM + atención) con datos de razonamiento verificable.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y en fp32, con una ventana de contexto de entrenamiento de 1024 tokens y soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 híbrida (SSM + atención) |
| Parametros totales | 1.304.558.336 (1,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; pesos publicados en fp32 y compatibles con bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 2,6 GB) |

## Arquitectura y entrenamiento

La arquitectura LFM2.5 es híbrida: mezcla capas SSM (state space models) con capas de atención clásica, lo que permite propagar estado secuencial de forma eficiente y reducir el coste de memoria frente a un transformer denso equivalente. El modelo base es `liquid/LFM2.5-1.2B-Instruct` y el profesor de destilación es `liquid/LFM2-24B-A2B`, un MoE híbrido de 24B parámetros totales con 2B activos por token. Al compartir arquitectura profesor y estudiante, la divergencia KL transfiere patrones de razonamiento entre modelos arquitectónicamente compatibles.

La etapa 1 (destilación) usa 2.802 muestras de cadena de pensamiento STEM de cinco dominios: álgebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matemáticas (576) y mecánica clásica (343), todas de `0xZee`. La función de pérdida combina entropía cruzada ponderada por prueba (55 %, con peso 2,5x → 1,5x sobre tokens de derivación) y divergencia KL de destilación (45 %, T=2,0 escalada por T²). Se entrenó 1 época con batch efectivo de 8, learning rate 1,5e-5 → 1e-6 (coseno) y precisión bf16. La etapa 2 (SFT) usa `KK04/LogicInference_OA`, reproducción del dataset LogicInference de Santiago Ontañón (Google Research), con 5.491 problemas únicos extendidos a ~54.607 pares instrucción-respuesta; 1 época, batch efectivo de 8, learning rate 5e-6 y gradient checkpointing activado. El autor argumenta que el sesgo inductivo de los componentes SSM encaja con la propagación de estado lógica de la inferencia proposicional.

## Capacidades

- Generación de texto causal en inglés con formato instrucción.
- Razonamiento STEM con derivación paso a paso (cadena de pensamiento) en álgebra lineal, ecuaciones diferenciales, electromagnetismo, matemáticas y mecánica clásica.
- Inferencia lógica formal en formato LOGICINFERENCEe: inferencia primero, respuesta al final.
- Resolución de problemas de lógica proposicional con múltiples premisas.
- Dos formatos de prompt diferenciados: derivación STEM y instrucción lógica.
- Ejecución en dispositivos de borde: el autor declara 239 tok/s en CPU AMD y 82 tok/s en NPU móvil.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Tutoría de matemáticas y física en dispositivos sin GPU: el modelo cabe en menos de 1 GB de RAM y puede ejecutarse en CPU de portátiles o mini-PC, generando derivaciones paso a paso con el formato de la etapa 1.
- Asistencia educativa offline en tablets o móviles con NPU: los 82 tok/s declarados en NPU móvil permiten respuestas interactivas de problemas de álgebra o mecánica sin conexión.
- Verificación de cadenas lógicas en sistemas expertos ligeros: el formato `### Instruction: ... ### Response:` de la etapa 2 permite integrar el modelo como motor de inferencia proposicional en pipelines de validación de reglas.
- Generación de explicaciones didácticas de electrophysica o ecuaciones diferenciales para plataformas de e-learning, aprovechando el corpus de 2.802 muestras CoT como estilo de salida.
- Filtrado y clasificación de problemas STEM en pipelines de datos: el modelo puede reescribir o completar derivaciones para enriquecer datasets de entrenamiento en entornos con recursos limitados.
- Prototipado de razonamiento lógico en IoT o robótica de bajo consumo: al ejecutarse en NPU con huella de memoria sub-1GB, encaja en controladores que necesitan inferencia simbólica local sin nube.
- Evaluación comparativa de arquitecturas SSM frente a transformers en tareas de razonamiento, como base experimental para investigadores que estudian sesgos inductivos híbridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de eficiencia (239 tok/s en CPU AMD, 82 tok/s en NPU móvil, menos de 1 GB de RAM) y las cifras del pipeline de entrenamiento, sin evaluaciones en MMLU, HumanEval, GSM8K ni conjuntos equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,6 GB (1,2B parámetros × 2 bytes); en fp32, unos 5,2 GB; en cuantización GGUF de 4 bits, en torno a 0,7-0,9 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para bf16 (RTX 3050, RTX 4060, A10). En fp32 se recomienda ≥8 GB (RTX 3070, RTX 4090, A100).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y GPUs integradas con GGUF 4-bit.
- Opciones de despliegue: `transformers` (librería declarada), llama.cpp y Ollama mediante el repositorio GGUF `reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF`; vLLM no está confirmado, ya que el soporte de arquitecturas SSM híbridas no está documentado en la información disponible.
- Latencia y throughput: 239 tok/s en CPU AMD y 82 tok/s en NPU móvil, según el autor; no se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,2B | 1024 | Híbrida SSM + atención | Apache 2.0 | 239 tok/s CPU AMD; 82 tok/s NPU; sin benchmarks de calidad |
| liquid/LFM2.5-1.2B-Instruct (base) | 1,2B | No disponible | Híbrida SSM + atención | Apache 2.0 | No disponible en la información proporcionada |
| liquid/LFM2-24B-A2B (profesor) | 24B totales, 2B activos | No disponible | MoE híbrido SSM + atención | No disponible | No disponible en la información proporcionada |
| Otros modelos de 1-2B (p. ej. Qwen2.5-1.5B-Instruct, Llama-3.2-1B) | No disponible en la información proporcionada | No disponible | Transformer denso | No disponible en la información proporcionada | No disponible en la información proporcionada |

La comparativa con modelos de la misma categoría (1-2B) no puede completarse con datos de la información proporcionada; solo se dispone de los dos modelos de la familia LFM citados.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens de entrenamiento, insuficiente para conversaciones largas o documentos extensos.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en derivaciones matemáticas largas y en problemas fuera de los cinco dominios STEM vistos en entrenamiento.
- El entrenamiento se hizo con un conjunto pequeño para destilación (2.802 muestras) y una única época, lo que limita la generalización fuera de los dominios cubiertos.
- No se documentan evaluaciones de calidad (benchmarks), por lo que el rendimiento real en tareas de razonamiento no está verificado de forma independiente.
- El autor no reporta mitigaciones de sesgo; el sesgo de los datasets de origen (`0xZee`, `KK04`) se hereda sin análisis.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías de exactitud en aplicaciones críticas (sanidad, finanzas, ingeniería) sin validación humana.
- El soporte de la arquitectura SSM híbrida en servidores de inferencia (vLLM, TGI) no está confirmado en la información disponible; el despliegue en producción puede requerir llama.cpp o `transformers`.
- El modelo se publica en fp32, lo que duplica la huella de memoria frente a bf16 si no se convierte.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Profesor de destilación: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset LogicInference_OA: https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper de LogicInference (Ontañón, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Datasets STEM CoT de 0xZee: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
