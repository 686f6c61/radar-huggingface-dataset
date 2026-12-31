# Xylolabs/granite-4.2-8b-NVFP4

## Resumen

`Xylolabs/granite-4.2-8b-NVFP4` es una cuantizacion en formato NVFP4 (4 bits) del modelo `ibm-granite/granite-4.2-8b`, un transformer denso decoder-only de 8.000 millones de parametros desarrollado por el equipo Granite de IBM. La cuantizacion la publica Xylolabs y reduce el peso de los 280 niveles de atencion y MLP a 4 bits, manteniendo embeddings y capa de salida en BF16, con un tamano de repositorio de 6,1 GB frente a los aproximadamente 16 GB del modelo en BF16.

El modelo base pertenece a la generacion Granite 4.2, publicada el 25 de agosto de 2026, que introduce razonamiento nativo mediante etiquetas think y modos de pensamiento configurables (completo, sin pensamiento y de bajo esfuerzo). Esta pensado para razonamiento, generacion de codigo, tool calling y flujos agenticos, con soporte nativo de 128K tokens de contexto y extension a 512K.

La relevancia de esta variante cuantizada reside en que permite servir un modelo de 8B con contexto de 32K en una GPU de 16 GB, algo imposible con los pesos en BF16. La model card reporta una divergencia KL media de 0,06656 y una concordancia top-1 del 90,32% frente al original en BF16, con perplejidad en WikiText-2 de 25,03 frente a 24,68 del BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (GraniteForCausalLM) |
| Parametros totales | 8B (modelo base; recuento sin verificar en el repo cuantizado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128K nativo, extension a 512K en el modelo base |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos de 4 bits, activaciones de 16 bits) via modelopt; embeddings y capa de salida en BF16 |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino (otros pueden funcionar sin haber sido probados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso decoder-only de 8B parametros, derivado de `Granite-4.1-8B-Base`. La generacion 4.2 anade razonamiento nativo mediante cadena de pensamiento en etiquetas think, con tres modos de esfuerzo (completo por defecto, sin pensamiento y bajo esfuerzo) que permiten ajustar profundidad frente a latencia por consulta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de Xylolabs aplica NVFP4 a los 280 niveles de atencion y MLP, dejando embeddings y capa de salida en BF16. La model card indica que se probo tambien una variante con activaciones de 4 bits, pero su perplejidad empeoraba (25,88 en WikiText-2 y 9,04 en held-out frente a 25,03 y 8,82 de la version W4A16), por lo que se publican solo los pesos W4A16. La cuantizacion se sirve con el backend `modelopt_fp4` de vLLM.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento nativa (etiquetas think) y modos de pensamiento completo, sin pensamiento y de bajo esfuerzo.
- Generacion de codigo y resolucion de problemas matematicos y de logica multi-paso.
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Capacidades multilingues en 12 idiomas probados, incluido el espanol.
- Conversacion multi-turno con ventana de contexto de 128K tokens (hasta 512K con extension).
- Integracion con vLLM mediante cuantizacion NVFP4 para inferencia acelerada en GPUs NVIDIA.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, suficiente para incorporar historial de cliente, politicas y documentacion en el mismo prompt, y responder en cualquiera de los 12 idiomas soportados, incluido el espanol.
- Generacion de codigo en produccion: con tool calling nativo, puede integrarse en pipelines de CI/CD para generar tests, revisar cambios o invocar herramientas externas, y su modo de bajo esfuerzo reduce latencia en tareas sencillas.
- Agentes autonomos multi-paso: la cadena de pensamiento nativa y el soporte de function calling permiten construir agentes que planifican, invocan APIs y verifican resultados intermedios antes de dar una respuesta final.
- Razonamiento matematico y analisis de documentos largos: el contexto de 128K y el modo de pensamiento completo son adecuados para resolver problemas con enunciados extensos, estados financieros o informes tecnicos.
- Asistente de codigo en IDE o terminal: el modelo cuantizado cabe en una GPU de 16 GB, lo que permite desplegarlo en estaciones de trabajo locales con vLLM y servir peticiones de autocompletado y explicacion de codigo.
- Extraccion estructurada y clasificacion sobre corpus multilingues: al soportar 12 idiomas probados y tool calling, puede usarse para poblar bases de datos a partir de documentos en varios idiomas devolviendo JSON mediante llamadas a funciones.
- Despliegue en hardware de borde o estaciones con DGX Spark: la model card indica que el modelo arranca en vLLM 0.34.0 en una unica NVIDIA DGX Spark, lo que lo hace viable para entornos con recursos limitados.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta metricas de fidelidad frente al modelo en BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K no estan disponibles en la informacion proporcionada).

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 6,13 GB | no disponible |
| WikiText-2 KL | 0,07828 | referencia |
| Chat KL | 0,05617 | referencia |
| Held-out KL | 0,06523 | referencia |
| Mean KL | 0,06656 | referencia |
| Top-1 agreement | 90,32% | referencia |
| Perplejidad WikiText-2 (vLLM, DGX Spark) | 25,03 | 24,68 |
| Perplejidad held-out (vLLM, DGX Spark) | 8,82 | 8,78 |

Las metricas KL se calcularon sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens. Las perplejidades se midieron sobre 16 ventanas de 512 tokens por texto en vLLM 0.35.0rc1.dev1031. La variante con activaciones de 4 bits obtuvo perplejidades de 25,88 y 9,04, peores que la version W4A16 publicada.

## Requisitos de hardware

- Los pesos ocupan 6,1 GB; la cache KV para un contexto de 32K requiere 5,4 GB adicionales. Sumando los buffers de vLLM, la model card recomienda planificar para una GPU de 16 GB.
- Probado en una NVIDIA DGX Spark con vLLM 0.34.0 y el backend `modelopt_fp4`.
- Cabe en GPUs de consumo con 16 GB o mas de VRAM, como RTX 4080, RTX 4090, RTX 5080 o RTX 5090.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (unico backend documentado en la model card). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que las activaciones de 4 bits pueden ser mas rapidas en GPUs Blackwell, pero no se comparo la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-NVFP4 | 8B | 128K (512K con extension) | NVFP4 (W4A16), 6,13 GB | Apache 2.0 | Cuantizacion para vLLM; KL medio 0,06656 y top-1 90,32% frente a BF16 |
| ibm-granite/granite-4.2-8b | 8B | 128K (512K con extension) | BF16 | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |
| Otros modelos de 8B de la familia Granite 4.2 | no disponible | no disponible | no disponible | Apache 2.0 | La coleccion Granite 4.2 incluye varios tamanos, pero no se detallan en la informacion disponible |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento frente a modelos de otros fabricantes (Llama, Qwen, Mistral), por lo que la comparativa se limita a la fidelidad frente al modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: 0,06656 de KL media y 90,32% de concordancia top-1 frente al BF16, con perplejidad en WikiText-2 de 25,03 frente a 24,68.
- La model card no documenta sesgos conocidos ni tasas de alucinacion del modelo base; se recomienda evaluacion propia antes de uso en produccion.
- Los idiomas distintos de los 12 probados pueden funcionar, pero no han sido validados.
- El modelo cuantizado solo esta documentado para su uso con vLLM y el backend `modelopt_fp4`; no hay soporte declarado para otros motores de inferencia.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero se deben respetar los avisos de cambios recogidos en el fichero NOTICE de la cuantizacion.
- El recuento de parametros del repositorio cuantizado figura sin verificar; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo base tiene 81 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/granite-4.2-8b-NVFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Modelo base de la generacion anterior: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/granite-4.2-8b-nvfp4/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog tecnico de Granite 4.2: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio GitHub de Granite 4.2: https://github.com/ibm-granite/granite-4.2-language-models
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Benchmarks detallados de la cuantizacion: https://huggingface.co/Xylolabs/granite-4.2-8b-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/granite-4.2-8b-NVFP4/blob/main/accuracy-by-size.csv
