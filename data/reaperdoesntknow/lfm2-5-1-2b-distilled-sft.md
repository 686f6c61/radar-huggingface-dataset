# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un modelo de lenguaje de 1.200 millones de parametros construido por Reaperdoesntrun / Convergent Intelligence LLC (Research Division) a partir del modelo base liquid/LFM2.5-1.2B-Instruct. El modelo parte de la arquitectura LFM2.5 de Liquid AI, un diseno hibrido que combina capas de espacio de estados (SSM) con atencion clasica, y se ha especializado mediante un pipeline de dos etapas: primero destilacion de conocimiento desde un profesor MoE hibrido de 24B (LFM2-24B-A2B) sobre datos de chain-of-thought de dominios STEM, y despues un ajuste supervisado sobre inferencia logica formal.

El objetivo del modelo es incorporar razonamiento estructurado en matematicas, fisica y logica a un sustrato de muy baja huella computacional. Segun la model card, la arquitectura LFM2.5 alcanza 239 tokens por segundo en CPU AMD y cabe en menos de 1 GB de RAM, lo que lo orienta a despliegue en dispositivos edge, moviles e IoT. El autor lo presenta como la primera aplicacion de un pipeline de destilacion ponderada por prueba (proof-weighted) mas SFT sobre una arquitectura no transformer pura.

El modelo se distribuye con licencia Apache 2.0, soporta unicamente ingles y se entreno con una longitud de contexto de 1024 tokens. Es relevante ahora porque demuestra que tecnicas de destilacion desde profesores grandes pueden transferir patrones de razonamiento a arquitecturas hibridas SSM-atencion de tamano reducido, un camino alternativo a escalar modelos densos para tareas de razonamiento acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (hibrida: SSM + atencion) |
| Parametros totales | 1.304.558.336 (1,2B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | bf16, fp32 (pesos publicados); versiones GGUF disponibles en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo adicional |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM2.5 de Liquid AI, que combina capas de espacio de estados (SSM) con capas de atencion en un diseno hibrido. El componente SSM aporta propagacion secuencial de estado, lo que el autor argumenta que encaja con cadenas de inferencia logica donde cada premisa actualiza un estado y la conclusion se deriva del estado final. El modelo base es liquid/LFM2.5-1.2B-Instruct y el profesor de destilacion es liquid/LFM2-24B-A2B, un MoE hibrido de 24B con 2B parametros activos por token; ambos comparten arquitectura, lo que facilita la transferencia por divergencia KL.

El entrenamiento consta de dos etapas. La etapa 1 (destilacion) usa 2.802 muestras de chain-of-thought STEM de cinco dominios: algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matematicas (576) y mecanica clasica (343). La funcion de perdida combina cross-entropy ponderada por prueba (55%, con peso 2,5x a 1,5x sobre tokens de derivacion) y divergencia KL de destilacion (45%, T=2.0 escalada por T²). Hiperparametros: 1 epoca, batch efectivo 8, learning rate 1,5e-5 a 1e-6 con decaimiento coseno, precision bf16. La etapa 2 (SFT) usa KK04/LogicInference_OA, una reproduccion del dataset LogicInference de Santiago Ontanon (Google Research) en formato instruccion-respuesta, con 5.491 problemas unicos extendidos a unos 54.607 pares. Hiperparametros: 1 epoca, batch efectivo 8, learning rate 5e-6, gradient checkpointing activado, bf16.

## Capacidades

- Generacion de texto causal con formato conversacional e instrucciones.
- Razonamiento matematico estructurado con derivaciones paso a paso (algebra lineal, ecuaciones diferenciales, matematicas generales).
- Razonamiento fisico con chain-of-thought (electromagnetismo, mecanica clasica).
- Inferencia logica formal: deduccion proposicional a partir de premisas, en formato instruccion-respuesta.
- Formato dual de prompt: derivacion STEM (bloque "Problem/Proof") e inferencia logica (bloques "Instruction/Response").
- Capacidades conversacionales heredadas del modelo base Instruct.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso autonomo.
- Sin capacidades de vision ni audio.
- Multilingue limitado al ingles.

## Casos de uso

- Tutoria de matematicas en dispositivos: el modelo puede generar derivaciones paso a paso de problemas de algebra lineal o ecuaciones diferenciales directamente en un movil o dispositivo IoT, gracias a su huella inferior a 1 GB de RAM y su velocidad de 239 tok/s en CPU.
- Asistente de fisica embebido: en entornos educativos o de laboratorio sin conectividad, el modelo resuelve problemas de mecanica clasica y electromagnetismo con razonamiento explicito, adecuado para su despliegue en hardware de bajo consumo.
- Verificacion de cadenas logicas: en herramientas de ensenanza de logica proposicional, el modelo puede tomar premisas y producir la inferencia formal en formato Instruction/Response, util para generar ejercicios o validar razonamientos de estudiantes.
- Preprocesado en pipelines de documentacion tecnica: dado su contexto de 1024 tokens, puede resumir o reescribir fragmentos cortos de enunciados cientificos con estructura de derivacion, integrado en herramientas de edicion.
- Prototipado rapido en edge con GGUF: mediante las versiones cuantizadas publicadas en el repo GGUF, se puede desplegar en llama.cpp u Ollama para demos de razonamiento STEM en portatiles sin GPU.
- Filtrado y clasificacion de razonamientos: el modelo puede usarse como generador de cadenas de razonamiento sinteticas para aumentar datasets de entrenamiento de modelos mayores en dominios STEM acotados.
- Base para experimentacion en destilacion: investigadores pueden partir de estos pesos para estudiar la transferencia de razonamiento desde profesores MoE a estudiantes hibridos SSM-atencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en fp32 (pesos completos), alrededor de 1,3 GB en bf16 y por debajo de 1 GB en cuantizaciones GGUF de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar el modelo en bf16; una RTX 3060, RTX 4060 o superior es suficiente. En A100 o H100 el modelo ocupa una fraccion minima de memoria y el cuello de botella es la latencia, no la capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Despliegue: transformers (referencia oficial), llama.cpp y Ollama mediante los GGUF publicados, y potencialmente vLLM o TGI si el soporte de la arquitectura LFM2.5 esta disponible en esas herramientas (no confirmado en la informacion proporcionada).
- Latencia y throughput: 239 tok/s en CPU AMD y 82 tok/s en NPU movil, segun la model card; no se proporcionan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,2B | 1024 | Hibrida SSM + atencion | Apache 2.0 | Especializado en STEM y logica via destilacion y SFT |
| liquid/LFM2.5-1.2B-Instruct (base) | 1,2B | no disponible en la informacion | Hibrida SSM + atencion | Apache 2.0 | Modelo generalista Instruct; el distilled anade razonamiento STEM y logico |
| liquid/LFM2-24B-A2B (profesor) | 24B totales, 2B activos | no disponible en la informacion | MoE hibrida SSM + atencion | no disponible en la informacion | Profesor de destilacion; mucho mayor coste computacional |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Transformer denso | Apache 2.0 | Alternativa generalista de tamano similar con contexto mucho mayor |

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens, insuficiente para conversaciones largas, documentos extensos o razonamientos multi-paso con mucho historial.
- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion en derivaciones matematicas y fisicas: el modelo no dispone de verificador simbolico y puede producir pasos plausibles pero incorrectos.
- El ajuste se realizo sobre datasets acotados (2.802 muestras STEM y unos 54.607 pares de inferencia logica), por lo que la generalizacion fuera de esos dominios es limitada.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base ni de calidad en tareas estandar.
- Los sesgos del corpus de destilacion y del modelo base Instruct se heredan sin mitigacion documentada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de produccion.
- La model card no documenta soporte de tool calling, agentes ni modos de razonamiento extendido; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Versiones GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Modelo profesor: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset de inferencia logica: https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper de LogicInference (Ontanon, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Perfil del autor de datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
