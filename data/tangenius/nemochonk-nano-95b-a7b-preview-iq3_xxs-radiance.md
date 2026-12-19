# Tangenius/NemoChonk-Nano-95B-A7B-Preview-IQ3_XXS-Radiance

## Resumen

NemoChonk-Nano-95B-A7B-Preview-IQ3_XXS-Radiance es una cuantizacion de terceros del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE (Mixture of Experts) de Mistral con 95.000 millones de parametros totales y 7.000 millones activos por token. Esta conversion, publicada por el usuario Tangenius, reduce los expertos a 3 bits (IQ3_XXS) y el resto de la red a int8 rotado (IQ8R) para generar un archivo `.rad` de 48,7 GB pensado para ejecutarse en una unica GPU de 32 GB con el motor Radiance.

El objetivo es que los expertos que no caben en la VRAM se transmitan desde memoria del sistema a traves de PCIe, de modo que cuantizar mas agresivamente los expertos reduce el trafico por el bus y mejora el rendimiento. No es una publicacion oficial de Mistral y requiere un fork parcheado del motor Radiance (constantix/radiance-nemochonk) para leer expertos en formato GGUF.

Su relevancia practica radica en que demuestra que un modelo MoE de 95B puede servirse en hardware consumer de gama alta (Radeon AI PRO R9700, 32 GB) con velocidades de decodificacion de 64,9 tok/s en un solo request y 147,1 tok/s con 16 requests concurrentes, frente a 40,5 y 29,1 tok/s respectivamente con los expertos originales de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada del transformer, con draft head |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible (se midio lectura de prompt a 64K) |
| Tipos de cuantizacion | IQ3_XXS (expertos, 3 bits) + IQ8R (resto, int8 rotado); draft head en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | `.rad` (Radiance), 48,7 GB (45,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95B de parametros totales y 7B activos, lo que permite un coste de computo por token equivalente a un modelo denso de 7B mientras se mantiene la capacidad de representacion de 95B. Esta build mantiene los expertos del draft head en MXFP4 y cuantiza el resto de los expertos a IQ3_XXS usando la matriz de importancia de superbolt-labs, mientras que las capas no expertas se cuantizan a int8 rotado (IQ8R) siguiendo las reglas de 1337Hero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta build es el esquema de offloading de expertos: los expertos que no caben en los 32 GB de VRAM se transmiten desde memoria del sistema, y la reduccion a 3 bits disminuye el volumen de datos transferidos por PCIe. Segun las mediciones del autor, con un enlace de 6,8 GB/s la build de 3 bits alcanza 64,9 tok/s en un request y 147,1 tok/s con 16 requests, frente a 40,5 y 29,1 tok/s de los expertos originales de 4 bits. La contrapartida de calidad es que el modelo elige el mismo siguiente token que el original el 87,5% de las veces, con una divergencia KL media de 0,077 y una perplejidad de 4,59 frente a 4,33 del original.

## Capacidades

- Generacion de texto en modo base (pipeline text-generation), sin vision ni audio (el autor solo probo texto).
- Razonamiento y resolucion de problemas, con modo de pensamiento activable y nivel de esfuerzo alto (segun la configuracion de QualityBench 0.4.0).
- Generacion de codigo: los resultados de LiveCodeBench, MBPP+ y HumanEval+ indican competencia en tareas de programacion.
- Seguimiento de instrucciones (IFEval) y llamada a funciones (BFCL, 34/40).
- Matematicas y razonamiento cuantitativo (GSM8K, 130/132 tras recuento manual).
- Conocimiento general y razonamiento de nivel universitario (MMLU-Pro, 82/100).
- Capacidad multilingue: no disponible, no se especifican idiomas soportados.
- Decodificacion especulativa mediante draft head, aunque en esta build el drafting se desactiva porque ralentizaba el modelo en una sola tarjeta.

## Casos de uso

- Servicio de generacion de texto en una unica GPU de 32 GB: el modelo cabe con offloading de expertos a memoria del sistema, lo que permite desplegar un MoE de 95B en una Radeon AI PRO R9700 sin cluster multi-GPU, con 64,9 tok/s en un request y 147,1 tok/s con 16 requests concurrentes.
- Asistente de programacion en local: los resultados de HumanEval+ (16/17), MBPP+ (29/38) y LiveCodeBench (15/18) lo hacen adecuado para autocompletado y generacion de codigo en entornos con requisitos de privacidad, donde no se puede enviar codigo a APIs externas.
- Automatizacion de agentes con llamada a funciones: la puntuacion de 34/40 en BFCL indica que puede invocar herramientas y encadenar pasos en flujos de agentes, integrándose en pipelines que requieran function calling.
- Procesamiento de documentos largos: aunque la longitud de contexto no esta documentada, el autor midio lectura de prompt a 64K a 3.034 tok/s, lo que permite analizar contratos, informes o bases de codigo extensas con baja latencia de prefill.
- Evaluacion y prototipado de investigacion: util para investigadores que necesitan probar un MoE de 95B en hardware consumer antes de escalar a infraestructura mayor, con la advertencia de que la cuantizacion a 3 bits introduce una divergencia medible respecto al original.
- Razonamiento matematico y tareas de QA de dominio: GSM8K (130/132) y MMLU-Pro (82/100) lo sitúan como candidato para tutoria automatizada o resolucion de problemas en entornos educativos o de analisis.
- Despliegue en entornos con restricciones de memoria: al requerir solo 15 GiB de RAM del sistema libres ademas de la VRAM, es viable en estaciones de trabajo con 64 GB de RAM y una GPU de 32 GB.

## Benchmarks y rendimiento

Rendimiento medido en una Radeon AI PRO R9700 (32 GB) con enlace PCIe de 6,8 GB/s:

| Metrica | Expertos originales 4 bits | Esta build (IQ3_XXS) |
|---|---|---|
| BetterBench, 1 request, combinado | 40,5 tok/s | 64,9 tok/s |
| BetterBench, 16 requests, total | 29,1 tok/s | 147,1 tok/s |
| Primer token | 1,14 s | 243 ms |
| Lectura de prompt a 64K | 930 tok/s | 3.034 tok/s |
| Perplejidad | 4,33 | 4,59 |
| Coincidencia de siguiente token | — | 87,5% (KL media 0,077) |

QualityBench 0.4.0 (ejecucion rapida, una decima parte de cada tarea, thinking on, effort high):

| Tarea | Resultado |
|---|---|
| LiveCodeBench | 15/18 |
| MBPP+ | 29/38 |
| HumanEval+ | 16/17 |
| IFEval | 50/55 |
| BFCL | 34/40 |
| MMLU-Pro | 82/100 |
| GSM8K | 130/132 (recuento manual; el grader reporto 124/132 por un fallo al leer respuestas con LaTeX) |

La version de 4 bits no se evaluo en QualityBench, por lo que no hay comparacion directa de calidad en esas tareas.

## Requisitos de hardware

- VRAM: 32 GB para el archivo `.rad` de 48,7 GB con offloading de expertos; se probo en una Radeon AI PRO R9700 de 32 GB.
- Memoria del sistema: al menos 15 GiB libres para los expertos que permanecen fuera de la tarjeta.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201, probada); el motor se compila con `GPU_TARGETS=gfx1201`. No hay datos para GPUs NVIDIA ni para otras arquitecturas AMD.
- Cabe en GPU consumer: si, en tarjetas de 32 GB como la R9700; no se documenta funcionamiento en tarjetas de 24 GB o menos.
- Despliegue: motor Radiance 2.10.1 con el fork constantix/radiance-nemochonk parcheado (commit 7d4d303e7) y el archivo `nemochonk.yaml` incluido. No funciona en Radiance estandar ni en el fork sin parchear.
- Latencia y throughput: primer token de 243 ms, 64,9 tok/s en un request, 147,1 tok/s con 16 requests, 3.034 tok/s de lectura de prompt a 64K. Un enlace PCIe mas rapido que 6,8 GB/s deberia mejorar notablemente el rendimiento.
- La decodificacion especulativa esta desactivada en la configuracion medida porque ralentizaba el modelo en una sola tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / 7B activos | no disponible | original Mistral | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (superbolt-labs) | 95B / 7B activos | no disponible | GGUF | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| nemochonk-nano-native-radiance (1337Hero) | 95B / 7B activos | no disponible | `.rad` | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Esta build (Tangenius) | 95B / 7B activos | no disponible | `.rad` (IQ3_XXS + IQ8R) | Mistral 5 Ecosystem Open-Weight | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base; no se dispone de datos de benchmarks de las otras variantes salvo el rendimiento de los expertos originales de 4 bits frente a esta build en la tabla de rendimiento.

## Limitaciones y advertencias

- No funciona en Radiance estandar ni en el fork sin parchear: requiere compilar constantix/radiance-nemochonk con el parche `mistrallarge5-gguf-experts.patch`, que modifica dos archivos fuente y anade un test.
- El Dockerfile completo no fue probado; el autor verifico solo el motor de la etapa `build` sobre la imagen stock de Radiance 2.10.1.
- La cuantizacion a 3 bits introduce perdida de calidad medible: 87,5% de coincidencia de siguiente token, perplejidad 4,59 frente a 4,33 y divergencia KL media de 0,077.
- El grader de GSM8K malinterpreta respuestas que terminan en LaTeX (reporto 124/132 frente al recuento manual de 130/132), lo que afecta a la fiabilidad de las metricas automatizadas.
- Solo se probo texto; no hay validacion de capacidades multimodales ni de idiomas distintos del ingles.
- El rendimiento depende fuertemente del ancho de banda PCIe: con 6,8 GB/s se obtienen las cifras indicadas, y enlaces mas lentos degradaran el throughput.
- La decodificacion especulativa con draft head ralentiza el modelo en una sola tarjeta y esta desactivada en la configuracion recomendada.
- Requiere al menos 15 GiB de RAM del sistema libres; en maquinas con menos memoria el offloading fallara o degradara el rendimiento.
- La licencia Mistral 5 Ecosystem Open-Weight impone obligaciones de atribucion y condiciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en produccion.
- El parche del motor esta bajo Apache 2.0, pero el modelo y sus pesos derivados siguen sujetos a la licencia de Mistral.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos conocidos ni evaluaciones de seguridad en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tangenius/NemoChonk-Nano-95B-A7B-Preview-IQ3_XXS-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork del motor Radiance: https://github.com/constantix/radiance-nemochonk
- Version GGUF con matriz de importancia: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Conversion nativa a Radiance: https://huggingface.co/1337Hero/nemochonk-nano-native-radiance
