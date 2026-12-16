# shebxyd/gemma-3-270m-muda-rag

## Resumen

`shebxyd/gemma-3-270m-muda-rag` es un ajuste fino (full SFT en BF16) del modelo `google/gemma-3-270m`, publicado por el usuario `shebxyd`. El objetivo declarado en la model card es convertir el modelo base en un "motor RAG mudo": un modelo que responde a partir de un contexto inyectado sin muletillas conversacionales, con extraccion directa, salida JSON plana y una politica estricta de abstencion marcada con el literal `NO_DATA` cuando la respuesta no esta en el contexto.

El modelo emplea un formato de prompt muy concreto basado en etiquetas XML: un bloque `ctx` con el contexto recuperado, un bloque `q` con la pregunta y un bloque `ans` que actua como prefijo de la respuesta. El ajuste esta orientado a entornos de edge AI y pipelines RAG donde se prioriza la concision, la predictibilidad del formato de salida y la capacidad de rechazar preguntas fuera de contexto, en lugar de mantener una conversacion natural.

Por su tamano (268 millones de parametros) y su enfoque, el modelo es relevante como ejemplo de especializacion de un LLM pequeno para una tarea acotada de extraccion y respuesta sobre contexto, un patron cada vez mas habitual para reducir costes y latencia en despliegues RAG en dispositivos o entornos con recursos limitados. No obstante, la informacion publicada es muy escasa: no hay licencia declarada, no hay idiomas declarados, no hay benchmarks y el repositorio no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (familia `gemma3_text`), transformer decoder-only |
| Parametros totales | 268.098.176 (268 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ajuste se realizo en BF16; no consta publicacion de GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m`, un transformer decoder-only de la familia Gemma 3 con 268 millones de parametros. Sobre esa base se ha realizado, segun la model card, un ajuste completo supervisado (Full SFT) en precision BF16. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la longitud de secuencia usada ni si hubo fases adicionales de RLHF o DPO.

La innovacion tecnica declarada no esta en la arquitectura sino en el comportamiento inducido por el SFT: el modelo aprende a operar con un formato de prompt fijo (`ctx` / `q` / `ans`) y a producir respuestas directas en JSON plano, absteniendose con el literal `NO_DATA` cuando el contexto no contiene la informacion solicitada. El repo ocupa 1,6 GB, coherente con pesos en BF16 mas posibles artefactos adicionales (optimizador, tokenizer o ficheros de configuracion). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Respuesta a preguntas sobre contexto inyectado (question answering extractivo y generativo) siguiendo el formato `ctx` / `q` / `ans`.
- Salida en JSON plano, pensada para ser parseada de forma determinista por un pipeline.
- Abstencion estricta mediante el literal `NO_DATA` cuando la respuesta no esta en el contexto proporcionado.
- Estilo "mudo": sin muletillas conversacionales, sin preambulos ni cortesias, orientado a extraccion directa.
- Orientado a despliegue en edge AI por su tamano reducido (268 M de parametros).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Otras capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- **Pipelines RAG de extraccion sobre documentos**: el modelo recibe el fragmento recuperado en `<ctx>` y la pregunta en `<q>`, y devuelve una respuesta JSON plana que puede consumirse directamente sin post-procesado conversacional. Es adecuado porque el SFT fuerza un formato de salida estable y una politica explicita de abstencion (`NO_DATA`).
- **Sistemas de QA sobre bases de conocimiento internas**: al no generar muletillas y abstenerse cuando falta evidencia, reduce el riesgo de respuestas inventadas en consultas sobre manuales, politicas o fichas tecnicas, siempre que el contexto recuperado contenga la respuesta.
- **Asistentes de extraccion de campos en formularios o facturas**: el formato JSON plano permite mapear la salida a campos estructurados en un pipeline de automatizacion documental, con el modelo actuando como extractor sobre el texto OCR inyectado en el contexto.
- **Despliegue en edge AI y dispositivos con recursos limitados**: con 268 M de parametros en BF16 (o cuantizado a menor precision si el usuario lo genera), el modelo puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace apto para asistentes locales sin conexion.
- **Filtrado y validacion de respuestas en cadenas RAG**: puede usarse como verificador que responde `NO_DATA` cuando la evidencia recuperada no soporta la pregunta, actuando como guardrail barato antes de invocar un modelo mayor.
- **Generacion de respuestas cortas y deterministas para APIs**: la ausencia de preambulos y el formato JSON facilitan la integracion en servicios backend donde la latencia y el coste por token importan y no se requiere conversacion abierta.
- **Prototipado rapido de motores RAG especializados**: sirve como plantilla para experimentar con SFT sobre un modelo pequeno antes de escalar a modelos mayores, dado su bajo coste de inferencia y entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 268 M de parametros, en BF16 los pesos ocupan aproximadamente 0,54 GB; en FP16, lo mismo; en cuantizacion de 8 bits, alrededor de 0,27 GB; en 4 bits, alrededor de 0,14 GB. A esto hay que sumar la memoria de la cache KV, que depende de la longitud de contexto (no disponible) y del batch.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, asi como en GPUs de datacenter como A100 o H100, aunque en estas ultimas estara muy infrautilizado.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- **Opciones de despliegue**: al ser un modelo `gemma3_text` en safetensors, puede servirse con frameworks compatibles con la familia Gemma 3 (por ejemplo, transformers, vLLM o TGI si la version soporta `gemma3_text`). No consta publicacion de pesos GGUF, por lo que el uso con llama.cpp u Ollama requeriria conversion previa por parte del usuario.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU consumer y ejecucion viable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shebxyd/gemma-3-270m-muda-rag` | 268 M | no disponible | SFT para RAG mudo con salida JSON y abstencion `NO_DATA` | no disponible | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-3-270m` (modelo base) | 268 M | no disponible en esta ficha | LLM generalista de la familia Gemma 3 | licencia de Gemma (segun el modelo base, no verificada aqui) | Hugging Face, ampliamente disponible |
| Otros ajustes SFT de Gemma 3 270M para RAG | 268 M | no disponible | Extraccion y QA sobre contexto | variable segun autor | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de otros ajustes comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles; al derivar de Gemma 3 270M, hereda los sesgos del modelo base, que no se documentan en esta ficha.
- **Riesgo de alucinacion**: el SFT introduce abstencion con `NO_DATA`, pero no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion ni la tasa de falsos `NO_DATA`.
- **Limitaciones de contexto e idioma**: no se declara longitud de contexto ni idiomas soportados; el formato de prompt esta disenado para un uso muy especifico y fuera de ese formato el comportamiento no esta garantizado.
- **Restricciones de licencia**: la licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial. Ademas, al derivar de `google/gemma-3-270m`, estan sujetas las condiciones de la licencia del modelo base, que deben verificarse antes de cualquier uso en produccion.
- **Madurez y soporte**: el repositorio tiene 0 descargas y 0 likes, y la model card es minima (solo formato de prompt y descripcion del SFT). No hay benchmarks, no hay guia de cuantizacion ni pesos GGUF publicados.
- **Dependencia del formato**: el modelo asume el esquema `ctx` / `q` / `ans`; cambios en el formato de prompt o en el esquema JSON esperado pueden degradar la calidad de forma no documentada.
- **Caveat para produccion**: la ausencia de licencia explicita y de evaluaciones publicadas hace recomendable validar el modelo en un entorno controlado antes de integrarlo en un sistema en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/shebxyd/gemma-3-270m-muda-rag
- Modelo base: https://huggingface.co/google/gemma-3-270m
