# StevenWoods/vaca-llm

## Resumen

Vaca LLM es un conjunto de ficheros de modelo publicados por StevenWoods dentro del proyecto Vaca OS, orientado a dotar de capacidades conversacionales, de ejecucion de comandos y de vision a un escritorio Linux denominado Vaca. El nucleo del paquete es un ajuste (fine-tuning) por LoRA del modelo Qwen2.5-Coder-7B-Instruct, distribuido en formato GGUF Q4_K_M bajo el nombre `qwen7b-vaca-tone5-q4_k_m.gguf`, junto con adaptadores LoRA especificos para interpretacion de comandos y verbos (`next11-lora.gguf` como version activa, mas `next9` y `next5` por compatibilidad).

El repositorio no contiene un modelo entrenado desde cero, sino una integracion de inferencia completa para llama.cpp: un modelo borrador Qwen2.5-0.5B-Instruct en Q4_K_M para decodificacion especulativa, y un modelo de vision SmolVLM2-256M-Video-Instruct en Q8_0 con su proyector multimodal. La relevancia practica reside en que ejemplifica un patron de despliegue reproducible en local: modelo base de 7B cuantizado a 4 bits, adaptador LoRA conmutable en caliente y borrador especulativo que eleva el rendimiento medido de unos 52 a unos 75 tokens por segundo en el equipo de referencia.

El paquete se distribuye bajo licencia Apache-2.0 y esta etiquetado exclusivamente para ingles (`en`). El repositorio ocupa 5,9 GB y acumula 1011 descargas desde su creacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA; modelo de vision auxiliar SmolVLM2-256M-Video-Instruct |
| Parametros totales | No disponible de forma verificada (el modelo base es de 7B por nomenclatura; el recuento no esta verificado por el autor) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 16384 tokens (valor empleado en el comando de ejemplo de `llama-server`); el limite nativo del modelo base no se detalla |
| Tipos de cuantizacion | Q4_K_M (modelo de chat y borrador), Q8_0 (modelo de vision), LoRA en GGUF (154 MB por adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); adaptadores LoRA en GGUF |
| Tamano del repositorio | 5,9 GB |
| Ficheros incluidos | `qwen7b-vaca-tone5-q4_k_m.gguf` (4,4 GB), `next11-lora.gguf` (154 MB, activo), `next9-lora.gguf` (154 MB), `next5-lora.gguf` (154 MB), `qwen2.5-0.5b-instruct-q4_k_m.gguf` (469 MB), `SmolVLM2-256M-Video-Instruct-Q8_0.gguf` (167 MB), `mmproj-SmolVLM2-256M-Video-Instruct-Q8_0.gguf` (99 MB) |

## Arquitectura y entrenamiento

El componente principal es un transformer decoder-only derivado de Qwen2.5-Coder-7B-Instruct, ajustado por el proyecto Vaca OS con un estilo conversacional propio ("Vaca tone5") y complementado con adaptadores LoRA que se aplican en tiempo de inferencia mediante el flag `--lora` de `llama-server`. Los adaptadores `next11` (activo), `next9` y `next5` estan especializados en la interpretacion de comandos y verbos del sistema, y son versiones sucesivas mantenidas por compatibilidad con instalaciones antiguas. Los detalles del proceso de entrenamiento (volumen de tokens, composicion del dataset, presencia de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica visible es la combinacion de decodificacion especulativa con un modelo borrador de 0,5B (`qwen2.5-0.5b-instruct-q4_k_m.gguf`, Q4_K_M) configurada con `--spec-type draft-simple`, `--spec-draft-ngl 99` y `--spec-draft-n-max 3`. Segun la model card, esto eleva la mediana de velocidad en el equipo de referencia de aproximadamente 52 a aproximadamente 75 tokens por segundo. El paquete tambien incorpora un pipeline multimodal independiente basado en SmolVLM2-256M-Video-Instruct en Q8_0 con su proyector `mmproj`, pensado para entrada de imagenes y camara. La integracion se completa con despliegue en `/var/lib/vassist/models`, con el adaptador en `adapters/` y el borrador en `draft/`.

## Capacidades

- Generacion de chat en ingles sobre un modelo base orientado a codigo (Qwen2.5-Coder-7B-Instruct).
- Interpretacion de comandos y verbos del sistema mediante el adaptador LoRA activo (`next11-lora.gguf`).
- decodificacion especulativa integrada para reducir la latencia de generacion.
- Capacidades de vision (imagenes y camara) mediante SmolVLM2-256M-Video-Instruct y su proyector multimodal.
- Ejecucion en local con llama.cpp (`llama-server`), con contexto configurable hasta 16384 tokens.
- Soporte de adaptadores LoRA conmutables en inferencia sin recargar el modelo base.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de escritorio integrado: el modelo actua como asistente conversacional del escritorio Vaca, recibiendo peticiones en lenguaje natural y respondiendo gracias al ajuste "Vaca tone5" sobre el modelo base de 7B.
- Traduccion de lenguaje natural a comandos del sistema: el adaptador `next11-lora.gguf`, especializado en comandos y verbos, se emplea para convertir instrucciones del usuario en acciones ejecutables dentro del escritorio.
- Inferencia local sin GPU dedicada: los pesos GGUF Q4_K_M (4,4 GB) permiten ejecutar el modelo en llama.cpp en equipos modestos, con decodificacion especulativa para sostener el throughput.
- Despliegue con latencia reducida: el modelo borrador de 0,5B eleva el rendimiento de unos 52 a unos 75 tokens por segundo en el equipo de referencia, adecuado para respuestas interactivas en escritorio.
- Entrada multimodal por imagen o camara: SmolVLM2-256M con su `mmproj` habilita consultas sobre capturas de pantalla o fotogramas de camara dentro de la misma instalacion.
- Gestion de versiones en produccion: los adaptadores `next9` y `next5` se conservan para instalaciones antiguas, lo que permite un esquema de actualizacion controlada del comportamiento del asistente.
- Instalacion reproducible en maquina fisica: el instalador de Vaca OS descarga los ficheros a `/var/lib/vassist/models` y los organiza por subdirectorios (`adapters/`, `draft/`), lo que simplifica el aprovisionamiento de entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es la mediana de velocidad de generacion en el equipo de referencia: aproximadamente 75 tokens por segundo con el modelo borrador activado (`--spec-draft-n-max 3`), frente a aproximadamente 52 tokens por segundo sin decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada: el modelo de chat Q4_K_M ocupa 4,4 GB en disco, a lo que hay que sumar el borrador de 0,5B Q4_K_M (469 MB), el adaptador LoRA activo (154 MB) y, si se usa vision, 167 MB del modelo SmolVLM2-256M Q8_0 mas 99 MB del proyector. La model card no publica cifras de VRAM medidas.
- GPU recomendadas: no disponibles; el autor no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: el tamano de 4,4 GB en Q4_K_M permite, en principio, ejecucion en GPU de consumo con 8 GB o mas de VRAM, aunque no se detalla ningun caso verificado.
- Opciones de despliegue: llama.cpp (`llama-server`) es el unico runtime documentado, con flags `--lora`, `--spec-type draft-simple`, `--spec-draft-model`, `--spec-draft-ngl 99`, `--spec-draft-n-max 3`, `--ctx-size 16384` y `--port 8080`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de aproximadamente 75 tokens/s con borrador y aproximadamente 52 tokens/s sin el, ambos en el equipo de referencia del autor.
- Almacenamiento: el repositorio completo ocupa 5,9 GB; en maquina fisica los ficheros se descargan a `/var/lib/vassist/models`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Vaca LLM (este paquete) | Base 7B (no verificado) + LoRA; vision 256M; borrador 0,5B | 16384 (configurado) | Apache-2.0 | GGUF / LoRA GGUF | Paquete de integracion para escritorio Vaca; solo ingles |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en esta ficha | Apache-2.0 | Safetensors, GGUF | Modelo base original; sin adaptadores de dominio ni vision integrada |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Apache-2.0 | Safetensors, GGUF | Usado aqui exclusivamente como modelo borrador |
| SmolVLM2-256M-Video-Instruct | 256M | No disponible en esta ficha | Apache-2.0 | Safetensors, GGUF | Modelo de vision del paquete; solo se incluyen pesos Q8_0 y proyector |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia, formato y rol dentro del paquete de Vaca.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles; no se ha declarado soporte de castellano ni de otros idiomas.
- No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni equivalentes), por lo que su calidad no es verificable ni comparable de forma objetiva.
- El proceso de entrenamiento de los adaptadores "Vaca tone5" y `next*` no esta documentado: no se conoce el dataset, su composicion, el volumen de tokens ni si hubo RLHF o DPO.
- El recuento de parametros no esta verificado por el autor; el tamano de 7B se infiere de la nomenclatura del modelo base y no debe usarse para dimensionar VRAM sin medir.
- Los adaptadores estan especializados en comandos y verbos del escritorio Vaca; fuera de ese dominio su comportamiento no esta caracterizado.
- Existen dos adaptadores antiguos (`next9`, `next5`) junto al activo (`next11`), lo que puede provocar inconsistencias si se cargan versiones cruzadas con instalaciones no actualizadas.
- El paquete depende de llama.cpp y de flags concretos (`--spec-type draft-simple`, `--spec-draft-ngl`, `--spec-draft-n-max`); versiones mas antiguas de llama.cpp pueden no soportarlos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla obligaciones adicionales sobre los adaptadores entrenados por el proyecto Vaca OS.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; no se publica evaluacion de esa degradacion.
- El modelo base es de tipo coder y no un modelo generalista; su comportamiento en tareas abiertas fuera de codigo y comandos puede ser limitado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/StevenWoods/vaca-llm
- Dataset con imagen y sistema de ficheros raiz de Vaca OS: https://huggingface.co/datasets/StevenWoods/vaca-os
- Instalador y repositorio de Vaca OS: https://github.com/Demorolled/vaca-os
