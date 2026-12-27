# peasantsmith/Hy4.1-Flash-Maya-GGUF

## Resumen

Hy4.1-Flash-Maya-GGUF es una familia de cuantizaciones GGUF del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario peasantsmith bajo el proyecto denominado Project Maya. El modelo original es un Mixture-of-Experts (MoE) multimodal de tipo image-text-to-text, con 218.938.353.741 parámetros totales según los metadatos del Hub, pensado para tareas conversacionales e instrucciones con entrada de texto e imagen.

La relevancia de esta release radica en que no se limita a una única cuantización, sino que ofrece cinco niveles de compresión (Maya-XS-8GB, Maya-XS, Maya-S, Maya-M y Maya-L) con métricas explícitas de fidelidad frente al modelo original: divergencia KL y porcentaje de coincidencia del token top-1, medidas sobre un conjunto de evaluación de 111.963 tokens. Esta transparencia permite a un desarrollador elegir el compromiso entre huella de memoria y fidelidad sin adivinar.

El repo ocupa 365,4 GB e incluye, además del tronco cuantizado, una tabla Engram compartida de 63,36 GB en FP8 (8,0 bpw) que permanece en SSD durante la inferencia, y un proyector de visión opcional (mmproj, 784,5 MB) que se carga solo cuando se envían imágenes. La licencia es tencent-hy-license, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, tipo image-text-to-text, con tabla Engram de lookups n-gram y proyector de visión |
| Parametros totales | 218.938.353.741 (metadatos del Hub); 155,5B en el tronco (backbone) según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Maya-XS-8GB (2,2 bpw), Maya-XS (IQ2_XXS, 2,3 bpw), Maya-S (IQ2_S, 2,7 bpw), Maya-M (IQ3_XXS, 3,5 bpw), Maya-L (IQ4_XS, 4,6 bpw); Engram en FP8 (8,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia HY de Tencent) |
| Formato de pesos | GGUF (archivos divididos en shards .gguf y .gguf_file), más escalas Engram en BF16 |

## Arquitectura y entrenamiento

Se trata de una cuantización GGUF de un modelo base MoE multimodal de Tencent. Los tags del repositorio indican arquitectura mixture-of-experts con capacidad image-text-to-text y ajuste de tipo instruct. La model card describe una separación poco habitual entre el tronco (backbone) de 155,5B parámetros objeto de cuantización y una tabla Engram compartida por todos los tamaños: 63,36 GB almacenados a 8,0 bpw en FP8, que permanecen en SSD durante la inferencia y funcionan como lookup n-gram. El repositorio incluye también 1,32 GB de escalas en BF16 para dicha tabla.

En cuanto a la visión, el proyector mmproj-Hy4.1-Flash.gguf (784,5 MB) se carga bajo demanda cuando la petición contiene imágenes, lo que permite operar en modo texto sin reservar memoria para visión. La cuantización de cada variante se identifica con formatos IQ de llama.cpp: IQ2_XXS, IQ2_S, IQ3_XXS e IQ4_XS. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO ni detalles concretos de innovaciones como decodificación especulativa o atención lineal.

La model card documenta la fidelidad de cada variable respecto al modelo de precisión completa sobre un conjunto de evaluación retenido de 111.963 tokens: divergencia KL media de 0,0199 a 0,2274 y coincidencia de token top-1 entre el 86,61 % y el 96,52 %, con la calidad creciendo monótonamente con el bpw.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones (tag instruct, pipeline image-text-to-text).
- Comprensión de imagen combinada con texto: el proyector de visión se carga cuando la petición incluye imágenes.
- Razonamiento y código: el modelo original es de tipo instruct, pero no se documentan capacidades concretas en la model card.
- Autocompletado de tokens mediante la tabla Engram de lookups n-gram compartida entre todos los tamaños.
- Ejecución en local con el ecosistema GGUF de llama.cpp y compatibilidad con endpoints según el tag endpoints_compatible.
- Multilingüe: no disponible (los idiomas soportados no se listan).
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.

## Casos de uso

- Asistencia en 8 GB de VRAM: la variante Maya-XS-8GB (tronco de 43,6 GB, 2,2 bpw) está diseñada para tarjetas de 8 GB con presupuestos de memoria ajustados; la tabla Engram permanece en SSD y no compite por la VRAM.
- Aplicaciones multimodales locales: el proyector de visión opcional permite enviar imágenes junto a texto en un flujo GGUF, cargando 784,5 MB adicionales solo cuando hace falta.
- Evaluación de compromiso calidad-memoria: con cinco niveles de bpw y métricas KL publicadas, un equipo puede elegir Maya-M (0,0572 KL, 93,38 % top-1) o Maya-L (0,0199 KL, 96,52 % top-1) según el hardware disponible, sin reentrenar.
- Prototipado en estaciones de un solo nodo: Maya-XS (44,8 GB) y Maya-S (53,0 GB) caben en GPUs de 48 GB a 80 GB y permiten pruebas de investigación con un MoE de 155,5B de tronco.
- Servicio conversacional self-hosted: el tag endpoints_compatible y el formato GGUF permiten exponer el modelo mediante servidores compatibles con llama.cpp sin adaptar la aplicación cliente.
- Procesamiento de documentos con imágenes: casos como extracción de información de capturas, formularios o gráficas, donde el tronco de texto y el proyector de visión se combinan en una única llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente al modelo original sobre 111.963 tokens puntuados:

| Variante | Tronco | bpw | Divergencia KL media | Mismo token top-1 que el original |
|---|---|---|---|---|
| Maya-XS-8GB | 43,6 GB | 2,2 | 0,2274 | 86,61 % |
| Maya-XS | 44,8 GB | 2,3 | 0,1819 | 88,22 % |
| Maya-S | 53,0 GB | 2,7 | 0,1034 | 91,48 % |
| Maya-M | 68,4 GB | 3,5 | 0,0572 | 93,38 % |
| Maya-L | 89,5 GB | 4,6 | 0,0199 | 96,52 % |

La tabla Engram compartida de 63,4 GB se almacena a 8,0 bpw en FP8; las métricas de bpw se refieren únicamente al tronco.

## Requisitos de hardware

- VRAM estimada: el tronco va de 43,6 GB (Maya-XS-8GB) a 89,5 GB (Maya-L), a lo que hay que añadir la caché KV y los buffers de inferencia; la tabla Engram (63,36 GB) más sus escalas BF16 (1,32 GB) permanecen en SSD.
- GPU recomendadas: para Maya-L y Maya-M, GPUs de 80 GB o más (A100 80GB, H100); para Maya-S (53,0 GB) hacen falta al menos 64 GB de VRAM; para Maya-XS (44,8 GB) una GPU de 48 GB o una configuración multi-GPU.
- Consumer GPU: la variante Maya-XS-8GB está declarada por el autor como opción para tarjetas de 8 GB, pero el tronco mide 43,6 GB, por lo que no cabe en una consumer GPU convencional sin descarga a memoria del sistema o segmentación entre dispositivos; no se documenta el procedimiento.
- Opciones de despliegue: llama.cpp por el formato GGUF, servidores compatibles con endpoints y llama-server; no se documenta soporte específico para vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los únicos datos contrastables son las cinco variantes de la propia familia:

| Variante | Tronco | bpw | KL media | Top-1 |
|---|---|---|---|---|
| Maya-XS-8GB | 43,6 GB | 2,2 | 0,2274 | 86,61 % |
| Maya-XS | 44,8 GB | 2,3 | 0,1819 | 88,22 % |
| Maya-S | 53,0 GB | 2,7 | 0,1034 | 91,48 % |
| Maya-M | 68,4 GB | 3,5 | 0,0572 | 93,38 % |
| Maya-L | 89,5 GB | 4,6 | 0,0199 | 96,52 % |

Todas comparten la tabla Engram de 63,36 GB y el proyector de visión de 784,5 MB, así que la elección se reduce a tronco frente a fidelidad.

## Limitaciones y advertencias

- Licencia tencent-hy-license (licencia HY de Tencent): es una licencia "other", no estándar; cualquier uso comercial debe revisarse contra el texto enlazado en la model card antes de desplegar.
- Las cuantizaciones de 2,2 a 2,7 bpw (XS-8GB, XS, S) pierden entre el 11,8 % y el 13,4 % de coincidencia en el token top-1 respecto al original; no son adecuadas si la tarea exige alta fidelidad.
- La tabla Engram de 63,36 GB debe residir en SSD: un almacenamiento lento convertirá la inferencia en un cuello de botella y, además, el repo completo ocupa 365,4 GB.
- Riesgo de alucinación: no se documentan ni tasas ni mitigaciones; es un modelo instruct multicomponente cuantizado y no hay benchmarks de tareas que acoten el riesgo.
- Longitud de contexto desconocida: no permite planificar aplicaciones con entradas largas.
- Idiomas soportados no declarados: no se garantiza un comportamiento multilingüe.
- No hay información sobre sesgos conocidos, soporte de tool calling ni rendimiento en agentes.
- El proyecto de cuantización es de terceros (peasantsmith), no de Tencent; la responsabilidad de validar la calidad de cada shard recae en el usuario (se publican SHA-256 por archivo).
- Las descargas y los likes son bajos (67.906 descargas, 28 likes), lo que sugiere una base de usuarios limitada para reportar problemas.

## Enlaces

- [Modelo en Hugging Face: peasantsmith/Hy4.1-Flash-Maya-GGUF](https://huggingface.co/peasantsmith/Hy4.1-Flash-Maya-GGUF)
- [Modelo base: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Licencia tencent-hy-license del modelo base](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
