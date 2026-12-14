# Xylolabs/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Ornith-1.5-35B-A3B, desarrollado originalmente por Ornith Team (ornith-ai) y convertido a GGUF por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. Se trata de un modelo de generacion de texto con arquitectura de mezcla de expertos (MoE), con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B de su denominacion.

El modelo esta disenado para generacion de texto conversacional y soporta los idiomas ingles y coreano. La cuantizacion publicada es Q4_K_M, que ocupa 21,71 GB en un unico fichero e incluye el tokenizador original y la plantilla de chat. Segun la model card, el modelo soporta contextos de hasta 256K tokens en funcion del hardware disponible, aunque el ejemplo de ejecucion en llama-cli utiliza una ventana de 8192 tokens.

La relevancia de esta ficha radica en que es una de las pocas distribuciones GGUF del modelo Ornith-1.5, lo que permite ejecutarlo en hardware de consumo y estaciones de trabajo sin necesidad de GPUs de datacenter, manteniendo una fidelidad declarada de 87,63 % de top-1 y una divergencia KL media de 0,079160 respecto a la referencia BF16 en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer (inferido del sufijo A3B y del modelo base) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | aproximadamente 3B (segun sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | hasta 256K tokens segun hardware; 32K en RTX 4090/3090 con offload; 128K en RTX 5090 |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (un fichero por cuantizacion, con tokenizador y plantilla de chat incluidos) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no detalla la arquitectura interna del modelo base Ornith-1.5-35B-A3B. Por la denominacion (35B-A3B) y el tamano de pesos (34,66 mil millones de parametros totales), se trata de un modelo de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token, lo que explica que un fichero Q4_K_M de 21,71 GB pueda ejecutarse con velocidades propias de un modelo mucho menor en terminos de computo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. La model card cita el paper del modelo original, titulado "Ornith-1.5: From Self-Scaffolding to Self-Improvement", disponible en ornith.ai, que es la fuente recomendada para detalles de entrenamiento. La cuantizacion Q4_K_M se ha generado con imatrix (segun los tags del repositorio) y se ha validado frente a una referencia BF16 en Transformers, con una divergencia KL media de 0,079160 y un acuerdo top-1 del 87,63 % en una mezcla de texto en ingles y coreano.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del repositorio.
- Soporte de los idiomas ingles y coreano, con calidad de cuantizacion validada en ambos (KL de 0,080474 en ingles y 0,077846 en coreano).
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue como servicio.
- Ejecucion en llama.cpp mediante llama-cli y llama-server, con soporte de plantilla de chat via `--jinja`.
- Capacidad de razonamiento y generacion de codigo no confirmada en la informacion disponible; la model card no las menciona explicitamente.
- Soporte de tool calling / function calling no confirmado en la informacion disponible.
- Capacidades multimodales (vision, audio) no disponibles en este repositorio GGUF.

## Casos de uso

- Asistente conversacional autoalojado en ingles o coreano: el modelo puede gestionar dialogos multi-turno con una ventana de contexto de hasta 256K tokens en hardware de 48 GB o superior, lo que permite mantener historiales largos sin truncamiento.
- Despliegue en estaciones de trabajo con GPU de consumo: con una RTX 5090 (32 GB) se puede ejecutar el fichero Q4_K_M completo con 128K de contexto, adecuado para prototipos y entornos de desarrollo sin infraestructura de datacenter.
- Servicio de generacion de texto en produccion mediante llama-server: el binario expone una API compatible con OpenAI, lo que facilita la integracion en aplicaciones existentes con el flag `--jinja` para la plantilla de chat.
- Procesamiento de documentos largos en coreano: la validacion de cuantizacion en coreano (KL 0,077846, top-1 86,93 %) indica que el modelo mantiene fidelidad suficiente para tareas de resumen y extraccion sobre textos extensos en ese idioma.
- Ejecucion en hardware unificado (Mac Studio M5 Max/Ultra, DGX Spark): con 128 GB o mas de memoria unificada se puede cargar el modelo completo y aprovechar contextos de 256K, util para laboratorios de investigacion sin GPUs dedicadas.
- Offload parcial en GPUs de 24 GB: mediante `--n-cpu-moe 40` se mantienen los pesos de expertos en RAM del sistema y se conserva un contexto de 32K en una RTX 4090 o 3090, lo que permite experimentar con el modelo en equipos de gama alta de consumo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para investigadores que quieran comparar la fidelidad de esta cuantizacion frente a las de otros publicadores.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Q4_K_M (21,71 GB) |
|---|---|
| Divergencia KL media | 0,079160 |
| Acuerdo top-1 medio | 87,63 % |
| KL en ingles | 0,080474 |
| Top-1 en ingles | 88,32 % |
| KL en coreano | 0,077846 |
| Top-1 en coreano | 86,93 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,71 GB para el fichero Q4_K_M completo; con offload parcial en GPUs de 24 GB se mantienen los expertos en RAM del sistema.
- GPU recomendadas segun la model card:
  - RTX 4090 / RTX 3090 (24 GB): offload, contexto de 32K.
  - RTX 5090 (32 GB): modelo completo, contexto de 128K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): modelo completo, contexto de 256K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB): modelo completo, contexto de 256K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con offload y en RTX 5090 sin offload.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; soporte CUDA, Metal y CPU.
- Memoria unificada: Mac Studio M5 Max/Ultra (128-512 GB) y DGX Spark (128 GB) pueden cargar el modelo completo con contexto de 256K.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El repositorio incluye un fichero accuracy-by-size.csv con puntuaciones de otros publicadores, pero su contenido no se ha facilitado. Como referencia estructural, el modelo base Ornith-1.5-35B-A3B (BF16) seria el comparable directo, pero no se dispone de sus especificaciones completas ni de benchmarks de capacidad.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-GGUF (este) | 34,66B totales, ~3B activos | hasta 256K | MIT | GGUF Q4_K_M |
| Ornith-1.5-35B-A3B (base) | 34,66B totales, ~3B activos | no disponible | MIT | safetensors (presumiblemente) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se ha publicado la cuantizacion Q4_K_M; no hay versiones de mayor o menor precision en este repositorio, lo que limita el ajuste fino entre calidad y VRAM.
- La cuantizacion introduce una perdida de fidelidad medible: 12,37 % de desacuerdo top-1 medio respecto a BF16, con mayor perdida en coreano (13,07 %) que en ingles (11,68 %).
- El modelo solo declara soporte de ingles y coreano; el rendimiento en castellano u otros idiomas no esta validado y podria degradarse.
- No se han publicado benchmarks de capacidad (razonamiento, codigo, matematicas), por lo que no se puede evaluar su rendimiento real en tareas complejas a partir de la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; aplican las advertencias habituales de los modelos generativos.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia y las condiciones del modelo base original (ornith-ai/Ornith-1.5-35B-A3B) antes de desplegarlo en produccion.
- El contexto maximo depende del hardware: en RTX 4090/3090 con offload se reduce a 32K, muy por debajo de los 256K declarados para GPUs de mayor memoria.
- La plantilla de chat requiere el flag `--jinja` en llama.cpp; sin el, el formato de conversacion puede no aplicarse correctamente.
- El repositorio tiene 0 likes y 1815 descargas en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paper del modelo original (Ornith-1.5: From Self-Scaffolding to Self-Improvement): https://ornith.ai/ornith_1_5.html
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
