# verycoololiver/Agnes-3.1-Flash-REAP-33B-24GB-GGUF

## Resumen

Agnes-3.1-Flash-REAP-33B-24GB-GGUF es una version podada y cuantizada del modelo Agnes-3.1-Flash (63B-A3B) de Agnes-AI, distribuida por el usuario verycoololiver en formato GGUF modular para llama.cpp. El objetivo es permitir que un modelo MoE de gran tamano encoja lo suficiente para caber integramente en una GPU de 24 GB de VRAM sin renunciar a un contexto de hasta 128K tokens. Para lograrlo, se aplica un podado del 25 % de expertos por capa (de 256 a 192 expertos) mediante Cerebras REAP (arXiv:2510.13999) y se separa la tabla Per-Layer Embedding (PLE) en un shard independiente que se carga en RAM del sistema.

El backbone podado ocupa 16,60 GiB en cuantizacion IQ4_XS, mientras que el shard PLE en Q4_0 ocupa 10,73 GiB y se pasa mediante la opcion `--ple` de llama.cpp. Segun la model card, se conserva el 97,14 % de la masa de saliencia ponderada por enrutamiento (minimo 95,20 % en capa), con una perplejidad WikiText-2 de 8,93 y un 91,7 % de acierto en GSM8K y HumanEval con muestras pequenas (n=12). Es relevante porque demuestra una estrategia reutilizable para servir modelos MoE grandes en hardware de consumo, combinando podado de expertos, cuantizacion y offload modular de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 / qwen4exp), con Per-Layer Embedding (PLE) y MTP; podado REAP a 192/256 expertos por capa |
| Parametros totales | 32.823.857.664 (metadatos del Hub; modelo podado del base 63B-A3B) |
| Parametros activos | no disponible (el base se etiqueta como 63B-A3B; el podado no publica cifra de activos) |
| Longitud de contexto | hasta 128K segun la model card (64K-128K en GPU de 24 GB con KV en q8_0) |
| Tipos de cuantizacion | IQ4_XS (backbone) y Q4_0 (shard PLE); calibracion con imatrix |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modular, con shard PLE separado) |

## Arquitectura y entrenamiento

El modelo parte de Agnes-AI/Agnes-3.1-Flash, un MoE de 48 capas MoE mas MTP etiquetado como 63B-A3B, con una tabla Per-Layer Embedding de 19B parametros en la capa 1. Sobre ese base se aplica un podado por capas con Cerebras REAP exacto: se mantienen 192 de los 256 expertos por capa, con inyeccion de la PLE durante la calibracion para preservar el enrutamiento. El resultado conserva el 97,14 % de la masa de saliencia agregada, con un minimo por capa del 95,20 %. No se publica informacion sobre datos de entrenamiento originales, numero de tokens, composicion del dataset ni uso de RLHF/DPO en la model card proporcionada.

La cuantizacion se hizo con llama.cpp (commit 2836c22, backend qwen4exp) partiendo de Q8_0 sin PLE, pasando por una imatrix entrenada solo con WikiText-2 y Evol-Code, hasta IQ4_XS. La PLE se extrae como shard Q4_0 independiente y se carga desde RAM con `--ple`, lo que reduce la VRAM necesaria en GPU a 16,60 GiB. El soporte de esta cuantizacion requiere llama.cpp >= 2836c22.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Generacion de codigo (evaluado con HumanEval en Python mediante ejecucion en sandbox).
- Resolucion de problemas aritmeticos y matematicos basicos (evaluado con GSM8K).
- Modo de razonamiento controlable mediante `enable_thinking` (etiquetas think).
- Soporte de tool calling y function calling segun los tags del modelo (`endpoints_compatible`, `conversational`).
- Capacidad de contexto largo (hasta 128K tokens) en hardware de 24 GB con KV en q8_0.
- Soporte multilingue limitado a ingles y chino.
- Integracion con llama.cpp y con el formato modular `--ple`, lo que permite offload selectivo de capas.

## Casos de uso

- Asistente conversacional local en un PC con RTX 3090, 4090 o 5090: el backbone podado de 16,60 GiB cabe en VRAM con contexto de 64K-128K y el shard PLE se cachea en RAM del sistema; permite conversaciones largas sin llamadas a la nube.
- Generacion de codigo asistida en IDE local: el modelo obtuvo 91,7 % en HumanEval con n=12 y admite tool calling, por lo que puede integrarse en plugins de autocompletado y refactorizacion en entornos sin conexion.
- Automatizacion de tareas de agentes con contexto extenso: ventana efectiva de hasta 128K permite mantener historial de herramientas, trazas y documentos largos en un solo prompt.
- Servicio interno sobre GPU de 24 GB con llama-server: el despliegue via `llama-server` con `--jinja` y KV en q8_0 ofrece una API compatible con clientes OpenAI en una unica máquina.
- Despliegue hibrido en GPU de 16 GB: con `-ot` se offloadean los bloques de expertos 36-47 a CPU, permitiendo usar el modelo en estaciones de trabajo con menos VRAM a cambio de menor throughput.
- Evaluacion IR/ML de estrategias de podado REAP: el repo incluye audit JSON con scores y estadisticas, util para replicar y comparar tecnicas de compression de MoE sobre Qwen4.
- Procesamiento de documentos tecnicos en ingles y chino con resumenes y extraccion de datos, aprovechando la ventana larga y la naturaleza conversacional.

## Benchmarks y rendimiento

Evaluacion verificada en llama.cpp 2836c22 con el shard `--ple` activo, `enable_thinking=False`, `temp=0`:

| Metrica | REAP-33B (192E, IQ4_XS + Q4_0 `--ple`) |
|---|---|
| Masa REAP retenida (192/256 expertos) | 97,14 % (minimo por capa 95,20 %) |
| WikiText-2 Test PPL (10x512) | 8,93 ± 0,45 |
| GSM8K Test (n=12) | 11/12 (91,7 %), 100 % cierre limpio |
| HumanEval Python pass@1 (n=12) | 11/12 (91,7 %), 100 % cierre limpio |
| Tamano backbone en GPU | 16,60 GiB |
| Tamano shard PLE en RAM | 10,73 GiB (Q4_0) |

No se han publicado resultados de benchmarks completos sobre MMLU, MMLU-Pro u otros suites estandar en la informacion disponible. Las evaluaciones de GSM8K y HumanEval tienen muestras muy pequenas (n=12), por lo que la incertidumbre estadistica es amplia.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,60 GiB para el backbone en IQ4_XS mas espacio para KV cache. Con `-ctk q8_0 -ctv q8_0` y 64K de contexto en una GPU de 24 GB segun los ejemplos de la model card.
- RAM: al menos ~12 GB adicionales para el shard PLE Q4_0 (10,73 GiB) y el overhead de llama.cpp.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (24 GB) o sistemas Apple con 32 GB+ de memoria unificada para carga completa del backbone.
- Cabe en GPU consumer de 24 GB; en GPU de 16 GB funciona con offload hibrido de expertos (los bloques 36-47 a CPU segun el ejemplo del autor).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con soporte `--ple`; no se documenta soporte de vLLM, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles. El modelo card no publica cifras de tok/s ni latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-REAP-33B-24GB-GGUF | 32,8B (podado, 192/256 expertos) | hasta 128K | PPL 8,93; GSM8K 91,7 % (n=12); HumanEval 91,7 % (n=12) | Apache 2.0 | Hugging Face (repo verycoololiver) |
| Agnes-AI/Agnes-3.1-Flash (base) | 63B-A3B | no disponible en la info | no disponible | Apache 2.0 | Hugging Face (repo Agnes-AI) |
| Otros MoE Qwen4 cuantizados en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del autor; no hay datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluaciones con muestras muy reducidas (n=12) en GSM8K y HumanEval; los porcentajes tienen alta varianza y no deben tomarse como estimaciones fiables de rendimiento general.
- El proceso de podado elimina el 25 % de los expertos por capa; el 2,86 % de masa de saliencia perdida puede degradar tareas especializadas, aunque la model card reporta 95,20 % minimo por capa.
- Sesgos conocidos: no documentados en la model card; heredados del base Agnes-3.1-Flash sin evaluacion especifica.
- Riesgo de alucinacion: propio de los modelos generativos; la model card no aporta tasas de alucinacion ni evaluaciones de fidelidad.
- Idiomas: solo ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card del podado no aporta aviso adicional; conviene revisar la licencia del base por si el autor original anade condiciones.
- Dependencia fuerte de una version concreta de llama.cpp (>= 2836c22) con soporte `--ple` y backend qwen4exp; versiones anteriores no cargaran correctamente el modelo o el shard PLE.
- Necesita ~12 GB de RAM del sistema ademas de la VRAM; en configuraciones con poca RAM el beneficio de la modularidad se pierde.
- No hay datos de throughput ni latencia; para produccion se recomienda medir sobre el hardware objetivo antes de comprometer SLA.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni incidencias reportadas.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/verycoololiver/Agnes-3.1-Flash-REAP-33B-24GB-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Paper de Cerebras REAP: https://arxiv.org/abs/2510.13999
