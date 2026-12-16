# WaveCut/Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all

## Resumen

Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all es un artefacto cuantizado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros con aproximadamente 3.000 millones activos por token, desarrollado originalmente por Qwen y cuantizado por Huawei Computing Systems Lab (Huawei-CSL) mediante su metodo MACaQ. Este repositorio concreto, publicado por el usuario WaveCut, empaqueta el GGUF resultante en el formato del motor de inferencia NInfer v3, especificamente en la bifurcacion NInfer-all, que anade soporte para esta familia de modelos y sus formatos `gguf_*`.

El modelo resuelve el problema de ejecutar un MoE de 35B en hardware de consumo, en concreto una RTX 4090, gracias a una cuantizacion mixta de 3,00 bits por peso o menos en el decodificador, con tipos ggml distintos por capa y proyeccion de expertos, y un refinamiento selectivo de pesos (MACaQ). Incluye torre de vision, bloque MTP (multi-token prediction) y un head de propuesta de 131.072 filas para decodificacion especulativa, todo dentro de un repositorio de 14,6 GB.

Es relevante ahora porque demuestra que un MoE multimodal de 35B puede caber y decodificar a velocidades practicas (en torno a 250-350 tok/s segun el autor) en una unica GPU consumer, a costa de depender de un fork no oficial del motor y de una cuantizacion agresiva que introduce degradacion medible en perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, embedding n-gram con hash (PLE), torre de vision y bloque MTP |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta de 3,00 bits/peso o menos en el decodificador: expertos enrutados IQ2_XS/IQ2_S (gate/up) e IQ2_S/IQ3_XXS/IQ3_S (down); expertos compartidos Q8_0; capas QSA en Q6_K con indexador BF16; capas Gated DeltaNet en Q5_K/Q6_K/Q8_0; head de salida Q6_K; tabla de tokens IQ4_NL; routers BF16; proyecciones n-gram BF16; torre de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, con bloques ggml originales multiplicados in-place por el motor) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de 40 capas que combina 30 capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y 10 capas de atencion dispersa (QSA). Cada capa dispone de 256 expertos enrutados, de los que se activan 8 por token mas un experto compartido, lo que da lugar a unos 3.000 millones de parametros activos sobre un total de 35.000 millones. Se anaden un embedding n-gram con hash (PLE, probablemente "position/layer embedding" o similar), una torre de vision para entrada image-text-to-text y un bloque MTP (multi-token prediction).

El entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion disponible: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion posterior: Huawei-CSL asigna a cada capa y proyeccion de expertos su propio tipo ggml (gate y up en IQ2_XS en 24 capas e IQ2_S en 16; down en IQ2_S en 6 capas, IQ3_XXS en 18 e IQ3_S en 16) y refina selectivamente ciertos pesos de expertos dentro de esos formatos mediante MACaQ (paper arXiv:2611.10649). El artefacto de WaveCut conserva los bloques del GGUF y el motor NInfer-all los multiplica in-place, sin recuantizar. Como innovacion destacable, el head de propuesta usa 131.072 filas del head de salida (los tokens mas frecuentes del corpus de ranking del repositorio) para proyectar borradores en decodificacion especulativa, verificados despues por el head completo; este archivo lleva el primer bloque MTP de Qwen y no incluye drafter DFlash2.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con torre de vision en BF16 (0,9 GB).
- Razonamiento y matematicas: capacidad esperable por la familia Qwen4, aunque no hay evaluaciones publicadas en la informacion disponible.
- Generacion de codigo: no hay datos especificos en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio figura como no disponible.
- Decodificacion especulativa con MTP: bloque MTP de Qwen y head de propuesta de 131.072 filas, con hasta dos borradores MTP segun las cifras del autor.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 4090: el artefacto ocupa 14,6 GB y esta disenado para caber en 24 GB de VRAM, permitiendo ejecutar un modelo de 35B con ~3B activos en un equipo de escritorio con NInfer-all.
- Asistente multimodal de escritorio: al incluir torre de vision, puede procesar imagenes y texto en local para tareas de descripcion, extraccion de informacion de capturas o documentos escaneados, sin enviar datos a la nube.
- Generacion de texto de alta velocidad en local: con decodificacion especulativa MTP (253 tok/s sin borradores y 352 tok/s con dos borradores, segun el autor), es adecuado para aplicaciones interactivas donde la latencia percibida importa.
- Prototipado de investigacion sobre cuantizacion: el repositorio permite comparar tres esquemas (MACaQ-R, GSQ-RCO y QUASAR) con perplejidades de 6,211, 6,275 y 6,860 respectivamente, util para estudiar el compromiso entre tamano, velocidad y calidad.
- Evaluacion de motores de inferencia alternativos: sirve como banco de pruebas para NInfer-all frente a llama.cpp u otros motores, dado que los formatos `gguf_*` solo existen en el fork.
- Despliegue en entornos con restricciones de memoria: para servidores con GPU de 16-24 GB donde un modelo de 35B en BF16 (unos 70 GB) seria inviable, esta cuantizacion de ~3 bits reduce el requisito en mas de un 75%.
- Experimentacion con decodificacion especulativa: el head de propuesta y el bloque MTP permiten medir el impacto de distintos numeros de borradores en throughput.

## Benchmarks y rendimiento

El autor publica datos de perplejidad y velocidad comparando las tres cuantizaciones de 3 bits de la familia:

| Metrica | MACaQ-R 3bit (este) | GSQ-RCO IQ2_S | QUASAR IQ2_S |
|---|---|---|---|
| Tamano | ~14 GiB | 13,94 GiB | 13,93 GiB |
| Perplejidad | 6,211 | 6,275 | 6,860 |
| Velocidad sin borradores | 253 tok/s | 285 tok/s | 285 tok/s |
| Velocidad con 2 borradores MTP | 352 tok/s | 418 tok/s | 383 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que la perplejidad mas baja no prueba que este archivo sea el mas cercano al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 14,6 GB; con la torre de vision (0,9 GB) y los buffers del motor, el consumo real ronda los 16-18 GB, por lo que cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 4090 (etiqueta explicita del repositorio), y por capacidad de memoria tambien A100 40/80 GB, H100, RTX 3090/4080 de 24 GB o superiores.
- Cabe en GPU consumer: si, en tarjetas con 24 GB de VRAM (RTX 3090, 4080, 4090) o superiores; en 16 GB es dudoso y en 12 GB no cabe.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut sobre Neroued/ninfer), en la release 2026-12-15.1 o posterior, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el archivo porque la familia de modelo y los formatos `gguf_*` solo existen en el fork. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: 253 tok/s sin borradores y 352 tok/s con dos borradores MTP, segun el autor, presumiblemente en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-3bit (este) | 35B totales, ~3B activos | no disponible | Perplejidad 6,211; 253/352 tok/s | Apache 2.0 | NInfer-all unicamente |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S | 35B totales, ~3B activos | no disponible | Perplejidad 6,275; 285/418 tok/s | Apache 2.0 | NInfer-all unicamente |
| Qwen4-35B-A3B-QUASAR-IQ2_S | 35B totales, ~3B activos | no disponible | Perplejidad 6,860; 285/383 tok/s | Apache 2.0 | NInfer-all unicamente |
| Qwen4-35B-A3B-UD-IQ4_XS | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | NInfer-all (20,15 GiB) |

## Limitaciones y advertencias

- Dependencia de un fork no oficial: el artefacto solo funciona en NInfer-all; las builds estandar de NInfer lo rechazan. Esto implica menor mantenimiento, menor comunidad y riesgo de abandono del proyecto (el autor solicita patrocinadores para sufragar las GPU).
- Cuantizacion agresiva: ~3 bits por peso en el decodificador con expertos en IQ2_XS/IQ2_S e IQ3_XXS, lo que introduce degradacion de calidad medible (perplejidad 6,211 frente a valores no publicados del modelo original en BF16).
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que la calidad en tareas concretas es desconocida.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo base con posible ajuste, hereda los sesgos del entrenamiento original de Qwen4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion de 3 bits puede incrementarlo.
- Idioma: el campo de idiomas no esta disponible, aunque la familia Qwen suele estar orientada a chino e ingles; el soporte de espanol no esta verificado.
- Longitud de contexto: no disponible; las capas Gated DeltaNet y QSA sugieren contexto largo, pero no hay cifra confirmada.
- Licencia Apache 2.0: permite uso comercial, pero el codigo del motor NInfer-all tiene su propia licencia no detallada en la informacion disponible.
- El head de propuesta usa solo 131.072 filas del vocabulario, seleccionadas por frecuencia en el corpus de ranking del repositorio; la calidad de los borradores depende de esa seleccion.
- Fecha de creacion del repositorio: diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all
- Modelo base (GGUF cuantizado): https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork del motor): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release concreta de verificacion: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-15.1
- NInfer upstream: https://github.com/Neroued/ninfer
- MACaQ (repositorio de Huawei-CSL): https://github.com/huawei-csl/MACaQ
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Variante GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Variante QUASAR IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
