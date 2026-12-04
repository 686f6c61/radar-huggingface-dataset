# SEE7/Astheral-Developer-4B

## Resumen

Astheral Developer 4B es un adaptador LoRA publicado por el usuario SEE7 sobre el modelo base Qwen/Qwen3.5-4B-Base (revision `1001bb4d826a52d1f399e183466143f4da7b741b`). No se trata de un modelo completo, sino de un conjunto de pesos PEFT que debe cargarse junto al checkpoint base mediante la libreria `peft`. Su especializacion declarada es el desarrollo de sistemas operativos y el razonamiento sobre ejercicios de sistemas (OSDev), con ejemplos de entrenamiento derivados de los traces del simulador OSTEP y de ejercicios de sistemas generados.

El modelo resuelve un nicho muy concreto: preguntas y ejercicios de sistemas operativos con respuesta numerica o semantica verificable, como los que aparecen en el material docente de OSTEP (Operating Systems: Three Easy Pieces). El autor publica una evaluacion comparativa frente a Kimi K3.1 Pro sobre 120 prompts frescos de OSTEP, con un resultado de 90/120 respuestas correctas frente a 106/120 del modelo de referencia, lo que situa al adaptador por debajo en precision pero en un rango funcional para un modelo de 4B.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador pequeno y de licencia Apache 2.0 util para tareas de ensenanza y evaluacion de sistemas; por otro, sirve como ejemplo de publicacion con trazabilidad de datos (manifest de split, training.json, auditoria de respuestas). El contexto maximo no esta declarado en la model card y depende del modelo base Qwen3.5-4B-Base, cuyo valor exacto no se proporciona en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B-Base |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B-Base; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; los ejemplos de entrenamiento son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-4B-Base, un transformer decoder-only de 4B parametros. La publicacion es un LoRA (Low-Rank Adaptation) gestionado con la libreria `peft`, que anade matrices de bajo rango a determinadas capas del modelo base sin modificar los pesos originales. El autor indica que la ultima ejecucion de entrenamiento completo 470 pasos de optimizador, un numero bajo que sugiere un ajuste fino ligero y centrado en el dominio OSDev mas que un reentrenamiento extenso.

La mezcla de entrenamiento y los totales de tokens estan documentados en el fichero `training.json` del repositorio, aunque esos valores no se reproducen en la model card. Los ejemplos de sistemas provienen de los traces del simulador OSTEP y de ejercicios de sistemas generados. El repositorio incluye el tokenizer y la plantilla de chat de Qwen. El manifest de split (`benchmarks/split-manifest.json`) registra el rango de semillas del conjunto de test y una comprobacion de solapamiento exacto de prompts, lo que aporta trazabilidad sobre la separacion entre entrenamiento y evaluacion. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento sobre dominios de sistemas operativos (planificacion, memoria virtual, concurrencia, sistemas de ficheros).
- Resolucion de ejercicios tipo OSTEP con respuesta numerica o semantica verificable.
- Modo thinking: la evaluacion se realizo con la plantilla de pensamiento de Qwen (etiquetas think), por lo que el adaptador conserva esa capacidad del modelo base.
- Generacion de codigo y explicaciones tecnicas en el ambito de sistemas (derivada del modelo base, no evaluada especificamente en la model card).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; heredado del modelo base en la medida en que este lo soporte.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la model card.
- Capacidades multilingues: no declaradas; los ejemplos de entrenamiento y evaluacion son en ingles.

## Casos de uso

- Evaluacion automatica de ejercicios de sistemas operativos: el modelo puede recibir un enunciado tipo OSTEP y devolver una respuesta numerica o semantica que un script audite, como hace el propio autor con el "paired audit" descrito en la model card.
- Asistente docente para asignaturas de sistemas operativos: responde preguntas sobre planificacion de CPU, paginacion, semaforos o sistemas de ficheros con un estilo tecnico y verificable, adecuado para material de practicas.
- Generacion de trazas y ejercicios de simulador: dado que se entreno con traces de OSTEP, puede producir variantes de ejercicios y trazas de ejemplo para profesores que preparan material docente.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador sobre un modelo de 4B, se puede servir en una unica GPU de consumo, lo que facilita desplegar un asistente de sistemas en un portatil o en una estacion de trabajo.
- Base para ajuste posterior en dominios adyacentes: al ser un LoRA Apache 2.0, se puede combinar con otros adaptadores o continuar el entrenamiento con datos propios de sistemas embebidos o kernel Linux.
- Filtrado y clasificacion de dudas tecnicas: el modelo puede usarse para etiquetar o priorizar preguntas de un foro de sistemas segun su tematica y dificultad, aprovechando su especializacion.
- Comparativa de referencia en investigacion sobre evaluacion: el repositorio incluye manifest de split y resultados item a item, lo que lo hace util como baseline reproducible en estudios de evaluacion de modelos pequenos en dominios tecnicos.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la model card, sobre 120 prompts frescos de OSTEP (semillas 30881-30900, limite de 768 tokens de completion). Astheral uso decodificacion greedy y la plantilla thinking de Qwen; Kimi K3.1 Pro uso temperatura 1 y esfuerzo de razonamiento bajo en el endpoint publico de Runpod.

| Modelo | Strict integer | Audited semantic answer | Missing | Unparsed |
|---|---:|---:|---:|---:|
| Astheral Developer 4B | 90/120 | 90/120 | 0 | 0 |
| Kimi K3.1 Pro | 106/120 | 106/120 | 0 | 0 |

En el desglose por items, Astheral acerto 14 preguntas que Kimi fallo, y Kimi acerto 30 que Astheral fallo. Ademas, el subconjunto de opcion multiple de sistemas operativos en ingles de CS-Bench obtuvo 157/262 en modo directo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en fp16 requiere aproximadamente 8 GB de VRAM; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 3 GB. El adaptador LoRA anade una sobrecarga minima (del orden de decenas de MB).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en fp16 con concurrencia; RTX 4090 o RTX 3090 para inferencia en fp16 de un solo usuario; RTX 3060 12 GB o superior para cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, dependiendo de la cuantizacion y del contexto utilizado.
- Opciones de despliegue: vLLM y TGI para servir el modelo base con el adaptador cargado (soporte de adaptadores LoRA en vLLM); llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; transformers + peft para prototipado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OSTEP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astheral Developer 4B | 4B (base) + LoRA | no disponible | 90/120 | Apache 2.0 | Hugging Face (adaptador) |
| Kimi K3.1 Pro | no disponible | no disponible | 106/120 | no disponible | Endpoint publico Runpod |
| Qwen3.5-4B-Base | 4B | no disponible | no evaluado en la model card | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparativa con Kimi K3.1 Pro es la unica que aporta el autor, y no es una comparacion de igual a igual: Kimi es un modelo de mayor escala servido como API, mientras que Astheral es un adaptador de 4B ejecutable localmente. Frente al modelo base Qwen3.5-4B-Base no se publican resultados, por lo que no es posible cuantificar la mejora atribuible al ajuste LoRA. No se dispone de comparaciones con otros adaptadores OSDev en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo es utilizable junto al checkpoint exacto Qwen/Qwen3.5-4B-Base en la revision indicada; cargarlo sobre otra revision o sobre un modelo distinto puede degradar el rendimiento o fallar.
- El entrenamiento es muy corto (470 pasos de optimizador), lo que limita la generalizacion fuera del dominio OSTEP y de los ejercicios de sistemas.
- La evaluacion se limita a 120 prompts de un unico benchmark; no hay datos sobre MMLU, HumanEval, GSM8G ni sobre robustez multilingue.
- Riesgo de alucinacion en preguntas tecnicas fuera del dominio de entrenamiento y en cuestiones que requieran conocimiento actualizado.
- La model card no declara lista de idiomas ni evaluacion en castellano; los ejemplos son en ingles, por lo que el rendimiento en espanol es incierto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al derivar de Qwen3.5-4B-Base, hereda los sesgos y limitaciones del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base en su repositorio original.
- El repositorio tiene un tamano de 0.0 GB y solo 13 descargas en el momento de la consulta, lo que indica una validacion externa practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SEE7/Astheral-Developer-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Traces y ejercicios de OSTEP: https://pages.cs.wisc.edu/~remzi/OSTEP/Homework/homework.html
- CS-Bench: https://github.com/csbench/csbench
- Libreria PEFT: https://github.com/huggingface/peft
- Ficheros del repositorio citados en la model card: `training.json` y `benchmarks/split-manifest.json` (disponibles en el propio repositorio de Hugging Face)
