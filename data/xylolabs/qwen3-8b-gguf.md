# Xylolabs/Qwen3-8B-GGUF

## Resumen

Xylolabs/Qwen3-8B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-8B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de 8.190.735.360 parametros (~8,19 mil millones) desarrollado por Alibaba Qwen, orientado a generacion de texto conversacional y razonamiento. La cuantizacion permite ejecutar el modelo en hardware de consumo con perdidas de precision controladas y medidas.

El repositorio incluye varios niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat y Q2_K), con tamanos que van desde 8,710 GB hasta 3,282 GB, acompanados de ficheros imatrix para calibracion. La model card publica metricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia, tanto en WikiText-2 como en un conjunto held-out y en datos de chat, lo que permite elegir el nivel de compresion segun el presupuesto de memoria y la tolerancia a perdida de calidad.

Es relevante ahora porque ofrece una via practica de desplegar un modelo de 8B en GPUs de 24 GB o en Apple Silicon con contextos de hasta 32K, manteniendo la licencia Apache 2.0 del modelo original y compatibilidad con el ecosistema llama.cpp (llama-cli, llama-server y endpoints compatibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B); pesos en formato GGUF |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K segun la model card (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat, Q2_K |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido; el repo contiene cuantizaciones GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de aproximadamente 8,19 mil millones de parametros. La model card de esta ficha no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Qwen/Qwen3-8B, que se enlaza como referencia.

La contribucion de Xylolabs es la conversion a GGUF y la cuantizacion de los pesos BF16 de referencia, con ficheros imatrix (`Qwen3-8B-2m.imatrix` y `Qwen3-8B-imat.imatrix`, 10,70 MB cada uno) para calibracion de cuantizaciones IQ. La model card reporta metricas de fidelidad frente a BF16: por ejemplo, Q8_0 alcanza un KL de 0,001430 y un top-1 del 98,235% en WikiText-2, mientras que Q4_K_M obtiene 0,025368 de KL y 93,402% de top-1. En datos de chat, Q4_K_M logra 0,023227 de KL y 95,157% de top-1. El modelo se ejecuta con llama.cpp a partir del commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con soporte de plantilla Jinja (`--jinja`).

## Capacidades

- Generacion de texto conversacional en ingles y coreano (idiomas declarados en los metadatos).
- Razonamiento y respuesta multi-turno, con soporte de plantilla de chat via `--jinja`.
- Ejecucion local en llama.cpp sobre CUDA, Metal y CPU.
- Compatibilidad con `llama-cli` y `llama-server`, incluyendo endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- Uso con contextos de hasta 32K tokens segun la model card (ejemplo documentado con 8192 tokens).
- Capacidades de tool calling, agentes o vision no estan documentadas en la informacion disponible para esta ficha.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (5,028 GB) o Q5_K_M (5,851 GB) se puede servir un chatbot multi-turno en una GPU de 24 GB o en un Mac con Apple Silicon, usando `llama-server` con plantilla Jinja y contexto de 8K a 32K.
- Despliegue en portatil o equipo sin GPU dedicada: la cuantizacion Q2_K (3,282 GB) permite ejecutar el modelo en CPU con llama.cpp, aceptando una perdida de calidad mayor (KL de 0,194131 y top-1 del 82,554% en WikiText-2).
- Generacion de texto en ingles y coreano: util para aplicaciones bilingues en, por ejemplo, atencion al cliente o traduccion asistida entre ambos idiomas, aprovechando el soporte declarado de `en` y `ko`.
- Prototipado rapido de pipelines de generacion: al ser compatible con endpoints de llama.cpp, se puede integrar en servicios HTTP locales para pruebas de prompts y evaluacion de respuestas antes de pasar a un despliegue mayor.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar el nivel de cuantizacion segun el equilibrio entre memoria (de 3,282 GB a 8,710 GB) y fidelidad frente a BF16.
- Inferencia en entornos con memoria limitada: IQ4_XS (4,581 GB) e IQ4_XS-imat (4,562 GB) ofrecen alternativas de ~4,5 GB para GPUs de 8-12 GB o Macs con memoria unificada moderada.
- Servicio de generacion de texto con contexto largo: la model card indica soporte de hasta 32K con Q8_0 en GPUs de 24 GB o superiores, adecuado para tareas que requieren documentos extensos en la ventana de contexto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval).

WikiText-2 y conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8,710 GB | 0,001430 | 98,235% | 0,001289 | 98,431% |
| Xylolabs Q6_K | 6,726 GB | 0,004610 | 96,735% | 0,004184 | 97,343% |
| Xylolabs Q5_K_M | 5,851 GB | 0,007599 | 96,255% | 0,005816 | 96,804% |
| Xylolabs Q4_K_M | 5,028 GB | 0,025368 | 93,402% | 0,023066 | 93,833% |
| Xylolabs IQ4_XS | 4,581 GB | 0,027581 | 93,039% | 0,024024 | 93,765% |
| Xylolabs IQ4_XS-imat | 4,562 GB | 0,035033 | 92,353% | 0,032134 | 92,863% |
| Xylolabs Q2_K | 3,282 GB | 0,194131 | 82,554% | 0,184509 | 83,667% |

Datos de chat:

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 8,710 GB | 0,001321 | 98,696% |
| Xylolabs Q6_K | 6,726 GB | 0,004262 | 97,902% |
| Xylolabs Q4_K_M | 5,028 GB | 0,023227 | 95,157% |
| Xylolabs Q2_K | 3,282 GB | 0,287853 | 84,363% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,3 GB (Q2_K) y ~8,7 GB (Q8_0) solo para pesos; hay que anadir el coste de la KV cache, que crece con la longitud de contexto.
- GPU recomendadas: la model card indica que con Q8_0 (8,7 GB) cabe en GPUs de 24 GB o superiores y en Apple Silicon Macs con hasta 32K de contexto. No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: las cuantizaciones Q4_K_M (5,028 GB) e IQ4_XS (4,581 GB) son las mas adecuadas para GPUs de 8-12 GB; Q2_K (3,282 GB) reduce aun mas el requisito a costa de calidad.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, en CUDA, Metal o CPU. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8,19B | Hasta 32K (segun model card) | GGUF (multiples cuantizaciones) | Apache 2.0 | Hugging Face, 16.741 descargas |
| Qwen/Qwen3-8B (base) | 8,19B | No disponible en esta ficha | Pesos originales (BF16) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-8B | 8,19B | Depende de la implementacion | GGUF | Apache 2.0 (heredada) | No disponible en esta ficha |

La comparativa con alternativas concretas (por ejemplo, cuantizaciones GGUF de otros autores o modelos de 8B de otros fabricantes) no esta disponible en la informacion proporcionada. El propio repositorio incluye un fichero `BENCHMARKS.md` que, segun la model card, compara "all files and rivals", pero su contenido no se ha incluido en esta ficha.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: Q2_K reduce el top-1 a 82,554% en WikiText-2 y 84,363% en chat, frente a 98,235% y 98,696% de Q8_0.
- Los idiomas declarados en los metadatos son solo `en` y `ko`; el rendimiento en castellano u otros idiomas no esta documentado en esta ficha.
- La model card no detalla sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia correspondientes; el repositorio incluye el fichero `LICENSE`.
- El despliegue requiere una version de llama.cpp igual o posterior al commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`; versiones anteriores pueden no soportar correctamente el modelo o la plantilla Jinja.
- El tamano del repositorio es de 79,0 GB porque contiene todas las cuantizaciones; para descargar solo una variante conviene usar descarga selectiva de ficheros.
- No hay informacion sobre tool calling, agentes, vision u otras capacidades avanzadas en la documentacion disponible; conviene verificar la model card original de Qwen3-8B antes de asumirlas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de assets y herramientas de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/BENCHMARKS.md
- Informe tecnico de Qwen3: referenciado en la model card original de Qwen/Qwen3-8B (no se proporciona URL directa en la informacion disponible)
