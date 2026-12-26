# ZhaolunYin/Deepseek-v4.1-1214-GSQ-RCO-IQ1_M.basalt

## Resumen

DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M (Basalt pack) es un empaquetado cuantizado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario ZhaolunYin. El paquete agrupa en un único fichero `.basalt` los pesos cuantizados a IQ1_M (expertos enrutados), la tabla Engram en MXFP8, el proyector de visión en Q8_0 y los metadatos necesarios para servirlo con el runtime Basalt. El trabajo de cuantización original procede de ISTA DASLab y la tabla Engram de la versión MXFP8 de Unsloth.

El modelo emplea la arquitectura `deepseek41` con 40 capas, 384 expertos enrutados con top-6 más un experto compartido por capa, y una longitud de contexto declarada de 1.048.576 tokens. El pack ocupa 324,8 GB y está dominado por la tabla Engram (188,83 GiB) y los expertos cuantizados (106,98 GiB), lo que lo convierte en una pieza de interés para quienes investigan despliegues de modelos MoE de contexto ultra-largo en hardware con memoria agregada (SSD/NVMe o RAM), dado que la tabla Engram se lee por filas directamente desde el pack sin cargarse íntegra en RAM.

Su relevancia es limitada pero específica: no es un modelo nuevo, sino una receta reproducible de conversión (con el wrapper `convert_split_engram.py`) para servir una cuantización IQ1_M extrema con dos tablas de embeddings separadas en un único contenedor Basalt, algo que los formatos GGUF estándar no permiten sin dividir el modelo. La licencia es MIT y el repo se publicó el 23 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `deepseek41` (MoE, 40 capas, 384 expertos enrutados top-6 + 1 experto compartido por capa) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | IQ1_M (expertos enrutados); Engram en MXFP8 (`F8_E4M3_RAW`, type 43); proyector de visión en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt pack (`.basalt`), construido a partir de GGUF en 5 shards + GGUF de Engram + GGUF mmproj |
| Tamaño del repo | 324,8 GB |
| Secciones del pack | `dense` 0,41 GiB; `experts` 106,98 GiB; `gguf` 5,74 GiB; `engram` 188,83 GiB; `vision/mmproj` 0,48 GiB |
| Tabla Engram | `per_layer_token_embd.weight`, 768.022.850 filas × 256 valores, 202.758.032.400 bytes |
| Drafter DSpark | ausente (`meta.mtp` es null) |
| Runtime | Basalt (`basalt serve <pack>`) |

## Arquitectura y entrenamiento

La arquitectura declarada en el pack es `deepseek41`, un transformer MoE de 40 capas con mezcla dispersa: 384 expertos enrutados por capa con selección top-6 y un experto compartido adicional. No se dispone de información sobre dimensiones de atención, cabezas, número de parámetros activos, datos de entrenamiento, número de tokens vistos, composición del dataset ni si se aplicaron etapas de RLHF, DPO o refuerzo posterior al preentrenamiento del modelo base.

El elemento técnico distintivo del pack es la separación de la tabla Engram (`per_layer_token_embd.weight`) de los shards del backbone. El wrapper `convert_split_engram.py` sobreescribe `model_sections.check_split` para permitir que un shard GGUF contenga únicamente esa tabla y la combine con los 5 shards IQ1_M del backbone. La tabla Engram se almacena en MXFP8 (`F8_E4M3_RAW`, type 43) con 768.022.850 filas de 256 valores, y en tiempo de ejecución se lee por filas directamente desde el pack (`--ple-io direct`), de modo que no consume RAM propia. El proyector de visión (`vision/mmproj`, 518.043.616 bytes) proviene de la variante Q8_0 de ISTA DASLab. El pack no incluye drafter DSpark (`meta.mtp` es null), por lo que no hay decodificación especulativa asociada.

## Capacidades

- Generación de texto autorregresiva con ventana de contexto de 1.048.576 tokens.
- Capacidad multimodal de entrada visual: el pack incluye proyector de visión (`vision/mmproj`), aunque la model card no detalla las tareas exactas cubiertas.
- Razonamiento y generación de código: capacidad esperable del modelo base DeepSeek-V4.1-Flash, aunque no se documenta de forma explícita en la model card del pack.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Etiquetas think / modo de razonamiento: no documentado en la model card del pack.
- Lectura de la tabla Engram en modo directo por filas sin carga íntegra en RAM, controlado con `--ple-io direct`.

## Casos de uso

- Servicio de inferencia con contexto de 1M de tokens sobre documentos extensos: el modelo cubre ventanas de hasta 1.048.576 tokens, adecuado para análisis de bases de código completas, expedientes o corpus largos en una sola pasada, siempre que el hardware permita mover los 324,8 GB del pack.
- Evaluación comparativa de cuantizaciones IQ1_M frente a Q4/Q8: al derivar de la misma base que las variantes de ISTA DASLab, permite medir la degradación de calidad de IQ1_M en tareas concretas frente a formatos menos agresivos.
- Investigación en infraestructuras de memoria fuera de core: el modo `--ple-io direct` lee la tabla Engram (188,83 GiB) por filas desde el pack, un patrón interesante para estudiar almacenamiento en NVMe/SSD como extensión de memoria en MoE de gran escala.
- Desarrollo de convertidores y tooling de paquetes: el wrapper `convert_split_engram.py` documenta cómo combinar shards GGUF con una tabla de embeddings separada, útil como referencia para ingeniería de formatos de pesos.
- Pruebas de recuperación de contenido multimodal con el proyector de visión incluido, en tareas de descripción de imágenes o extracción de información visual combinada con contexto largo.
- Generación de código en entornos con presupuesto de memoria no convencional (offload a SSD), ya que la cuantización IQ1_M reduce los expertos a 106,98 GiB frente a los cientos de GB del modelo original.
- Evaluación académica del efecto de IQ1_M en perplejidad y tareas de razonamiento, publicando resultados reproducibles con la receta de conversión incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia completa en memoria: no disponible con precisión; el pack ocupa 324,8 GB en disco y con `--ple-io direct` la tabla Engram no requiere RAM propia, pero los expertos (106,98 GiB), la parte dense (0,41 GiB), el gguf (5,74 GiB) y el proyector (0,48 GiB) sí deben residir en memoria o mapearse.
- GPU recomendadas: no disponibles en la documentación; el tamaño del pack excede la capacidad de una sola GPU comercial (incluso H100 80 GB), por lo que requiere múltiples aceleradores o técnicas de offload a SSD/RAM.
- Cabe en GPU de consumo: no en una sola GPU. Necesitaría varias RTX 4090 (24 GB) o combinaciones con offload, sin datos confirmados por el autor.
- Opciones de despliegue: `basalt serve Deepseek-v4.1-1214-GSQ-RCO-IQ1_M.basalt` (runtime Basalt). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato `.basalt` es específico de Basalt.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: 324,8 GB libres para el pack (un único fichero, dado que con el límite por defecto de 480 GB de `cut_into_parts()` no se divide).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M (Basalt pack, este) | no disponible | 1.048.576 | MIT | Basalt |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO GGUF (ISTA DASLab, variantes IQ1_M) | no disponible | 1.048.576 (heredado) | MIT presumible según base | GGUF, runtime GGUF estándar |
| DeepSeek-V4.1-Flash-1214 GGUF MXFP8 de Unsloth | no disponible | 1.048.576 (heredado) | MIT presumible según base | GGUF, runtime GGUF estándar |
| Modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` | no disponible | 1.048.576 (heredado) | MIT | Hugging Face |

Los tres modelos derivados comparten el mismo backbone y contextos; las diferencias son el formato (Basalt frente a GGUF) y el tratamiento de la tabla Engram (separada y en MXFP8 en este pack, o ausente en las variantes solo-texto según la receta). No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Cuantización IQ1_M: se trata de una cuantización de ~1 bit por peso en los expertos, con la degradación de calidad asociada; los resultados pueden diferir sustancialmente de la versión en BF16 o de cuantizaciones menos agresivas, y no hay benchmarks del autor que cuantifiquen esa pérdida.
- Riesgo de alucinación: no se ha documentado para este pack; es razonable esperar mayor incertidumbre con cuantizaciones extremas.
- Idiomas soportados: no disponibles; no hay evidencia de cobertura multilingüe en la model card.
- Restricción de licencia: MIT según el pack, pero la model card indica que se incluye el texto de licencia de DeepSeek en `meta` y `LICENSE`; conviene revisar el texto completo de la base para uso comercial.
- Dependencia de Basalt: el formato `.basalt` y la lectura directa de la tabla Engram requieren el runtime Basalt, un proyecto en checkout concreto (`tools/` en el commit `7dab37b53415bc8ada7da3805b420de58cd3168f`). No es un GGUF estándar; herramientas habituales como llama.cpp o vLLM no lo consumirán sin conversión previa.
- Ausencia de drafter DSpark: `meta.mtp` es null, por lo que no hay decodificación especulativa incorporada; la latencia puede ser mayor que con un pack que incluya drafter.
- Descargas y likes: 0 descargas publicadas en el momento de la ficha, por lo que el pack no ha sido validado de forma pública.
- Tamaño masivo: 324,8 GB requiere almacenamiento y ancho de banda considerables; desplegarlo en producción puede no ser viable sin una infraestructura dedicada.
- Reproducibilidad: la conversión depende de scripts externos (ISTA DASLab, Unsloth y Basalt en un commit concreto); cualquier cambio en ellos puede invalidar la receta.
- Sin benchmarks publicados: no es posible verificar empíricamente el rendimiento frente a la versión de referencia o a otras cuantizaciones.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/ZhaolunYin/Deepseek-v4.1-1214-GSQ-RCO-IQ1_M.basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF IQ1_M IQ1_M (ISTA DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/main
- Tabla Engram MXFP8 (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/blob/main/engram/DeepSeek-V4.1-Flash-1214-engram-MXFP8.gguf_file
- Repositorio Basalt (commit referenciado): no disponible como URL directa; se menciona el commit `7dab37b53415bc8ada7da3805b420de58cd3168f` en la model card.
