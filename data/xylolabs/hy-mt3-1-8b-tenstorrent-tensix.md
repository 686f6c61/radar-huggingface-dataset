# Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix

## Resumen

Hy-MT3-1.8B-Tenstorrent-Tensix es una version cuantizada en formato de bloque (block floating point) de tencent/Hy-MT3-1.8B, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix (en concreto, Blackhole) mediante el stack tt-metal/ttnn y su runner propio tensix-runner. El repositorio no redistribuye pesos en formato generico (safetensors clasicos o GGUF), sino safetensors en bf16 cuyas matrices lineales cuantizadas caen de forma bit-exacta sobre la rejilla de `ttnn.bfloat4_b` o `ttnn.bfloat8_b`, que es el formato nativo que consumen los nucleos Tensix.

El modelo resuelve un problema concreto de despliegue: permitir inferencia en hardware sin GPU convencional, con consumo estimado de 51-53 W por chip en el caso de un solo dispositivo, manteniendo una fidelidad frente al BF16 de referencia muy alta en la variante bfp8 (KL media de 0,001485 y top-1 del 97,98 %) y aceptable en bfp4 (KL media de 0,090841 y top-1 del 84,73 %). Su relevancia actual es de nicho pero creciente: hay pocas alternativas publicadas que lleven modelos de lenguaje de ~1,8 B a aceleradores Tensix con resultados medidos de throughput (hasta 110,12 tok/s sostenidos en tg512 con un chip en bfp8) y con comparacion exhaustiva de paridad frente a una referencia en CPU.

El repo ocupa 7,2 GB en total, repartidos en dos carpetas (bfp4 y bfp8) de 1,531 GB y 2,135 GB en tamaño empacado respectivamente. La licencia es Apache 2.0 y el pipeline declarado es text-generation. No se declaran idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder) derivado de tencent/Hy-MT3-1.8B; pesos cuantizados en formato block floating point para Tensix |
| Parametros totales | 1,8 B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en la configuracion de benchmark (`max_seq=4224`); longitud nativa maxima no disponible |
| Tipos de cuantizacion | `ttnn.bfloat4_b` (MLP en bfp4, atencion en bfp8), `ttnn.bfloat8_b` (capas lineales del decoder), `bf16` (norms y embeddings) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales fijadas en rejilla bfloat4_b o bfloat8_b); no se ofrecen GGUF ni otros formatos |
| Pipeline declarado | text-generation |
| Tamano del repositorio | 7,2 GB totales; carpeta `bfp4/` 1,531 GB empacados, carpeta `bfp8/` 2,135 GB empacados |
| Revision del modelo base | `tencent/Hy-MT3-1.8B` commit `3e6f986e` |
| Hardware objetivo | Tenstorrent Blackhole (`p300c`), via tt-metal/ttnn |
| Autoria | Xylolabs |
| Fecha de creacion / actualizacion | 2026-12-03 / 2026-12-29 |
| Descargas y likes | 0 descargas, 0 likes en el momento de la consulta |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base tencent/Hy-MT3-1.8B, un transformer decoder de aproximadamente 1,8 B de parametros para generacion de texto. Lo especifico de esta publicacion es la transformacion de sus pesos a block floating point: cada matriz lineal cuantizada se hace coincidir de forma bit-exacta con la rejilla de `ttnn.bfloat4_b` o `ttnn.bfloat8_b`, de modo que las cargas en los nucleos Tensix no requieren conversion en tiempo de ejecucion. Las capas de normalizacion y los embeddings se conservan en `bf16`. En `bfp4/` se usa bfloat4_b para el MLP y bfloat8_b para la atencion; en `bfp8/` todas las capas lineales del decoder emplean bfloat8_b.

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. La cuantizacion es una compresion post-entrenamiento (el autor menciona el proyecto tensix-bfp-gptq como origen de la herramienta), con evaluacion cuantitativa de la distorsion: KL media frente a BF16, top-1, coincidencia greedy 32/32 en 32 pruebas y PCC minimo por capa (0,999983 para bfp4 y 0,999989 para bfp8). Se menciona tambien que la decodificacion en bfp4 es entre un 10 % y un 13 % mas rapida en un chip a cambio de una KL dos ordenes de magnitud mayor.

## Capacidades

- Generacion de texto autoregresiva, batch 1 en las configuraciones probadas.
- Traduccion y trabajo multilingue implicito: el ejemplo de arranque del autor es una instruccion de traduccion («Translate into Korean: Good morning.»), pero la lista de idiomas soportados no esta declarada.
- Se ejecuta con decodificacion trazada (traced decode) y soporta un modo MTP (que en los benchmarks se mantiene desactivado).
- Inferencia sobre kernel compilado a medida mediante tensix-kernels; el primer arranque compila kernels y tarda mas.
- Capacidad de ejecucion multi-chip con paralelismo tensorial de 2 y 4 chips (TP2/TP4) con interconexion `FABRIC_1D_RING`.
- Soporte de trazas de ejecucion (`--trace`) para perfilado.
- No se documentan tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Traduccion e inferencia en equipos de bajo consumo: con 52,7 W y 0,478 J/token en bfp8 a un chip, el modelo encaja en despliegues embebidos o en laboratorios con placas Blackhole (TT-QuietBox 2) donde no se quiere depender de GPU. La instruccion de ejemplo del autor es justamente una tarea de traduccion.
- Servicios de generacion de texto en local para prototipado: permite levantar un endpoint de text-generation en un equipo Tenstorrent sin GPU, con 8.434 tok/s de prefill y 100 tok/s de decodificacion en un solo chip.
- Procesamiento por lotes en contextos de 4.096 tokens: en la configuracion `max_seq=4224`, con decodificacion a d4096 de 89,48 tok/s (bfp8), es adecuado para tareas como resumen, reescritura o clasificacion sobre entradas largas.
- Integracion como componente en pipelines de jogging/normalizacion de textos en investigacion: licencia Apache 2.0 y pesos safetensors permiten inspeccionar y comparar la distorsion de cuantizacion frente al BF16 de referencia, con metricas ya publicadas.
- Evaluacion de cuantizacion y benchmarking de hardware: las dos carpetas permiten medir el compromiso entre memoria (1,531 GB frente a 2,135 GB), throughput y fidelidad (top-1 84,73 % frente a 97,98 %) en un mismo stack.
- Ensayos de despliegue multi-chip: los datos de TP2 y TP4 (por ejemplo, 121,03 tok/s en bfp8 con 2 chips, frente a 100,13 tok/s con 1) sirven de referencia para decidir la topologia en un sistema Blackhole.
- Uso educativo o de demostracion de block floating point: el repo fija de forma explicita el grid ttnn y documenta el procedimiento exacto de rejilla, lo que resulta util para entender cuantizacion por bloques en aceleradores dedicados.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole `p300c` (180 W TDP, frecuencias de fabrica, batch 1, decodificacion trazada, MTP desactivado, `max_seq=4224`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs CPU ref |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| bfp4 | 1 | 4.187,06 | 87,65 | 77,18 | 93,98 | 50,9 | 0,542 | 32/32 greedy (min layer PCC 0,999983) |
| bfp4 | 2 | 12.862,91 | 74,90 | 66,39 | 76,66 | 86,3 | 1,126 | 32/32 greedy (min layer PCC 0,999983) |
| bfp4 | 4 | 12.116,52 | 75,66 | 68,18 | 77,32 | 168,6 | 2,180 | 32/32 greedy (min layer PCC 0,999983) |
| bfp8 | 1 | 8.434,19 | 100,13 | 89,48 | 110,12 | 52,7 | 0,478 | 32/32 greedy exact (min layer PCC 0,999989) |
| bfp8 | 2 | 10.076,41 | 121,03 | 105,80 | 131,37 | 105,1 | 0,800 | 32/32 eager=traced (min layer PCC 0,999989) |
| bfp8 | 4 | 12.132,78 | 75,08 | 67,06 | 77,27 | 170,4 | 2,205 | 32/32 greedy (min layer PCC 0,999989) |

Fidelidad frente a BF16:

| Carpeta | Formatos | Tamano empacado (GB) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| bfp4 | MLP `bfloat4_b`, atencion `bfloat8_b`, norms/embeddings `bf16` | 1,531 | 0,090841 | 84,73 % |
| bfp8 | lineales del decoder `bfloat8_b`, norms/embeddings `bf16` | 2,135 | 0,001485 | 97,98 % |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. Las metricas de speedup del bfp4 son de un 10-13 % mas de velocidad de decodificacion en un chip, con 0,6 GB menos de tamaño.

## Requisitos de hardware

- VRAM o memoria: no aplica GPU; el destino son chips Tenstorrent Blackhole con memoria propia. Los pesos empacados ocupan 1,531 GB (`bfp4/`) y 2,135 GB (`bfp8/`).
- GPU recomendadas: no se declara soporte de GPU en esta publicacion; el stack es tt-metal/ttnn sobre Tensix. El hardware objetivo citado es Blackhole `p300c` (por ejemplo, TT-QuietBox 2).
- Cabe en consumer GPU: no disponible; el repo no incluye pesos en formatos habituales de consumo (GGUF, safetensors estandar para transformers).
- Opciones de despliegue: tensix-runner (v0.4.0 en las instrucciones) junto con tensix-kernels, y el runtime oTensix, donde el modelo aparece con el nombre corto `hy-mt3:1.8b`.
- Consumo y energia: 50,9 W y 0,542 J/token con 1 chip en bfp4; 52,7 W y 0,478 J/token en bfp8; 86,3 W y 1,126 J/token (2 chips, bfp4); 105,1 W y 0,800 J/token (2 chips, bfp8); 168,6 W y 2,180 J/token (4 chips, bfp4); 170,4 W y 2,205 J/token (4 chips, bfp8).
- Latencia y throughput: prefill pp512 entre 4.187 y 12.863 tok/s segun carpeta y numero de chips; decodificacion entre 66,39 y 131,37 tok/s en las configuraciones probadas.
- Nota de arranque: el primer run compila los kernels y es mas lento que los siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-Tenstorrent-Tensix (este) | ~1,8 B | 4.224 en config. de benchmark (maximo nativo no disponible) | TG sostenido 110,12 tok/s en 1 chip bfp8; KL media 0,0015 | Apache 2.0 | Hugging Face (0 descargas, 0 likes al consultar) |
| tencent/Hy-MT3-1.8B (modelo base BF16) | ~1,8 B | No disponible en esta informacion | Referencia de fidelidad (BF16); no se publican tok/s en este repo | No disponible en esta informacion | Hugging Face |
| tencent/Hy-MT3-1.8B en cuantizacion generica para GPU (alternativas tipo GGUF) | ~1,8 B | No disponible | No disponible | Depende de cada repo | No disponible en esta informacion |

No se dispone de datos de calidad (MMLU y similares) que permitan una comparacion mas fina con otras alternativas de 1-2 B; la unica comparacion con datos es la del propio modelo base, con la KL media y el top-1 frente a BF16.

## Limitaciones y advertencias

- Hardware ligado: los pesos estan fijados al grid de `ttnn.bfloat4_b`/`ttnn.bfloat8_b` y al stack tt-metal; no son directamente utilizables en GPU o CPU sin reentrenar o recuantizar.
- En `bfp4/` la distorsion es notable: KL media 0,090841 y top-1 del 84,73 % frente a BF16, un sacrificio considerable frente al 0,001485 y 97,98 % de `bfp8/`.
- El modo MTP aparece desactivado en todas las mediciones, por lo que su comportamiento en produccion no esta caracterizado.
- La longitud de contexto probada es 4.224 tokens; no se documenta un maximo nativo superior, y los resultados a d4096 muestran una caida de throughput respecto a d0 (89,48 frente a 100,13 tok/s en bfp8 a 1 chip, y descensos aun mayores en otras configuraciones).
- El escalado multi-chip no es lineal y en varios casos empeora el throughput de decodificacion (por ejemplo, bfp8 a 4 chips da 75,08 tok/s frente a 131,37 con 2 chips).
- Idiomas soportados no declarados: no hay evaluacion multilingue publicada, por lo que no se puede garantizar calidad fuera del idioma de entrenamiento del modelo base.
- No hay metricas de alucinacion, sesgos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 1,8 B, sin datos de evaluación especificos.
- Licencia Apache 2.0 permeable, pero el propio aviso del autor indica que se trata de un proyecto comunitario independiente no afiliado a Tenstorrent; las marcas Tensix, Blackhole y Wormhole son de Tenstorrent Inc.
- El catalogo de descarga debe incluir la carpeta deseada (`--include "bfp8/*"`), lo que puede sorprender a quien descargue el repo completo (7,2 GB).
- Consejo operativo del autor: el primer arranque compila kernels y tarda mas, algo a tener en cuenta en despliegues automatizados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix)
- [Modelo base tencent/Hy-MT3-1.8B](https://huggingface.co/tencent/Hy-MT3-1.8B)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-tenstorrent-tensix/)
- [Repositorio XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio XylolabsInc/tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Repositorio XylolabsInc/oTensix](https://github.com/XylolabsInc/oTensix)
- Referencia a `BENCHMARKS.md` dentro del repositorio del modelo (no se incluye URL directa en la informacion disponible)
