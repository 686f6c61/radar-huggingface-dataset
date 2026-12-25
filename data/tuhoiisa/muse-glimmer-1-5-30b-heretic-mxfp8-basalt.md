# tuhoiisa/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt es un empaquetado en un único archivo del modelo multimodal Muse-Glimmer-1.5-30B en su variante "Heretic" (abliterada y sin censura), convertido a MXFP8 de 8 bits y al formato Basalt v2 (`.basalt`). Lo publica el usuario tuhoiisa a partir del checkpoint de synthetic0x/Muse-Glimmer-1.5-30B-Heretic, que a su vez deriva del modelo base de meta-models. El archivo, de 30,14 GiB (32,4 GB), incluye el decoder denso de 52 capas, el embedding de tokens, la cabeza de salida, una torre de visión/vídeo ViT-G/14 de 50 capas y un borrador especulativo DFlash-2 de bloques de 16 tokens.

El problema que resuelve es el de disponer de un checkpoint multimodal de 30B en precisión de 8 bits con un único fichero autocontenido, pensado para servirse con el motor Basalt desde v0.10.0 en tarjetas de 32 GB o en configuraciones multi-GPU. Al ser una cuantización MXFP8 con escalas de bloque potenciales de dos por cada 32 valores, el autor reporta una fidelidad claramente superior a los empaquetados de 4 bits (KLD medio de 0,0084 frente a 0,0493 de NVFP4).

Su relevancia es acotada: se trata de una conversión recién publicada (24 de diciembre de 2026), sin descargas ni validación local en `sm_120`, por lo que debe tratarse como un artefacto experimental de cuantización más que como un despliegue listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decoder de 52 capas) con torre de visión/vídeo ViT-G/14 de 50 capas y borrador especulativo DFlash-2 |
| Parametros totales | 30B (nominal, segun el nombre del modelo); reparto exacto no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8 (8 bits, formato E4M3 con escalas de bloque en potencias de dos cada 32 valores); KV cache opcionalmente en int8 |
| Idiomas soportados | Inglés (en) y multilingüe (sin listado de idiomas concretos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`), archivo único de 30,14 GiB (32,4 GB); conversión directa desde safetensors BF16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer denso con 52 capas de decoder, emparejado con una torre de visión y vídeo ViT-G/14 de 50 capas atribuida a Meta (1,61 GiB, copiada byte a byte desde meta-models/Muse-Glimmer-1.5-30B-NVFP4) y con un borrador especulativo DFlash-2 (1,74 GiB) que predice bloques de 16 tokens para decodificación especulativa. El pack ocupa unos 26,8 GiB de pesos residentes en GPU.

La cuantización se realiza con el conversor `tools/convert/convert.py` del proyecto jesdga95/basalt, partiendo del checkpoint BF16 del modelo Heretic. No hay información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ni sobre el procedimiento de abliteración empleado para producir la variante Heretic. El autor indica que no ha ejecutado inferencia local sobre `sm_120`, por lo que el comportamiento del empaquetado no está validado en la práctica.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con torre ViT-G/14 para imágenes y vídeo.
- Razonamiento explícito con niveles de esfuerzo configurables: `reasoning_effort` admite `low`, `medium`, `high` y `xhigh` (etiquetas think en la model card).
- Generación de código, según las etiquetas del repositorio (`coding`, `reasoning`).
- Decodificación especulativa integrada mediante el borrador DFlash-2 de bloques de 16 tokens, activable con `--spec 16`.
- Atención con visión dinámica (`--vision dynamic`) y caché KV en int8 (`--kv int8`).
- Modelo "uncensored" / abliterated: se ha eliminado la capa de rechazo, lo que amplía el rango de respuestas pero elimina las salvaguardas habituales.
- Soporte multilingüe declarado en las etiquetas, sin detalle de idiomas cubiertos.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imágenes en un solo archivo: el pack autocontenido incluye torre de visión y decoder, de modo que un único `basalt serve` permite procesar capturas, diagramas o páginas escaneadas sin descargar componentes adicionales.
- Servicio de razonamiento en una única GPU de 32 GB: el modelo denso de 30B en MXFP8 con ~26,8 GiB de pesos encaja en tarjetas como RTX 5090, RTX PRO 6000 o DGX Spark, útil para entornos con presupuesto de una sola tarjeta.
- Despliegue multi-GPU con reparto de capas: `--gpu-mode split` permite partir el modelo entre varias GPU cuando no se dispone de una tarjeta de 32 GB (el modo `peer` no está soportado).
- Generación de código y asistencia técnica en pipelines internos: las etiquetas `coding` y `reasoning` lo orientan a tareas de programación; conviene validar la calidad real, ya que no se publican benchmarks.
- Aplicaciones de IA sin filtros de rechazo: la variante Heretic abliterada es adecuada para investigación sobre comportamiento de modelos, evaluación de sesgos o generación creativa con contenido sensible, siempre con supervisión humana por la ausencia de salvaguardas.
- Evaluación de cuantización: el pack sirve para medir la degradación real de MXFP8 frente a BF16 en tareas multimodales, dado que el autor reporta KLD de 0,0084 frente a 0,0493 en NVFP4.
- Inferencia con baja latencia por decodificación especulativa: activando el borrador DFlash-2 (`--spec 16`) se acelera la generación en escenarios de chat o autocompletado con contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la divergencia de cuantización reportada por el autor: KLD medio de 0,0084 para MXFP8 frente a 0,0493 para NVFP4, medido frente a BF16 en la referencia de Basalt. No hay cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26,8 GiB de pesos residentes en GPU, con el archivo completo de 30,14 GiB; el borrador especulativo y la torre de visión suman 1,74 GiB y 1,61 GiB respectivamente, con parte de ese peso ya contabilizada en el total.
- GPU recomendadas por el autor: 32 GB o más de VRAM, es decir, RTX 5090, RTX PRO 6000 o DGX Spark en configuración de una sola tarjeta.
- Reparto multi-GPU: soportado mediante `--gpu-mode split`; el modo `peer` no está soportado para este modelo denso.
- Encaje en GPU de consumo: únicamente en tarjetas de 32 GB como la RTX 5090; no cabe en tarjetas de 16 GB o 24 GB sin reparto multi-GPU.
- Opciones de despliegue: motor Basalt v0.10.0 o superior, arquitectura `museglimmer`, mediante `basalt serve`. No se indican conversiones a GGUF, ni soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El autor advierte de que no ha ejecutado inferencia local sobre `sm_120`, por lo que no hay mediciones reales.
- Muestreo recomendado: `temperature=1.0`, `top_p=0.95`, `top_k=64`, con `reasoning_effort` en `low`, `medium`, `high` o `xhigh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt | 30B (dato nomimal, reparto no disponible) | No disponible | `.basalt`, MXFP8 8 bits, archivo único con visión y borrador | Apache 2.0 | Repo tuhoiisa, 0 descargas |
| Muse-Glimmer-1.5-30B-Heretic | No disponible | No disponible | BF16 safetensors | No disponible en la información | Repo de synthetic0x |
| Muse-Glimmer-1.5-30B-NVFP4 | No disponible | No disponible | NVFP4 (4 bits) | No disponible en la información | Repo de meta-models |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | No disponible | No disponible | NVFP4 (borrador especulativo) | No disponible en la información | Repo de meta-models |

El diferencial medible frente a la versión NVFP4 de 4 bits es la pérdida de calidad: KLD de 0,0084 frente a 0,0493. No hay datos publicados de rendimiento de tareas que permitan comparar el modelo Heretic con los checkpoints oficiales.

## Limitaciones y advertencias

- Riesgo de alucinación: no hay benchmarks publicados; sin mediciones de rigor no es posible acotar la tasa de error, especialmente en tareas de razonamiento prolongado.
- Ausencia de salvaguardas: la variante Heretic está abliterada y etiquetada como `uncensored`, por lo que no rechazará solicitudes dañinas; requiere supervisión y políticas de uso propias.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio añade un `USAGE_POLICY.md` que debe revisarse antes de desplegar.
- Validación local pendiente: el autor indica explícitamente que no ha ejecutado inferencia en `sm_120`, lo que supone un riesgo de incompatibilidad no comprobada.
- Dependencia de motor: el formato `.basalt` exige Basalt v0.10.0+; no hay rutas de despliegue estándar (vLLM, llama.cpp, Ollama) indicadas.
- Contexto desconocido: no se declara la longitud de ventana, dato crítico para planificar aplicaciones multi-turno.
- Idiomas: la model card solo afirma inglés y "multilingüe" sin lista de idiomas; no hay evidencia de calidad en castellano.
- Estado experimental: 0 descargas y 0 likes, dos días de antigüedad; el modelo no ha sido evaluado por terceros.
- Función de la cita en el README: el pack es una conversión de una conversión (BF16 a MXFP8), de modo que la degradación puede acumularse respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt
- Modelo base (Heretic): https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Visión NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Borrador especulativo DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor y conversor Basalt: https://github.com/jesdga95/basalt
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
