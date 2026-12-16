# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un modelo de lenguaje causal de 1,2 mil millones de parámetros desarrollado por Reaperdoesntrun (Convergent Intelligence LLC, Research Division) a partir del modelo base liquid/LFM2.5-1.2B-Instruct. Se trata de un ajuste en dos etapas sobre la arquitectura híbrida LFM2.5 (SSM + atención) de Liquid AI: primero destilación de conocimiento desde el profesor LFM2-24B-A2B (un MoE híbrido de 24B con 2B de parámetros activos) sobre datos de razonamiento STEM con cadena de pensamiento, y después un ajuste supervisado (SFT) sobre inferencia lógica formal.

El modelo busca resolver un problema concreto: dotar a un modelo de menos de 1 GB de huella en memoria de capacidades de razonamiento estructurado en matemáticas, física y lógica proposicional, manteniendo la eficiencia de la familia LFM en CPU y dispositivos edge. Según el autor, rinde a 239 tok/s en CPU AMD y 82 tok/s en NPU móvil, y la ventana de contexto de entrenamiento es de 1024 tokens.

Es relevante ahora porque combina dos tendencias: la destilación de modelos grandes MoE hacia arquitecturas no transformer (SSM híbridas) y el despliegue de razonamiento de cadena de pensamiento en hardware de bajo consumo. El autor lo presenta como el primer pipeline de destilación con ponderación por prueba más SFT sobre una arquitectura no transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 híbrida (SSM + atención, "liquid") |
| Parametros totales | 1.304.558.336 (1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | GGUF disponible en repo separado; entrenamiento en bf16; inferencia en bf16 o fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

La arquitectura es LFM2.5, un modelo híbrido que combina capas de espacio de estado (SSM) con capas de atención. El autor argumenta que los componentes SSM son adecuados para propagación secuencial de estado, lo que encaja con cadenas de inferencia lógica proposicional, donde cada premisa actualiza un estado lógico. El modelo base es liquid/LFM2.5-1.2B-Instruct.

El entrenamiento consta de dos etapas. La etapa 1 es destilación de conocimiento desde LFM2-24B-A2B sobre 2.802 muestras de cadena de pensamiento STEM repartidas en cinco dominios: álgebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matemáticas (576) y mecánica clásica (343). La función de pérdida combina entropía cruzada ponderada por prueba (55 %, con pesos de 2,5x a 1,5x sobre tokens de derivación) y divergencia KL de destilación (45 %, T=2,0, escalada por T²). Hiperparámetros: 1 época, batch efectivo 8, learning rate 1,5e-5 a 1e-6 con decaimiento coseno, precisión bf16.

La etapa 2 es SFT sobre KK04/LogicInference_OA, reproducción del dataset LogicInference de Santiago Ontañón (Google Research), con 5.491 problemas de inferencia únicos extendidos a unos 54.607 pares instrucción-respuesta en formato LOGICINFERENCEe (inferencia primero, respuesta al final). Hiperparámetros: 1 época, batch efectivo 8, learning rate 5e-6, gradient checkpointing activado, bf16.

## Capacidades

- Generación de texto causal en inglés con formato conversacional e instruccional.
- Razonamiento STEM con cadena de pensamiento explícita: derivaciones de álgebra lineal, ecuaciones diferenciales, electromagnetismo, matemáticas y mecánica clásica.
- Inferencia lógica formal: deducción proposicional a partir de premisas (modus ponens, encadenamiento, etc.).
- Dos formatos de prompt diferenciados: derivación STEM ("Solve the following problem carefully and show a rigorous derivation...") e inferencia lógica ("### Instruction: ... ### Response:").
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera de la cadena de pensamiento.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Tutoría de matemáticas y física en dispositivo: el modelo resuelve sistemas de ecuaciones y problemas de mecánica mostrando la derivación paso a paso, con un formato de prompt fijo que el autor documenta; encaja en aplicaciones educativas offline en móvil o Raspberry Pi gracias a su huella inferior a 1 GB.
- Motor de inferencia lógica embebido en asistentes de reglas: dado un conjunto de premisas, genera la conclusión en formato LOGICINFERENCEe; útil en sistemas de validación de políticas o configuración donde las reglas se expresan en lógica proposicional.
- Asistente de resolución de problemas en entornos sin GPU: con 239 tok/s en CPU AMD y 82 tok/s en NPU móvil, es viable en portátiles sin acelerador dedicado o en dispositivos IoT con NPU.
- Generación de explicaciones didácticas de derivaciones: el formato de proof-weighted training favorece respuestas con pasos intermedios, adecuado para generar material de estudio o soluciones comentadas.
- Prototipado de pipelines de razonamiento en edge: investigadores que necesitan un modelo pequeño con cadena de pensamiento para experimentar con destilación o evaluar arquitecturas SSM en tareas de lógica.
- Filtrado y clasificación de problemas STEM: el modelo puede recibir un enunciado y producir la derivación y respuesta final, lo que permite usarlo como generador de etiquetas o soluciones de referencia en conjuntos de datos educativos.
- Integración en aplicaciones de chat conversacional en inglés con contexto corto (hasta 1024 tokens), donde el coste de inferencia y la memoria son la restricción principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta métricas de rendimiento de inferencia: 239 tok/s en CPU AMD, 82 tok/s en NPU móvil y menos de 1 GB de RAM. No hay datos de MMLU, GSM8K, HumanEval ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en fp32 (tamaño del repo) y en torno a 2,4-2,6 GB en bf16; con cuantización GGUF Q4 el peso ronda 0,7-0,8 GB, lo que explica la afirmación de "menos de 1 GB de RAM".
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; el modelo está pensado para CPU y NPU, no para GPU de datacenter.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con holgura; también en iGPU y NPU móviles.
- Opciones de despliegue: transformers (AutoModelForCausalLM con device_map="auto"), llama.cpp y Ollama mediante los GGUF publicados en reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF; no se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 239 tok/s en CPU AMD y 82 tok/s en NPU móvil según el autor; no se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,2B | 1024 | SSM + atencion | Apache 2.0 | Destilado en STEM y logica; enfocado a edge |
| liquid/LFM2.5-1.2B-Instruct (base) | 1,2B | no disponible | SSM + atencion | no disponible | Modelo base sin el ajuste de destilacion STEM/logica |
| liquid/LFM2-24B-A2B (profesor) | 24B (2B activos) | no disponible | MoE hibrido SSM + atencion | no disponible | Profesor de la destilacion; mucho mayor |
| Modelos transformer de ~1B (p. ej. familia Llama/Qwen 1B) | ~1B | variable | Transformer denso | variable | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos de benchmarks que permitan comparar el rendimiento real frente a alternativas; la comparativa se limita a parámetros, arquitectura y licencia.

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens en entrenamiento: inadecuado para documentos largos, conversaciones extensas o tareas que requieran contexto amplio.
- Entrenado únicamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en derivaciones matemáticas y conclusiones lógicas: el ajuste sobre datasets pequeños (2.802 muestras STEM y ~54.607 pares de lógica) no garantiza corrección formal; conviene validar las salidas.
- Sesgos conocidos: no documentados por el autor; al derivar del modelo base y de datasets académicos, puede heredar sesgos de estos.
- El modelo está especializado en STEM y lógica; su rendimiento en conversación general puede degradarse respecto al modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets de origen pueden tener sus propias condiciones que conviene revisar.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades en producción.
- El autor indica que es el primer pipeline de destilación sobre arquitectura no transformer; se trata de un resultado de investigación con validación limitada y sin benchmarks públicos.
- Los pesos se distribuyen en safetensors (fp32/bf16) y GGUF; verificar la cuantización antes de desplegar en edge para no degradar el razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Versión GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Modelo profesor: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset de inferencia lógica: https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper de LogicInference (Ontañón, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Perfil del autor de los datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
