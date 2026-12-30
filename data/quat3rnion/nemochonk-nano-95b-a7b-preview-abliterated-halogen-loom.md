# Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom

## Resumen

NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom es una conversión de solo pesos (weights-only) de precisión mixta publicada por Quat3rnion para el runtime Halogen Loom 0.3.0 sobre aceleradores AMD Strix Halo (`gfx1151`). Deriva del modelo base NemoChonk-Nano-95B-A7B-Preview-abliterated, un modelo multimodal de arquitectura tipo Mixture-of-Experts con 95B parámetros totales y 7B activos (según la nomenclatura del propio identificador), y conserva el pipeline `image-text-to-text` gracias a un encoder de visión Pixtral incluido en los pesos.

El propósito de esta variante es empaquetar el modelo en un formato optimizado para ejecución en hardware AMD integrado: los expertos enrutados se almacenan en MXFP4 sin pérdida, mientras que las capas densas de prefill usan cuantización híbrida W4-N16K16 (4,0625 bits por peso) con rotación Sylvester y clipping MSE, y las proyecciones densas de decodificación emplean `Q4_0` alineado. El resultado ocupa unos 54,8 GiB totales (52,5 GiB en texto activo), lo que lo hace relevante ahora porque permite servir un modelo MoE multimodal de 95B parámetros con ventana declarada de 1M de tokens sobre hardware de consumo con VRAM unificada.

La colección también incluye cabecera MTP (`mtp.safetensors`) y soporte para borrador adaptativo DFlash2, pensados para decodificación especulativa. El repositorio no contiene código de inferencia: el programa Loom, el tokenizador y los scripts de instalación residen en el repositorio `peonist-ai/textiles`. La licencia del modelo es la Mistral 5 Ecosystem Open-Weight License, que conviene revisar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con encoder Pixtral; detalles de capas no disponibles |
| Parámetros totales | 95B (según nombre del modelo; no se detalla desglose) |
| Parámetros activos | 7B (según nombre del modelo, "A7B") |
| Longitud de contexto | 1M de tokens (etiqueta `1m-context`; cabecera objetivo de 262K en `aq.safetensors`) |
| Tipos de cuantización | MXFP4 lossless (expertos enrutados), W4-N16K16 4,0625 bpw (densas de prefill), Q4_0 alineado (decodificación densa y LM head), Q4_0 uniforme (`q4_tiny`), BF16/F32 (normas, convoluciones, embeddings, encoder de visión) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license:other`) |
| Formato de pesos | `safetensors` (19 archivos, ~54,8 GiB totales / 52,5 GiB texto activo) |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE de 95B parámetros totales con 7B activos, a la que se añade un encoder de visión Pixtral en BF16 (`vision.safetensors`, 3,11 GiB). Los pesos se distribuyen en 12 archivos de capas (`layers_00` a `layers_66`) que contienen expertos enrutados en MXFP4 sin pérdida combinados con normas y convoluciones en BF16/F32, más archivos específicos para prefill denso, decodificación, embeddings, cabecera MTP y visión.

La innovación técnica principal es el empaquetado de precisión mixta: aplica rotación Sylvester `H_128` sobre las proyecciones que no son `w2`, con clipping de 5 puntos por MSE, para las capas densas de prefill en W4-N16K16, lo que reduce el tamaño en 4,41 GiB respecto a BF16. Las proyecciones `w_beta` y `w_decay` se cuantizan de forma uniforme en `Q4_0` y las proyecciones de decodificación densa junto con la cabecera LM de 262K usan `Q4_0` alineado. También incluye `mtp.safetensors` (1,80 GiB) para predicción multi-token y permite activar DFlash2 para drafting adaptativo. No se dispone de información sobre los datos de entrenamiento, el número de tokens ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de texto multimodal: acepta entrada de imagen y texto (`image-text-to-text`) mediante el encoder Pixtral incluido.
- Razonamiento y generación de código y matemáticas: atributos implícitos en la familia de modelos, sin documentación específica en la model card.
- Ventana de contexto declarada de hasta 1M de tokens (etiqueta `1m-context`), con cabecera objetivo de 262K.
- Decodificación especulativa mediante MTP y DFlash2 (borrador adaptativo activable con `--dflash`).
- Ejecución concurrente: el instalador admite hasta 16 carriles concurrentes (`--slots 16`).
- Tool calling, soporte de agentes, capacidades multilingües y modo "thinking": no disponible en la documentación publicada.

## Casos de uso

- Inferencia local en Strix Halo: despliegue del modelo sobre GPUs AMD con `gfx1151` usando el runtime Halogen Loom y los pesos W4-N16K16, que caben en memoria unificada de 128 GiB con espacio para caché KV.
- Análisis de documentos con imágenes: el encoder Pixtral permite procesar capturas, escaneos o gráficos junto con texto en una misma conversación de largo contexto.
- Procesamiento de contexto largo: con 1M de tokens declarados, se puede alimentar el modelo con bases de código completas o libros técnicos para tareas de resumen y preguntas y respuestas.
- Decodificación especulativa en producción: activando `--dflash` y aprovechando la cabecera MTP para reducir la latencia de generación con borradores adaptativos.
- Servicio multi-lane: con `--slots 16`, se pueden atender hasta 16 sesiones concurrentes en una única máquina, adecuado para demos internas o entornos de desarrollo compartidos.
- Evaluación de modelos abliterated: esta variante sirve para investigar el comportamiento, seguridad y tasas de rechazo de un modelo con las capas de alineamiento modificadas, comparándolo con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan ~54,8 GiB en total; el texto activo ~52,5 GiB. Con caché KV y buffers de ejecución, conviene contar con al menos 64 GiB de memoria unificada.
- GPU recomendadas: AMD Strix Halo (`gfx1151`), que es el objetivo declarado del repo. No se documenta compatibilidad ni rendimiento en NVIDIA (A100, H100, RTX 4090).
- GPU de consumo: cabe en equipos con memoria unificada de 128 GiB; no cabe en GPUs consumer con 24 GiB o menos.
- Opciones de despliegue: runtime Halogen Loom 0.3.0 mediante `tools/install.py` del repositorio `peonist-ai/textiles`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-abliterated (base) | 95B totales / 7B activos | 1M (según etiquetas) | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Esta variante Halogen Loom | 95B totales / 7B activos | 1M (según etiquetas) | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otras alternativas de 95B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es contra el modelo base, que esta variante cuantiza y adapta al runtime Loom; no hay datos de rendimiento publicados para ninguno de los dos.

## Limitaciones y advertencias

- Es un modelo "abliterated": las capas de alineamiento de seguridad han sido modificadas, lo que aumenta el riesgo de respuestas no filtradas o inapropiadas en producción.
- El repositorio contiene únicamente pesos: sin el programa Loom, el tokenizador y `model.json` (del repo `peonist-ai/textiles`), los archivos no son directamente cargables en frameworks habituales.
- No se documenta compatibilidad con runtimes estándar (transformers, vLLM, llama.cpp); la hoja de ruta técnica está ligada a hardware AMD `gfx1151`.
- Los idiomas soportados no están declarados, por lo que el rendimiento multilingüe es desconocido.
- Licencia `other` (Mistral 5 Ecosystem Open-Weight License): es imprescindible revisar el archivo `LICENSE` antes de un uso comercial, ya que puede imponer restricciones de uso, redistribución o atribución.
- Riesgo de alucinación no evaluado en la documentación publicada.
- La cuantización MXFP4 y `Q4_0` puede degradar la precisión respecto al modelo en BF16; no hay benchmarks que cuantifiquen esa pérdida.
- La ventana de 1M de tokens está indicada por etiqueta y no se ha verificado experimentalmente en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom
- Modelo base: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Repositorio del runtime textiles: https://github.com/peonist-ai/textiles
- Carpeta del programa Loom para este modelo: https://github.com/peonist-ai/textiles/tree/main/programs/Quat3rnion/nemochonk
- Licencia: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom/blob/main/LICENSE
