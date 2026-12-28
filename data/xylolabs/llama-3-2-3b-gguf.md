# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Xylolabs/Llama-3.2-3B-GGUF es una colección de cuantizaciones GGUF del modelo meta-llama/Llama-3.2-3B, generadas por Xylolabs y calibradas con imatrix para su uso con llama.cpp. El paquete cubre un rango amplio de cuantizaciones que va desde IQ1_S (0,87 GB) hasta Q8_0 (3,42 GB), ofreciendo al usuario distintos equilibrios entre tamaño en disco, memoria necesaria y fidelidad respecto al modelo original en BF16.

El modelo subyacente es Llama 3.2 3B, un transformer denso con 3.212.749.888 parámetros (según los metadatos del Hub), publicado por Meta bajo la licencia Llama 3.2 Community License. La relevancia práctica de esta conversión reside en que permite ejecutar un modelo de 3B en GPUs de consumo, portátiles o incluso entornos con poca memoria, con cuantizaciones de menos de 1 GB para escenarios extremos y opciones de alta fidelidad de 2 a 3,4 GB.

La ficha resulta útil ahora, a finales de 2026, porque la cuantización GGUF sigue siendo el formato estándar para inferencia local en llama.cpp y derivados (Ollama, LM Studio, text-generation-webui), y esta colección ofrece métricas objetivas de degradación (KL divergence y top-1 agreement) por cada nivel de cuantización, lo que permite elegir la variante con criterio técnico en lugar de a ciegas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama 3.2 3B); formato GGUF cuantizado para llama.cpp |
| Parametros totales | 3.212.749.888 (~3,21B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card cita un ejemplo de 32K en la seccion de hardware) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (safetensors solo como base original de Meta antes de la conversion) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: convierte a GGUF los pesos de meta-llama/Llama-3.2-3B (commit `13afe512`) y los cuantiza con calibracion mediante imatrix. El modelo base es un transformer denso de la familia Llama 3.2 de 3B parametros. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original de Meta, ni si hubo RLHF, DPO u otras fases de alineamiento; esos datos corresponden a la model card oficial de Meta, no a esta conversión.

La contribucion tecnica destacable de esta publicacion es el uso de imatrix para calibrar las cuantizaciones de baja precision (especialmente las familias IQ), lo que reduce la divergencia respecto al modelo en BF16 en cuantizaciones muy agresivas. La propia model card aporta una recomendacion concreta: usar IQ3_XXS (1,35 GB) en lugar de Q2_K, porque ocupa lo mismo y queda mucho mas cerca del original. Tambien se incluye un aviso de que el repositorio usa el formato GGUF compatible con llama.cpp y agentes que lo consuman via `llama-cli -hf`.

## Capacidades

- Generacion de texto autoregresiva en castellano y otros idiomas, segun las capacidades del modelo base Llama 3.2 3B (los idiomas concretos no se detallan en esta publicacion).
- Razonamiento general y respuesta a preguntas, heredado del modelo base 3B.
- Generacion y comprension de codigo basica, limitada por el tamaño de 3B parametros.
- Matemáticas basicas y tareas de sentido comun, sin garantias de exactitud comparables a modelos mayores.
- Soporte de tool calling y function calling a traves del prompt template de Llama 3.2, segun el modelo base (no se documenta de forma especifica en esta model card).
- Uso en pipelines de agentes: la model card sugiere un prompt para que un agente de codigo ejecute el modelo en llama.cpp.
- No se documentan capacidades especiales como thinking mode, vision ni audio en esta publicacion.

## Casos de uso

- Inferencia local en portatiles y equipos sin GPU dedicada: con cuantizaciones IQ1_S a IQ2_M (0,87–1,23 GB) el modelo cabe en RAM de cualquier portatil moderno, y se ejecuta con llama.cpp en CPU con latencia aceptable para generacion de texto asistencial.
- Prototipado rapido de aplicaciones de chat: usar Q4_K_M (2,02 GB) como equilibrio por defecto, con KL de 0,024 y top-1 del 92,65% en WikiText-2, suficiente para pruebas de prompt antes de escalar a modelos mayores.
- Generacion de codigo asistida en el editor: variantes Q5_K_M o Q6_K (2,32–2,64 GB) conservan mas del 94-96% de top-1, aptas para autocompletado y explicacion de fragmentos en un IDE con plugin llama.cpp.
- Agentes que ejecutan el modelo via `llama-cli -hf Xylolabs/Llama-3.2-3B-GGUF:Q4_K_M`: la propia model card sugiere este flujo, util para evaluar el modelo desde un agente de codigo sin descargar manualmente los ficheros.
- Despliegue en servidores de bajo coste: Q8_0 (3,42 GB) permite servir el modelo con contexto de 32K en una GPU de 12 GB, segun la model card, lo que encaja en instancias con A10G o RTX 3060 12 GB.
- Evaluacion e investigacion sobre cuantizacion: las tablas de KL divergence y top-1 agreement permiten estudiar el impacto de cada nivel de cuantizacion sobre la calidad, util en trabajos academicos sobre compresion de modelos.
- Escenarios edge o embebidos con restricciones de almacenamiento: IQ3_XXS (1,35 GB) ofrece un punto dulce recomendado por el autor para entornos con poca memoria.

## Benchmarks y rendimiento

La model card no presenta resultados en benchmarks clasicos como MMLU, HumanEval o GSM8K. En su lugar incluye una tabla de fidelidad respecto al GGUF de BF16 (KL divergence media y top-1 token agreement en WikiText-2 y prose reservada) por cada cuantizacion. Se transcribe a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 0,87 GB | 2,741080 | 31,03% | 3,173909 | 20,81% |
| IQ1_M | 0,92 GB | 1,887716 | 44,17% | 2,159744 | 34,23% |
| IQ2_XXS | 1,02 GB | 0,967640 | 58,03% | 1,316207 | 46,84% |
| IQ2_XS | 1,10 GB | 0,652527 | 64,78% | 0,878781 | 56,47% |
| IQ2_S | 1,15 GB | 0,478012 | 69,15% | 0,611258 | 62,79% |
| IQ2_M | 1,23 GB | 0,335126 | 73,38% | 0,419703 | 68,27% |
| IQ3_XXS | 1,35 GB | 0,203356 | 79,40% | 0,249075 | 75,44% |
| Q2_K | 1,36 GB | 0,345659 | 73,42% | 0,450136 | 67,64% |
| IQ3_S | 1,54 GB | 0,108809 | 84,49% | 0,131720 | 81,35% |
| IQ3_M | 1,60 GB | 0,083515 | 86,53% | 0,093896 | 83,92% |
| Q3_K_M | 1,69 GB | 0,070606 | 87,19% | 0,077884 | 85,46% |
| IQ4_XS | 1,83 GB | 0,031852 | 91,07% | 0,035228 | 90,12% |
| IQ4_NL | 1,92 GB | 0,031040 | 91,25% | 0,034146 | 90,51% |
| Q4_K_S | 1,93 GB | 0,027127 | 92,01% | 0,030037 | 90,61% |
| Q4_K_M | 2,02 GB | 0,024528 | 92,65% | 0,025705 | 91,30% |
| Q5_K_M | 2,32 GB | 0,009271 | 95,47% | 0,009340 | 94,67% |
| Q6_K | 2,64 GB | 0,004323 | 96,89% | 0,004459 | 96,25% |
| Q8_0 | 3,42 GB | 0,000677 | 98,68% | 0,000849 | 98,21% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: proporcional al tamaño de la cuantizacion, con overhead por contexto y cache KV. Q4_K_M (2,02 GB de pesos) puede ejecutarse en GPUs de 4–6 GB con contexto moderado; Q8_0 (3,42 GB) cabe en una GPU de 12 GB con 32K de contexto, segun la model card.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y A10G para Q8_0 con contexto largo; GPUs de 4–8 GB para Q4_K_M/Q5_K_M. En CPU, cualquier equipo con 4–8 GB de RAM libre puede ejecutar variantes IQ2 a Q4.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas para Q4_K_M y con 12 GB o mas para Q8_0. Las cuantizaciones IQ1 a IQ3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), LM Studio, text-generation-webui y cualquier runtime compatible con GGUF (kobold.cpp, etc.). Tambien compatible con endpoints Hub (`endpoints_compatible` en los tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia general no verificada, un 3B cuantizado a Q4_K_M en RTX 4090 suele superar varias decenas de tokens por segundo, pero no hay mediciones publicadas en esta model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-GGUF (esta publicacion) | 3,21B | No especificado (ejemplo 32K en la card) | Llama 3.2 Community License | GGUF en HF, 29.789 descargas, 0 likes | Coleccion completa IQ1_S a Q8_0 con metricas KL/top-1 |
| meta-llama/Llama-3.2-3B (original) | 3,21B | No especificado aqui | Llama 3.2 Community License | safetensors en HF (pesos BF16) | Requiere ~6–7 GB en BF16; sin cuantizar |
| bartowski/Llama-3.2-3B-Instruct-GGUF (referencia de mercado) | 3,21B | No especificado aqui | Llama 3.2 Community License | GGUF en HF | Variante Instruct de otro cuantizador; sin metricas KL publicadas comparables |
| Llama-3.2-1B (misma familia) | 1,24B | No especificado aqui | Llama 3.2 Community License | safetensors y GGUF disponibles | Menor calidad pero menor huella; alternativa si el hardware es muy limitado |

No se dispone de datos de benchmarks de tareas (MMLU, HumanEval) que permitan comparar rendimiento entre estas opciones dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base Llama 3.2 3B de Meta; no se documentan en esta publicacion.
- Riesgo de alucinacion: propio de un modelo de 3B; especialmente sensible en tareas de conocimiento factual y razonamiento multietapa. Las cuantizaciones IQ1 e IQ2 amplifican la degradacion (top-1 inferior al 70% por debajo de IQ2_M), por lo que no son recomendables para tareas de precision.
- Limitaciones de contexto o idioma: los idiomas soportados no se detallan; la ventana de contexto no se especifica de forma explicita, aunque la card menciona un ejemplo con 32K en Q8_0. Se recomienda verificar el limite real antes de usarlo en produccion con contextos largos.
- Restricciones de licencia: Llama 3.2 Community License, con Acceptable Use Policy en `USE_POLICY.md`. Existen condiciones especificas para uso comercial a partir de ciertos umbrales de usuarios mensuales; conviene revisar la licencia completa antes de desplegar en producto.
- Caveats para produccion: el repo pesa 29,9 GB porque aloja todas las cuantizaciones; hay que descargar solo la variante necesaria. Las variantes IQ1_S (0,87 GB) tienen top-1 del 31% en WikiText-2, por lo que su uso en produccion es desaconsejado salvo para pruebas de concepto extremas. El modelo es base (no instruct) segun los metadatos de la publicacion, por lo que no esta alineado para seguir instrucciones sin prompt template adicional.
- La cuantizacion imatrix puede introducir diferencias sutiles en lenguas distintas al ingles, no evaluadas en la tabla de fidelidad (WikiText-2 y prose en ingles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/llama-3.2-3b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (referenciado en los assets de la card): https://github.com/XylolabsInc/tensix-bfp-gptq
