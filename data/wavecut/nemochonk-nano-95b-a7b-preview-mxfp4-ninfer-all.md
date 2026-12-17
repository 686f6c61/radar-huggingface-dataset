# WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all

## Resumen

NemoChonk Nano 95B-A7B Preview MXFP4 NInfer-all es una conversión comunitaria, publicada por WaveCut, del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo multimodal de tipo mezcla de expertos (MoE) entrenado conjuntamente por Mistral y NVIDIA. El modelo original cuenta con 95,2 mil millones de parámetros totales y activa 6,7 mil millones por token, lo que permite ejecutar una arquitectura de gran tamaño con un coste computacional por token relativamente bajo.

El repositorio empaqueta el modelo en un único archivo de 58,95 GiB en formato NInfer v4, pensado para el motor de inferencia NInfer-all sobre una sola GPU NVIDIA. La conversión preserva los expertos enrutados en precisión MXFP4 (bloques de 32 códigos de 4 bits con escala E8M0), mantiene los tensores BF16 y FP32 en su precisión original e incluye el tokenizador Tekken v15, la plantilla de chat, el codificador de imagen Pixtral y un borrador MTP para decodificación especulativa.

Su relevancia radica en que demuestra que un modelo MoE multimodal de casi 100.000 millones de parámetros puede ejecutarse en una GPU de consumo o de gama de estación de trabajo (16 GB de VRAM) manteniendo los expertos en RAM del sistema o en disco, lo que abre la puerta a despliegues locales de modelos de gran escala con cuantización de bajo nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con codificador de imagen Pixtral y borrador MTP |
| Parametros totales | 95,2 mil millones (95,2B) |
| Parametros activos | 6,7 mil millones por token (6,7B) |
| Longitud de contexto | 1 millón de tokens según el modelo fuente; no validado en NInfer a contexto completo |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (bloques de 32 códigos de 4 bits + escala E8M0); BF16 y FP32 en el resto de tensores |
| Idiomas soportados | No disponibles (la model card no los enumera) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | NInfer v4 (archivo único .ninfer de 58,95 GiB); los pesos originales en safetensors (cuatro shards) son la fuente de la conversión |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B activos por token. Incorpora un codificador de imagen Pixtral para entrada multimodal (image-text-to-text) y un borrador MTP (multi-token prediction) embebido que permite decodificación especulativa. El tokenizador es Tekken v15. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esa información corresponde al modelo original de Mistral y no está incluida en esta conversión.

La conversión de WaveCut reorganiza el orden de los nibbles empaquetados de los expertos MXFP4 para adaptarlos al motor NInfer, conservando los 32 códigos de 4 bits por bloque y su escala E8M0. Todos los tensores BF16 y FP32 permanecen en su precisión original. El archivo incluye además la plantilla de chat, el codificador de imagen y el borrador MTP. NInfer utiliza directamente las matrices BF16 almacenadas, mientras que la referencia de vLLM de Mistral puede emplear MXFP8 en determinadas proyecciones y activaciones, por lo que los resultados numéricos pueden diferir entre motores.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables: `--reasoning-effort low`, `high` o `max` (por defecto, `high`).
- Entrada de imagen mediante `--vision --vision-residency resident`, con soporte de un límite de celdas fusionadas (`--vision-max-merged`).
- Decodificación especulativa con el borrador MTP embebido (`--spec mtp --draft-tokens 3`) y propuestas por copia con `--lookup-ngram`.
- Razonamiento multilingüe: en las pruebas publicadas respondió correctamente a una pregunta de multiplicación en ruso (17 × 23 = 391).
- Capacidad de seguir instrucciones de formato estricto (por ejemplo, responder solo con el nombre de una ciudad).
- No soporta llamadas a herramientas (tool calling) ni vídeo en esta implementación.
- No se documentan capacidades de audio ni de agentes multi-paso.

## Casos de uso

- Inferencia local de un modelo de casi 100B en una GPU de 16 GB: con `--expert-residency host`, los expertos enrutados (44,6 GiB) residen en RAM del sistema y solo 9,3 GiB de pesos fijos van a la GPU, lo que permite ejecutar el modelo en tarjetas como la RTX A4000.
- Asistente multimodal con lectura de imágenes: el modo visión (12,4 GiB de pesos en GPU con 128 celdas fusionadas) permite leer texto en carteles y localizar objetos en imágenes, útil para tareas de accesibilidad o inspección visual.
- Razonamiento con presupuesto de cómputo ajustable: los niveles `low`, `high` y `max` permiten equilibrar latencia y calidad según la tarea, desde respuestas rápidas de una palabra hasta problemas matemáticos complejos.
- Despliegue como servidor compatible con OpenAI: `ninfer-serve` expone un endpoint de chat que separa el razonamiento en un campo propio, lo que facilita integrarlo en aplicaciones existentes que consumen la API de OpenAI.
- Generación acelerada con decodificación especulativa: el borrador MTP embebido reduce la latencia en generaciones largas, adecuado para entornos interactivos con presupuesto de VRAM limitado.
- Evaluación de arquitecturas MoE de gran escala en investigación: el formato NInfer y la colocación selectiva de expertos (host, disco o dispositivo) permiten estudiar el compromiso entre memoria, latencia y throughput sin necesidad de clústeres multi-GPU.
- Procesamiento de documentos con contexto largo: aunque el contexto completo de 1M tokens no está validado en NInfer, se han probado ventanas de 512 y 2048 tokens con éxito en la RTX A4000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas realizadas (respuesta "Paris" a la capital de Francia, 391 para 17 × 23 en ruso, lectura de un 24 en un cartel y localización del sol a la derecha) son comprobaciones cortas que no establecen puntuaciones de benchmark ni equivalencia con otro motor.

## Requisitos de hardware

- VRAM para pesos de texto fijos en GPU: aproximadamente 9,31 GiB (modo texto), 9,46 GiB con tres borradores MTP y 12,4 GiB en modo imagen con 128 celdas fusionadas permitidas.
- VRAM para colocación completa en dispositivo: aproximadamente 53,9 GiB solo para los pesos de texto.
- RAM del sistema en modo host: 44,6 GiB adicionales para los expertos enrutados en RAM fijada (pinned), más espacio para el sistema operativo, activaciones, caché KV, transferencias de expertos y caché del dispositivo.
- Alternativa con menos RAM: `--expert-residency disk` sobre un SSD local rápido.
- GPU probada: NVIDIA RTX A4000 de 16 GB con CUDA 12.8, un solo request, contexto de 512 tokens y muestreo greedy. La implementación soporta una única GPU.
- Opciones de despliegue: NInfer-all (CLI `ninfer` y servidor `ninfer-serve` con endpoint compatible con OpenAI). Se requiere una versión con soporte de Mistral 5 Nano (build posterior a `2026-12-17.3` o la revisión `7bc7a20` de `master`). La referencia de Mistral para vLLM está disponible en el repositorio Mistral5-NemoChonk-Preview.
- Latencia y throughput: no disponibles; la model card no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview MXFP4 NInfer-all (esta ficha) | 95,2B / 6,7B | 1M (no validado en NInfer) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato NInfer v4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face, safetensors (4 shards) |
| Referencia vLLM de Mistral (Mistral5-NemoChonk-Preview) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | GitHub, motor vLLM |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La implementación NInfer soporta una única GPU; no hay soporte multi-GPU documentado.
- No soporta llamadas a herramientas (tool calling) ni entrada de vídeo.
- El contexto completo de 1M tokens no ha sido validado en NInfer; el contexto real está limitado por la capacidad de hardware y caché (se probaron 512 y 2048 tokens).
- Los resultados numéricos pueden diferir de la referencia de vLLM de Mistral porque NInfer usa las matrices BF16 almacenadas mientras vLLM puede emplear MXFP8 en algunas proyecciones y activaciones.
- Las pruebas publicadas son comprobaciones cortas y no establecen puntuaciones de benchmark ni equivalencia con otros motores.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de atribución y licenciamiento comercial que deben revisarse antes del despliegue.
- No se documentan sesgos conocidos, riesgo de alucinación ni idiomas soportados en la información disponible; deben consultarse en la model card del modelo original.
- El tamaño del repositorio (63,3 GB) y la necesidad de 44,6 GiB de RAM adicional en modo host o un SSD rápido en modo disco son requisitos de infraestructura significativos.
- La conversión es comunitaria y no está respaldada oficialmente por Mistral ni NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Pull request de soporte para Mistral 5 Nano: https://github.com/iamwavecut/ninfer-all/pull/945
- Revisión de código fuente recomendada: https://github.com/iamwavecut/ninfer-all/tree/7bc7a20de293d5605bbe47c3a850ee74b2ec83f7
- Guía de NInfer para Nano: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
- Referencia vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
