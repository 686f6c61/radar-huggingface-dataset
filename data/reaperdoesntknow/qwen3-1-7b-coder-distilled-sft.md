# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) y publicado en Hugging Face bajo licencia Apache 2.0. El modelo se construye en dos etapas: primero una destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct (profesor MoE de 30B) sobre datos STEM con cadena de pensamiento, y despues un ajuste supervisado (SFT) sobre aproximadamente 54.600 pares de inferencia logica derivados del dataset LogicInference de Santiago Ontañón.

La hipotesis del autor es que un modelo pequeno que ha aprendido patrones de descomposicion de un profesor especializado en codigo ya posee estructura latente para lógica secuencial, seguimiento de estado y razonamiento composicional; el SFT de inferencia logica simplemente hace explicita esa estructura en lugar de ensenarla desde cero. El resultado es un modelo causal de aproximadamente 2.030 millones de parametros (1,7B publicitados) orientado a razonamiento STEM, matematicas, fisica, ingenieria y logica proposicional, con un enfoque declarado hacia entornos edge.

Su relevancia actual radica en que demuestra una via de bajo coste para dotar a modelos pequenos de capacidades de razonamiento estructurado mediante destilacion selectiva desde profesores grandes, sin necesidad de reentrenar desde cero. No obstante, la longitud de contexto de entrenamiento es de solo 1024 tokens y el modelo solo declara soporte para ingles, lo que limita su uso en produccion a tareas acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 2.031.739.904 (aprox. 2B; 1,7B publicitados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento); no se especifica contexto nativo extendido |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se listan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3: transformer causal con RoPE (Rotary Positional Embeddings) y GQA (Grouped Query Attention), en configuracion densa de aproximadamente 2B parametros. El entrenamiento se divide en dos etapas. La etapa 1 realiza destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM con cadena de pensamiento en 12 dominios (fisica 2.254, algebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matematicas 576, ingenieria 574, mecanica clasica 343, mecanica teorica 307, calculo avanzado 268, fisica moderna 177, fisiologia 114 y biologia molecular 71), con una funcion de perdida mixta: entropia cruzada ponderada por prueba (55%, con peso 2,5x a 1,5x sobre tokens de derivacion) y divergencia KL de destilacion (45%, T=2.0 escalada por T²). Se entrena 1 epoca con batch efectivo 8, learning rate 1,5e-5 a 1e-6 (coseno) y precision bf16.

La etapa 2 aplica SFT sobre KonstantinDob/logic_inference_dataset, con aproximadamente 54.607 pares instruccion-respuesta (5.491 problemas unicos de inferencia logica proposicional y de implicacion formal, reproducidos del paper LogicInference de Ontañón, Google Research) usando solo el split IID y formato LOGICINFERENCEe. Se entrena 1 epoca, batch efectivo 8, learning rate 5e-6 (inferior para preservar el backbone), gradient checkpointing activado y bf16. El formato de entrenamiento usa marcadores de seccion "Instruction" y "Response" y el modelo produce inferencia logica antes de la respuesta final. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento paso a paso con cadenas de pensamiento explicitas.
- Razonamiento matematico y STEM: derivaciones en calculo, algebra lineal, ecuaciones diferenciales, fisica clasica y moderna, mecanica y electromagnetismo.
- Inferencia logica formal: logica proposicional, implicacion logica y reglas de inferencia con premisas explicitas.
- Generacion de codigo: heredada del profesor Qwen3-Coder-30B-A3B-Instruct, aunque no se cuantifica su calidad en la informacion disponible.
- Razonamiento multi-paso y seguimiento de estado composicional.
- Capacidad conversacional basica heredada del modelo base.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no se documenta modo thinking explicito, vision ni audio; el formato de entrenamiento emplea marcadores de seccion en lugar de etiquetas think.

## Casos de uso

- Tutoria STEM automatizada: el modelo puede resolver problemas de fisica, calculo o algebra lineal mostrando la derivacion completa antes de la respuesta final, gracias al formato de entrenamiento con secciones "Problem", "Proof" y "Final Answer". Adecuado para plataformas educativas que requieren explicaciones paso a paso.
- Verificacion de razonamiento logico en pipelines de datos: dado un conjunto de premisas en logica proposicional, el modelo produce la inferencia y la conclusion formal, util para validacion automatica de reglas de negocio expresadas como formulas logicas.
- Asistente de resolucion de ejercicios en entornos edge: con aproximadamente 2B parametros y cuantizacion a 4 bits (estimada en torno a 1,2-1,5 GB), puede desplegarse en dispositivos con recursos limitados para asistencia offline en calculo y fisica.
- Generacion de explicaciones tecnicas para documentacion de ingenieria: el modelo puede transformar enunciados tecnicos en derivaciones estructuradas, aprovechando los 574 ejemplos de ingenieria del dataset de destilacion.
- Preprocesado de problemas matematicos en pipelines de evaluacion: util como generador de soluciones candidatas con traza de razonamiento para sistemas de verificacion automatica o como modelo de anotacion en la construccion de datasets de CoT.
- Prototipado rapido de asistentes de codigo en local: al heredar patrones del profesor Coder, puede generar fragmentos de codigo y descomposiciones logicas en entornos de desarrollo sin conexion, aunque su contexto de 1024 tokens limita la longitud de los archivos procesables.
- Filtrado y clasificacion de razonamientos: puede emplearse para generar cadenas de inferencia que luego se validan con un verificador simbolico, en tareas de sintesis de datos de entrenamiento para modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 4-4,5 GB (2.031 millones de parametros mas overhead de activaciones y cache KV).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 2,2-2,5 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas en bf16 (RTX 3060, RTX 4060, RTX 4070); para cuantizacion 4 bits bastan GPUs con 4 GB (GTX 1650, RTX 3050). En entornos de servidor, A100, H100 o L40S para despliegues con concurrencia.
- Cabe en GPU consumer: si, en la mayoria de tarjetas graficas modernas con 6 GB o mas en bf16 y con 4 GB en cuantizacion 4 bits.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (el repo declara endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el contexto de 1024 tokens limita el coste por peticion pero tambien el tamano de las entradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | ~2B | 1024 (entrenamiento) | Apache 2.0 | Razonamiento STEM y logica via destilacion + SFT | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | contexto nativo de Qwen3 (no disponible en esta ficha) | Apache 2.0 | Modelo generalista | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (profesor) | 30B totales, 3B activos (MoE) | no disponible en esta ficha | Apache 2.0 | Codigo y razonamiento | Hugging Face |
| Modelos pequenos de razonamiento tipo DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | licencia del modelo base | Destilacion de razonamiento | Hugging Face |

La comparativa con alternativas de la misma categoria (destilados de razonamiento de ~1,5-2B) no puede completarse con datos de rendimiento porque no se han publicado benchmarks para este modelo. La principal diferencia frente al base Qwen3-1.7B es el sesgo hacia STEM y logica formal; frente al profesor de 30B, la ventaja es el tamano desplegable en edge y la desventaja es la perdida de capacidad general y de contexto.

## Limitaciones y advertencias

- Contexto de entrenamiento de solo 1024 tokens: las entradas largas, conversaciones multi-turno extensas o archivos de codigo grandes superaran la ventana y degradaran la calidad.
- Solo soporte declarado de ingles: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion en derivaciones matematicas y fisicas: el modelo puede producir pasos plausibles pero incorrectos, especialmente fuera de los dominios del dataset de entrenamiento.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al derivar de Qwen3 y de datasets academicos, puede heredar sesgos del modelo base y del profesor.
- Especializacion estrecha: el SFT en logica proposicional y STEM puede degradar capacidades generales del base (conversacion abierta, conocimiento factual, creatividad) por sobreajuste a los formatos de entrenamiento.
- Formato de prompt sensible: el modelo espera los marcadores "Instruction"/"Response" (etapa 2) o "Problem"/"Proof"/"Final Answer" (etapa 1); usarlo con otras plantillas puede reducir el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluaciones independientes; el modelo tiene solo 1 like y 2.940 descargas, lo que sugiere escasa validacion por la comunidad.
- No se proporcionan pesos cuantizados ni artefactos GGUF en el repositorio, por lo que el despliegue en edge requiere conversion manual.
- El modelo base Qwen3 puede tener sus propias restricciones de uso; conviene revisar la licencia y politica del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference (Ontañón, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Datasets STEM de 0xZee: https://huggingface.co/0xZee
- Web del desarrollador (Convergent Intelligence LLC): https://convergentintel.com
