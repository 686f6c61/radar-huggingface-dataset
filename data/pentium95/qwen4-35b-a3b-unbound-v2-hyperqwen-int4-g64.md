# Pentium95/Qwen4-35B-A3B-Unbound-v2-HyperQwen-int4-g64

## Resumen

Qwen4-35B-A3B-Unbound-v2-HyperQwen-int4-g64 es una cuantizacion de tipo GPTQ int4 (grupo 64) de los expertos enrutados del modelo nokeepai/Qwen4-35B-A3B-Unbound v2.0, publicada por el usuario Pentium95 mediante el pipeline de conversion HyperQwen. El objetivo es claro: comprimir un modelo MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos hasta un tamano que quepa en una sola GPU de 24 GB (RTX 3090, RTX 4090) sin perder apenas calidad respecto a la version NVFP4.

El modelo conserva la arquitectura MoE del base (etiqueta qwen4_moe) y soporta entrada de imagen y texto (pipeline image-text-to-text), con torre de vision en bf16 y una capa MTP (multi-token prediction) para decodificacion especulativa. Se distribuye en safetensors con licencia Apache-2.0 y esta marcado como uncensored, es decir, responde a peticiones que el modelo original rechaza.

Su relevancia practica radica en que ofrece una via realista de despliegue local de un MoE grande con vision y contexto largo en hardware de consumo, con mediciones publicadas de perplexidad, velocidad de decodificacion y divergencia KL frente a la cuantizacion NVFP4 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (etiqueta qwen4_moe) con torre de vision y capa MTP |
| Parametros totales | ~35B (segun el nombre del checkpoint; no verificado) |
| Parametros activos | ~3B (segun el nombre del checkpoint; no verificado) |
| Longitud de contexto | no disponible (la model card menciona evaluacion por encima de 32k tokens) |
| Tipos de cuantizacion | Expertos enrutados: GPTQ int4 simetrico, group 64, sin act-order. Capas densas y LM head en int8. Embedding en NVFP4. Tabla PLE n-gram en FP8. Sidecar int4 para proyecciones GDN. Torre de vision en bf16. Capa MTP con expertos NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 43,1 GB; incluye archivo sidecar w4_gptq.safetensors) |

## Arquitectura y entrenamiento

El checkpoint es una mezcla de precisiones sobre el modelo base Qwen4-35B-A3B-Unbound v2.0 (revision 3aaa02a). La cuantizacion de los expertos enrutados se realizo con GPTQModel 7.14 en 4 bits simetricos, sin act-order y con group size 64, usando enrutamiento real durante la calibracion con aproximadamente 600.000 tokens: un 63% de peticiones de procesamiento de documentos con imagenes de pagina, un 27% de texto generico y un 10% de function calling. El sidecar w4_gptq.safetensors aplica GPTQ int4 sobre las proyecciones GDN del propio modelo Unbound, calibrado con texto generico; es opcional y puede desactivarse con la variable HQ_W4 para mantener esas proyecciones en int8.

La capa MTP con expertos NVFP4 habilita decodificacion especulativa, y la model card reporta velocidades de decodificacion superiores cuando se activa. La conversion se hizo con el script qwen4/scripts/int4_experts.py de HyperQwen, y el soporte de expertos int4 se incorporo en HyperQwen main mediante el pull request syv-ai/HyperQwen#521. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de vision en bf16.
- Procesamiento de documentos con imagenes de pagina, dado que el 63% de los tokens de calibracion provenian de ese tipo de peticiones.
- Function calling y tool calling (10% de los tokens de calibracion).
- Decodificacion especulativa mediante capa MTP, con modo de servicio MODE=mtp.
- Respuestas sin filtros de rechazo (modelo uncensored).
- Capacidades multilingues: no disponible (la evaluacion KL menciona documentos en ingles e italiano, pero no se declara la lista de idiomas).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (se han evaluado ventanas por encima de 32k tokens) en una sola GPU de 24 GB, lo que permite desplegar un asistente con vision para adjuntos e imagenes sin infraestructura de servidor dedicada.
- Procesamiento inteligente de documentos: extraccion y resumen de informacion de paginas escaneadas o capturas, aprovechando la torre de vision y la calibracion especifica en peticiones de procesamiento documental con imagenes.
- Generacion de codigo en produccion: el soporte de function calling y la capa MTP para decodificacion rapida lo hacen apto para integrarse en pipelines de CI/CD o asistentes de IDE que necesitan llamadas a herramientas.
- Agentes locales con tool calling: la velocidad medida de 914 tok/s con 8 streams en una RTX 3090 Ti permite servir varios flujos concurrentes de agentes en hardware de escritorio.
- Analisis de imagenes en local: la torre de vision en bf16 permite describir, clasificar o extraer datos de imagenes sin enviar contenido a servicios en la nube, relevante por privacidad.
- Evaluacion de modelos sin censura en investigacion: util para estudios de seguridad, red teaming o analisis de comportamiento de modelos sin filtros, siempre con las advertencias de la seccion de limitaciones.
- Prototipado de aplicaciones con contexto largo: la divergencia KL medida frente a NVFP4 por encima de 32k tokens (0,017 en codigo, 0,42 en ingles, 0,06 en documentos en italiano) permite usar el modelo en tareas de resumen o busqueda sobre documentos extensos con degradacion controlada.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una RTX 3090 Ti (350 W):

| Metrica | Unbound v2.0, expertos NVFP4 | Unbound v2.0, int4 g64 (este) |
|---|---|---|
| Peso en tarjeta, solo texto | 19,34 GiB | 18,40 GiB |
| NLL por token, conjunto mixto | 1,8820 | 1,8851 |
| QA aritmetica | 65/65 | 65/65 |
| Decodificacion sin MTP, 1 / 8 streams | 202 / 890 tok/s | 194 / 914 tok/s |
| KL top-5 frente a NVFP4 por encima de 32k tokens (codigo / ingles / documentos en italiano) | – | 0,017 / 0,42 / 0,06 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,40 GiB de pesos en tarjeta para inferencia solo texto, medido en una RTX 3090 Ti. Con vision y contexto largo en una tarjeta de 24 GB, la model card recomienda ejecutar con HQ_LM_SCREEN=0 porque la pantalla de 0,5 GB no cabe junto a los expertos group 64.
- GPU recomendadas: RTX 3090, RTX 3090 Ti y RTX 4090 (24 GB). No hay datos para A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con las precauciones anteriores.
- Opciones de despliegue: HyperQwen main con el script qwen4/serve.sh (MODE=mtp MODEL=<directorio>; VISION=1 para imagenes). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 194 tok/s con 1 stream y 914 tok/s con 8 streams sin MTP en una RTX 3090 Ti; no se publican cifras con MTP activado.
- Tamano del repo: 43,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (int4 g64) | ~35B totales / ~3B activos (segun nombre) | no disponible | NLL 1,8851; 194/914 tok/s sin MTP en RTX 3090 Ti | Apache-2.0 | Hugging Face (0 descargas) |
| nokeepai/Qwen4-35B-A3B-Unbound v2.0 (NVFP4) | ~35B totales / ~3B activos (segun nombre) | no disponible | NLL 1,8820; 202/890 tok/s; 19,34 GiB en tarjeta | Apache-2.0 | Hugging Face |
| Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64 | ~35B totales / ~3B activos (segun nombre) | no disponible | no disponible | Apache-2.0 | Hugging Face |

Frente a la version NVFP4 del modelo base, este checkpoint ocupa aproximadamente 0,94 GiB menos en tarjeta con una perdida de NLL de 0,0031 y mejora el throughput con 8 streams (914 frente a 890 tok/s). Comparte diseno de cuantizacion con Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64, del que difiere por partir del modelo Unbound v2.0.

## Limitaciones y advertencias

- Modelo uncensored: responde a peticiones que el modelo original rechaza; la model card recomienda leer la model card original antes de exponerlo a usuarios.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasa de alucinacion; la NLL y el QA aritmetico no cubren ese riesgo.
- Divergencia por contexto largo: la KL top-5 frente a NVFP4 llega a 0,42 en documentos en ingles por encima de 32k tokens, muy superior a la de codigo (0,017) e italiano (0,06); conviene validar calidad en ventanas largas.
- Idiomas soportados no declarados; solo hay evidencia de evaluacion en ingles e italiano.
- Restricciones de licencia: Apache-2.0, pero debe conservarse el archivo NOTICE al redistribuir y, si se ofrece como servicio o producto, acreditar "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- En tarjetas de 24 GB con vision y contexto largo es necesario desactivar HQ_LM_SCREEN (0,5 GB) para que quepan los expertos group 64.
- El sidecar GDN int4 es opcional y esta calibrado solo con texto generico; puede mantenerse en int8 con HQ_W4.
- El recuento de parametros del nombre del checkpoint no esta verificado; no debe usarse para estimar VRAM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- No hay datos de despliegue fuera de HyperQwen (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/Qwen4-35B-A3B-Unbound-v2-HyperQwen-int4-g64
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Checkpoint hermano: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64
- HyperQwen: https://github.com/syv-ai/HyperQwen
- Pull request de soporte int4: https://github.com/syv-ai/HyperQwen/pull/521
- nokeep: https://huggingface.co/nokeepai y https://nokeep.ai
- Equipo Qwen: https://huggingface.co/Qwen
