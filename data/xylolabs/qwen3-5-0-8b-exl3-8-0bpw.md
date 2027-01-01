# Xylolabs/Qwen3.5-0.8B-EXL3-8.0bpw

## Resumen

Qwen3.5-0.8B-EXL3-8.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 8.0 bits por peso del modelo base Qwen/Qwen3.5-0.8B, publicada por Xylolabs. El checkpoint resultante ocupa 1,333 GB (666.351.168 parametros almacenados) y esta pensado para servirse con TabbyAPI y el motor ExLlamaV3, reduciendo el coste de VRAM frente al BF16 original manteniendo una divergencia KL media de 0,00069 frente a BF16 sobre un conjunto de 160 ventanas de evaluacion.

El modelo base es un modelo de generacion de texto conversacional de la familia Qwen3.5, con un tamano nominal de 0,8B de parametros y capacidad multimodal parcial: la model card indica que las capas de vision elegibles se cuantizan a 6 bpw, lo que sugiere que el modelo base incluye torre de vision. La cuantizacion a 8.0 bpw se situa en el rango de "casi sin perdida" para modelos pequenos, lo que la hace adecuada para inferencia en GPU de consumo y para despliegues de bajo coste.

Su relevancia es practica: los modelos de menos de 1B de parametros son utiles para tareas acotadas (clasificacion, extraccion, agentes simples, asistentes embebidos) y la version EXL3 permite ejecutarlos en GPUs con 8-12 GB de VRAM con una fidelidad respecto a BF16 superior al 98% en top-1 en los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-0.8B (detalle de capas no disponible); formato de pesos EXL3 para ExLlamaV3 |
| Parametros totales | 666.351.168 (pesos almacenados en el checkpoint cuantizado; tamano nominal del base: 0,8B) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 8.0 bpw en la mayoria de capas; 6 bpw en capas de vision elegibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El checkpoint no es un modelo entrenado desde cero, sino una cuantizacion del base Qwen/Qwen3.5-0.8B (revision `2fc0636471`). La arquitectura subyacente es la del modelo Qwen3.5-0.8B de Qwen; la model card no detalla numero de capas, dimension del hidden, atencion utilizada ni datos de preentrenamiento, por lo que esos extremos quedan como no disponibles.

El proceso de cuantizacion emplea el formato EXL3 de ExLlamaV3 con un presupuesto de 8,0 bits por peso (6 bpw en las capas de vision elegibles). La evaluacion publicada se ejecuto con ExLlamaV3 1.7.5 sobre NVIDIA H200, con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, midiendo divergencia KL y acuerdo top-1 frente a BF16. No se documenta si el base paso por RLHF, DPO o un modo de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-0.8B.
- Capacidad multimodal parcial: la cuantizacion reserva capas de vision a 6 bpw, lo que implica que el base incluye vision; el alcance exacto (imagen, video) no se detalla.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas del modelo no estan declarados en los metadatos.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Integracion directa con TabbyAPI como servidor de inferencia compatible con API de chat.

## Casos de uso

- Servidor local de chat ligero: desplegar el checkpoint en TabbyAPI sobre una GPU de consumo y exponer una API compatible con OpenAI para prototipos de asistentes conversacionales con presupuesto de VRAM bajo.
- Clasificacion y extraccion de informacion en pipelines: usar el modelo para etiquetar documentos, extraer campos o resumir textos cortos, donde un modelo de 0,8B cuantizado a 8 bpw ofrece latencia baja y coste minimo.
- Enrutado y preprocesado en sistemas RAG: emplear el modelo como primera etapa para reescribir consultas, filtrar fragmentos o generar preguntas de clarificacion antes de llamar a un modelo mayor.
- Generacion asistida en entornos con GPU limitada: integrar el checkpoint en estaciones de trabajo con 8-12 GB de VRAM donde no cabe un modelo de 7B en BF16.
- Evaluacion de cuantizaciones: servir como referencia practica para medir el impacto de EXL3 a 8 bpw frente a BF16 en tareas concretas, dado que se publican metricas KL y top-1 frente al original.
- Prototipado de asistentes multimodales: aprovechar las capas de vision cuantizadas a 6 bpw para experimentar con entrada de imagen en un modelo pequeno antes de escalar a variantes mayores.
- Inferencia en lote de bajo coste: procesar grandes volumenes de texto corto (titulos, descripciones, respuestas breves) con un throughput alto por el reducido tamano del modelo.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a BF16 publicados por el autor (ExLlamaV3 1.7.5, NVIDIA H200, 80 ventanas WikiText-2, 40 de chat y 40 held-out):

| Metrica | Valor |
|---|---|
| Tamano del fichero | 1,332858 GB |
| WikiText-2 KL | 0,000525094 |
| Chat KL | 0,000783135 |
| Held-out KL | 0,000761086 |
| Mean KL | 0,000689771 |
| Mean top-1 | 98,2682% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,333 GB en disco; en EXL3 la carga en VRAM ronda esa cifra mas el overhead de cache KV y buffers de ExLlamaV3, por lo que cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con compute capability soportada por ExLlamaV3 (Ampere, Ada, Hopper). El autor valido en H200; para uso local son adecuadas RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4090 y GPUs de datacenter A100/H100/H200.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA con 4 GB o mas de VRAM.
- Opciones de despliegue: TabbyAPI con ExLlamaV3 es la via documentada por el autor (`hf download Xylolabs/Qwen3.5-0.8B-EXL3-8.0bpw --local-dir models/...` y arranque con `./start.sh --model-name Qwen3.5-0.8B-EXL3-8.0bpw`). Otros motores como llama.cpp, Ollama o TGI no son compatibles con el formato EXL3 salvo conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-EXL3-8.0bpw | 666.351.168 almacenados (base 0,8B) | no disponible | EXL3 8.0 bpw (6 bpw en vision) | Apache-2.0 | Hugging Face, motor ExLlamaV3/TabbyAPI |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | BF16 | Apache-2.0 (segun el checkpoint derivado) | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 0,8B | no disponible | 4-8 bits | Apache-2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de 0,8B de parametros: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas claramente inferior a modelos de 7B o mayores; el riesgo de alucinacion es alto en preguntas abiertas o dominios especializados.
- Sesgos conocidos: no documentados en la model card; al no declararse idiomas soportados, no puede garantizarse un comportamiento multilingue equilibrado.
- Formato EXL3: no es portable a llama.cpp, Ollama ni TGI sin conversion; el despliegue esta atado al ecosistema ExLlamaV3 y TabbyAPI.
- La evaluacion de fidelidad se limita a 160 ventanas sobre WikiText-2, chat y held-out; no cubre tareas de codigo, matematicas ni vision, por lo que el impacto de la cuantizacion en esas areas es desconocido.
- Capas de vision a 6 bpw: la precision reducida en vision puede degradar tareas de imagen respecto a BF16; no se publican metricas especificas para esa parte.
- Fecha y autor: el checkpoint fue creado el 2027-01-01 por Xylolabs con 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los ficheros LICENSE y NOTICE del repositorio y las condiciones del modelo base Qwen3.5-0.8B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
