# tjarvis91/Qwen3-4B-Instruct-2507-quanted

## Resumen

Qwen3-4B-Instruct-2507-quanted es una cuantizacion del modelo Qwen3-4B-Instruct-2507 de Alibaba Cloud, publicada por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador tjarvis91 en Hugging Face. El modelo base es un transformer denso de unos 4.020 millones de parametros (el campo de metadatos del Hub indica 301.523.328 parametros, dato que no coincide con la descripcion de la model card y conviene tratar con cautela). El modelo esta orientado a generacion de texto conversacional y el pack cuantizado ocupa 1,118 GiB frente a los 7,492 GiB de los pesos originales en BF16, lo que supone una compresion de 6,7x con 2,387 bits efectivos por peso.

La relevancia de esta ficha radica en que propone un formato de cuantizacion poco comun: LookAtMyQuant (LAMQ), que combina una transformada de Hadamard con cuantizacion trellis por filas. El objetivo es desplegar un modelo de 4.000 millones de parametros en entornos con poca VRAM o incluso en CPU, aunque los datos publicados por el propio autor indican un coste notable en latencia en CPU (72,679 s frente a 15,384 s de un Qwen3-1.7B Q4_K_S en llama.cpp).

No se trata de un modelo nuevo: las capacidades, el entrenamiento y el comportamiento funcional son los del Qwen3-4B-Instruct-2507 original. Las unicas diferencias son el formato de pesos y el requisito de usar un runtime compatible con LAMQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); pesos en formato LAMQ con transformada de Hadamard y trellis por filas |
| Parametros totales | 4.020 millones segun la model card; 301.523.328 segun metadatos del Hub (discrepancia no resuelta) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | LookAtMyQuant (LAMQ): Hadamard + row-trellis, 2,387 bits efectivos por peso, 1,118 GiB |
| Idiomas soportados | Ingles (declarado en la model card y en los tags del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetado (`model.safetensors`) con fichero de configuracion `lamq.json`; libreria `lookatmyquant` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.020 millones de parametros. La informacion proporcionada no detalla el numero de capas, dimensiones de atencion, cabezas, tipo de atencion ni el regimen de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO); esos datos corresponden a la ficha del modelo original de Qwen y no aparecen en la model card de esta cuantizacion.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion. El autor aplica la transformada de Hadamard a las matrices de pesos y despues cuantiza mediante trellis por filas, un esquema que codifica secuencias de pesos como caminos en una rejilla. El resultado son 1,118 GiB de pesos con 2,387 bits efectivos por peso, frente a 7,492 GiB en BF16, con una compresion de 6,7x. La model card reporta un RMSE medio de reconstruccion de matrices de 0,20466. No se menciona calibracion, datos de compensacion de precision ni fine-tuning posterior a la cuantizacion.

## Capacidades

Las capacidades equivalen a las del Qwen3-4B-Instruct-2507 sin cuantizar; la model card de esta cuantizacion no documenta otras especificas.

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones (modelo de la variante Instruct).
- Generacion de codigo y matematicas: capacidad propia del Qwen3-4B base, no verificada ni evaluada en la informacion disponible para esta version cuantizada.
- Tool calling y function calling: no documentado en la informacion proporcionada; depende del modelo base y del chat template del runtime.
- Uso en agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Modo de pensamiento extendido: la informacion disponible no confirma si esta variante Instruct-2507 lo mantiene ni si la cuantizacion afecta a etiquetas think; debe verificarse en el runtime.

## Casos de uso

- Despliegue en equipos con poca VRAM: el pack de pesos de 1,118 GiB permite cargar el modelo en GPUs consumer de 4-8 GB o en entornos integrados donde no cabria la version BF16 de 7,492 GiB.
- Pruebas de concepto y entornos de desarrollo en portatiles: util para levantar un chatbot local en ingles sin acceso a GPU dedicada, siempre que el runtime LAMQ este disponible.
- Evaluacion comparativa de metodos de cuantizacion: permite medir la perdida de calidad de LAMQ respecto a GGUF IQ4_XS (2,27 GB) o IQ3_M (2,00 GB) del mismo modelo base, publicados por el mismo autor.
- Integracion en investigacion sobre compresion extrema de LLM: con 2,387 bits por peso, sirve como punto de referencia para estudios de reconstruccion de matrices (RMSE 0,20466) y de latencia en CPU.
- Servidores de inferencia con restricciones de memoria: en escenarios donde el cuello de botella es el espacio de almacenamiento o la memoria total del nodo, el empaquetado reduce el footprint a 1,118 GiB, aunque el rendimiento dependera del soporte del runtime.
- Experimentos con llamadas a herramientas y pipelines conversacionales en ingles: si el runtime implementa correctamente el chat template del modelo base, puede usarse como motor de chat para prototipos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos medidos que aparece en la model card son de reconstruccion de pesos y de un estudio de latencia en CPU:

| Medicion | Resultado |
|---|---|
| Pesos BF16 originales | 7,492 GiB |
| Pesos LAMQ | 1,118 GiB |
| Compresion | 6,7x |
| Bits efectivos por peso | 2,387 |
| RMSE medio de reconstruccion de matrices | 0,20466 |
| Latencia en CPU frente a Qwen3-1.7B Q4_K_S (llama.cpp), mediana | 72,679 s vs 15,384 s (4,72x mas lento) |
| RSS pico en ese estudio | 9,223 GiB vs 2,009 GiB |
| Sonda de un solo token, RSS pico | 2,448 GiB |
| Sonda de un solo token, tiempo hasta el primer token | 87,010 s |
| Tamano del fichero de pesos | 1.200.402.152 bytes |

No se dispone de mediciones de throughput en GPU, latencia por token en vLLM ni resultados de calidad generados por el autor.

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 1,118 GiB (1.200.402.152 bytes). A esto hay que sumar la memoria de la cache KV, el overhead del runtime y el contexto elegido. La model card advierte de que la memoria depende de la longitud de contexto, la cache y el backend.
- GPU recomendadas: no se especifican en la informacion disponible. Con 1,118 GiB de pesos, el modelo cabe en GPUs consumer de 4 GB o superiores, aunque la falta de datos de rendimiento impide recomendar modelos concretos como RTX 4090, A100 o H100.
- GPU consumer: si, en principio el pack de pesos cabe en cualquier GPU con al menos 2 GB libres, incluida una RTX con 4 GB, siempre que el runtime LAMQ la soporte.
- CPU: es el escenario realmente medido por el autor. En el estudio comparativo, el archivo LAMQ resulto 4,72 veces mas lento que un Qwen3-1.7B Q4_K_S en llama.cpp y consumio 9,223 GiB de RSS pico frente a 2,009 GiB. La sonda de un solo token necesito 87,010 s hasta el primer token. Otro articulo del mismo autor, en el que se compara con un Qwen3-1.7B Q4_K_S GGUF en llama.cpp, arroja cifras en el mismo orden.
- Opciones de despliegue: la model card indica usar el `model.safetensors` empaquetado con `lamq.json` y un runtime compatible con LookAtMyQuant (repositorio `ShinMegamiBoson/lookatmyquant`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este formato. El autor publica ademas variantes GGUF del mismo modelo base (IQ4_XS de 2,27 GB e IQ3_M de 2,00 GB) para entornos con llama.cpp.
- Latencia y throughput: solo hay datos de CPU del estudio citado; no hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-quanted (esta ficha) | 4.020 M segun model card | LAMQ safetensors | 1,118 GiB | No disponible | Apache-2.0 | 2,387 bpw; requiere runtime LAMQ; solo ingles declarado |
| Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB (mismo autor) | 4.020 M | GGUF imatrix IQ4_XS | 2,27 GB | 16K en 8 GB segun la card | Apache-2.0 | Compatible con llama.cpp; compresion 3,55x |
| Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB (mismo autor) | 4.020 M | GGUF imatrix IQ3_M | 2,00 GB | No disponible | Apache-2.0 | Compresion 4,02x; orientado a 8 GB |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.020 M | Safetensors BF16 | 7,492 GiB | No disponible en la informacion | Apache-2.0 | Referencia sin cuantizar |
| Qwen3-1.7B Q4_K_S GGUF (usado como referencia en el estudio del autor) | Aprox. 1.700 M | GGUF Q4_K_S | No disponible | No disponible | Apache-2.0 | 4,72x mas rapido que el pack LAMQ en el estudio de CPU |

La comparativa muestra que, dentro del mismo modelo base, el pack LAMQ es el de menor tamano (1,118 GiB frente a 2,00 GB) pero carece de soporte en runtimes extendidos como llama.cpp y presenta cifras de latencia peores en CPU que una alternativa GGUF de menor tamano de parametros.

## Limitaciones y advertencias

- Soporte de runtime muy limitado: el modelo exige un runtime compatible con LookAtMyQuant; no esta documentado su funcionamiento en vLLM, llama.cpp, Ollama, TGI ni en servidores de inferencia estandar.
- Panfleto de rendimiento en CPU: el propio estudio del autor reporta 72,679 s de mediana frente a 15,384 s de un modelo mas pequeno en GGUF, y 87,010 s hasta el primer token en una sonda de un solo token. No es adecuado para uso interactivo en CPU.
- Discrepancia en el numero de parametros: la model card indica 4.020 millones y los metadatos del Hub indican 301.523.328; conviene verificar que el archivo cargado corresponde al modelo esperado.
- Idiomas: solo se declara ingles. No hay garantia de calidad en castellano.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas para esta version cuantizada; con 2,387 bits por peso y un RMSE de reconstruccion de 0,20466 es esperable una degradacion respecto a BF16, pero su magnitud no esta medida.
- Sin datos de benchmarks: no se han publicado resultados de MMLU, HumanEval, GSM8K ni de tareas de razonamiento o codigo para el modelo cuantizado.
- Contexto: la longitud de contexto soportada no aparece en la informacion proporcionada; la memoria adicional de cache KV debe considerarse al planificar el despliegue.
- Licencia: Apache-2.0 heredada del modelo base, por lo que el uso comercial esta permitido con las obligaciones de atribucion y avisos de licencia. La model card incluye el fichero LICENSE y exige mantener la atribucion a Qwen y a JE Horizon.
- Promocion cruzada: la model card incluye enlaces a productos de terceros (Pool Forge, Discord, Microsoft Store) que no forman parte del modelo y deben ignorarse en un contexto de evaluacion tecnica.
- Ultima actualizacion: 30 de diciembre de 2026; la publicacion es reciente (11 de diciembre de 2026) y cuenta con 304 descargas y 0 likes, por lo que hay poca validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Runtime LookAtMyQuant (GitHub): https://github.com/ShinMegamiBoson/lookatmyquant
- Estudio de latencia en CPU (JE Horizon): https://jehorizon.com/research/lookatmyquant-cpu/
- Informes de investigacion de JE Horizon: https://jehorizon.com/research/
- Resumen y citacion en GitHub: https://github.com/jarvist0254/research/tree/main/lookatmyquant-cpu
- Repositorio de investigacion adicional: https://github.com/jarvist0254/research
- Coleccion de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Variantes GGUF del mismo modelo base:
  - https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB
  - https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB
- Otras cuantizaciones LAMQ del mismo autor:
  - https://huggingface.co/tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted
  - https://huggingface.co/tjarvis91/Llama-3.2-1B-Instruct-quanted
- Otras publicaciones del autor referenciadas en la model card:
  - https://huggingface.co/tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB
  - https://huggingface.co/spaces/Qovaryx/poolforge
  - https://jehorizon.com/poolforge/
  - https://apps.microsoft.com/detail/9PD4M5KH2TQC
  - https://discord.gg/PtuHZDv5ju
