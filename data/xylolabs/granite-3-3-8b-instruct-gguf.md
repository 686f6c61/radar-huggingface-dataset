# Xylolabs/granite-3.3-8b-instruct-GGUF

## Resumen

Xylolabs/granite-3.3-8b-instruct-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo ibm-granite/granite-3.3-8b-instruct de IBM, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de aproximadamente 8.170 millones de parametros (8,17 B) orientado a generacion de texto conversacional e instrucciones, distribuido bajo licencia Apache 2.0. Esta publicacion no introduce un modelo nuevo, sino una escalera de cuantizaciones que va desde Q2_K (3,10 GB) hasta Q8_0 (8,87 GB), pensada para desplegar el modelo en hardware de consumo y estaciones de trabajo.

La relevancia de esta ficha radica en que resuelve el problema practico de ejecutar un modelo de 8 B en GPUs consumer con perdida de calidad controlada y medida. El autor publica metricas de divergencia KL y de acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir el nivel de cuantizacion segun el compromiso entre VRAM y fidelidad. La cuantizacion Q4_K_M (4,94 GB) mantiene un 89,56 % de acuerdo top-1 en WikiText-2, mientras que Q8_0 alcanza el 97,03 %.

El modelo base Granite 3.3 8B Instruct forma parte de la familia Granite de IBM, disenada para tareas empresariales de generacion, razonamiento, codigo y function calling. La model card de esta cuantizacion no detalla la longitud de contexto del modelo base, los idiomas soportados ni los datos de entrenamiento; esos datos deben consultarse en la model card original de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 3.3 8B Instruct); cuantizacion GGUF para llama.cpp |
| Parametros totales | 8.170.864.640 (8,17 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (no confirmado en la model card del modelo base) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8,17 B de parametros. Esta publicacion concreta no entrena el modelo, sino que aplica cuantizacion de pesos en formato GGUF con calibracion imatrix (importance matrix) para llama.cpp. La escalera cubre desde Q2_K hasta Q8_0, con el fichero Q8_0 conservando el embedding de tokens atado (tied token embedding) en BF16. El repositorio ocupa 42,5 GB en total, incluyendo todos los ficheros de cuantizacion, graficas de precision y un MANIFEST.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco se detalla ninguna innovacion arquitectonica especifica (atencion lineal, decodificacion especulativa, etc.) en la model card de esta cuantizacion. Para esos datos hay que remitirse a la model card de ibm-granite/granite-3.3-8b-instruct.

## Capacidades

- Generacion de texto conversacional e instrucciones (pipeline text-generation).
- Razonamiento y respuesta a instrucciones, propio del modelo base Instruct.
- Capacidad de codigo y matematicas heredada del modelo base Granite 3.3 8B Instruct (no cuantificada en esta ficha).
- Soporte de function calling y tool calling del modelo base (no verificado en la model card de la cuantizacion).
- Uso en flujos de agentes y razonamiento multi-paso (heredado del modelo base, no documentado aqui).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints (tag endpoints_compatible) para despliegue via API.
- Ejecutable con llama.cpp mediante `llama-cli -hf Xylolabs/granite-3.3-8b-instruct-GGUF:Q4_K_M`.

## Casos de uso

- Despliegue en GPU consumer: usar Q4_K_M (4,94 GB) en una RTX 4090 o 3090 de 24 GB permite ejecutar el modelo con contexto de 32K segun la tabla de hardware del autor, con un 89,56 % de acuerdo top-1 frente a BF16.
- Asistente conversacional local: Q5_K_M (5,80 GB) ofrece un 92,86 % de acuerdo top-1 en WikiText-2 y cabe en GPUs de 8-12 GB junto con contexto moderado, adecuado para chatbots de escritorio sin conexion.
- Evaluacion de calidad de cuantizacion: las metricas KL y top-1 publicadas permiten a un equipo elegir el rung optimo para su presupuesto de VRAM sin re-evaluar manualmente.
- Servicio de API compatible con endpoints: el tag endpoints_compatible facilita exponer el modelo cuantizado tras una API HTTP para integraciones ligeras.
- Procesamiento por lotes en estaciones de trabajo: Q8_0 (8,87 GB) en RTX 6000 Ada (48 GB) o H100 (80 GB) permite maxima fidelidad (97,03 % top-1 en WikiText-2) para tareas que exigen precision cercana al BF16.
- Experimentacion en Apple Silicon: Mac Studio M5 Max con 128 GB puede ejecutar Q8_0 con contexto de 32K, util para prototipado en local sin GPU dedicada.
- Fine-tuning o destilacion sobre el modelo base: usar la cuantizacion como referencia de inferencia para comparar salidas antes de entrenar adaptadores sobre el modelo BF16 original.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1) frente a la referencia BF16 en WikiText-2 y en prosa reservada. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,519240 | 74,15 % | 0,379258 | 72,79 % |
| Q3_K_M | 4,00 GB | 0,257491 | 82,72 % | 0,109553 | 84,65 % |
| IQ4_XS | 4,43 GB | 0,155124 | 87,53 % | 0,041407 | 90,78 % |
| Q4_K_S | 4,69 GB | 0,073664 | 89,44 % | 0,035161 | 91,00 % |
| Q4_K_M | 4,94 GB | 0,073503 | 89,56 % | 0,029003 | 91,90 % |
| Q5_K_M | 5,80 GB | 0,090813 | 92,86 % | 0,008531 | 95,71 % |
| Q6_K | 6,71 GB | 0,017088 | 95,61 % | 0,004124 | 96,75 % |
| Q8_0 | 8,87 GB | 0,017847 | 97,03 % | 0,001240 | 98,34 % |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3,10 GB (Q2_K) hasta 8,87 GB (Q8_0) solo para los pesos; anadir memoria para KV cache segun contexto.
- GPU recomendadas por el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU consumer: si; Q4_K_M (4,94 GB) y Q5_K_M (5,80 GB) caben en GPUs de 8-12 GB con contexto reducido; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp (principal, con `llama-cli -hf`), Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere soporte de despliegue via API.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Apple Silicon: Mac Studio M5 Max (128 GB) puede ejecutar Q8_0 con contexto de 32K.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de tareas del modelo base Granite 3.3 8B frente a alternativas, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-GGUF | 8,17 B | 32K (segun autor) | Apache 2.0 | GGUF (Q2_K a Q8_0) |
| ibm-granite/granite-3.3-8b-instruct | 8,17 B | No disponible | Apache 2.0 | Safetensors (BF16) |
| Alternativas de 7-8 B de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: Q2_K baja al 74,15 % de acuerdo top-1 en WikiText-2, por lo que no es recomendable para tareas sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion agresiva puede incrementarlo.
- No se documentan sesgos conocidos en la model card de esta cuantizacion; deben consultarse los del modelo base.
- Idiomas soportados no disponibles en la informacion proporcionada; no asumir cobertura multilingue sin verificar el modelo base.
- La longitud de contexto de 32K aparece en la tabla de hardware del autor, no en la model card del modelo base; conviene confirmarla en la fuente original.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de IBM por si anaden condiciones adicionales.
- El repositorio ocupa 42,5 GB; descargar solo el fichero de cuantizacion necesario, no el repo completo.
- Fecha de creacion del repositorio (2026-12-03) y actualizacion (2026-12-14) segun metadatos del Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
