# OnileIT/Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3

## Resumen

Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3 es un artefacto cuantizado del modelo Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud y reempaquetado por el usuario OnileIT para el motor de inferencia NInfer. Se trata de una conversión directa desde los safetensors BF16 oficiales mediante la receta `qwen3_8_flash_next_q8`, que produce un contenedor autocontenido con expertos en Q8_0, atención en Q8, cabeza de salida en Q6 y una torre de visión en BF16. El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, con capacidades multimodales de imagen-texto.

La relevancia de este artefacto radica en que es la única receta de Qwen4 que soporta tensor parallelism en NInfer, gracias a sus bancos de expertos en formato GGUF Q8_0. Incorpora además el bloque MTP (multi-token prediction) para decodificación especulativa, una tabla n-gram embebida de 160 millones de filas y la torre de visión propia del checkpoint oficial. Todo ello en un único fichero de 60,1 GB que no requiere artefactos secundarios ni mmproj externo.

El modelo está pensado para despliegues en hardware de consumo de gama alta: la model card reporta su funcionamiento verificado en 2 GPUs RTX 5090 con 24 GB cada una, alcanzando ~220 tokens por segundo en decodificación y ~8.000 tokens por segundo en prefill de 100K. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, Gated DeltaNet, torre de visión y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 131.072 tokens por slot; pool KV de 524.288 tokens (4 slots); 768K sin caché host/disk; 1M carga pero falla el primer prefill de 16K con la torre residente |
| Tipos de cuantizacion | Expertos Q8_0 (g32, escalas FP16), atención/Gated DeltaNet/embedding Q8 (g32, FP16), cabeza de salida Q6 (g64), torre de visión BF16, normas/routers/hyper-connections/controles GDN BF16/FP32, tabla n-gram FP8 E4M3 con escalas FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor NInfer (`.ninfer`), 1177 objetos en un fichero; 60,1 GB en disco; 38,2 GiB residentes en GPU con la torre de visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token. La model card del artefacto menciona componentes específicos: capas de atención, bloques Gated DeltaNet (GDN), hyper-connections y un bloque MTP (multi-token prediction) para decodificación especulativa. La torre de visión tiene profundidad 27, hidden 1152, patch 16 y `out_hidden_size` 2048, que coincide con el `hidden_size` del texto. El artefacto incluye además una tabla n-gram embebida de 160.003.584 filas × 128 con filas en FP8 E4M3 y escalas FP16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La conversión del artefacto se realizó con la receta `qwen3_8_flash_next_q8` y el manifiesto `Qwen4-35B-A3B-q8-vision-ninfer-v3.ninfer.conversion.json` documenta cada objeto, su dtype y su tensor de origen. La conversión tarda unos ocho minutos en 20 núcleos de CPU con `torch 2.15.0+cpu`.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 131.072 tokens por slot).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): descripción de formas, colores y contenido visual.
- Decodificación especulativa mediante bloque MTP con 2 tokens de borrador y modo adaptativo.
- Soporte de tensor parallelism para repartir el modelo entre varias GPUs.
- Gestión avanzada de caché KV: pool de 524.288 tokens, caché en host y en disco, restauración de caché.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en producción: el modelo puede recibir una imagen y generar descripciones textuales precisas, como demuestra la prueba verificada con un círculo rojo sobre un rectángulo azul. Adecuado para tareas de accesibilidad, moderación de contenido visual o etiquetado automático.
- Procesamiento de documentos largos con contexto extendido: con 131.072 tokens por slot y un pool KV de 524.288 tokens, puede analizar contratos, informes o expedientes completos en una sola pasada sin truncar.
- Asistentes conversacionales multi-turno: la ventana de contexto larga y la caché KV en disco permiten mantener conversaciones extensas con historial completo, restaurando el estado entre sesiones.
- Despliegue en estaciones de trabajo con 2 GPUs de consumo: el artefacto está verificado en 2× RTX 5090 con 24 GB, lo que permite montar un servidor de inferencia local con ~220 t/s de decodificación.
- Generación de código y razonamiento técnico: aunque no se han publicado benchmarks específicos en la información disponible, el modelo base Qwen4-35B-A3B está orientado a tareas de razonamiento y generación; la cuantización Q8 conserva precisión alta en los expertos.
- Investigación en decodificación especulativa: el bloque MTP con draft de 2 tokens y modo adaptativo sirve como banco de pruebas para estudiar el impacto de la predicción multi-token en latencia y throughput.
- Servicio de inferencia con tensor parallelism: la receta Q8_0 es la única de Qwen4 que soporta tensor parallelism en NInfer, lo que la hace adecuada para entornos que necesitan repartir el modelo entre GPUs.

## Benchmarks y rendimiento

La model card indica que la página completa de benchmarks (MMLU-Pro, GSM8K, IFEval, HumanEval y comparación con Qwen3.8-27B) está en medición y se añadirá próximamente. Los únicos datos medidos disponibles son de rendimiento de inferencia en 2× RTX 5090 (tensor parallel, sin P2P, PCIe Gen5 x8, KV `rk8v4`, visión residente, MTP draft 2):

| Metrica | Valor |
|---|---|
| Carga del modelo | 38,2 GiB de pesos, motor listo en 12–23 s |
| Decodificación | ~220 t/s en completaciones de 256 tokens (228 t/s mejor configuración) |
| Prefill 16K | ~7,0–7,5k t/s |
| Prefill 100K | ~8,0k t/s |
| Pool KV | 524.288 tokens (4 slots × 131.072), 4,4–5,8 GiB libres por GPU |
| Consumo | ~305 W por GPU en decodificación |
| Latencia de visión | 0,3 s en la prueba de descripción de imagen |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 38,2 GiB residentes con la torre de visión incluida; 60,1 GB en disco.
- GPUs recomendadas: 2× RTX 5090 (24 GB cada una), verificado con CUDA 13.1 para `sm_120`. Se requieren al menos 2 GPUs de 24 GB o más con tensor parallel.
- Cabe en GPU de consumo: sí, en 2× RTX 5090. No cabe en una sola GPU de 24 GB por el requisito de 38,2 GiB residentes.
- Opciones de despliegue: NInfer-all (no NInfer estándar), verificado en la versión `2026-12-03.2` (commit `799b3c74`). La familia Qwen4, los formatos `gguf_*` y la visión a hidden 2048 solo existen en `iamwavecut/ninfer-all`.
- Latencia y throughput: ~220 t/s de decodificación, ~7,0–7,5k t/s de prefill a 16K, ~8,0k t/s a 100K, ~305 W por GPU en decodificación.
- Configuración de despliegue: `--vision-residency resident` es obligatorio; `cpu` y `overlay` se rechazan para esta familia. Tensor parallel con `--tensor-split 1,1`, transporte automático.
- Caché: opciones de caché KV en host (`--host-kv-mib 12000`) y en disco (`--disk-kv-gib 300`, `--disk-kv-restore`).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (NInfer v3, este artefacto) | 35B | 3B | 131.072 por slot; pool 524.288 | Apache 2.0 | NInfer, 60,1 GB |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B | 3B | No disponible | Apache 2.0 | Safetensors BF16 |
| Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | No disponible |

La model card menciona una comparación con Qwen3.8-27B que se añadirá a la página de benchmarks, pero los datos no están disponibles todavía. No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El artefacto requiere NInfer-all, no NInfer estándar; la familia Qwen4, los formatos `gguf_*` y la visión a hidden 2048 solo existen en `iamwavecut/ninfer-all`.
- `--vision-residency resident` es obligatorio; los modos `cpu` y `overlay` se rechazan explícitamente para esta familia.
- Con la torre de visión residente, un contexto de 1M carga pero el primer prefill de 16K agota la memoria; el contexto práctico verificado es de 512K con todas las capas de caché y 768K sin caché host/disk.
- El artefacto está verificado únicamente en 2× RTX 5090 con CUDA 13.1 para `sm_120`; no hay datos de funcionamiento en otras GPUs.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K, IFEval) en la información disponible, por lo que no se puede evaluar su rendimiento frente a alternativas.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones del artefacto se documentan en `NOTICE` y la licencia se reproduce en `LICENSE`; conviene revisar ambos ficheros antes de un despliegue en producción.
- El artefacto tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/OnileIT/Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
