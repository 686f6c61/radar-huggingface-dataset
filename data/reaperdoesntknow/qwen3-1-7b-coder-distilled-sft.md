# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un modelo de lenguaje causal de aproximadamente 2.031 millones de parametros (1.7B nominales) desarrollado por el autor independiente reaperdoesntknow, vinculado al laboratorio Convergent Intelligence LLC. Se construye sobre Qwen/Qwen3-1.7B mediante un pipeline de dos etapas: primero una destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct para transferir patrones de razonamiento estructurado, y despues un ajuste supervisado (SFT) sobre problemas de inferencia logica formal.

El objetivo declarado es obtener un razonador compacto capaz de resolver derivaciones STEM (matematicas, fisica, ingenieria) y problemas de logica proposicional con cadenas de razonamiento explicitas, apto para despliegue en entornos con recursos limitados (edge). La hipotesis del autor es que la estructura de descomposicion aprendida del profesor Coder sirve como base latente para el razonamiento logico secuencial, que el SFT posterior hace explicita.

El modelo emplea la arquitectura Qwen3 (transformer causal con RoPE y GQA) y se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 4.1 GB. Esta orientado exclusivamente al idioma ingles y su ventana de contexto de entrenamiento es de 1024 tokens, una limitacion notable frente a otros modelos de su familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal, RoPE, GQA) |
| Parametros totales | 2.031.739.904 (~2B, 1.7B nominales) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se documenta safetensors en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer causal denso con embeddings rotatorios (RoPE) y atencion con query grouping (GQA). Sobre esa base se aplica un pipeline en dos etapas. La primera etapa realiza destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct (un MoE de 30B con 3B activos) usando 6.122 muestras de chain-of-thought STEM repartidas en 12 dominios (fisica con 2.254 muestras, algebra lineal con 667, ecuaciones diferenciales con 636, electromagnetismo con 580, matematicas con 576, ingenieria con 574, mecanica clasica con 343, mecanica teorica con 307, calculo avanzado con 268, fisica moderna con 177, fisiologia con 114 y biologia molecular con 71). La funcion de perdida combina Cross-Entropy ponderada por prueba (55% del peso, con factor de 2.5 a 1.5 sobre tokens de derivacion) y divergencia KL de destilacion (45%, temperatura T=2.0 escalada por T²). Se entrena 1 epoca con 5.815 muestras efectivas, batch efectivo de 8, learning rate de 1.5e-5 a 1e-6 con decaimiento coseno y precision bf16.

La segunda etapa aplica SFT sobre KonstantinDob/logic_inference_dataset, un corpus de aproximadamente 54.607 pares instruccion-respuesta derivado del paper LogicInference de Santiago Ontañón (Google Research), usando solo el split IID con formato LOGICINFERENCEe (primero la inferencia logica, luego la respuesta final). Se parte de 5.491 problemas unicos de inferencia. Se entrena 1 epoca con batch efectivo de 8, learning rate de 5e-6 (inferior al de la etapa 1 para preservar el backbone), gradient checkpointing activado y precision bf16. El formato de prompt de la etapa 1 sigue la plantilla "Solve the following problem carefully and show a rigorous derivation" con secciones Problem, Proof y Final Answer; el de la etapa 2 usa "### Instruction" y "### Response".

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento explicitas (chain-of-thought) en dominios STEM.
- Resolucion de derivaciones matematicas, fisicas, de ingenieria y de biologia, con formato de prueba paso a paso.
- Inferencia logica formal: logica proposicional, implicacion logica y reglas de inferencia con premisas explicitas.
- Razonamiento multi-paso y seguimiento de estado (state tracking) derivado del profesor Coder.
- Generacion de codigo y tareas de programacion (heredadas del profesor Coder, aunque no son el foco del SFT).
- Conversacion multi-turno basica (tag "conversational").
- Orientado a despliegue en edge por su tamano reducido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no documentado de forma explicita; el modelo no incluye un modo de agente ni herramientas integradas.
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: no; solo ingles.

## Casos de uso

- Tutoria STEM automatizada: el modelo puede generar derivaciones paso a paso de problemas de calculo, algebra lineal o fisica gracias a su entrenamiento sobre 6.122 muestras CoT en 12 dominios, adecuado para asistentes educativos que requieren explicar el razonamiento y no solo la respuesta.
- Verificacion de demostraciones matematicas: con su formato de salida "Proof / Final Answer" puede integrarse en pipelines de revision de ejercicios donde se necesite comprobar la validez de una derivacion, aunque con supervision humana dado el riesgo de alucinacion.
- Razonamiento logico en sistemas expertos: los 54.607 pares de inferencia logica formal permiten usarlo para resolver problemas de logica proposicional, entailment y deduccion con premisas, util en motores de reglas o validacion de argumentos.
- Generacion de codigo asistida en entornos con recursos limitados: al derivar de un profesor Coder y pesar ~2B parametros, puede ejecutarse en portatiles o dispositivos edge para autocompletado y generacion de fragmentos, aunque su contexto de 1024 tokens limita el tamano de los archivos que maneja.
- Prototipado rapido de razonadores compactos: sirve como base para experimentos de destilacion o SFT adicionales en investigacion, dado que es Apache 2.0 y su tamano permite iterar en una sola GPU consumer.
- Clasificacion y extraccion con razonamiento: para tareas que requieren justificar la decision (por ejemplo, deducir la categoria de un caso a partir de reglas), el modelo produce la cadena de inferencia antes de la respuesta, lo que facilita la auditoria.
- Educacion en fisica e ingenieria: resolucion de problemas de mecanica clasica, electromagnetismo o ecuaciones diferenciales con explicacion intermedia, apto para plataformas de ejercicios autoevaluables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion practica de 5-6 GB en bf16).
- En cuantizacion de 8 bits: alrededor de 2,1 GB de pesos; en 4 bits, alrededor de 1,1 GB (estimaciones teoricas a partir del numero de parametros; el autor no publica cuantizaciones oficiales).
- GPU recomendadas: cabe con holgura en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; tambien en A100, H100 y L4 para despliegue en servidor.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas en bf16, y en GPUs de 4 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria oficial del repo), text-generation-inference (tag text-generation-inference y endpoints_compatible), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | ~2B | 1024 (entrenamiento) | Apache 2.0 | Razonamiento STEM + logica | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible en esta ficha | Apache 2.0 | Modelo general | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B (3B activos) | no disponible en esta ficha | Apache 2.0 | Codigo y agente | Hugging Face |
| Modelos logicos de ~1-2B (p. ej. derivados de LogicInference) | ~1-2B | no disponible | variable | Inferencia logica | no disponible |

La comparativa de rendimiento cuantitativo no esta disponible: el autor no publica benchmarks frente a la base ni frente a otros modelos. Frente a Qwen3-1.7B, este modelo anade especializacion en CoT STEM e inferencia logica a costa de un contexto de entrenamiento corto (1024 tokens) y de un posible olvido de capacidades generales por el SFT estrecho.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo pequeno entrenado con SFT estrecho, puede generar derivaciones plausibles pero incorrectas, especialmente fuera de los dominios de entrenamiento.
- Contexto muy limitado: 1024 tokens de entrenamiento restringen conversaciones largas, documentos extensos y codigo de gran tamano; no es adecuado para tareas de contexto largo.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable, lo que limita su uso en produccion multilingue.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3 y de datasets academicos, puede heredar sesgos de esos corpus, no cuantificados.
- Olvido catastrofico potencial: el SFT sobre logica y STEM puede degradar capacidades generales o de codigo del modelo base; no hay evaluacion publicada que lo descarte.
- Datos de entrenamiento reducidos: 5.815 muestras efectivas en la etapa 1 y una sola epoca en cada etapa, lo que sugiere poca cobertura y posible sobreajuste a los formatos de prompt exactos.
- Formato de prompt sensible: el modelo espera plantillas concretas ("Solve the following problem..." y "### Instruction / ### Response"); usarlo con otros formatos puede degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar en el dominio objetivo antes de produccion.
- No hay cuantizaciones oficiales ni pesos GGUF publicados; el despliegue en edge requiere conversion manual.
- Fecha de creacion y actualizacion en el repositorio (2026) poco habitual; verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor Coder: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference (Ontañón, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Datasets STEM de 0xZee (ejemplo): https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
