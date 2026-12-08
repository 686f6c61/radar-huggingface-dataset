# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.6-35B-A3B realizada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen, con 35.951.822.704 parametros totales y 3.000 millones de parametros activos por token (segun la nomenclatura A3B del nombre). Esta version cuantizada emplea formato de coma flotante por bloques bfloat4_b (BFP4) sobre las matrices de atencion, DeltaNet y expertos, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha radica en que es una de las primeras distribuciones publicas de un modelo Qwen3.6 en formato optimizado para hardware Tenstorrent, un ecosistema alternativo a las GPU de NVIDIA. El repositorio ocupa 71,9 GB, pero el paquete cuantizado `bfp4/` se reduce a 20,991 GB empaquetados, lo que facilita su despliegue en memorias DRAM de los aceleradores Tensix. La licencia es Apache 2.0, heredada del modelo base.

El modelo base esta orientado a tareas de codigo agentico y generacion de texto, segun el blog de Qwen citado en la model card. La cuantizacion reporta una divergencia media de KL de 0,05013 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano, dentro del limite de 1,5 veces la referencia Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (DeltaNet) y atencion completa; cuantizacion BFP4 para Tensix |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion, DeltaNet y expertos enrutados/compartidos; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e index.json para empaquetado Tensix) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE), con 35.951.822.704 parametros totales y aproximadamente 3.000 millones activos por token. La model card menciona capas de atencion lineal de tipo DeltaNet (`linear_attn`) combinadas con atencion completa, una arquitectura hibrida que reduce el coste computacional en secuencias largas. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion principal de esta version es la cuantizacion BFP4 implementada por Xylolabs mediante su herramienta `tensix-bfp-gptq`. Se aplica formato bfloat4_b a las matrices de atencion, DeltaNet y a los expertos enrutados y compartidos, mientras que el resto de pesos permanece en bf16. El paquete cuantizado incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en formato Tensix y verificar la integridad de la cuantizacion. La evaluacion de calidad reporta una KL media de 0,05013 frente a BF16 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta disenado para tareas de codigo agentico y razonamiento multi-paso, segun el titulo del blog de Qwen.
- Codigo y agentes: orientado a "agentic coding", lo que implica soporte para generacion de codigo, uso de herramientas y planificacion multi-paso.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales de entrada imagen y salida texto.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el enfoque agentico del modelo base lo hace probable.
- Capacidades multilingues: la evaluacion KL incluye ingles y coreano; el conjunto completo de idiomas no esta disponible.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar y refactorizar codigo, aprovechando su orientacion a coding agentico y su naturaleza MoE que activa solo 3.000 millones de parametros por token.
- Despliegue en hardware Tenstorrent: adecuado para entornos que ya operan aceleradores Wormhole o Blackhole y buscan ejecutar un LLM de 35.000 millones de parametros con un paquete de 20,991 GB que cabe en DRAM del dispositivo.
- Analisis de documentos con imagen: al declarar pipeline `image-text-to-text`, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Asistentes de codigo en IDE: su naturaleza MoE reduce el coste por token, lo que permite servir autocompletado y explicaciones de codigo con latencia contenida en infraestructura Tensix.
- Procesamiento por lotes de texto a gran escala: la cuantizacion BFP4 reduce el peso del modelo a menos de un tercio del original, facilitando trabajos batch de clasificacion, resumen o extraccion en entornos con memoria limitada.
- Evaluacion de cuantizaciones en hardware alternativo: util para investigadores que comparan la calidad de BFP4 frente a BF16 y Q4_K_M en tareas de texto en ingles y coreano, usando la metrica KL publicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media vs BF16 (8.188 posiciones, ingles y coreano) | 0,05013 |
| Limite de referencia | 1,5 veces el KL de Q4_K_M |
| Tamano empaquetado (bfp4/) | 20,991 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el paquete `bfp4/` ocupa 20,991 GB empaquetados; se requiere al menos esa capacidad en memoria del acelerador, mas espacio para activaciones y cache KV.
- GPU/aceleradores recomendados: NPU Tenstorrent Wormhole y Blackhole (objetivo principal); el modelo tambien puede cargarse en GPU convencionales via `transformers` con `device_map="auto"`, aunque el formato BFP4 esta pensado para Tensix.
- Cabe en GPU de consumo: no confirmado; un modelo de 35.000 millones de parametros en bf16 no cabe en GPU de consumo de 24 GB, pero la cuantizacion BFP4 podria permitir su carga parcial o total en GPUs de 24-48 GB, dato no verificado en la informacion disponible.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForCausalLM`), `tt-metal` v0.81.1 con demos `models/demos/blackhole/qwen36/demo/text_demo.py`, scripts `pack_tensix.py` y `verify_grid.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tensix-BFP4 (este) | 35.951.822.704 | ~3.000 M | no disponible | Apache 2.0 | Hugging Face, formato BFP4 para Tensix |
| Qwen/Qwen3.6-35B-A3B (base) | 35.951.822.704 | ~3.000 M | no disponible | Apache 2.0 | Hugging Face, bf16 |
| Referencia Q4_K_M (mencionada en model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona una comparacion completa en `BENCHMARKS.md` frente a "rivals", pero los datos concretos de esos rivales no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,05013 frente a BF16; aunque dentro del limite declarado, puede degradar tareas sensibles a precision como matematicas o razonamiento largo.
- El modelo esta optimizado para hardware Tenstorrent; su uso en GPU convencionales puede no aprovechar el formato BFP4 y requerir conversion o recarga en bf16.
- Riesgo de alucinacion inherente a los LLM; no se documentan mitigaciones especificas en la model card.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: la evaluacion de calidad solo cubre ingles y coreano; el soporte real para otras lenguas, incluido el espanol, no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- El repositorio incluye scripts y demos que dependen de `tt-metal` v0.81.1; versiones distintas pueden romper la compatibilidad.
- El nombre del repositorio cambio el 2026-11-27 (antes `Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4`), lo que puede afectar a enlaces y scripts antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
