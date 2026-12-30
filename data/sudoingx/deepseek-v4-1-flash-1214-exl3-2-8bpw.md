# sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantizacion en formato EXL3 del modelo base DeepSeek-V4.1-Flash-1214 (checkpoint `1589ebaad349c28fa53ee02584ff0b48c1728522`), publicada por el usuario sudoingx. El objetivo es servir el modelo en dos unidades NVIDIA DGX Spark (GB10) con paralelismo de tensores 2, mediante vLLM upstream con los parches y el plugin de `github.com/sudoingX/dgx-spark-deepseek-v41`. El checkpoint es de tipo MoE con 15.360 expertos enrutados en el backbone y 40 capas densas cuantizadas, a 2,80 bits por peso en memoria y 3,10 bits por token decodificado.

La cuantizacion aplica tensores EXL3 trellis a 2, 3, 4 o 5 bits por peso, elegidos por experto segun estadisticas y sensibilidad medidas sobre el modelo original. Segun el autor, el resultado iguala al modelo nativo en codigo, seguimiento de instrucciones e imagenes medicas (p de McNemar pareada entre 0,45 y 1,0 en todas las metricas) y alcanza una concordancia top-1 del 96,25 % frente al modelo original. El interes ahora es que permite ejecutar un modelo de esta escala en hardware de escritorio con 128 GB de memoria unificada por unidad, con una ventana de contexto de 262.144 tokens por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 MoE con 40 capas, backbone con 15.360 expertos enrutados y drafter DSpark integrado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion (1M no soportado en este build) |
| Tipos de cuantizacion | EXL3 trellis mixta: K2, K3, K4 y K5 (2,80 bpw en memoria; 3,10 bpw por token decodificado: K2 5.703, K3 7.068, K4 2.547, K5 42 expertos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellis), con tablas Engram oficiales leidas de disco |
| Tamanio del repositorio | 203,9 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 @ `1589ebaad349c28fa53ee02584ff0b48c1728522` |
| Motor de inferencia | vLLM main `6e517b15` + parches 0001-0039 + plugin `vllm_exl3_moe` |
| Metodo de cuantizacion declarado | `deepseek_v41_exl3` (no reconocido por vLLM stock) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek V4.1: un transformer MoE con 40 capas y 15.360 expertos enrutados en el backbone. En esta cuantizacion, los expertos enrutados se almacenan como tensores EXL3 trellis con precisiones elegidas por experto (2, 3, 4 o 5 bits por peso). Los lineales densos de las 40 capas tambien son EXL3: `wq_a`, `wo_a`, `wo_b` y el experto compartido a K5, `wq_b` a K4, y la LM head a K5. El drafter DSpark lleva sus lineales densos a EXL3 K5 (salvo `main_proj` y `attn.wo_a`, que permanecen en FP8), sus expertos enrutados a K3 y su propia copia K4 de la LM head. El resto de componentes (normas de atencion, compresores, routers, embeddings y torre de vision) se toman tal cual del checkpoint original.

No se detallan los datos de entrenamiento del modelo base. En cuanto al proceso de cuantizacion, el autor declara seleccionar la precision de cada experto a partir de estadisticas y sensibilidad medidas sobre 1214; 693 de los 15.360 expertos tienen un ancho distinto respecto al build 1017. Incluye ademas `dspark_conf_feat_head.npz`, un modelo de profundidad de borrador por ronda ajustado a la tasa de aceptacion de este mismo pack (registro de 30 prompts de panel en cada uno de los 8 dominios). Las tablas Engram oficiales se leen de disco en el momento del lookup; el repositorio no incluye los dos shards Engram oficiales (203 GB), que deben descargarse por separado.

## Capacidades

- Generacion de texto y razonamiento en dominios generales, con panel de evaluacion repartido en 8 dominios.
- Generacion de codigo: HumanEval+ y MBPP+ evaluados, con rendimiento practicamente identico al modelo nativo.
- Seguimiento de instrucciones: IFEval con puntuacion strict de prompt 87,6 e instruction strict 91,6.
- Matematicas: el autor reporta mejor KLD que el pack de Avifenesh en los dos paneles (0,0123 frente a 0,0139 en el panel propio).
- Vision: torre de vision del checkpoint original, con evaluacion en VQA-RAD y SLAKE English.
- Contexto largo: pruebas de aguja en pajar 3/3 a 8K, 32K, 128K y 256K tokens (255.709 tokens de prompt) con vision activada, y a 64K solo texto.
- Decodificacion especulativa: drafter DSpark incluido con su modelo de aceptacion por profundidad.
- Soporte de serving con vLLM y plugin `vllm_exl3_moe`; otros motores no han sido probados.
- Idiomas soportados: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Serving de codigo en produccion sobre dos DGX Spark: el modelo alcanza 97,0 en HumanEval+ base y 92,1 en plus, con 100,5 tok/s de decodificacion en la suite de codigo de `kit_bench.py`. Permite despliegue local sin GPU de centro de datos.
- Analisis de documentos largos: con 262.144 tokens de contexto por peticion y agujas 3/3 a 256K, es adecuado para resumen y preguntas sobre contratos, expedientes o codigo de repositorios completos.
- Asistencia clinica con imagenes: los resultados en VQA-RAD (64,5 %) y SLAKE English (66,3 %) coinciden con el modelo nativo, lo que permite evaluar radiologia y terminologia medica en un entorno local y aislado.
- Generacion estructurada: 142,9 tok/s en salida estructurada con el drafter activado, adecuado para extraccion de entidades y construccion de JSON o XML a partir de texto libre.
- Razonamiento matematico asistido: el pack conserva mejor fidelidad frente al nativo en matematicas que el pack comparable de Avifenesh, por lo que sirve para tareas de demostracion y calculo simbologico en entornos aislados.
- Sustitucion de un despliegue de 1214 con una sola Spark: el autor ofrece un build alternativo (2,6 bpw, una Spark) con todos los expertos, leyendo los frios desde el SSD, para entornos donde no hay dos unidades disponibles.
- Experimentacion con cuantizacion en investigacion: el repositorio publica mediciones completas de KLD, concordancia top-1 y pruebas de MCNemar frente al nativo, util para reproducir comparativas de packs.

## Benchmarks y rendimiento

| Metrica | Este build | Nativo 1214 |
|---|---|---|
| KLD vs nativo, panel propio (media, nats) | 0,0158 (0,0259) | referencia |
| Concordancia top-1, panel propio | 96,25 % | referencia |
| KLD vs nativo, panel de 1214 (dominios equiponderados) | 0,0168 (0,0323) | referencia |
| Concordancia top-1, panel de 1214 | 96,46 % | referencia |
| KLD en panel IFEval-reply (300 prompts) | 0,0726 | referencia |
| Perplejidad, panel propio / panel de 1214 | 1,6974 / 1,5317 | 1,6891 / 1,5188 |
| HumanEval+ (164), base / plus | 97,0 / 91,5 | 97,6 / 92,1 |
| MBPP+ (378), base / plus | 92,1 / 77,0 | 92,1 / 77,5 |
| IFEval (541), prompt strict / instruction strict | 87,6 / 91,6 | 87,3 / 91,4 |
| VQA-RAD (451) accuracy | 64,5 % | 64,5 % |
| SLAKE English (1.061) accuracy | 66,3 % | 66,1 % |

Comparativa entre packs del mismo modelo (mismos paneles y misma implementacion de referencia):

| Pack | Panel propio, KLD / top-1 | Panel 1214, KLD / top-1 | IFEval-reply KLD |
|---|---|---|---|
| Este build (2,80 bpw) | 0,0158 / 96,25 % | 0,0168 / 96,46 % | 0,0726 |
| Avifenesh 2.8 bpw | 0,0146 / 96,43 % | 0,0158 / 96,61 % | 0,0711 |
| Mia-AiLab v3 2.9 bpw | 0,0216 / 95,52 % | 0,0225 / 95,83 % | 0,0829 |

Rendimiento de decodificacion y prefill (dos DGX Sparks a 2.000 MHz, DSpark activado):

| Metrica | Valor |
|---|---|
| Decode code / prose / structured | 100,5 / 54,3 / 142,9 tok/s |
| Prefill a 2K / 8K / 32K | 1.771 / 1.878 / 1.865 tok/s |
| Decode entre 8K y 256K de profundidad con vision | 71,6 - 77,7 tok/s |

## Requisitos de hardware

- VRAM estimada: no se indica VRAM por GPU, pero el despliegue de referencia usa dos NVIDIA DGX Spark (GB10) con paralelismo de tensores 2 y deja MemAvailable de 6 GiB en head y 7 GiB en worker tras la carga (texto) y de 5 GiB / 6-7 GiB con vision; tras un prompt de 256K con vision quedan 4.310 / 5.618 MiB.
- GPU recomendadas: NVIDIA DGX Spark (GB10), dos unidades; el autor calibra el rendimiento a 2.000 MHz en ambas GPUs.
- Cabe en GPU de consumo: no en el sentido habitual; cabe en dos DGX Spark, que son dispositivos de 128 GB de memoria unificada. No se reportan pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: vLLM main `6e517b15` con los parches 0001-0039 y el plugin `vllm_exl3_moe`; imagen construida por `install.sh` (`dsv41-serve:v6`). Otros motores: no probados. vLLM stock no reconoce el metodo `deepseek_v41_exl3`.
- Latencia y throughput: decodificacion de 100,5 tok/s en codigo, 54,3 en prosa y 142,9 en salida estructurada; prefill entre 1.771 y 1.878 tok/s entre 2K y 32K.
- Almacenamiento: repositorio de 203,9 GB mas los dos shards Engram oficiales (203 GB adicionales) que hay que descargar al mismo directorio.
- Compatibilidad de contexto: el contexto maximo por peticion es 262.144 tokens; 1M no esta soportado en este build.

## Comparativa con modelos similares

| Modelo | Tamano / bits | Contexto | Rendimiento (KLD vs nativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (sudoingx, 2,8 bpw) | 2,80 bpw memoria / 3,10 por token | 262.144 | 0,0158 / 0,0168 (paneles) | MIT | Hugging Face, 235 descargas |
| Avifenesh 2.8 bpw | 2,794 bpw | no disponible | 0,0146 / 0,0158 | no disponible | Hugging Face |
| Mia-AiLab v3 2.9 bpw | 2,92 bpw | no disponible | 0,0216 / 0,0225 | no disponible | Hugging Face |
| Build 1xSpark 2,6 bpw | 2,59 bpw | no disponible | no disponible | MIT | Hugging Face |
| Version uncensored 2,8 bpw | 2,80 bpw | no disponible | no disponible | MIT | Hugging Face |

En velocidad sobre el mismo hardware, este build decodifica codigo un 11,7 % mas rapido y salida estructurada un 3,1 % mas rapido que la receta TensorFold de Mia-AiLab; esa receta es un 2,9 % mas rapida en prosa y entre un 25 % y un 39 % mas rapida en prefill, y soporta 1M tokens por peticion frente a los 262.144 de este build.

## Limitaciones y advertencias

- Requiere un fork parcheado de vLLM (parches 0001-0039 y plugin `vllm_exl3_moe`); vLLM stock falla al no reconocer el metodo de cuantizacion.
- Contexto maximo de 262.144 tokens; no soporta 1M, a diferencia de la receta de Mia-AiLab.
- El repositorio no incluye los dos shards Engram oficiales (203 GB), que deben descargarse por separado; sin ellos el modelo no funciona correctamente.
- Todos los resultados se han medido sobre dos DGX Spark (GB10) con ese motor; no hay validacion en otras GPU ni en otros motores.
- Perdida de fidelidad respecto al nativo: KLD media de 0,0158 nats y perplejidad ligeramente superior (1,6974 frente a 1,6891 en el panel propio).
- El pack de Avifenesh es mas fiel al nativo en los tres paneles (KLD 7,7 %, 5,7 % y 2,1 % inferior) y en 7 de los 8 dominios del panel propio.
- En HumanEval+ pierde 1 problema en base y plus, y en MBPP+ plus pierde 2 problemas respecto al nativo.
- Nota sobre el idioma y capacidades no documentadas: no se informa de idiomas soportados, sesgos conocidos, soporte de tool calling ni riesgo de alucinacion; conviene validar en el caso concreto de uso.
- Licencia MIT, por lo que el uso comercial no presenta restricciones de licencia en el modelo publicado, aunque el modelo base y el codigo de vLLM parcheado dependen de sus propias condiciones.
- La cuantizacion EXL3 es experimental y el autor declara no haber probado otros motores distintos de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack 1xSpark 2,6 bpw: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.6bpw-1xSpark
- Version uncensored: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-uncensored-EXL3-2.8bpw
- Pack comparable de Avifenesh: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Pack comparable de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Motor y parches: https://github.com/sudoingX/dgx-spark-deepseek-v41
