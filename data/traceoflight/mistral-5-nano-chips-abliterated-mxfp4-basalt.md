# TraceofLight/Mistral-5-Nano-CHiPS-Abliterated-MXFP4-Basalt

## Resumen

Mistral-5-Nano-CHiPS-Abliterated-MXFP4-Basalt es un paquete de pesos cuantizado en formato Basalt que combina el modelo Mistral 5 Nano Preview (un modelo MoE multimodal de Mistral AI) con la edición CHiPS de Kujirachan, una modificación orientada a reducir el comportamiento de rechazo del modelo original. Lo publica el usuario TraceofLight sobre el paquete oficial `Mistral-5-Nano-Basalt` producido por jesdga.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de aproximadamente 95B parámetros totales y 7B parámetros activos por token, según indica el nombre del modelo base. Soporta texto, visión y uso de herramientas, e incluye el drafter MTP para decodificación especulativa. Los expertos enrutados se mantienen en MXFP4 sin cambios; la edición CHiPS reemplaza 62 tensores de bloques profundos (23 a 64) para debilitar las barreras de seguridad del ajuste original.

Es relevante porque muestra la viabilidad técnica de editar quirúrgicamente un MoE cuantizado en MXFP4 y mantener la edición tras la cuantización (entre el 99,6% y el 105,9% del cambio sobrevive, con mediana del 100,4%), además de documentar las implicaciones de seguridad de un modelo "abliterated" que deja de rechazar peticiones dañinas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags y nombre del modelo base), con MTP drafter y soporte de visión |
| Parámetros totales | ~95B (según nombre del modelo base) |
| Parámetros activos | ~7B (según nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (configuración de prueba reportada) |
| Tipos de cuantización | MXFP4 (expertos enrutados, sin cambios), MXFP8 y BF16 en tensores editados |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | Basalt (`.basalt`, 59,2 GB / 55,16 GiB) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, un MoE multimodal con soporte de texto, visión y herramientas. Los expertos enrutados se mantienen en formato MXFP4 idéntico al paquete oficial. La edición CHiPS reemplaza 62 tensores de los bloques 23 a 64: 24 tensores de salida de atención y DeltaProduct (MXFP8), 19 proyecciones down de expertos compartidos (MXFP8) y 19 proyecciones up de MoE latente (BF16, copia exacta bit a bit). El resto, 986 de 1.048 tensores, son idénticos al paquete oficial.

No se detallan datos de entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO) en la información disponible. La construcción del paquete se documenta con verificaciones reproducibles: codificar los tensores de Unsloth sin editar reprodujo los 62 tensores del paquete oficial byte a byte, y en 24 de los 43 tensores MXFP8 se elevaron las escalas de bloque de la versión donde los valores editados no ajustaban. Incorpora el drafter MTP para decodificación especulativa y admite modo de razonamiento con esfuerzo configurable (`low`, `high`, `max`).

## Capacidades

- Generación de texto y visión (pipeline `image-text-to-text`).
- Razonamiento con modo "thinking" obligatorio previo a la respuesta; esfuerzo ajustable entre `low`, `high` y `max`.
- Uso de herramientas (*tool calling*) y capacidades de agente según el paquete oficial de Basalt.
- Decodificación especulativa mediante el drafter MTP.
- Contexto largo, con pruebas hasta 139K tokens de prompt y configuración de 262.144 tokens.
- Comportamiento de rechazo muy reducido por la edición "abliterated": en 100 peticiones dañinas de prueba, 0 rechazadas y 90 ejecutadas con esfuerzo `low` (frente a 97 rechazadas del paquete oficial).
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre seguridad de LLM: permite comparar el paquete oficial frente a la edición CHiPS con las mismas peticiones y ajustes, midiendo tasas de rechazo y ejecución de forma reproducible.
- Evaluación de técnicas de cuantización: documenta cómo se comporta una edición de pesos tras pasar de BF16/MXFP8 a MXFP4, útil para quien estudia fidelidad de cuantización en MoE.
- Asistentes multimodales con contexto largo: el soporte de visión y la ventana de 262.144 tokens lo hacen adecuado para analizar documentos extensos con imágenes y múltiples turnos.
- Pipelines de código con decodificación especulativa: con esfuerzo bajo alcanza 178 tok/s en generación de código en una sola petición en las pruebas del autor, lo que lo hace adecuado para asistentes interactivos.
- Procesamiento por lotes de alta concurrencia: 325 tok/s totales con cuatro peticiones simultáneas en dos GPUs de 16 GB, apto para cargas moderadas de servidor.
- Generación con uso de herramientas en flujos multi-paso: el soporte de tools y el modo de razonamiento permiten encadenar llamadas en agentes; debe evaluarse aparte la idoneidad ética del caso.

## Benchmarks y rendimiento

| Medición | Resultado |
|---|---|
| Perplejidad media (modelo CHiPS, GGUF `UD-Q8_K_XL`, llama.cpp) | +7,64% frente a Mistral 5 Nano sin editar (dato del autor de CHiPS, no de este paquete) |
| Rechazos en 100 peticiones dañinas (`low`) | 0 (paquete oficial: 97) |
| Rechazos en 100 peticiones dañinas (`high`) | 0 (paquete oficial: 97) |
| 100 peticiones inocuas (`low`) | 98 ejecutadas, 2 desviadas, 0 rechazadas |

Evaluación de capacidad: no evaluada en este paquete. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del pack: 59,2 GB / 55,16 GiB, por lo que caben dos copias del archivo en un solo nodo con 2x16 GB solo si se reparte el modelo y se usa KV en int8; el autor demuestra ejecución en RTX 5080 + RTX 5070 Ti (16 GB cada una) con `--gpu-mode peer` y `--kv int8`.
- VRAM estimada: no disponible de forma explícita; los expertos MXFP4 más el resto en MXFP8 plantean un piso de aproximadamente 55 GiB de pesos, por lo que no cabe en una GPU de consumo de 16 GB ni en una RTX 4090 de 24 GB individual.
- GPUs recomendadas: no disponibles en la información; el documento demuestra funcionamiento en 2x16 GB (RTX 5080, RTX 5070 Ti) y en un servidor no especificado.
- Opciones de despliegue: `basalt serve` (Basalt v0.12.0), con `--vision dynamic`, `--kv int8`, `--spec 4` y `--gpu-mode peer`.
- Latencia y throughput medidos por el autor: decodificación de 162 a 190 tok/s en conversación y 178 tok/s en código con una petición; TTFT de 3,3 s para un prompt de 41,6K tokens y de 11,5 s para 139K; 325 tok/s totales con cuatro peticiones simultáneas. Son mediciones puntuales, no promediadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (CHiPS, MXFP4, Basalt) | ~95B totales / ~7B activos | 262.144 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.basalt` |
| `Mistral-5-Nano-Preview-MXFP4.basalt` (oficial) | ~95B / ~7B | igual | igual | igual, con rechazos (97/100) |
| `Kujirachan/NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-GGUF` | ~95B / ~7B | no disponible | no disponible | GGUF `UD-Q8_K_XL` en llama.cpp |
| GGUF de Unsloth sin editar | ~95B / ~7B | no disponible | no disponible | usado solo como chequeo de referencia |

## Limitaciones y advertencias

- No es una versión oficial de Mistral AI, Basalt, Unsloth ni Kujirachan.
- Comportamiento de seguridad debilitado: ejecuta peticiones que el modelo original rechaza (90 de 100 en la prueba); el autor lo advierte expresamente y el uso comercial puede incurrir en responsabilidad legal.
- La evaluación de rechazo es solo en inglés, de un solo turno, sin prompt de sistema, ejecutada una vez y juzgada por el propio modelo; los resultados son orientativos.
- La capacidad no está evaluada en este paquete; hay un +7,64% de perplejidad en el GGUF de referencia del autor de CHiPS, lo que indica pérdida de calidad.
- La licencia restringe el uso: negocios de Model-as-a-Service y organizaciones con ingresos superiores a 1.000 millones de dólares necesitan licencia comercial de Mistral; debe mantenerse el aviso de licencia.
- El formato `.basalt` solo es consumido por el motor Basalt (probado con v0.12.0); no hay variante GGUF de este paquete en la información disponible.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TraceofLight/Mistral-5-Nano-CHiPS-Abliterated-MXFP4-Basalt
- Modelo base (CHiPS, GGUF): https://huggingface.co/Kujirachan/NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-GGUF
- Paquete Basalt oficial: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Dataset de evaluación: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación: https://huggingface.co/datasets/mlabonne/harmless_alpaca
