# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Qwen3-4B-Thinking-2507-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3-4B-Thinking-2507, desarrollado originalmente por Alibaba Qwen y cuantizado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 4.022 millones de parametros (4B) especializado en razonamiento con modo de pensamiento explicito, publicado bajo licencia Apache 2.0. Esta version GGUF resuelve el problema de despliegue en hardware de consumo y entornos sin GPU de datacenter, ofreciendo desde Q2_K (1,67 GB) hasta Q8_0 (4,28 GB).

La relevancia de esta ficha radica en que las cuantizaciones han sido calibradas con imatrix y evaluadas con divergencia KL frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion con datos objetivos de perdida de calidad. El repositorio incluye ocho niveles de cuantizacion con metricas de KL y top-1 token agreement sobre WikiText-2 y prosa reservada, algo que no es habitual en cuantizaciones comunitarias.

El modelo base Qwen3-4B-Thinking-2507 pertenece a la familia Qwen3 y esta orientado a tareas de razonamiento multi-paso, matematicas y codigo, con soporte de contexto largo. Esta version GGUF mantiene esas capacidades en un formato portable para llama.cpp, Ollama y otros runners compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4B parametros de la familia Qwen3, en su variante Thinking-2507, que incorpora un modo de razonamiento explicito mediante etiquetas think antes de emitir la respuesta final. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se reproducen aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: las ocho variantes han sido calibradas con imatrix (importance matrix) y evaluadas contra la referencia BF16 en GGUF, midiendo divergencia KL media y acuerdo top-1 sobre WikiText-2 y un conjunto de prosa reservada. Esto permite seleccionar el nivel de cuantizacion en funcion de la perdida de calidad tolerada, en lugar de elegir a ciegas.

## Capacidades

- Generacion de texto conversacional y multi-turno.
- Razonamiento multi-paso con modo de pensamiento explicito (etiquetas think).
- Razonamiento matematico y resolucion de problemas.
- Generacion y comprension de codigo.
- Soporte de contexto largo de hasta 32K tokens.
- Compatibilidad con endpoints y runners de llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (modelo de solo texto).

## Casos de uso

- Asistente de razonamiento local en estaciones de trabajo: con la cuantizacion Q4_K_M (2,50 GB) el modelo cabe en cualquier GPU de consumo y permite ejecutar cadenas de razonamiento multi-paso sin conexion a la nube, util para entornos con requisitos de privacidad.
- Generacion de codigo en pipelines de desarrollo: la variante Q5_K_M (2,89 GB) mantiene un 95,20% de acuerdo top-1 con BF16, suficiente para autocompletado y generacion de funciones en editores o scripts de CI, ejecutandose en una RTX 4090.
- Tutoria matematica y resolucion de problemas paso a paso: el modo thinking permite mostrar el razonamiento intermedio, adecuado para herramientas educativas que necesitan explicar el proceso y no solo la respuesta.
- Procesamiento de documentos largos: con 32K tokens de contexto y Q8_0 (4,28 GB) en una GPU de 24 GB, se pueden analizar informes, contratos o articulos completos en una sola pasada.
- Despliegue en hardware Apple Silicon: la tabla de la model card confirma ejecucion en Mac Studio M5 Max con 128 GB de memoria unificada, lo que permite servir el modelo en Q8_0 con contexto completo sin GPU dedicada.
- Prototipado rapido de agentes y asistentes: al ser compatible con llama.cpp y endpoints, se puede integrar en flujos de agentes locales para pruebas antes de migrar a modelos mayores.
- Evaluacion de cuantizaciones en investigacion: las metricas KL y top-1 publicadas permiten usar este repositorio como referencia para estudiar el impacto de la cuantizacion en modelos de razonamiento de 4B.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,309184 | 76,69% | 0,376487 | 74,98% |
| Q3_K_M | 2,08 GB | 0,098871 | 86,38% | 0,111466 | 86,72% |
| IQ4_XS | 2,27 GB | 0,034857 | 91,54% | 0,036137 | 91,71% |
| Q4_K_S | 2,38 GB | 0,034398 | 91,89% | 0,035464 | 91,90% |
| Q4_K_M | 2,50 GB | 0,029217 | 92,47% | 0,031708 | 92,19% |
| Q5_K_M | 2,89 GB | 0,010457 | 95,20% | 0,012350 | 95,46% |
| Q6_K | 3,31 GB | 0,004391 | 96,83% | 0,005375 | 96,82% |
| Q8_0 | 4,28 GB | 0,001171 | 98,28% | 0,001327 | 98,22% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2 GB (Q2_K) hasta aproximadamente 5 GB (Q8_0) para los pesos, mas la memoria para el contexto KV; con 32K de contexto el consumo total sube de forma notable.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 8 GB o mas puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; Q8_0 requiere 8-12 GB para contexto corto y 24 GB para 32K.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf`), Ollama, y runners compatibles con GGUF; tambien servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-GGUF | 4B | 32K | Apache 2.0 | GGUF | Cuantizaciones imatrix con metricas KL publicadas |
| Qwen/Qwen3-4B-Thinking-2507 (original) | 4B | no disponible | Apache 2.0 | safetensors | Modelo base en BF16, referencia de calidad |
| Otras cuantizaciones GGUF comunitarias de Qwen3-4B | 4B | 32K | Apache 2.0 | GGUF | Sin metricas KL publicadas en la informacion disponible |

No se dispone de datos de benchmarks de tareas para comparar rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: Q2_K baja al 76,69% de acuerdo top-1, lo que puede degradar el razonamiento; para produccion se recomienda Q5_K_M o superior.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento en castellano antes de desplegar.
- El modo thinking genera tokens adicionales de razonamiento, lo que aumenta la latencia y el consumo de contexto.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- Las metricas KL y top-1 se midieron sobre WikiText-2 y prosa reservada; no garantizan el mismo comportamiento en dominios especializados como codigo o matematicas.
- Modelo de solo texto: no soporta vision ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
