# Xylolabs/Qwen3.5-2B-EXL3-7.0bpw

## Resumen

Xylolabs/Qwen3.5-2B-EXL3-7.0bpw es una cuantizacion en formato EXL3 (libreria exllamav3) del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs. El checkpoint pesa 3,04 GB en un unico `model.safetensors` y esta disenado para servir con TabbyAPI sobre GPUs NVIDIA, con un esquema de cuantizacion de 7,0 bits por peso (bpw) de media. Las capas de vision del modelo base, si las hay, usan 6 bpw segun la model card.

La relevancia practica es que permite desplegar un modelo de la familia Qwen3.5 con tan solo 3,04 GB de pesos en disco, lo que reduce drasticamente los requisitos de memoria frente al checkpoint BF16 y habilita la inferencia en GPUs de consumo y en nodos de servidor con poca VRAM, manteniendo una divergencia KL muy baja respecto al modelo original segun las mediciones del autor.

El modelo hereda las capacidades del base (generacion de texto y conversacion) con licencia Apache-2.0, y los metadatos del Hub registran 1.520.505.664 parametros en pesos completos. No se han publicado datos sobre la composicion del dataset de entrenamiento ni sobre benchmarks de tareas en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; sin detalles adicionales en la informacion disponible) |
| Parametros totales | 1.520.505.664 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 7,0 bpw (6 bpw en capas de vision elegibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, ligado a exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-2B (tipo de atencion, capas, si incorpora atencion lineal o decodificacion especulativa). Lo que si se documenta es el proceso de cuantizacion: los pesos se exportan en formato EXL3 de exllamav3, con un presupuesto medio de 7,0 bits por peso y un presupuesto reducido de 6 bpw en las capas de vision elegibles. El checkpoint proviene del commit `15852e8c16360a2fea060d615a32b45270f8a8fc` de Qwen/Qwen3.5-2B y se empaqueta en un unico fichero `model.safetensors` de 3,041218 GB.

El autor informa de una evaluacion de precision ejecutada con ExLlamaV3 1.7.5 sobre una NVIDIA H200, con 80 ventanas de WikiText-2, 40 de chat y 40 held-out, midiendo divergencia KL y acuerdo top-1 frente a BF16. Los resultados reportan un KL medio de 0,000764516 y un acuerdo top-1 medio del 98,4009 % (KL de 0,000552568 en WikiText-2, 0,000979806 en chat y 0,000761175 en held-out). No se indica si el modelo base se entreno con RLHF, DPO u otras tecnicas, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y modo conversacional (tags `text-generation` y `conversational`).
- Capacidad multimodal potencial: la model card menciona "capas de vision" y cuantizacion especifica a 6 bpw para ellas, pero no se detallan las tareas de vision soportadas.
- Razonamiento, codigo, matematicas y capacidades multilingues: no disponibles en la informacion proporcionada; se heredarian del modelo base, pero no hay confirmacion explicita.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Etiquetas think u otros modos de pensamiento: no se mencionan en la model card.

## Casos de uso

- Asistente conversacional en local: con 3,04 GB de pesos en EXL3, el modelo cabe en GPUs de consumo (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y se sirve con TabbyAPI, permitiendo un asistente privado sin salida de datos a la nube.
- Chatbot integrado en aplicaciones de escritorio o edge: el reducido tamano del checkpoint permite empaquetarlo en instalables y ejecutarlo desde un directorio `models/` local con TabbyAPI (`./start.sh --model-name Qwen3.5-2B-EXL3-7.0bpw`).
- Servicio de generacion de texto en servidor con GPU compartida: el ahorro de memoria frente a BF16 permite co-hospedar varias instancias del modelo o modelos mas grandes en la misma GPU (por ejemplo, H100, A100, H200).
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de EXL3 7,0 bpw frente a BF16 y otras cuantizaciones usando las metricas KL y top-1 publicadas.
- Prototipado de pipelines de texto antes de escalar a un modelo mayor: el modelo base 2B ofrece un coste de inferencia bajo para validar prompts y flujos.
- Integracion con frameworks de servidor de LLM compatibles con exllamav3: despliegue via TabbyAPI para exponer una API compatible con OpenAI (segun la documentacion indicada en la model card).

## Benchmarks y rendimiento

Unica metrica publicada por el autor: evaluacion de precision de la cuantizacion (divergencia KL y acuerdo top-1 frente a BF16), medida con ExLlamaV3 1.7.5 en una NVIDIA H200.

| Metricas | Xylolabs EXL3 7.0 bpw |
|---|---:|
| Tamano del fichero | 3,041218 GB |
| WikiText-2 KL | 0,000552568 |
| Chat KL | 0,000979806 |
| Held-out KL | 0,000761175 |
| Mean KL | 0,000764516 |
| Mean top-1 | 98,4009 % |

Evaluados sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,04 GB de pesos EXL3 7,0 bpw mas el margen de contexto y las estructuras de atencion (diccionario KV). Con contextos cortos puede operar en GPUs de 4-6 GB; con contextos largos el margen necesario crece y no se especifica.
- GPU recomendadas: el autor evaluo en NVIDIA H200; el formato exllamav3 esta orientado a GPUs NVIDIA.
- Cabe en GPU de consumo: si, dado el tamano del checkpoint (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090), siempre que el contexto configurado acepte el uso de KV cache adicional.
- Opciones de despliegue: TabbyAPI (recomendado por el autor, con instrucciones `hf download` y `./start.sh`); llama.cpp, Ollama o TGI no se mencionan como compatibles con el formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-EXL3-7.0bpw | 1,52 B (metadatos Hub) | no disponible | EXL3 7,0 bpw (safetensors) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | no disponible en la informacion | no disponible | BF16 (safetensors) | Apache-2.0 (herencia) | Hugging Face (commit `15852e8c16`) |
| Otras cuantizaciones del mismo base (p. ej. GGUF 4-8 bits) | no disponible | no disponible | GGUF / no disponible | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks de tareas ni de otros modelos de 2B publicados en la informacion proporcionada para una comparativa de rendimiento.

## Limitaciones y advertencias

- Solo es compatible con inferencia mediante exllamav3/TabbyAPI; no se garantiza funcionamiento con otros runners (llama.cpp, vLLM, TGI) al tratarse de un formato propietario de cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero incluye los avisos de `LICENSE` y `NOTICE` del author (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.); debe conservarse.
- La cuantizacion 7,0 bpw implica perdida de precision frente a BF16; el autor reporta KL medio de 0,00076 y top-1 98,4 %, no igualdad exacta.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben asumirse las limitaciones del modelo base Qwen3.5-2B.
- El modelo base es una version de la familia Qwen3.5-2B de 2B parametros; para tareas complejas de razonamiento o generacion de codigo puede ser insuficiente frente a modelos mayores.
- El repositorio tiene 0 descargas y 0 likes, por lo que existe poca validacion de la comunidad; conviene evaluar con datos propios antes de usarlo en produccion.
- No se proporciona documentacion sobre el uso de las capas de vision ni sobre como activarlas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-EXL3-7.0bpw
- Modelo base Qwen/Qwen3.5-2B (commit): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Fichero de benchmarks citado en la model card (relativo al repo): BENCHMARKS.md
- CSV de precision por tamano (relativo al repo): accuracy-by-size.csv
- Repositorio de assets/cuantizacion de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
