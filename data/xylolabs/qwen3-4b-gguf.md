# Xylolabs/Qwen3-4B-GGUF

## Resumen

Xylolabs/Qwen3-4B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B, publicadas por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) desarrollado por el equipo Qwen de Alibaba, orientado a generacion de texto, razonamiento y conversacion. Esta publicacion no introduce pesos nuevos: su valor anadido esta en la calidad de las cuantizaciones y en la documentacion de la perdida de fidelidad de cada nivel.

El repositorio incluye siete niveles de cuantizacion (desde Q8_0 de 4,280 GB hasta IQ3_XXS de 1,670 GB), dos matrices de importancia (imatrix) empleadas en el proceso de cuantizacion, y tablas de divergencia KL y de acuerdo top-1 frente a los pesos BF16 de referencia, medidas sobre WikiText-2 y sobre un conjunto held-out, ademas de una tabla especifica para datos de chat. Es relevante para desarrolladores que quieren desplegar un modelo de 4B en hardware de consumo o en servidores modestos con una idea clara del coste en calidad de cada nivel de compresion.

La licencia es Apache 2.0, heredada del modelo base, y los idiomas declarados en el Hub son ingles y coreano. La model card no detalla la longitud de contexto del modelo base, aunque las recomendaciones de hardware de la propia ficha usan 32K tokens como contexto de referencia para el archivo Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K segun las recomendaciones de hardware de la model card; el valor nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_XXS |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); los pesos de referencia del modelo base son BF16 |
| Tamano del repositorio | 19,3 GB |
| Matrices de importancia | Qwen3-4B-2m.imatrix, Qwen3-4B-imat.imatrix (7,75 MB cada una) |
| Version minima de llama.cpp | commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: convierte y cuantiza los pesos BF16 de Qwen/Qwen3-4B, un transformer denso de aproximadamente 4B parametros. La model card no reproduce la descripcion del entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO); para esos datos remite a la model card original de Qwen3-4B y al informe tecnico de Qwen3.

La innovacion tecnica de esta ficha esta en el proceso de cuantizacion. Se emplean matrices de importancia (imatrix) especificas para guiar la asignacion de bits, y en los niveles superiores se aplican tecnicas de optimizacion de pesos: la model card menciona OBS/GPTQ para las actualizaciones de Q5_K_M e IQ4_XS de diciembre de 2026, y una implementacion propia de GSQ (Gumbel-softmax code search, del IST Austria) con calibracion de la escala de salida para IQ3_XXS. El resultado se documenta con metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion con criterio cuantitativo en lugar de por regla general.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-4B.
- Razonamiento y matematicas a nivel de un modelo de 4B; la model card no aporta evaluaciones propias de estas capacidades.
- Generacion de codigo: capacidad esperable del modelo base, no verificada con benchmarks en esta publicacion.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think), siempre que la plantilla de chat se aplique correctamente con la opcion `--jinja` de llama.cpp.
- Soporte de plantilla de chat mediante Jinja en `llama-cli` y `llama-server`.
- Capacidades multilingues limitadas, segun los metadatos del Hub, a ingles y coreano.
- No se documentan en esta publicacion capacidades de vision, audio, tool calling ni uso agentico; deben consultarse en la model card del modelo base.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con Q4_K_M (2,493 GB) o Q5_K_M (2,890 GB) el modelo cabe holgadamente en GPUs de 8-12 GB de VRAM, dejando espacio para cache KV y contexto extendido, lo que permite asistentes de texto privados sin conexion.
- Servicio de chat en CPU: el archivo IQ3_XXS (1,670 GB) permite ejecutar el modelo en servidores sin GPU, aceptando la perdida de fidelidad documentada (KL de 0,1986 y top-1 de 82,76 % en WikiText-2) a cambio de un footprint minimo.
- Generacion aumentada por recuperacion (RAG) sobre documentos: con Q8_0 y 32K de contexto se puede inyectar documentacion extensa y mantener alta fidelidad respecto a los pesos BF16 (KL de 0,001566 en WikiText-2), adecuado para resumenes y extraccion de datos.
- Prototipado y evaluacion de pipelines: al ser un GGUF compatible con `llama-server`, se integra como endpoint compatible con la API de OpenAI en entornos de desarrollo y pruebas antes de migrar a pesos completos.
- Educacion e investigacion: las tablas de divergencia KL y top-1 por tamano de archivo permiten estudiar el impacto real de la cuantizacion en un modelo de 4B con datos reproducibles.
- Procesamiento por lotes de texto en ingles y coreano: traduccion, clasificacion y resumen de volumenes moderados en hardware modesto, dado el soporte declarado de ambos idiomas.
- Despliegue en hardware Apple Silicon: la model card incluye configuraciones para Mac Studio con memoria unificada, lo que habilita inferencia local en Metal con Q8_0 y 32K de contexto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia (divergencia KL y acuerdo top-1), no resultados de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001566 | 98,407 % | 0,001625 | 98,147 % |
| Q6_K | 3,306 GB | 0,006034 | 96,887 % | 0,006976 | 96,676 % |
| Q5_K_M | 2,890 GB | 0,011236 | 95,456 % | 0,010252 | 95,980 % |
| Q4_K_M | 2,493 GB | 0,028130 | 93,319 % | 0,021732 | 93,912 % |
| Q4_K_S | 2,383 GB | 0,035409 | 92,495 % | 0,028137 | 93,284 % |
| IQ4_XS | 2,271 GB | 0,048621 | 91,529 % | 0,037710 | 92,441 % |
| IQ3_XXS | 1,670 GB | 0,198634 | 82,760 % | 0,183483 | 82,931 % |

La model card incluye ademas una tabla de fidelidad sobre datos de chat, parcialmente publicada:

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001453 | 98,686 % |
| Q6_K | 3,306 GB | 0,006422 | 97,627 % |
| Q4_K_M | 2,493 GB | 0,028130 | 93,319 % |
| Q4_K_S | 2,383 GB | 0,035409 | 92,495 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,7 GB (IQ3_XXS) y 4,3 GB (Q8_0) solo para los pesos; hay que sumar la cache KV, que crece con el contexto (la model card asume 32K en sus recomendaciones).
- GPU recomendadas segun la model card: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y 32K de contexto; RTX 5090 (32 GB); RTX 6000 Ada o dos GPU de 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, cualquier GPU con 6-8 GB o mas puede ejecutar Q4_K_M o Q5_K_M con contexto amplio; con 8 GB es posible usar Q8_0 con contexto moderado.
- Memoria unificada: la model card documenta configuraciones para DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 y 512 GB).
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con compilacion CUDA (`-DGGML_CUDA=ON`), Metal o CPU; la model card indica el commit minimo cd959bae99ff4bed22bef2604f45241c09bbb8c8. Tambien es compatible con Ollama y otros runners basados en llama.cpp, aunque la model card no lo menciona explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-GGUF | 4,02B | 32K (recomendado en la ficha) | GGUF (7 niveles) | Apache 2.0 | Cuantizaciones con metricas KL y top-1 publicadas |
| Qwen/Qwen3-4B | 4,02B | no disponible en esta informacion | safetensors (BF16) | Apache 2.0 | Modelo base de referencia |
| Otras cuantizaciones GGUF de Qwen3-4B | 4,02B | depende del runner | GGUF | Apache 2.0 | La model card menciona comparaciones externas en BENCHMARKS.md, pero los datos no se incluyen en la informacion disponible |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento funcional con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- La fidelidad respecto a BF16 se degrada de forma notable por debajo de Q4_K_M: IQ3_XXS pierde mas de 15 puntos de acuerdo top-1 en WikiText-2 (82,76 %) y multiplica por mas de 100 la divergencia KL de Q8_0.
- Los idiomas declarados son solo ingles y coreano; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Riesgo de alucinacion inherente a un modelo de 4B, no mitigado por la cuantizacion; no hay evaluaciones de veracidad en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en esta publicacion; deben consultarse en la model card de Qwen3-4B.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las obligaciones de atribucion.
- Requiere una version concreta o posterior de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8); versiones antiguas pueden no cargar correctamente los archivos IQ.
- Para usar el modo de razonamiento y la plantilla de chat del modelo base es necesario pasar `--jinja`; sin ella el comportamiento conversacional puede degradarse.
- Las tablas de la model card contienen filas duplicadas o incompletas (por ejemplo, la tabla de chat repite valores de la tabla general en Q4_K_M y Q4_K_S), por lo que conviene contrastar con BENCHMARKS.md antes de tomar decisiones de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Benchmarks completos del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
