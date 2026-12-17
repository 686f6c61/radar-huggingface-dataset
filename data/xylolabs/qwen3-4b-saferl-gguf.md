# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen

Xylolabs/Qwen3-4B-SafeRL-GGUF es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen3-4B-SafeRL (commit `1b95ccb8`), desarrollado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 4.022.468.096 parametros (~4B) derivado de la familia Qwen3, con ajuste adicional mediante RL orientado a seguridad (SafeRL) por parte de Qwen.

El repositorio ofrece versiones cuantizadas desde Q2_K (1,67 GB) hasta Q8_0 (4,28 GB), lo que permite ejecutar el modelo en GPUs de consumo, portatiles con Apple Silicon y CPUs. La calibracion imatrix reduce la divergencia KL respecto a la referencia BF16, con una perdida de fidelidad medida y documentada por el autor para cada nivel de cuantizacion.

Su relevancia practica reside en que permite desplegar un modelo de 4B con contexto de hasta 32K en hardware modesto, manteniendo un 90-98 % de acuerdo top-1 con el modelo original segun la cuantizacion elegida, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun el modelo base) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (en Q8_0) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-4B-SafeRL (commit 1b95ccb8) |
| Metodo de calibracion | imatrix |
| Tamano del repo | 37,0 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-4B-SafeRL, un transformer denso de ~4B parametros de la familia Qwen3. El sufijo SafeRL indica que el modelo base ha pasado por un proceso de ajuste con aprendizaje por refuerzo orientado a seguridad, aunque la model card del repositorio cuantizado no detalla el dataset, el numero de tokens de entrenamiento ni la metodologia de RL empleada. No se dispone de informacion sobre si hubo RLHF, DPO u otras tecnicas concretas.

La aportacion tecnica del repositorio es la generacion de cuantizaciones GGUF calibradas con imatrix (importance matrix) para llama.cpp, con metricas de fidelidad publicadas frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out). El autor reporta divergencia KL media y acuerdo top-1 para cada nivel de cuantizacion, lo que permite elegir el compromiso entre tamano y calidad de forma informada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo inherentes al modelo base Qwen3-4B-SafeRL (no detallado en la model card del cuantizado).
- Ajuste orientado a seguridad en el modelo base (SafeRL).
- Ejecucion local con llama.cpp, incluida la descarga directa desde Hugging Face con `llama-cli -hf`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede gestionar dialogos multi-turno en equipos de sobremesa o portatiles gracias a las versiones Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB), que caben en GPUs de consumo y mantienen un 90-95 % de acuerdo top-1 con la referencia BF16.
- Despliegue en Apple Silicon: la model card indica que el Q8_0 (4,28 GB) cabe en Macs con Apple Silicon hasta 32K de contexto, adecuado para aplicaciones de escritorio que requieran maxima fidelidad sin GPU dedicada.
- Entornos con memoria muy limitada: la version Q2_K (1,67 GB) permite ejecutar el modelo en dispositivos con poca VRAM o RAM, aceptando una perdida de fidelidad notable (74,65 % de acuerdo top-1 en WikiText-2).
- Servicios de generacion de texto autoalojados: al ser compatible con llama.cpp y con endpoints, puede integrarse en servidores HTTP locales para tareas de resumen, redaccion o clasificacion sin depender de APIs externas.
- Prototipado e investigacion: la disponibilidad de ocho niveles de cuantizacion con metricas KL y top-1 publicadas facilita estudios de sensibilidad a la cuantizacion y comparativas de calidad frente al modelo BF16.
- Aplicaciones con requisitos de seguridad: al derivar de un modelo ajustado con SafeRL, es candidato para prototipos de asistentes donde se quiera reducir respuestas inseguras, siempre validando el comportamiento en el caso de uso concreto.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion (divergencia KL media y acuerdo top-1) frente a la referencia BF16 en WikiText-2 y en prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,435808 | 74,65 % | 0,465768 | 72,79 % |
| Q3_K_M | 2,08 GB | 0,149285 | 84,81 % | 0,157652 | 84,25 % |
| IQ4_XS | 2,27 GB | 0,058376 | 90,56 % | 0,056032 | 90,75 % |
| Q4_K_S | 2,38 GB | 0,052518 | 91,17 % | 0,053659 | 90,61 % |
| Q4_K_M | 2,50 GB | 0,046543 | 91,75 % | 0,046023 | 90,77 % |
| Q5_K_M | 2,89 GB | 0,015944 | 94,67 % | 0,017414 | 94,78 % |
| Q6_K | 3,31 GB | 0,005922 | 96,77 % | 0,007880 | 96,28 % |
| Q8_0 | 4,28 GB | 0,001609 | 98,18 % | 0,001653 | 98,11 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,7 GB (Q2_K) y ~4,3 GB (Q8_0) solo para los pesos; hay que anadir el espacio de la cache KV, que crece con el contexto (hasta 32K en Q8_0 segun el autor).
- GPU recomendadas: la model card indica que el Q8_0 cabe en GPUs de 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, A5000, A100, H100), aunque el margen es amplio para un modelo de este tamano.
- GPU de consumo: si, cabe en GPUs consumer con 8 GB o mas en cuantizaciones Q4_K_M o superiores; las versiones Q2_K y Q3_K_M pueden ejecutarse incluso en GPUs de 4-6 GB.
- Apple Silicon: soportado; el Q8_0 cabe en Macs con Apple Silicon hasta 32K de contexto.
- Opciones de despliegue: llama.cpp (comando de ejemplo `llama-cli -hf Xylolabs/Qwen3-4B-SafeRL-GGUF:Q4_K_M`), y en general cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores basados en llama.cpp). El tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-GGUF | ~4B | hasta 32K (Q8_0) | GGUF | Apache 2.0 | Cuantizaciones imatrix de Qwen3-4B-SafeRL, 8 niveles Q2_K-Q8_0 |
| Qwen/Qwen3-4B-SafeRL (base) | ~4B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo original en BF16; mayor huella de memoria |
| Otras cuantizaciones GGUF de Qwen3-4B | ~4B | segun runtime | GGUF | Apache 2.0 | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores con metricas verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-4B-SafeRL, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como todo modelo de 4B, el riesgo existe y debe mitigarse con validacion en produccion.
- Limitaciones de contexto o idioma: la model card solo menciona soporte hasta 32K en Q8_0; no se detallan los idiomas soportados ni el comportamiento en contextos largos con cuantizaciones agresivas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-SafeRL y de los terminos de Qwen.
- Caveat de cuantizacion: las versiones Q2_K y Q3_K_M pierden bastante fidelidad (72,79 % y 84,25 % de acuerdo top-1 en held-out); para produccion se recomienda Q4_K_M o superior.
- La model card no documenta el proceso SafeRL ni datos de entrenamiento, por lo que no se puede verificar el alcance real de las mejoras de seguridad.
- El repositorio ocupa 37,0 GB porque incluye todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de llama.cpp (runtime recomendado): no disponible en la informacion proporcionada.
