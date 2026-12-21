# Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado cuantizado en formato Basalt (versión 2) del checkpoint BF16 no censurado `kitaniai/Qwen4-35B-A3B-Uncensored`, que a su vez deriva de `Qwen/Qwen4-35B-A3B` (revisión base `c06f0c1`). El autor del empaquetado es Shockem, y el modelo subyacente es un MoE de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B). El archivo `.basalt` integra los expertos enrutados en NVFP4, las proyecciones densas en int8, la tabla de n-gramas en Q8_0 y dos borradores de decodificación especulativa: DFlash 2 (bloque, de RadixArk) y el MTP oficial de Qwen.

La relevancia de esta ficha radica en que combina tres factores poco habituales: una cuantización agresiva (NVFP4 en expertos, int8 en densas) que reduce el peso a 41,798 GiB, un pipeline de decodificación especulativa doble (DFlash 2 y MTP) pensado para servir el modelo en una o varias GPU, y una variante "uncensored" obtenida mediante ablación ortogonal con Heretic 2.1.0 sobre 34 tensores de proyección. El repositorio acumula 760.700 descargas y 81 likes, lo que indica un uso activo en entornos de inferencia local y servidores dedicados.

El formato Basalt no es estándar (no es safetensors ni GGUF): requiere el motor Basalt 0.7.1 (engine `02b525dd1`) para cargar el archivo. Esto condiciona por completo el despliegue y las opciones de hardware disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con hiperconexiones (hyper-connections) y proyector de visión; incluye capas GDN |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 por filas con escala FP32 (proyecciones densas), Q8_0 (tabla de n-gramas, embeddings y cabeza de salida), FP8 E4M3 con escala BF16 por fila (hiperconexiones), Q2_0 (expertos del borrador MTP), BF16 (borrador DFlash 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt `.basalt` (formato versión 2); no safetensors ni GGUF |
| Tamano del archivo | 41,798 GiB (44.880.788.958 bytes) |
| Tamano del repositorio | 230,3 GB |
| Libreria | basalt |
| Modelo base | kitaniai/Qwen4-35B-A3B-Uncensored (revisión base Qwen `c06f0c1`) |
| Borrador especulativo | DFlash 2 (RadixArk, revisión `cb9d9b21`, 5 capas, block size 8, lee capas objetivo 19, 23, 27, 31 y 35) y MTP oficial de Qwen (commit `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`) |
| Motor requerido | Basalt 0.7.1 (engine `02b525dd1`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que sitúa su coste de inferencia en el rango de un modelo denso de ~3B pese a almacenar 35B. La arquitectura incorpora hiperconexiones (matrices down y up que se conservan en `hc_fp8`, 168 tensores en total, con una lectura fusionada de 2048 dimensiones), proyecciones GDN (probablemente relacionadas con atención lineal o gated delta networks) y un proyector de visión (`model.visual.*`, exportado como `vision/mmproj` junto con `vision/text_vocab`), lo que confirma capacidades multimodales de imagen.

El checkpoint no censurado `kitaniai/Qwen4-35B-A3B-Uncensored` modifica 34 tensores de proyección mediante Heretic 2.1.0, una técnica de ablación ortogonal que preserva la magnitud de los pesos (magnitude-preserving orthogonal ablation). Mantiene el layout upstream completo, incluida la parte de visión. El empaquetado de Shockem no reentrena ni afina el modelo: es una conversión de pesos. El proceso de conversión (visible en la model card) se ejecutó en seis pasos con `convert.py`: conversión del checkpoint a Basalt, inserción del borrador DFlash 2, conversión de proyecciones densas a int8, conversión de hiperconexiones a FP8, consolidación con `--one-copy` y sustitución del borrador MTP desde los shards oficiales de Qwen. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen y no están disponibles en la información proporcionada.

La innovación técnica destacable es la doble vía de decodificación especulativa: DFlash 2 es un borrador por bloques (block size 8, cinco capas que leen capas objetivo intermedias) que Basalt usa por defecto en una sola GPU; el MTP (multi-token prediction) oficial de Qwen queda como opción por defecto cuando hay varias GPU. La tabla de n-gramas (`per_layer_token_embd.weight`, 128 shards, 160.003.584 filas de 128) se conserva en Q8_0 y procede directamente de los shards BF16 del checkpoint, no de un reempaquetado previo.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de 35B totales y ~3B activos.
- Razonamiento multi-paso y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan en la model card).
- Generación de código (heredada del base; no se detalla).
- Capacidades de visión: el paquete incluye el proyector visual (`vision/mmproj` y `vision/text_vocab`), por lo que el modelo puede procesar imágenes junto con texto.
- Decodificación especulativa integrada: DFlash 2 (borrador por bloques, block size 8) y MTP oficial de Qwen, ambos incluidos en el archivo.
- Variante "uncensored": ablación ortogonal de 34 tensores de proyección que reduce los rechazos del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en una sola GPU con decodificación especulativa: el archivo incluye el borrador DFlash 2 y Basalt lo usa por defecto en una GPU, de modo que un único acelerador puede servir el modelo con generación acelerada por bloques de 8 tokens. Es adecuado porque el peso total (41,798 GiB) y el borrador (754 MiB en BF16) caben en GPU de gama alta.
- Servicio multiusuario en varias GPU: con `--spec 2` y varias GPU, Basalt activa el MTP oficial de Qwen como borrador por defecto; el autor verificó que el motor alcanza estado READY con tres GPU peer y `--spec 2`. Adecuado para despliegues con paralelismo de capas.
- Evaluación de modelos sin censura en investigación: la ablación con Heretic 2.1.0 sobre 34 tensores permite estudiar el efecto de eliminar direcciones de rechazo en un MoE de 35B sin reentrenar, manteniendo el layout upstream (incluida visión).
- Análisis multimodal de imágenes: el proyector visual incluido permite tareas de descripción, extracción de información o razonamiento sobre imágenes combinadas con texto, siempre que el motor Basalt exponga la ruta de visión.
- Benchmarking de cuantización NVFP4 en MoE: el paquete separa expertos en NVFP4, densas en int8, n-gramas en Q8_0 e hiperconexiones en FP8, lo que permite medir el impacto de cada esquema de cuantización por componente en un mismo archivo.
- Pruebas de decodificación especulativa comparada: al incluir DFlash 2 y MTP en el mismo `.basalt`, se pueden comparar tasas de aceptación, latencia y throughput entre ambos borradores cambiando `--drafter dflash2` o `--drafter mtp`.
- Integración en pipelines de generación de código o texto creativo sin filtros: el carácter "uncensored" del checkpoint es adecuado para entornos donde se requiere baja tasa de rechazo, siempre que el operador asuma la responsabilidad de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 41,798 GiB (44.880.788.958 bytes), repartidos en 16,875 GiB de expertos NVFP4, 21,273 GiB en la sección `gguf` (mayoritariamente la tabla de n-gramas Q8_0), 1,323 GiB de proyecciones densas int8, 0,121 GiB en el pool denso, 0,329 GiB de hiperconexiones FP8 y el borrador DFlash 2 (754 MiB BF16). El peso en VRAM debe cubrir al menos esos 41,798 GiB más la caché KV y el espacio de trabajo del motor.
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada. El autor reporta carga correcta con tres GPU peer y `--spec 2` en Basalt 0.7.1. Por el tamaño del archivo, se requiere un conjunto de GPU de gama alta (varias A100/H100 o equivalente) o una GPU con más de 48 GB de VRAM para una sola unidad.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; con 41,798 GiB de pesos, no cabe en GPU de consumo de 24 GB (RTX 4090) ni en 32 GB. Solo cabría en aceleradores profesionales de 48 GB o superiores, o repartido entre varias GPU.
- Opciones de despliegue: exclusivamente Basalt 0.7.1 (engine `02b525dd1`), con `basalt serve models/Qwen4-35B-A3B-Uncensored-NVFP4.basalt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` no es GGUF ni safetensors.
- Descarga: `hf download Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt Qwen4-35B-A3B-Uncensored-NVFP4.basalt --local-dir models`.
- Latencia y throughput: no disponibles. El autor menciona que una versión anterior del archivo (47.149.995.709 bytes) fallaba al cargar porque los mismos nombres de hiperconexión aparecían en `hc_fp8` y en el pool denso; la versión publicada con `--one-copy` corrige ese problema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / ~3B activos | no disponible | Apache 2.0 | Basalt v2 | Hugging Face, motor Basalt 0.7.1 |
| kitaniai/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | no disponible | no disponible | safetensors BF16 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Hugging Face |
| Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt | 35B totales / ~3B activos | no disponible | Apache 2.0 | Basalt v2 | Hugging Face (variante abliterada completa) |

La diferencia principal frente a los checkpoints originales es el formato y la cuantización: el paquete Basalt reduce el peso a 41,798 GiB e integra dos borradores especulativos, mientras que los checkpoints BF16 requieren infraestructura estándar de transformers. Frente a la variante "Abliterated" del mismo autor, la versión "Uncensored" aplica una ablación ortogonal más conservadora (34 tensores) en lugar de una abliteración completa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al ser una variante "uncensored" derivada de un modelo Qwen, es previsible que herede sesgos del base y que la ablación reduzca los rechazos en temas sensibles, pero no hay evaluación documentada.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni análisis de fiabilidad en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la model card ni en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen y el checkpoint no censurado tienen sus propias condiciones que no se detallan; conviene verificar la licencia del checkpoint `kitaniai/Qwen4-35B-A3B-Uncensored` antes de producción.
- Dependencia de un motor no estándar: el archivo `.basalt` solo carga en Basalt 0.7.1 (engine `02b525dd1`). No hay ruta documentada a vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Fragilidad del formato: el autor documenta que una versión previa del archivo fallaba al cargar por duplicación de tensores de hiperconexión entre `hc_fp8` y el pool denso; la versión publicada con `--one-copy` lo corrige, pero cualquier reempaquetado debe respetar esa consolidación.
- Divergencia del borrador MTP: el checkpoint de Kitani no contiene la actualización oficial del MTP; el paquete sustituye el borrador por los shards oficiales de Qwen (commit `e45bb952`), por lo que el borrador MTP no es idéntico al del checkpoint no censurado.
- El tamaño del repositorio (230,3 GB) es muy superior al del archivo `.basalt` (41,798 GiB), probablemente por artefactos de conversión; hay que descargar solo el archivo `.basalt` con el comando indicado.
- La ausencia de datos de benchmarks impide comparar rendimiento real frente a otras cuantizaciones o al modelo base en BF16.
- El uso de una variante "uncensored" traslada al operador la responsabilidad sobre el contenido generado; no se documenta ningún filtro de seguridad adicional en el paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Checkpoint base no censurado: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante abliterada del mismo autor: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
