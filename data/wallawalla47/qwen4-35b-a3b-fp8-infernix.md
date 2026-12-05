# wallawalla47/Qwen4-35B-A3B-FP8-Infernix

## Resumen

Qwen4-35B-A3B-FP8-Infernix es un artefacto de pesos publicado por el usuario wallawalla47 que empaqueta el checkpoint FP8 oficial de Qwen4-35B-A3B (modelo multimodal de Qwen con arquitectura MoE, 35.000 millones de parametros totales y 3.000 millones activos) para el motor de inferencia Infernix, escrito en C++/CUDA. El objetivo es ejecutar el modelo en una unica GPU de consumo, la RTX 5090 de 32 GB, manteniendo los pesos FP8 originales de Qwen sin alteracion (conversion bit-exact) y sirviendo los expertos enrutados que no caben en VRAM desde la RAM del sistema o desde el SSD mediante una cache de expertos.

El artefacto incluye en dos ficheros el modelo de texto, el drafter MTP, el drafter DFlash2 de RadixArk, la torre de vision, una cabeza de propuesta para `--lm-head-draft` y copias en 2 bits de las cabezas. La tabla n-gram de embeddings por capa (PLE) se distribuye como volumen separado de 20,5 GB. No es un modelo nuevo: es una compilacion de despliegue de un modelo de Qwen, con licencia Apache 2.0 heredada.

Su relevancia es practica: demuestra una via para correr un MoE multimodal de 35B con pesos FP8 en hardware de consumo, a costa de un diseno de offload de expertos dependiente de RAM, NVMe y de un motor concreto. No hay descargas ni likes registrados en el momento de la consulta, y el propio autor advierte que es trabajo de aficionado generado en gran parte con asistencia de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con drafter MTP y decodificacion especulativa DFlash2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos oficiales de Qwen, sin cambios); drafters recuantizados; cabezas en 2 bits; tabla PLE en FP8 con escala BF16 o BF16 empaquetada a 12 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` propietario del motor Infernix (dos ficheros: 32,0 GB + 8,11 GB); volumen `.ngram` separado de 20,48 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, con torre de vision para entrada image-text-to-text y embeddings por capa (PLE) que consultan una tabla n-gram de 160.003.584 filas. El artefacto no entrena nada: replica bit a bit los pesos FP8 del checkpoint oficial de Qwen y solo recuantiza los drafters, que no alteran la salida de una peticion aislada. La tabla PLE se publica como volumen aparte, en FP8 con una unica escala BF16 (palabra por palabra respecto al checkpoint) o en la variante BF16 P12 empaquetada sin perdida en 12 bits.

La innovacion tecnica esta en el empaquetado y el motor: cache de expertos en VRAM (8.499 de 10.240 expertos de 3,0 MiB en el ejemplo del autor), offload del resto a RAM o a lectura desde el artefacto en NVMe, decodificacion especulativa con MTP y DFlash2, y una cabeza de propuesta para `--lm-head-draft`. El artefacto exige Infernix desde el commit `f07ff163c` (2026-12-05) o posterior; versiones anteriores lo rechazan al arrancar. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagenes junto a texto mediante la torre de vision incluida en el artefacto.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Qwen4-35B-A3B, no verificadas de forma independiente en esta ficha.
- Decodificacion especulativa integrada: drafter MTP propio y drafter DFlash2 de RadixArk para acelerar la generacion.
- Consulta de tabla n-gram PLE de 160 millones de filas para los embeddings por capa.
- Soporte de tool calling, function calling y flujos de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal de 35B en una RTX 5090: el artefacto permite servir texto e imagen en una sola GPU de 32 GB manteniendo los pesos FP8 oficiales, con los expertos no residentes en VRAM servidos desde 26-31 GiB de RAM.
- Prototipado de asistentes conversacionales con vision: la torre de vision incluida permite pasar imagenes y texto en el mismo flujo, util para demos de descripcion de imagenes o respuesta a preguntas sobre documentos escaneados.
- Experimentacion con decodificacion especulativa: al incluir drafter MTP y DFlash2, sirve para medir el impacto de la decodificacion especulativa en latencia sobre un MoE con offload de expertos.
- Evaluacion de estrategias de offload de expertos: los parametros `--expert-ram-layout exclusive|full`, `--expert-ram-mib` y `--ngram-residency volume` permiten comparar latencias con distintos repartos entre VRAM, RAM y NVMe.
- Investigacion sobre embeddings n-gram por capa: la tabla PLE separada (FP8 o BF16 P12) facilita estudiar el efecto de la precision de la tabla en la calidad de salida.
- Banco de pruebas de motores de inferencia alternativos: al ser un formato propietario, sirve como referencia de rendimiento frente a vLLM, llama.cpp o TGI con el mismo modelo base en FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de ocupacion de memoria y reparto de expertos (8.499 de 10.240 expertos en cache de VRAM; 26,0 GiB de RAM para expertos y 19,1 GiB para la tabla n-gram FP8 en una maquina de 96 GB), sin cifras de latencia, throughput ni calidad.

## Requisitos de hardware

- GPU: construido y ajustado para NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB). Otras tarjetas no han sido probadas.
- VRAM: pesos densos, drafters, cache KV y cache de expertos comparten la tarjeta; en el ejemplo del autor la cache retuvo 8.499 expertos de 3,0 MiB cada uno.
- RAM: 26,0 GiB para expertos con `--expert-ram-layout exclusive` en una maquina de 96 GB (71 GiB libres), mas 19,1 GiB para la tabla n-gram FP8; con `--expert-ram-layout full` se requieren 31,1 GiB para todos los expertos.
- Disco: 40,1 GB para el artefacto y 20,5 GB para el volumen n-gram FP8 (34,5 GB para BF16 P12), en NVMe; los expertos ausentes de RAM se leen del artefacto.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB, con el reparto VRAM/RAM/NVMe descrito.
- Opciones de despliegue: exclusivamente el motor Infernix (lanzador `infernix-serve` o `infernix`), version del commit `f07ff163c` o posterior. No compatible con vLLM, llama.cpp, Ollama ni TGI por el formato propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Infernix | 35B totales / 3B activos | no disponible | FP8 + drafters recuantizados | Apache 2.0 | Solo Infernix, RTX 5090 |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B totales / 3B activos | no disponible | FP8 | Apache 2.0 | Ecosistema estandar (no detallado) |
| Qwen4-35B-A3B-NVFP4-Infernix | 35B totales / 3B activos | no disponible | NVFP4 (expertos caben en VRAM) | Apache 2.0 | Solo Infernix, RTX 5090 |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Solo Infernix, RTX 5090 |

## Limitaciones y advertencias

- Artefacto de aficionado: el autor declara que el artefacto, la receta de conversion, el motor y buena parte de la model card se generaron con IA y que puede ser incompleto o inexacto.
- Dependencia total del motor Infernix en una version concreta (commit `f07ff163c` o posterior); no es portable a otros runtimes.
- Solo probado en RTX 5090; el autor lo ejecuta en Windows y no ha validado el modelo en Linux.
- Requiere RAM abundante y NVMe: sin suficiente RAM, el rendimiento depende de la lectura de expertos y de la tabla n-gram desde disco.
- La tabla n-gram PLE no esta incluida en el artefacto y debe descargarse por separado (20,5 GB en FP8 o 34,5 GB en BF16 P12).
- La variante BF16 P12 de la tabla solo se valido funcionalmente en este artefacto; su calidad y velocidad se midieron en los artefactos NVFP4.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el artefacto ni sobre el motor.
- Sin descargas ni likes registrados: no hay evidencia de uso en produccion ni validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Commit requerido: https://github.com/Wallawalla47/Infernix/commit/f07ff163c
- Alternativa NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Alternativa NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
