# NeuralNotwerk/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-Radiance-IQ4R-IQ8R-DFlash2-R9700

## Resumen

Este repositorio contiene dos cuantizaciones calibradas en formato Radiance (`.rad`) del modelo Nemotron-Labs-Cascade-3-30B-A3B en su variante Heretic, una version abliterada (sin mecanismos de rechazo) del modelo MoE de NVIDIA. El trabajo lo publica el usuario NeuralNotwerk y toma como base el checkpoint `synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic`, al que se le incorpora el drafter especulativo DFlash2 de `leventct`. Se ofrecen dos variantes: IQ4R-V4 (4 bits, 19,6 GB) e IQ8R-V4 (8 bits, 34,8 GB).

La relevancia de esta ficha es doble. Por un lado, documenta una cuantizacion de un modelo MoE hibrido de 30B parametros totales con 3B activos y contexto de 524.288 tokens. Por otro, es un caso practico de despliegue en hardware AMD RDNA4 (Radeon AI PRO R9700 de 32 GB) mediante ROCm, con decodificacion especulativa y tensor parallel 2, algo poco habitual frente al ecosistema dominado por CUDA.

El modelo es solo de texto. La licencia declarada es OpenMDW-1.1. El repositorio tiene 54,4 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con capas Mamba-2 y proyecciones de atencion (tag `nemotron_h`) |
| Parametros totales | 30B (segun nomenclatura del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 524.288 tokens (segun configuracion de los builds) |
| Tipos de cuantizacion | IQ4R-V4 (4 bits, trellis + GPTQ en expertos enrutados) e IQ8R-V4 (8 bits, int8 + GPTQ); int8 en atencion, Mamba-2 y down del experto compartido; BF16 en `lm_head` y embeddings |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Radiance (`.rad`), libreria `radiance` |
| Drafter especulativo | DFlash2 en int8 (incluido en ambos ficheros) |
| Tamano de fichero | 19,6 GB (IQ4R-V4) / 34,8 GB (IQ8R-V4) |
| Peso en VRAM por tarjeta (TP2) | 8,9 GiB (4-bit) / 16,3 GiB (8-bit) |
| KV cache libre por tarjeta (TP2) | 20,7 GiB (4-bit) / 13,3 GiB (8-bit) |
| Sesiones completas de 524.288 tokens en cache | 25,2 (4-bit) / 15,4 (8-bit) |

## Arquitectura y entrenamiento

La arquitectura base es Nemotron-Labs-Cascade-3-30B-A3B, un modelo de mezcla de expertos (MoE) con 30B parametros totales y 3B activos por token, que combina capas Mamba-2 con proyecciones de atencion. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de NVIDIA y no aparece en la informacion disponible.

Sobre el modelo base se aplican dos transformaciones. La primera es la variante Heretic, que corresponde a un proceso de abliteracion (eliminacion de direcciones de rechazo en los pesos) para reducir las negativas del modelo. La segunda es la incorporacion del drafter DFlash2 de leventct, que habilita decodificacion especulativa con ventana adaptativa (`draft-window: adaptive`). La cuantizacion se realiza con Radiance, con calibracion frente al contenedor BF16 del propio checkpoint: los expertos enrutados usan trellis 4-bit con GPTQ en la variante IQ4R y int8 con GPTQ en la IQ8R; atencion, proyecciones Mamba-2 y la proyeccion down del experto compartido se mantienen en int8; `lm_head` y embeddings permanecen en BF16.

Un detalle operativo relevante: la version estandar de Radiance hasta la 2.12.0 rechaza este modelo, y es necesario el plugin `nemotronh` parcheado que se distribuye en el directorio `plugin/` del repositorio.

## Capacidades

- Generacion de texto en un unico turno y en conversaciones multi-turno, con ventana de hasta 524.288 tokens.
- Razonamiento: el autor indica explicitamente que se trata de un modelo de razonamiento, aunque los benchmarks publicados se midieron sin modo de razonamiento (MMLU zero-shot y GSM8K 5-shot sin plantilla de chat).
- Generacion de codigo y matematicas: evaluado en GSM8K con 70,4-73,6% de acierto segun cuantizacion.
- Extraccion estructurada de JSON sobre documentos largos con decodificacion restringida por gramatica (probado con prompts de ~85.400 tokens).
- Decodificacion especulativa integrada mediante DFlash2, con ventana adaptativa; la velocidad depende de la previsibilidad del texto.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Tool calling / function calling: no probado por el autor.
- Vision y audio: no soportados; el modelo es solo de texto.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo, y la cache de KV del build 4-bit en TP2 permite 25,2 sesiones simultaneas de 524.288 tokens, lo que facilita atender hilos largos con historial extenso sin truncar.
- Extraccion de datos de documentos largos: el autor probo extraccion JSON con gramatica sobre documentos de ~85.400 tokens, con 3.183 tokens de salida media por documento en el build 4-bit; es adecuado para pipelines de ingestion documental con salida estructurada.
- Evaluacion de razonamiento matematico en produccion: con 70,4-73,6% en GSM8K y decodificacion especulativa que acelera la generacion, sirve para tutoria o resolucion de problemas paso a paso en entornos donde se prioriza el throughput (626 tok/s estimados en el build 4-bit con 8 peticiones en paralelo).
- Despliegue en hardware AMD: es uno de los pocos ejemplos documentados de un MoE de 30B corriendo en dos Radeon AI PRO R9700 de 32 GB con ROCm, tensor parallel 2 y limite de 210 W por tarjeta, util para equipos que quieren evitar CUDA.
- Servicio de inferencia de alta concurrencia: en MMLU con 16 peticiones en paralelo el build 4-bit alcanza 89 peticiones por segundo y 13.470 tokens de prompt por segundo, cifras adecuadas para clasificacion o QA de respuesta corta a escala.
- Generacion de codigo asistida: aunque no se probo tool calling, el modelo puede usarse como backend de autocompletado o generacion de codigo en editores, aprovechando el contexto largo para incluir varios ficheros del repositorio.
- Investigacion sobre abliteracion y cuantizacion: el repositorio publica informes de KL, perplejidad y acuerdo top-1 frente a BF16, lo que lo convierte en material de referencia para estudiar el impacto de cuantizar modelos MoE hibridos.

## Benchmarks y rendimiento

Calidad frente al contenedor BF16 de referencia (44 documentos, 4.963 posiciones, vocabulario completo):

| Metrica | IQ4R-V4 | IQ8R-V4 |
|---|---:|---:|
| KL media vs BF16 | 0,0188 | 0,0101 |
| KL mediana vs BF16 | 0,0087 | 0,0047 |
| Acuerdo top-1 con BF16 | 93,1% | 94,7% |
| Perplejidad vs BF16 | x1,0033 | x0,9980 |
| MMLU (14.042 preguntas) | 67,28% | 67,53% |
| GSM8K (primeras 250, flexible / estricto) | 70,8 / 70,4 | 73,6 / 73,6 |

Rendimiento medido en dos Radeon AI PRO R9700 de 32 GB limitadas a 210 W, tensor parallel 2, Radiance 2.12.0, KV cache int8, DFlash2 con ventana adaptativa y 32 slots de secuencia:

| Carga | Metrica | 4-bit | 8-bit |
|---|---|---:|---:|
| GSM8K, 250 peticiones, 8 en paralelo | Decodificacion mediana por stream | 85,6 tok/s | 72,2 tok/s |
| GSM8K | Salida total estimada | 626 tok/s | 532 tok/s |
| GSM8K | TTFT mediano | 0,11 s | 0,13 s |
| MMLU, 14.042 peticiones, 16 en paralelo | Peticiones por segundo | 89 | 83 |
| MMLU | Tokens de prompt por segundo | 13.470 | 12.520 |
| Extraccion JSON, 24 documentos, 16 en paralelo | Decodificacion mediana por stream | 38,0 tok/s | 32,5 tok/s |
| Extraccion JSON | Tokens de salida medios por documento | 3.183 | 2.843 |
| Extraccion JSON | Tiempo total del conjunto | 285 s | 263 s |

Advertencias del autor sobre estas cifras: no hay mediciones limpias en un solo stream ni con una sola tarjeta; los resultados de MMLU y GSM8K no se compararon contra los pesos BF16, por lo que no aislan la perdida por cuantizacion; el tiempo total de extraccion JSON no es una comparacion limpia porque el build 8-bit genero un 11% menos de tokens; y no se probaron el comportamiento de rechazo tras cuantizar, el tool calling, el servicio con una tarjeta ni prompts por encima de ~118.000 tokens.

## Requisitos de hardware

- VRAM estimada: 8,9 GiB de pesos por tarjeta en el build 4-bit con TP2 y 16,3 GiB en el 8-bit; en una sola tarjeta el modelo completo ocupa 18,2 GiB (4-bit) o 32,4 GiB (8-bit).
- GPU recomendadas: dos Radeon AI PRO R9700 de 32 GB (RDNA4) con ROCm, que es la configuracion probada. Para CUDA no hay datos: el formato `.rad` y la libreria Radiance estan orientados a ROCm.
- Cabe en GPU de consumo: no hay datos para tarjetas de consumo; el build 4-bit de 18,2 GiB podria caber en tarjetas de 24 GB, pero no se ha probado ni documentado.
- Opciones de despliegue: Radiance 2.12.0 en contenedor Docker (`stilldeadcode/radiance:2.12.0`) con el plugin `nemotronh` parcheado y `RADIANCE_HOME` apuntando al directorio de plugins. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT mediano de 0,11 s (4-bit) y 0,13 s (8-bit) en GSM8K; decodificacion de 85,6 tok/s por stream en 4-bit con 8 peticiones concurrentes; 89 peticiones por segundo en MMLU con 16 en paralelo.
- Restriccion termica: todas las medidas se tomaron con cada tarjeta limitada a 210 W; a mayor limite de potencia los resultados pueden ser mejores, pero no se probo.
- Memoria del sistema: el contenedor se lanza con `--ulimit memlock=-1:-1` y acceso a `/dev/kfd` y `/dev/dri`, lo que implica permisos de grupo `video` y `render` y `seccomp=unconfined`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repositorio (Cascade-3-30B-A3B Heretic Radiance) | 30B totales / 3B activos | 524.288 | IQ4R-V4 e IQ8R-V4 | OpenMDW-1.1 | ROCm, RDNA4 (R9700) | Publicado, 0 descargas |
| `synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic` | 30B / 3B | no disponible | BF16 (base) | no disponible | no disponible | Publicado |
| `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2` | 30B / 3B | no disponible | BF16 con drafter DFlash2 | no disponible | no disponible | Publicado |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | 30B / 3B | no disponible | BF16 original | no disponible | no disponible | Publicado |

No se han publicado en la informacion disponible comparativas frente a modelos de otros fabricantes con arquitectura o tamano equivalente.

## Limitaciones y advertencias

- La variante Heretic es una version abliterada: se ha eliminado el comportamiento de rechazo, lo que implica que el modelo puede responder a peticiones que el modelo original rechazaria. El autor no probo el comportamiento de rechazo tras la cuantizacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- Los benchmarks de MMLU y GSM8K se midieron sin modo de razonamiento y sin plantilla de chat, por lo que subestiman el rendimiento real en uso conversacional, segun el propio autor.
- Las metricas de calidad KL se calcularon sobre un conjunto pequeno (44 documentos, 4.963 posiciones), lo que limita su representatividad.
- No se probaron prompts por encima de ~118.000 tokens, pese a que el contexto nominal es de 524.288; el comportamiento en el extremo de la ventana no esta verificado.
- No se probo tool calling ni function calling, por lo que no hay garantia de que funcionen en produccion.
- No hay cifras de rendimiento con una sola tarjeta ni en un solo stream; todas las medidas son con TP2 y concurrencia.
- La version estandar de Radiance hasta 2.12.0 rechaza el modelo: es obligatorio el plugin `nemotronh` parcheado, lo que anade una dependencia de mantenimiento.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales.
- El autor recomienda `temperature 1.0` y `top_p 0.95`; temperaturas bajas (0,3) degradan la calidad segun sus pruebas.
- El modelo es solo de texto y no se informan idiomas soportados.
- La velocidad de DFlash2 depende de la previsibilidad del texto generado, por lo que el throughput puede variar segun la tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeuralNotwerk/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-Radiance-IQ4R-IQ8R-DFlash2-R9700
- Modelo base Heretic: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Modelo base con DFlash2: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Libreria Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker de Radiance: `stilldeadcode/radiance:2.12.0` (referenciada en la model card)
