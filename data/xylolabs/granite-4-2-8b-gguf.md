# Xylolabs/granite-4.2-8b-GGUF

## Resumen

`Xylolabs/granite-4.2-8b-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `ibm-granite/granite-4.2-8b` de IBM, preparadas específicamente para su uso con `llama.cpp`. El autor, Xylolabs, publica versiones calibradas con imatrix desde `Q2_K` hasta `Q8_0`, cubriendo un rango de tamanos de 3,41 GB a 9,35 GB, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta estaciones de trabajo con 24 GB de VRAM o Macs con Apple Silicon.

El modelo base cuenta con 8.791.592.960 parametros (aproximadamente 8,8 mil millones) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones significativas. La relevancia de esta publicacion radica en que ofrece cuantizaciones con metricas de fidelidad publicadas (divergencia KL y acuerdo top-1 frente a la referencia BF16), algo poco habitual en repositorios GGUF de terceros, y con soporte declarado de hasta 32K tokens de contexto en configuraciones de 24 GB o superiores.

El repositorio acumula mas de 10.000 descargas, lo que indica una adopcion considerable dentro de la comunidad de usuarios de `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun la familia Granite de IBM) |
| Parametros totales | 8.791.592.960 (~8,8B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | hasta 32K tokens (segun la seccion Hardware de la model card, con Q8_0 en 24 GB+) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | ibm-granite/granite-4.2-8b (revision a7042144) |
| Tamano del repo | 78,3 GB (todas las cuantizaciones) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible corresponde exclusivamente a la cuantizacion, no al entrenamiento del modelo base. El repositorio indica que se trata de cuantizaciones GGUF calibradas con imatrix del modelo `ibm-granite/granite-4.2-8b` (revision `a7042144`), generadas para `llama.cpp`. La calibracion con imatrix (importance matrix) es una tecnica que ajusta la cuantizacion por capas segun la importancia de los pesos, medida sobre un corpus de calibracion, lo que reduce la perdida de calidad respecto a cuantizaciones sin calibracion.

Las metricas de fidelidad publicadas comparan cada cuantizacion frente a una referencia BF16 en GGUF sobre WikiText-2 y prosa reservada (held-out). Los datos detallados de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Granite 4.2 de IBM, aunque no se detallan en la model card de la cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados en los metadatos).
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia gestionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: la cuantizacion Q8_0 (9,35 GB) permite ejecutar el modelo con hasta 32K tokens de contexto en GPUs como la RTX 4090 o A5000, manteniendo un 97,44% de acuerdo top-1 con la referencia BF16 en WikiText-2.
- Ejecucion en Macs con Apple Silicon: las cuantizaciones Q4_K_M (5,35 GB) y Q5_K_M (6,25 GB) son adecuadas para portatiles y equipos de sobremesa con memoria unificada de 16-32 GB, ofreciendo un equilibrio entre calidad (89,21% y 92,88% de top-1 respectivamente) y consumo de memoria.
- Servidores de inferencia con multiples instancias: la cuantizacion Q4_K_S (5,09 GB) permite alojar varias instancias en una sola GPU de 24-48 GB, util para servir peticiones concurrentes de generacion de texto en produccion.
- Entornos con VRAM limitada (8-12 GB): Q3_K_M (4,35 GB) y Q2_K (3,41 GB) permiten ejecutar el modelo en GPUs de consumo como la RTX 3060 o RTX 4060, con una perdida de calidad medible (82,00% y 72,28% de top-1 en WikiText-2) que puede ser aceptable para tareas de baja exigencia como clasificacion o resumenes cortos.
- Integracion en pipelines de `llama.cpp`: el formato GGUF y la disponibilidad de todas las cuantizaciones facilitan la seleccion automatica del nivel de cuantizacion segun la memoria disponible del entorno de despliegue.
- Prototipado y evaluacion de modelos: las metricas de divergencia KL publicadas permiten a investigadores estimar el impacto de la cuantizacion en la calidad del modelo antes de desplegarlo, sin necesidad de ejecutar evaluaciones propias.
- Aplicaciones conversacionales de contexto medio: el tag `conversational` y el soporte de hasta 32K tokens lo hacen apto para asistentes con historial de conversacion extenso, siempre que el hardware lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,41 GB | 0,528974 | 72,28% | 0,646606 | 68,00% |
| Q3_K_M | 4,35 GB | 0,248784 | 82,00% | 0,238110 | 81,22% |
| IQ4_XS | 4,82 GB | 0,119851 | 87,97% | 0,097859 | 87,69% |
| Q4_K_S | 5,09 GB | 0,111676 | 88,14% | 0,090314 | 88,72% |
| Q4_K_M | 5,35 GB | 0,097330 | 89,21% | 0,073322 | 89,34% |
| Q5_K_M | 6,25 GB | 0,050171 | 92,88% | 0,031393 | 93,10% |
| Q6_K | 7,22 GB | 0,023382 | 95,43% | 0,013117 | 95,47% |
| Q8_0 | 9,35 GB | 0,011274 | 97,44% | 0,003813 | 97,56% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,41 GB (Q2_K) y 9,35 GB (Q8_0) solo para los pesos; hay que anadir la memoria de la cache KV, que crece con la longitud de contexto. La model card indica que Q8_0 cabe en 24 GB o mas con hasta 32K de contexto.
- GPU recomendadas: RTX 4090, A5000, A6000, L40S o superiores para Q8_0 con contexto largo; RTX 3060/4060 (8-12 GB) para Q2_K y Q3_K_M; GPUs de 16 GB para Q4_K_M y Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en el rango de 8-12 GB para cuantizaciones Q2_K a Q4_K_S; en 16-24 GB para Q4_K_M hasta Q8_0.
- Apple Silicon: la model card menciona compatibilidad con Macs con Apple Silicon hasta 32K de contexto con Q8_0, lo que implica equipos con al menos 24-32 GB de memoria unificada.
- Opciones de despliegue: `llama.cpp` (comando `llama-cli -hf Xylolabs/granite-4.2-8b-GGUF:Q4_K_M`), y por compatibilidad GGUF, herramientas derivadas como Ollama, LM Studio o servidores basados en llama.cpp. El tag `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-GGUF | ~8,8B | hasta 32K (Q8_0 en 24 GB+) | Apache 2.0 | GGUF (Q2_K a Q8_0) | Cuantizaciones calibradas con imatrix y metricas KL publicadas |
| ibm-granite/granite-4.2-8b | ~8,8B | no disponible | Apache 2.0 | safetensors (modelo base) | Modelo original de IBM; requiere cuantizacion propia para llama.cpp |
| Alternativas GGUF de ~8B (p. ej. Llama 3.1 8B, Qwen 2.5 7B) | 7-8B | 128K en algunos casos | licencias variables (Llama Community, Apache 2.0) | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion, los sesgos del modelo base se mantienen.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una caracteristica comun de los modelos de lenguaje de este tamano.
- Limitaciones de contexto o idioma: los idiomas soportados no estan listados; el contexto maximo de 32K esta condicionado al hardware (la model card lo vincula a Q8_0 en 24 GB+).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M presentan una perdida de calidad notable (72,28% y 82,00% de acuerdo top-1 en WikiText-2), por lo que no se recomiendan para tareas sensibles a la precision; para produccion se sugiere Q4_K_M o superior. El repositorio ocupa 78,3 GB en total, por lo que conviene descargar solo la cuantizacion necesaria. La model card no detalla el metodo de calibracion imatrix (corpus, numero de muestras) ni la configuracion exacta de la referencia BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- `llama.cpp`: no se proporciona enlace en la informacion disponible
