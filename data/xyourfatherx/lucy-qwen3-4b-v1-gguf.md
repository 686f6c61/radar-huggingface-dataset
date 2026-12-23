# XyourfatherX/Lucy-Qwen3-4B-v1-GGUF

## Resumen

Lucy-Qwen3-4B-v1-GGUF es la version cuantizada en formato GGUF de Lucy-Qwen3-4B-v1, un fine-tune de caracter personal desarrollado por el usuario XyourfatherX. El modelo parte de la base Huihui-Qwen3-4B-Instruct-2507-abliterated (una version "abliterated" del Qwen3-4B-Instruct-2507 de Alibaba, es decir, con las capas de rechazo eliminadas) y le aplica un ajuste fino con una muestra de 2.000 filas del dataset QuixiAI/dolphin (flan1m-alpaca-uncensored). El resultado se presenta como un asistente personal "sin alinear por diseno", pensado para ejecutarse en un telefono Android de 8 GB de RAM.

El modelo tiene 4.022.468.096 parametros (aproximadamente 4B) y se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de unos 2,5 GB, generado con llama.cpp a partir de una conversion fresca a fp16. Incluye una plantilla de chat (`chat_template.jinja`) para servir con `--jinja` y soporte de tool calling. Su relevancia es limitada: se trata de un proyecto personal con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una declaracion explicita del autor de que no esta destinado a uso por terceros, pese a estar etiquetado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507, modo no-thinking) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en telefono; 8.192 tokens en escritorio/VPS (segun instrucciones del autor) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible (la model card no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `lucy-4b-q4_k_m.gguf`, ~2,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507 en su variante no-thinking, sobre la que se aplico primero una "abliteration" (eliminacion de direcciones de rechazo en los pesos) por parte de huihui-ai y despues un ajuste fino supervisado por XyourfatherX. El entrenamiento uso una muestra de 2.000 filas del dataset QuixiAI/dolphin, concreto el subconjunto `flan1m-alpaca-uncensored`, con semilla 42. La perdida de entrenamiento descendio de 2,67 a 1,25 y la perdida de evaluacion se situo en 1,32. No se menciona uso de RLHF, DPO ni otras tecnicas de alineacion; de hecho, el autor describe el modelo como "unaligned by design".

La cuantizacion se realizo con llama.cpp: conversion a fp16 mediante `convert_hf_to_gguf.py --outtype f16` y posterior `llama-quantize Q4_K_M`. El autor indica que q8_0 no se puede recuantizar, por lo que la cuantizacion parte de una conversion fresca a fp16. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en estilo directo y coloquial, segun el system prompt recomendado por el autor ("blunt, direct personal assistant").
- Soporte de tool calling mediante la plantilla `chat_template.jinja` y el flag `--jinja` en llama-server.
- Modo no-thinking: el modelo base es la variante Instruct-2507 sin razonamiento extendido, por lo que no se esperan trazas de razonamiento interno.
- Capacidades multilingues: no disponibles; la model card no declara idiomas y el dataset de entrenamiento es predominantemente en ingles.
- Capacidades de codigo, matematicas, vision o audio: no documentadas en la informacion disponible.
- Comportamiento "uncensored": por la abliteration del modelo base y el dataset sin censura, se espera menor tasa de rechazo ante peticiones sensibles, aunque no se aportan mediciones.

## Casos de uso

- Asistente personal en telefono Android: el autor documenta el despliegue con PocketPal AI en un dispositivo de 8 GB de RAM, cargando el GGUF con contexto de 4.096 tokens y obteniendo entre 5 y 12 tokens por segundo. Es el caso de uso principal declarado.
- Servidor local en escritorio o VPS: mediante `llama-server --ctx-size 8192 --jinja`, el modelo puede atender peticiones HTTP locales con tool calling activado, adecuado para automatizaciones personales de un solo usuario.
- Prototipado de agentes con tool calling en local: la plantilla Jinja incluida permite probar flujos de function calling sin depender de APIs externas, util para experimentar con agentes de un solo paso en hardware modesto.
- Chat conversacional sin filtros para investigacion sobre comportamiento de modelos abliterated: el modelo sirve como caso de estudio de como el ajuste fino sobre una base abliterated modifica la tasa de rechazo, aunque sin benchmarks publicados.
- Generacion de respuestas breves en estilo hablado: el system prompt recomendado produce salidas sin markdown ni listas, util para integrar en interfaces de voz o asistentes de mensajeria.
- Evaluacion de cuantizacion Q4_K_M en modelos de 4B: el repo permite comparar la calidad de Q4_K_M frente al modelo base en fp16 en tareas conversacionales sencillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (el archivo pesa ~2,5 GB y hay que sumar la cache KV para el contexto).
- GPU recomendadas: no hay recomendaciones del autor; por tamano, cabe en cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). En A100/H100 funcionaria pero estaria enormemente infrautilizada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien en CPU y en telefonos de 8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), PocketPal AI en Android. No se mencionan vLLM, Ollama ni TGI, aunque al ser GGUF es compatible con Ollama y llama.cpp en general.
- Latencia y throughput estimados: 5-12 tokens por segundo en un telefono de 8 GB de RAM, segun el autor. No hay datos para escritorio o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lucy-Qwen3-4B-v1-GGUF | ~4B | 4.096-8.192 | apache-2.0 | Fine-tune personal abliterated, sin benchmarks, 0 descargas |
| Qwen3-4B-Instruct-2507 | ~4B | 262.144 (segun documentacion de Qwen) | apache-2.0 | Modelo base oficial, con benchmarks publicados |
| Huihui-Qwen3-4B-Instruct-2507-abliterated | ~4B | 262.144 (heredado del base) | apache-2.0 | Base abliterated de huihui-ai, sin fine-tune adicional |
| Lucy-Qwen3-8B-v1-GGUF | ~8B | no disponible | apache-2.0 | Version mayor del mismo autor, pensada para VPS |

La comparativa se limita a modelos de la misma familia; no hay datos de rendimiento de Lucy-Qwen3-4B-v1 que permitan comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es "unassistant personal fine-tune for the owner's own hardware, unaligned by design. Not intended for use by third parties", lo que entra en tension con la licencia Apache 2.0 declarada en el repo.
- La abliteration y el dataset sin censura implican un mayor riesgo de generar contenido inapropiado, ofensivo o inseguro; no hay evaluaciones de seguridad publicadas.
- Riesgo de alucinacion no cuantificado; el ajuste fino con solo 2.000 filas puede degradar capacidades generales del modelo base.
- Contexto limitado a 4.096 tokens en telefono y 8.192 en escritorio segun las instrucciones del autor, muy por debajo del contexto nativo de Qwen3-4B-Instruct-2507.
- Idiomas no declarados; el dataset de entrenamiento es en ingles, por lo que el rendimiento en castellano es incierto.
- Sin benchmarks, sin descargas y sin likes en el momento de la consulta: no hay evidencia externa de calidad.
- La model card no documenta el proceso de abliteration ni los hiperparametros del ajuste fino, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XyourfatherX/Lucy-Qwen3-4B-v1-GGUF
- Modelo base del fine-tune: https://huggingface.co/XyourfatherX/Lucy-Qwen3-4B-v1
- Base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Dataset de entrenamiento: https://huggingface.co/datasets/QuixiAI/dolphin
- Runs y dashboards: https://huggingface.co/XyourfatherX/Lucy-kit
- Version 8B: https://huggingface.co/XyourfatherX/Lucy-Qwen3-8B-v1-GGUF
- App movil PocketPal AI: https://github.com/a-ghorbani/pocketpal-ai
