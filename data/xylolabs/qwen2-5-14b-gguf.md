# Xylolabs/Qwen2.5-14B-GGUF

## Resumen

Xylolabs/Qwen2.5-14B-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen2.5-14B, publicada por Xylolabs. El repositorio contiene un unico fichero, `Qwen2.5-14B-Q4_K_M.gguf`, de 8,988 GB, pensado para ejecutarse con llama.cpp en hardware de consumo y estaciones de trabajo. No se trata de un modelo nuevo, sino de una conversion de pesos del modelo denso de 14.770.033.664 parametros de Qwen, con licencia Apache 2.0 heredada del original.

La relevancia de esta ficha es practica: permite desplegar un modelo de 14B en una unica GPU de 24 GB (RTX 4090/3090) con una ventana de contexto de 32K, o hasta 128K en GPUs de 48 GB o mas, segun la tabla de recomendaciones del autor. El autor documenta la perdida de calidad frente a BF16 mediante divergencia KL y precision top-1 sobre WikiText-2 y un conjunto held-out, lo que facilita decidir si la cuantizacion Q4_K_M es aceptable para un caso concreto.

La model card es escueta en cuanto a arquitectura y entrenamiento: remite al release original de Qwen2.5-14B y no describe el proceso de entrenamiento. Los metadatos declaran idiomas en y ko, aunque el modelo base Qwen2.5 es multilingue; conviene tratar esa lista como la declarada por el autor de la cuantizacion y no como una restriccion real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-14B; no detallada en la model card) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K en 24 GB; hasta 128K en 48 GB o mas (segun tabla del autor) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado); la tabla de precision incluye referencias a Q8_0, Q6_K, Q5_K_M, Q3_K_M de llama.cpp |
| Idiomas soportados | en, ko (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 8,988 GB (`Qwen2.5-14B-Q4_K_M.gguf`) |
| Tamano del repositorio | 9,0 GB |
| Modelo base | Qwen/Qwen2.5-14B |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento; se limita a indicar que los pesos proceden de Qwen/Qwen2.5-14B y que se han convertido a GGUF y cuantizado. Por tanto, la arquitectura es la del modelo base de Qwen, un transformer denso de 14.770.033.664 parametros, y cualquier detalle sobre composicion del dataset, numero de tokens, RLHF o DPO debe consultarse en la documentacion del release original de Qwen2.5-14B, no en este repositorio.

La innovacion tecnica de esta publicacion es la cuantizacion y su evaluacion. El autor incluye una tabla de precision frente a BF16 con dos metricas: divergencia KL sobre WikiText-2 y sobre un conjunto held-out, y precision top-1 en ambos. Para Q4_K_M reporta KL de 0,055209 en WikiText-2 y 0,016457 en held-out, con top-1 de 91,363% y 94,147% respectivamente. La tabla permite comparar con Q8_0 (KL 0,001566; top-1 98,240%), Q6_K (KL 0,006503; top-1 96,725%), Q5_K_M (KL 0,016084; top-1 95,216%) y Q3_K_M (KL 0,168777; top-1 85,020%). El salto de calidad entre Q4_K_M y Q5_K_M es apreciable, lo que es relevante si el caso de uso es sensible a errores.

## Capacidades

- Generacion de texto autoregresiva, en modo continuacion de prefijo (`llama-completion` con `-no-cnv`).
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-14B.
- Generacion de codigo y matematicas, en la medida en que lo soporte el modelo base.
- Capacidades multilingues segun el modelo base; la model card solo declara en y ko.
- Conversacion: el tag `conversational` aparece en los metadatos, aunque el ejemplo de uso documentado es de continuacion de texto, no de chat con plantilla.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documentan en esta ficha tool calling, function calling, modo thinking, vision ni audio; deben verificarse en el modelo base.

## Casos de uso

- Prototipado local en estacion de trabajo: cargar el GGUF Q4_K_M en una RTX 4090 con 24 GB y 32K de contexto permite iterar sobre prompts y evaluar el modelo sin coste de API, usando llama.cpp.
- Generacion de texto por lotes en CPU/GPU mixta: el formato GGUF y el peso de 9 GB facilitan ejecutar continuaciones de documentos largos en servidores sin GPU dedicada, aceptando mayor latencia.
- Asistente de documentacion tecnica: con 32K de contexto en 24 GB se pueden pasar manuales o ficheros de referencia completos y generar resumenes o respuestas extractivas.
- Experimentacion academica con cuantizacion: la tabla de KL y top-1 del autor sirve como punto de partida para estudiar el impacto de Q4_K_M frente a Q8_0 en una tarea concreta antes de adoptar el modelo.
- Despliegue en hardware Apple Silicon: la tabla del autor incluye Mac Studio con memoria unificada de 128 GB o mas, lo que permite ejecutar el modelo con contexto de 128K en un equipo de sobremesa.
- Base para ajuste fino o evaluacion comparativa: al ser una cuantizacion del modelo base, sirve para comparar el comportamiento del base frente a variantes instruidas o ajustadas del mismo tamano.
- Filtrado y clasificacion de texto a gran escala: con 9 GB de pesos se puede replicar en varias instancias modestas y procesar volumen alto de documentos con contexto medio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo unico disponible son las metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 15,702 GB | 0,001566 | 98,240% | 0,000701 | 98,559% |
| llama.cpp Q6_K | 12,125 GB | 0,006503 | 96,725% | 0,002581 | 97,382% |
| llama.cpp Q5_K_M | 10,509 GB | 0,016084 | 95,216% | 0,005369 | 96,324% |
| Q4_K_M (este repo) | 8,988 GB | 0,055209 | 91,363% | 0,016457 | 94,147% |
| llama.cpp Q3_K_M | 7,339 GB | 0,168777 | 85,020% | 0,060055 | 88,608% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9 GB para los pesos en Q4_K_M; el consumo real depende del contexto y del backend. La tabla del autor asocia 24 GB a 32K de contexto y 48 GB o mas a 128K.
- GPU recomendadas segun el autor: RTX 4090 y RTX 3090 (24 GB) con 32K; RTX 5090 (32 GB) con 64K; RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con 128K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con contexto de 32K; en RTX 5090 con 64K.
- Memoria unificada: DGX Spark (128 GB) y Mac Studio M5 Max/Ultra (128-512 GB) con 128K de contexto.
- Opciones de despliegue: llama.cpp (build enlazado en la model card o posterior); el ejemplo documentado es `llama-completion -m Qwen2.5-14B-Q4_K_M.gguf -f prompt.txt -no-cnv`. No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-GGUF (Q4_K_M) | 14,77B | 32K-128K segun hardware | GGUF | Apache 2.0 | Cuantizacion unica Q4_K_M; KL 0,055 en WikiText-2 |
| Qwen/Qwen2.5-14B (BF16) | 14,77B | el del modelo base | safetensors | Apache 2.0 | Referencia de calidad; requiere ~30 GB en BF16 |
| llama.cpp Q5_K_M del mismo modelo | 14,77B | idem | GGUF | Apache 2.0 | 10,509 GB; KL 0,016; mejor fidelidad que Q4_K_M |
| llama.cpp Q3_K_M del mismo modelo | 14,77B | idem | GGUF | Apache 2.0 | 7,339 GB; KL 0,169; perdida notable de calidad |

No se dispone de datos de benchmarks de tarea para comparar con otros modelos de 14B; la comparativa se limita a tamano, formato, licencia y fidelidad de cuantizacion.

## Limitaciones y advertencias

- Solo se publica una cuantizacion, Q4_K_M; no hay Q5_K_M, Q6_K ni Q8_0 en este repositorio, aunque el autor las use como referencia en su tabla.
- La perdida de fidelidad de Q4_K_M es medible: top-1 del 91,363% en WikiText-2 frente al 98,240% de Q8_0. Para tareas sensibles a errores conviene valorar una cuantizacion mayor.
- La model card no documenta sesgos, riesgo de alucinacion ni evaluaciones de seguridad; deben asumirse los del modelo base Qwen2.5-14B.
- Los idiomas declarados son solo en y ko; el comportamiento en castellano no esta verificado en esta publicacion.
- El ejemplo de uso es de continuacion de texto (`-no-cnv`), no de chat; el tag `conversational` no viene acompanado de plantilla de chat documentada.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base; conviene revisar la licencia de Qwen/Qwen2.5-14B.
- El repositorio tiene 601 descargas y 0 likes en el momento de la consulta; es una publicacion de terceros, no oficial de Qwen.
- No se documentan requisitos de tool calling ni de agentes; no deben asumirse sin verificar en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Build de llama.cpp enlazado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia en el repositorio: https://huggingface.co/Xylolabs/Qwen2.5-14B-GGUF/blob/main/LICENSE
