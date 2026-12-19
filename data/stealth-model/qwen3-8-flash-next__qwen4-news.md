# stealth-model/Qwen3.8-Flash-Next__Qwen4-news

## Resumen

Qwen3.8-Flash-Next__Qwen4-news es un repositorio de cuantizaciones GGUF publicado por Stealth Models bajo el identificador `stealth-model/Qwen3.8-Flash-Next__Qwen4-news`. No es un modelo entrenado desde cero: es un paquete de ficheros cuantizados en formato GGUF para llama.cpp derivado de dos modelos base de Alibaba, `Qwen/Qwen4-35B-A3B` y `Qwen/Qwen3.8-Flash-Next`, con relación declarada `quantized`. El repositorio combina los pesos cuantizados del Qwen4-35B-A3B con material informativo sobre la línea Qwen 4 y sobre Qwen3.8-Flash-Next, el preview previo de la arquitectura Qwen 4.

El modelo subyacente, Qwen4-35B-A3B, es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales de los que solo unos 3.000 millones se activan por token, lo que permite ejecutarlo en equipos modestos repartiendo expertos entre VRAM y RAM del sistema. Soporta contexto nativo de 1 millón de tokens, entrada de imagen y vídeo mediante proyector multimodal, y cuatro niveles de esfuerzo de razonamiento (xhigh, high, low y off). Su relevancia actual radica en que es el primer Qwen 4 con pesos abiertos y en que las cuantizaciones publicadas cubren desde GPUs de 8 GB hasta Macs de 64 GB.

El repositorio ocupa 668,9 GB en total, suma 36.359 descargas y 13 likes, y se actualizó por última vez el 19 de diciembre de 2026. Los metadatos del Hub reportan 176.943.899.520 parámetros de pesos completos, cifra que no concuerda con los 35B declarados para el modelo base y que probablemente refleje la suma de todos los ficheros del repositorio (múltiples cuantizaciones, tabla n-gram y proyectores multimodales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base; 176.943.899.520 en metadatos del Hub (suma de todos los ficheros del repo) |
| Parametros activos | 3B por token (modelo base 35B-A3B) |
| Longitud de contexto | 1.000.000 de tokens nativos |
| Tipos de cuantizacion | IQ1_S, Q2_K_XL, IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL; proyector multimodal en Q4_K, Q5_K, Q6_K, Q8_0 y F16 |
| Idiomas soportados | No disponible |
| Licencia | `qwen-community-1.0` (etiqueta `license: other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp), con tabla n-gram separada y ficheros mmproj para visión |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen4-35B-A3B: un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token. Esta relación de activación permite que la mayor parte de los expertos resida en RAM del sistema o incluso en SSD sin degradar gravemente la velocidad, ya que solo se leen los expertos seleccionados para cada token. El modelo incorpora además una tabla n-gram de 20B de parámetros (11,5 GB en las cuantizaciones estándar, 21,8 GB en Q8_K_XL) que llama.cpp lee por filas desde disco, de modo que no consume VRAM ni apenas RAM. La decodificación con esta tabla actúa como mecanismo de predicción de tokens, análogo a la decodificación especulativa.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento: esa información no está en la documentación proporcionada. Sí se documenta que el modelo base se publicó el 4 de diciembre de 2026 bajo Apache 2.0, y que el soporte en llama.cpp se añadió el 3 de diciembre de 2026 mediante el PR #33626. El repositorio de cuantizaciones selecciona los cinco tamaños principales a partir de mediciones de divergencia KL media respecto a BF16 sobre 11 conjuntos de texto: IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017. Por debajo de IQ3_XXS la pérdida crece rápido (Q2_K_XL 0,096; IQ1_S 0,301).

## Capacidades

- Generación de texto conversacional con plantilla Jinja (`--jinja` en llama-server).
- Razonamiento configurable en cuatro niveles: xhigh, high, low y off.
- Contexto largo nativo de 1 millón de tokens, con configuraciones prácticas documentadas a 128k y 256k.
- Entrada multimodal de imagen y vídeo mediante proyector `mmproj` en cinco precisiones.
- Capacidad de ejecución híbrida GPU/CPU con descarga selectiva de expertos a RAM (`--n-cpu-moe`).
- Tabla n-gram de 20B parámetros para aceleración de decodificación con lectura desde SSD.
- Soporte de tool calling y function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en el Hub.
- Modo de pensamiento con etiquetas think: no confirmado en la documentación proporcionada.

## Casos de uso

- Asistente local en equipos de gama media: con una GPU de 8 a 16 GB y 32 GB de RAM se puede ejecutar la cuantización Q4_K_XL (24,7 GB en memoria, 36,2 GB de descarga) repartiendo expertos a CPU con `--n-cpu-moe 38`, lo que permite un asistente conversacional privado sin depender de la nube.
- Procesamiento de documentos largos: el contexto nativo de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con KV cache en 8 bits (`-ctk q8_0 -ctv q8_0`) para reducir el consumo.
- Análisis de imagen y vídeo en local: la inclusión del proyector `mmproj-Q8_0.gguf` (0,61 GB) habilita descripción de imágenes, extracción de información de capturas y resumen de vídeo sin servicios externos.
- Razonamiento con presupuesto ajustable: los niveles xhigh, high, low y off permiten usar el mismo modelo para tareas que exigen cadenas de razonamiento largas (xhigh) y para respuestas rápidas de baja latencia (off) en un único despliegue.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantización IQ4_XS (20,5 GB en memoria, 32,0 GB de descarga) está pensada para RTX 3090, RTX 4090 y RX 7900 XTX, cubriendo casos de generación de código y análisis técnico con contexto extendido.
- Ejecución en Mac Apple Silicon: con 24 GB se usa IQ3_XXS (17,2 GB en memoria) y con 32-36 GB IQ4_XS, ajustando `iogpu.wired_limit_mb` para dar más memoria a la GPU; adecuado para desarrollo local en portátiles.
- Servidor de inferencia con llama-server: la combinación de `--jinja`, KV cache cuantizada, `-fa on` (flash attention) y `-ngl all` permite exponer una API compatible con clientes de chat en hardware de consumo.
- Evaluación comparativa de cuantizaciones: las divergencias KL publicadas (de 0,017 en Q8_K_XL a 0,076 en IQ3_XXS) permiten elegir el compromiso calidad/tamaño para pipelines de evaluación reproducibles.

## Benchmarks y rendimiento

| Modelo | StealthMark 1.9.2 | General Intelligence | Visual Intelligence | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B | 45,7 | 41,6 | 55,6 | Primer Qwen 4 abierto, Apache 2.0 |
| Qwen3.8-27B | 49,0 | No disponible | No disponible | Único modelo local con puntuación superior |
| Qwen3.6-35B-A3B | 18,4 | No disponible | No disponible | Generación anterior, muy por detrás |

Las cifras corresponden al modelo base Qwen4-35B-A3B y no a una cuantización concreta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card enlaza a la página de benchmarks de Stealth Models para el detalle completo.

## Requisitos de hardware

- VRAM y memoria según cuantización (con proyector de visión cargado y KV cache de 8 bits):
  - IQ3_XXS: 17,2 GB en memoria, 28,7 GB de descarga; orientado a Mac de 24 GB.
  - IQ4_XS: 20,5 GB en memoria, 32,0 GB de descarga; GPU de 24 GB o Mac de 32-36 GB.
  - Q4_K_XL: 24,7 GB en memoria, 36,2 GB de descarga; GPU de 8-16 GB con 32 GB de RAM.
  - Q5_K_XL: 27,8 GB en memoria, 43,2 GB de descarga; GPU de 32 GB (RTX 5090) o Mac de 48 GB.
  - Q8_K_XL: 40,5 GB en memoria, 62,3 GB de descarga; 48 GB de VRAM o más, Mac de 64 GB, AMD Strix Halo o NVIDIA DGX Spark.
  - La tabla n-gram añade 11,5 GB (21,8 GB en Q8_K_XL) en disco, sin consumo relevante de VRAM ni RAM.
- GPUs recomendadas por la documentación: RTX 3090, RTX 4090, RX 7900 XTX (24 GB, IQ4_XS), RTX 5090 (32 GB, Q5_K_XL), y configuraciones de 48 GB o más para Q8_K_XL.
- Configuración híbrida GPU + RAM: con 8 GB de GPU y 32 GB de RAM se usa `--n-cpu-moe 38` a 128k de contexto (20,2 GB de RAM para expertos) o `--n-cpu-moe 40` con `--cpu-moe` a 256k (21,4 GB), en este último caso sin proyector de visión. Con 12 GB de GPU: `--n-cpu-moe 31` a 128k (16,1 GB) y `--n-cpu-moe 33` a 256k (17,3 GB).
- Opciones de despliegue: llama.cpp (llama-server y llama-cli) con builds posteriores al 3 de diciembre de 2026 (PR #33626), con flags `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`, `-fa on` y `--jinja`. Parámetros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.
- Proyector multimodal: `mmproj-Q8_0.gguf` (0,61 GB), `mmproj-F16.gguf` (0,90 GB), `mmproj-Q6_K.gguf` (0,52 GB), `mmproj-Q5_K.gguf` (0,50 GB) y `mmproj-Q4_K.gguf` (0,46 GB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | StealthMark 1.9.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B | 3B | 1M | 45,7 | Apache 2.0 (base) | Pesos abiertos, GGUF en este repo |
| Qwen3.8-27B | 27B | No disponible | No disponible | 49,0 | No disponible | Local, según la model card |
| Qwen3.6-35B-A3B | 35B | 3B | No disponible | 18,4 | No disponible | Local, generación anterior |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible | Preview de la arquitectura Qwen 4 |

La comparativa se limita a los modelos mencionados en la documentación del repositorio. No hay datos de contexto, licencia ni benchmarks de los modelos de referencia más allá de lo indicado.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de IQ3_XXS pierden calidad rápidamente: Q2_K_XL eleva la divergencia KL a 0,096 e IQ1_S a 0,301 frente a los 0,017 de Q8_K_XL.
- El repositorio mezcla dos modelos base (`Qwen4-35B-A3B` y `Qwen3.8-Flash-Next`) y contenido informativo; hay que seleccionar los ficheros de la carpeta `Qwen4-35B-A3B/` para usar el modelo y no confundirlos con el material de la línea temporal de Qwen 4.
- La licencia declarada es `qwen-community-1.0` con etiqueta `license: other`, distinta del Apache 2.0 del modelo base; conviene revisar el enlace de licencia antes de uso comercial.
- Los metadatos del Hub reportan 176.943.899.520 parámetros de pesos completos, incoherente con los 35B del modelo base; probablemente sea la suma de todos los ficheros del repositorio, lo que puede confundir a herramientas que lean esos metadatos.
- Los idiomas soportados no están declarados, por lo que no hay garantía documentada de rendimiento multilingüe.
- Requiere builds de llama.cpp del 3 de diciembre de 2026 o posteriores (PR #33626); versiones anteriores no cargan el modelo.
- El contexto de 1M tokens es nativo, pero las configuraciones prácticas documentadas se limitan a 128k y 256k con KV cache de 8 bits; a 256k en equipos de 8 GB de GPU hay que prescindir del proyector de visión.
- No hay datos publicados sobre sesgos, tasas de alucinación ni comportamiento en tool calling en la información disponible.
- La tabla n-gram requiere lectura desde SSD; en discos lentos o con poco espacio libre (11,5-21,8 GB adicionales) el rendimiento puede degradarse.
- Riesgo de alucinación: no cuantificado en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen3.8-Flash-Next__Qwen4-news
- Licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Página de benchmarks de Qwen4-35B-A3B: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Stealth Models: https://stealthmodels.com
- PR de soporte Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
