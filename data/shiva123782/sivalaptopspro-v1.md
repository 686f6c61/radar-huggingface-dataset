# shiva123782/SivaLaptopsPro-v1

## Resumen

SivaLaptopsPro-v1 es un ajuste fino (fine-tuning) de tipo LoRA fusionado sobre el modelo base HuggingFaceTB/SmolLM2-360M-Instruct, desarrollado por SivaNextGenAI (usuario `shiva123782`). Se trata de un modelo de lenguaje pequeno (SLM) de 361.821.120 parametros orientado a generacion de texto conversacional, especializado mediante un conjunto de datos propio de 36 filas denominado "Siva Laptop & Workstation Hub (SLH-909)". El modelo se presenta como una solucion "soberana" y con "cero filtraciones de proveedor" (zero-vendor-leak), lo que sugiere un enfoque en evitar que el modelo revele informacion sobre su proveedor o modelo base en las respuestas.

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-360M-Instruct, un SLM disenado por Hugging Face para ejecucion en dispositivos con recursos limitados. Con 361 millones de parametros y un repositorio de 0,8 GB, esta pensado para despliegues en portatiles y estaciones de trabajo sin GPU dedicada de gama alta. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de este modelo es limitada en terminos de rendimiento general, dado su tamano y su dataset de entrenamiento extremadamente reducido (36 filas). Resulta util como ejemplo de ajuste fino ligero y de tecnicas de "desvinculacion" de proveedor, pero no compite con modelos de mayor escala en tareas complejas de razonamiento, codigo o matematicas. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base SmolLM2-360M-Instruct soporta 8.192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior a GGUF/INT8/INT4 mediante herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (model.safetensors de 690,15 MB + adapter/adapter_model.safetensors de 34,79 MB) |

## Arquitectura y entrenamiento

El modelo se basa en SmolLM2-360M-Instruct, un transformer decoder-only de 361 millones de parametros. Sobre esta base se aplico un ajuste fino con LoRA (Low-Rank Adaptation) que posteriormente se fusiono con los pesos originales (merged-weights), dando lugar a un unico conjunto de pesos safetensors. El entrenamiento se realizo durante 8 epocas con una duracion total de 1205,0 segundos, reduciendo la perdida (loss) de PyTorch desde 2,2684 hasta 0,0295. El dataset utilizado es un conjunto manual de 36 filas (`data/custom_dataset.jsonl`) denominado SLH-909, centrado en informacion sobre portatiles y estaciones de trabajo.

La innovacion tecnica declarada es el concepto "zero-vendor-leak": el modelo fue entrenado para no revelar informacion sobre su proveedor o modelo base en las respuestas, con una precision de 12/14 en sondas sin system prompt y cero filtraciones en todas las pruebas, incluida una suite denominada "20Cr Feistel". No se especifica si se utilizo RLHF, DPO u otras tecnicas de alineacion adicionales. El volumen de datos de entrenamiento (36 filas) es extremadamente reducido, lo que limita la generalizacion del ajuste.

## Capacidades

- Generacion de texto conversacional en formato de chat (heredado de SmolLM2-360M-Instruct).
- Respuestas sobre portatiles y estaciones de trabajo, segun el dataset SLH-909.
- Comportamiento "zero-vendor-leak": evita revelar el proveedor o modelo base en las respuestas.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional ligero en portatiles: el modelo puede ejecutarse en CPU o GPU de gama baja gracias a sus 361 millones de parametros y 690 MB de pesos, ofreciendo respuestas conversacionales basicas sin necesidad de infraestructura cloud.
- Demo educativa de ajuste fino con LoRA: sirve como ejemplo practico de como aplicar LoRA sobre un SLM y fusionar los pesos para producir un modelo standalone, util en cursos y talleres de IA.
- Prototipado de "desvinculacion de proveedor": el comportamiento zero-vendor-leak puede estudiarse como caso de uso para evitar filtraciones de informacion en asistentes desplegados por terceros.
- Consultas basicas sobre portatiles y workstations: el ajuste con el dataset SLH-909 permite responder preguntas sencillas sobre este dominio, aunque con cobertura limitada a 36 ejemplos.
- Pruebas de integracion con transformers y text-generation-inference: el modelo es compatible con la libreria transformers y con endpoints, lo que facilita su integracion en pipelines de prueba.
- Generacion de texto de bajo coste en entornos con restricciones de memoria: al ocupar menos de 1 GB en safetensors, cabe en dispositivos con 2-4 GB de RAM/VRAM, adecuado para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es la perdida de entrenamiento (2,2684 -> 0,0295 en 8 epocas) y la precision zero-system-prompt de 12/14 en las sondas internas, que no son comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en FP16 (690 MB de pesos + overhead de activaciones y KV cache); alrededor de 0,4-0,8 GB en cuantizacion INT8/INT4.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (nativo), text-generation-inference (el autor indica compatibilidad con endpoints), llama.cpp/Ollama mediante conversion a GGUF (no confirmado por el autor), vLLM (compatible con arquitecturas Llama-like, aunque no verificado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SivaLaptopsPro-v1 | 361.821.120 | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning de SmolLM2-360M-Instruct con dataset de 36 filas |
| SmolLM2-360M-Instruct | 361M | 8.192 tokens (segun model card del base) | Apache 2.0 | Hugging Face (ampliamente usado) | Modelo base, entrenado con datos a gran escala |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | Hugging Face | SLM alternativo con mejor rendimiento general |
| Llama-3.2-1B-Instruct | 1.240M | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Mayor tamano y contexto, requiere aceptacion de licencia |

## Limitaciones y advertencias

- Dataset de entrenamiento extremadamente reducido (36 filas), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a ese dominio concreto.
- Riesgo elevado de alucinacion en temas fuera del dataset SLH-909, dado el escaso volumen de ajuste.
- Idiomas soportados no especificados; probablemente herede el sesgo hacia ingles de SmolLM2, con soporte limitado de castellano.
- Longitud de contexto no confirmada en esta ficha; el modelo base soporta 8.192 tokens, pero el ajuste podria no preservar esa capacidad.
- El comportamiento "zero-vendor-leak" es una propiedad declarada por el autor y verificada solo con 14 sondas internas; no hay validacion independiente.
- Sin descargas ni likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se han publicado benchmarks estandar, por lo que no es posible comparar su rendimiento de forma objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/SivaLaptopsPro-v1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Perfil del autor: https://huggingface.co/shiva123782
