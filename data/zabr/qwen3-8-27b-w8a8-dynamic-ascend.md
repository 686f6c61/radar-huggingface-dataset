# zabr/Qwen3.8-27B-W8A8-Dynamic-Ascend

## Resumen

Qwen3.8-27B-W8A8-Dynamic-Ascend es una version cuantizada en INT8 (pesos y activaciones, esquema W8A8 dinamico) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario zabr para su despliegue sobre aceleradores Huawei Ascend (NPU 910B/910C) mediante CANN y ModelSlim. El objetivo es doble: reducir el peso de los pesos de 51,75 GiB a 30,51 GiB (factor 1,696) y desbloquear modos de ejecucion grafica (NPUGraph) que el modelo en BF16 no puede usar en una sola tarjeta de 64 GB.

La arquitectura del modelo base combina 64 capas con 48 capas de Gated DeltaNet (atencion lineal recurrente con relacion 3:1 respecto a GQA) y 16 capas de atencion completa, a las que se suman 27 capas de vision y cabezas MTP integradas. La cuantizacion no es lineal indiscriminada: se protegen de forma selectiva las capas sensibles (144 tensores de `linear_attn` se mantienen en BF16) para evitar la deriva del estado recurrente y el colapso de EOS.

El resultado practico es un drop-in para vLLM-Ascend y SGLang sobre NPU que alcanza 28,4 tok/s de mediana (29,1 de pico) en decodificacion B=1, 25,0 tok/s con 64K de contexto en una sola tarjeta sin OOM, y 159,2 tok/s agregados con concurrencia B=32. Es relevante para equipos que despliegan modelos multimodales grandes en infraestructura Huawei sin acceso a GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 64 capas, 48 Gated DeltaNet (atencion lineal) + 16 atencion completa (3:1 GQA), mas 27 capas de vision y MTP integrado |
| Parametros totales | 27B (modelo base Qwen3.8-27B); no se detalla desglose de parametros activos |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens (64K) configurados en los ejemplos de despliegue |
| Tipos de cuantizacion | W8A8 dinamico (INT8 en pesos y activaciones) con proteccion selectiva de capas en BF16; exportado con ModelSlim AscendV1 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 32,8 GB; pesos cuantizados que ocupan 30,51 GiB) |
| Biblioteca de inferencia | vLLM (vLLM-Ascend) y SGLang NPU |
| Hardware objetivo | Huawei Ascend 910B/910C (CANN 9.0.0) |
| Cobertura de cuantizacion | 352 tensores cuantizados / 1.199 tensores originales |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, una arquitectura hibrida de 64 capas en la que 48 son capas Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) y 16 son capas de atencion completa bajo GQA con proporcion 3:1. Incluye ademas una torre de vision de 27 capas y cabezas de decodificacion especulativa MTP (multi-token prediction) integradas en el mismo checkpoint. El pipeline declarado es image-text-to-text.

La cuantizacion W8A8 dinamica se aplica sobre los modulos dominantes en huella de memoria: 192 matrices `mlp.{gate,up,down}_proj` (que pasan de 31,87 a 15,94 GiB), 64 proyecciones de atencion completa `self_attn.{q,k,v,o}_proj` y 96 proyecciones `linear_attn.{in_proj_qkv,in_proj_z}` (de 7,50 a 3,75 GiB). En cambio, 144 tensores `linear_attn.{in_proj_a,in_proj_b,out_proj}` se mantienen en BF16 para preservar la estabilidad de la puerta de decaimiento y del estado oculto recurrente. La motivacion documentada es que una cuantizacion INT8 ciega sobre todas las capas lineales provoca un pico de valores atipicos de activacion de 19x despues de `final_norm`, con colapso de EOS y deriva del estado recurrente. La exportacion respeta la uniformidad de grupos empaquetados (`qkv_proj`, `gate_up_proj`, `in_proj_qkvz`, `in_proj_ba`), usa cero hooks y verifica 21/21 ficheros de tensores con SHA-256. No se detallan en la informacion disponible datos sobre el corpus de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagen conjuntamente con texto (pipeline image-text-to-text, torre de vision de 27 capas preservada en el proceso de cuantizacion).
- Razonamiento y generacion de codigo (la model card evalua prompts bilingues tipo `en_systems_design`).
- Decodificacion especulativa mediante cabezas MTP integradas intactas en el checkpoint cuantizado.
- Atencion de contexto largo: configurado y verificado a 65.536 tokens en una sola tarjeta Ascend de 64 GB.
- Ejecucion grafica en NPU (NPUGraph / ACLGraph) habilitada por la reduccion de huella de memoria.
- Soporte de servidores de inferencia vLLM-Ascend y SGLang NPU con `--quantization modelslim` o `--quantization ascend`.

## Casos de uso

- Despliegue de chat conversacional multimodal en infraestructura Ascend: con 64K de contexto y 25,0 tok/s en una sola tarjeta 910C a 64K, el modelo sirve conversaciones multi-turno con imagenes sin necesidad de GPUs NVIDIA.
- Servicios de inferencia a escala moderada: con concurrencia B=32 el modelo sostiene 159,2 tok/s agregados (15 peticiones activas y 17 en cola por el limite de la cache de estado Mamba/GDN), adecuado para API interna de un equipo.
- Migracion de un modelo Qwen3.8-27B en BF16 al hardware Ascend: la cuantizacion reduce 21,24 GiB de pesos y unifica 21/21 ficheros verificados con SHA-256, lo que permite un despliegue drop-in con una sola orden de `vllm serve`.
- Evaluacion y prototipado en entornos Huawei: el modelo permite medir el rendimiento real de la arquitectura hibrida GDN con decodificacion especulativa sobre CANN 9.0.0 sin depender de GPUs.
- Generacion de codigo asistida en pipelines internos con presupuesto de memoria acotado: la reduccion de huella deja margen para el pool de KV en una tarjeta de 64 GB.
- Analisis de documentos e imagenes tecnicas en ingles y chino, aprovechando la torre de vision preservada y el contexto de 64K.
- Banco de pruebas de cuantizacion selectiva: el esquema de proteccion por capas documentado (352 tensores cuantizados frente a 1.199 originales) sirve como receta reproducible para cuantizar otros modelos hibridos recurrentes.

## Benchmarks y rendimiento

| Metrica (1x Ascend 910C, 64GB, CANN 9.0.0) | BF16 (referencia) | W8A8_DYNAMIC (este modelo) | Mejora verificada |
|---|---|---|---|
| Decodificacion B=1 (mediana / pico) | 9,3 tok/s (Eager) | 28,4 / 29,1 tok/s (NPUGraph) | 3,05-3,13x combinado |
| Decodificacion B=1 mismo modo grafico (ACLGraph) | 19,22 tok/s | 30,8 tok/s | 1,60x |
| Prefill 2K (sin acierto de cache) | 3,79 s (Eager) | 1,60 s (Eager) | 2,37x |
| Peso de los pesos | 51,75 GiB | 30,51 GiB | 1,696x menor (-21,24 GiB) |
| Contexto 64K en una tarjeta | OOM | 25,0 tok/s, 0 OOM | Habilitado |
| Concurrencia B=32 | no disponible | 159,2 tok/s (15 activas, 17 en cola) | no disponible |
| Perplejidad unica (N=2048) | 6,1695 | 6,4646 (+0,2951) | 11/12 prompts greedy correctos |

Notas de transparencia declaradas por el autor: la comparacion BF16 frente a W8A8 no es estrictamente homogenea en modo grafico (BF16 uso Eager con grafos desactivados porque con 51,75 GiB de pesos solo quedaban 4,34 GiB libres); la comparacion homogenea bajo ACLGraph es 19,22 frente a 30,8 tok/s. En el unico prompt fallido (11/12, `en_systems_design`), el log solo guardo los primeros 160 caracteres, por lo que no se puede confirmar si hubo repeticion real. No se han publicado resultados histologicos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU recomendada para inferencia: una unica Ascend 910C de 64 GB con `--gpu-memory-utilization 0.88`, gracias a los 30,51 GiB de pesos cuantizados.
- Tambien dirigido a Ascend 910B segun la coleccion del autor "Single-Card Ascend 910B/910C Drop-In W8A8".
- No hay informacion sobre encaje en GPU consumer (RTX 4090 o similares): el modelo esta orientado a NPU Ascend con CANN 9.0.0.
- Opciones de despliegue: vLLM-Ascend (`--quantization ascend --tensor-parallel-size 1 --max-model-len 65536`) y SGLang NPU (`--quantization modelslim --device npu --tp-size 1`).
- Latencia y throughput medidos: 1,60 s de prefill para 2K tokens sin cache, 28,4 tok/s de mediana en decodificacion B=1, 159,2 tok/s agregados a B=32.
- Limitacion de concurrencia: la cache de estado Mamba/GDN limita a 15 peticiones activas simultaneas en la configuracion B=32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| zabr/Qwen3.8-27B-W8A8-Dynamic-Ascend | 27B (hibrido GDN) | 65.536 | W8A8 dinamico + BF16 selectivo | Apache 2.0 | Ascend 910B/910C (NPU) |
| Qwen/Qwen3.8-27B (BF16, base) | 27B | 65.536 | BF16 | Apache 2.0 | GPUs/NPU general (64GB+ para 64K) |
| zabr/Qwen3.5-9B-W8A8-Dynamic-Ascend | 9B | no disponible en la informacion | W8A8 dinamico | no disponible en la informacion | Ascend 910B/910C |
| zabr/SenseNova-Loop-9B-W8A8-Dynamic-Ascend | 9B | no disponible en la informacion | W8A8 dinamico | no disponible en la informacion | Ascend 910B/910C |

Los modelos comparables directos son el modelo base BF16 (mismo tamano y contexto, pero sin reduccion de peso ni grafos NPU habilitados a 64K en una tarjeta) y las variantes Ascend de 9B del mismo autor, de menor capacidad pero tambien cuantizadas. No hay en la informacion disponible comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Degradacion de calidad medible: perplejidad de 6,4646 frente a 6,1695 en el modelo BF16 (+0,2951) y 11/12 prompts greedy correctos.
- Ecosistema cerrado a Ascend: requiere CANN 9.0.0 y vLLM-Ascend o SGLang NPU; el tag `--quantization ascend` o `modelslim` no es portable a GPUs NVIDIA/AMD.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni evaluaciones exhaustivas de fidelidad en la informacion disponible; al ser un modelo cuantizado en INT8, cabe esperar mayor sensibilidad en tareas de precision.
- Cobertura de idiomas limitada a ingles y chino; no se declara soporte de castellano.
- Concurrencia acotada por la cache de estado GDN: solo 15 peticiones activas en B=32, con 17 en cola, lo que limita el throughput en cargas de muchos usuarios concurrentes.
- Las comparativas de rendimiento del autor mezclan modos de ejecucion (Eager frente a NPUGraph/ACLGraph); la mejora "de titular" de 3,05-3,13x no es una comparacion estricta de igualdad de condiciones.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B por si incluia terminos adicionales no reflejados en esta ficha.
- Numero de descargas y likes a fecha de creacion: 0; es un modelo recien publicado sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zabr/Qwen3.8-27B-W8A8-Dynamic-Ascend
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Espejo en ModelScope: https://modelscope.cn/models/zabr1314/Qwen3.8-27B-W8A8-Dynamic-Ascend
- Coleccion Ascend W8A8: https://huggingface.co/collections/zabr/single-card-ascend-910b-910c-drop-in-w8a8-6b37770ad617dd42fee292dd
- Modelo companion: https://huggingface.co/zabr/Qwen3.5-9B-W8A8-Dynamic-Ascend
- Modelo companion: https://huggingface.co/zabr/Matrix-Game-4.0-W8A8-Ascend
- Modelo companion: https://huggingface.co/zabr/SenseNova-Loop-9B-W8A8-Dynamic-Ascend
- Repositorio `npu-truth`: https://github.com/zabr1314/npu-truth
- Perfil del autor en GitHub: https://github.com/zabr1314
- Perfil del autor en X: https://x.com/Gprofessor516
- Perfil del autor en ModelScope: https://modelscope.cn/profile/zabr1314
- Contacto tecnico: yulin@yuyuanaigc.com
