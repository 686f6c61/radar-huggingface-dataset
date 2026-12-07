# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NVIDIA, con 30 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. La arquitectura combina capas Mamba-2 con capas de atencion, una hibridacion que busca reducir el coste computacional en secuencias largas manteniendo la calidad de un transformer clasico. Esta ficha cubre la version cuantizada en GGUF Q4_K_M publicada por Xylolabs, pensada para su ejecucion en llama.cpp.

El modelo base se distribuye en BF16 bajo licencia OpenMDW-1.1, y esta variante GGUF aplica cuantizacion de 4 bits con matriz de importancia (imatrix) para conservar la fidelidad respecto al original. El resultado es un unico fichero de 25,266 GB que cabe en GPUs de consumo de 32 GB (RTX 5090) o, con offload parcial de expertos a CPU, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo MoE de 30B con contexto de hasta 32K tokens en hardware asequible, manteniendo una divergencia KL media de 0,009 frente a los pesos BF16. Esta dirigido a desarrolladores que necesitan inferencia privada, sin dependencia de API, con un equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con capas Mamba-2 y atencion |
| Parametros totales | 32.913.266.240 (~30B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del autor de la cuantizacion) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo); incluye fichero imatrix |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (fichero unico de 25,266 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE que combina capas Mamba-2 (modelo de espacio de estados) con capas de atencion, segun la tabla de resumen del modelo base. Esta hibridacion permite procesar secuencias largas con coste sublineal en la parte SSM, mientras que las capas de atencion preservan la capacidad de recuperacion exacta de informacion. Con 30B parametros totales y solo 3B activos por token, el coste de inferencia se aproxima al de un modelo denso de 3B en terminos de FLOPs, aunque requiere mantener en memoria todos los pesos.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card del autor de la cuantizacion no incluye esa informacion y la seccion del modelo base aparece truncada. Tampoco se documentan innovaciones adicionales como decodificacion especulativa. El proceso de cuantizacion si esta detallado: Q4_K_M con imatrix, calibrado contra los pesos GGUF BF16 y evaluado con WikiText-2, con una divergencia KL media de 0,006790 y un acuerdo top-1 del 96,598 % en la evaluacion principal.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat original preservada en el GGUF.
- Razonamiento y respuesta a instrucciones en ingles y coreano.
- Procesamiento de contexto largo de hasta 32K tokens, favorecido por la componente Mamba-2.
- Compatibilidad con endpoints y con el ecosistema llama.cpp mediante `--jinja` para aplicar la plantilla de chat.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local: el modelo gestiona dialogos multi-turno con hasta 32K tokens de contexto, adecuado para despliegues en estaciones de trabajo con RTX 5090 donde la privacidad de los datos es requisito.
- Procesamiento de documentos largos en ingles o coreano: informes, contratos o transcripciones que requieren comprension global sin truncar, aprovechando la ventana de 32K y la eficiencia de Mamba-2 en secuencias extensas.
- Generacion de texto en pipelines editoriales: redaccion asistida y resumen de contenido en entornos con GPU unica, sin coste por token de API.
- Despliegue en hardware de consumo con offload: usando `--n-cpu-moe 52` en llama-server, el modelo corre en GPUs de 24 GB offloadando expertos a CPU, util para prototipado en equipos de desarrollo estandar.
- Servicio de inferencia interno: con llama-server y contexto de 32K, se puede exponer un endpoint compatible con la API de chat para equipos que no pueden enviar datos a servicios cloud.
- Experimentacion e investigacion: al ser un GGUF cuantizado con imatrix y metricas de fidelidad publicadas, sirve para estudiar el impacto de la cuantizacion en modelos MoE hibridos Mamba-2.
- Aplicaciones en coreano: traduccion y generacion de contenido para ese idioma, uno de los dos soportados explicitamente.

## Benchmarks y rendimiento

La informacion disponible incluye unicamente metricas de fidelidad de la cuantizacion frente a los pesos BF16, evaluadas con WikiText-2 en llama.cpp. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Xylolabs Q4_K_M |
|---|---|
| Tamano | 25,266 GB |
| WikiText-2 KL (media) | 0,006790 |
| WikiText-2 top-1 | 96,598 % |
| Held-out KL | 0,011575 |
| Held-out top-1 | 95,618 % |

## Requisitos de hardware

- VRAM para inferencia: 25,3 GB solo para los pesos en Q4_K_M; anadir memoria para KV cache segun contexto (32K tokens requiere margen adicional).
- GPU de 32 GB: RTX 5090, ejecucion completa del fichero Q4_K_M con contexto de 32K.
- GPU de 24 GB: RTX 4090 o RTX 3090, requiere offload de expertos a CPU (`--n-cpu-moe 52`).
- GPU profesionales: RTX 6000 Ada (48 GB), H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) segun la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB).
- Despliegue: llama.cpp (version cd959ba o posterior) con `llama-cli` o `llama-server`; no se documentan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de capacidad ni de especificaciones de modelos alternativos que permitan una comparativa rigurosa. La model card menciona "rivals" en el fichero BENCHMARKS.md, pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B (esta ficha) | 30B (3B activos) | 32K | OpenMDW-1.1 | GGUF Q4_K_M |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; cabe esperar los sesgos presentes en los datos de entrenamiento del modelo base, no detallados.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de veracidad; como todo modelo generativo, puede producir contenido incorrecto con apariencia de verosimilitud.
- Contexto: la ventana de 32K es la indicada por el autor de la cuantizacion para esta configuracion; superarla puede degradar la calidad o exceder la memoria.
- Cuantizacion: Q4_K_M introduce una divergencia medible frente a BF16 (KL media de 0,009); para tareas sensibles a la precision puede ser preferible el modelo base en BF16.
- Licencia: OpenMDW-1.1; es necesario revisar los terminos del fichero LICENSE y el NOTICE de atribucion antes de un uso comercial.
- Produccion: la informacion disponible no documenta soporte de tool calling ni modo de razonamiento, lo que limita su uso en pipelines de agentes sin validacion adicional.
- Fecha: los metadatos del repositorio indican creacion en noviembre de 2026 y actualizacion en diciembre de 2026; verificar la version de llama.cpp requerida (cd959ba o posterior) antes del despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Model card del modelo base (version fijada): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/blob/a9904d24bcc1d289a1950fa9d2b978c47cf903b9/README.md
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Chat en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- llama.cpp (version requerida): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
