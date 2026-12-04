# Synchopate/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo multimodal `baidu/Unlimited-SVG`, publicadas por el usuario Synchopate. El modelo base resuelve una tarea muy concreta: convertir imágenes raster (mapas de bits) en gráficos vectoriales SVG limpios, editables y agrupados semanticamente, a partir de una entrada de imagen y texto. La arquitectura combina un codificador visual compuesto por SAM-ViT-B y CLIP-L con un decodificador MoE de 12 capas derivado de DeepSeek-V2, con 2.934.734.080 parámetros totales y aproximadamente 0,5B activos por token.

La relevancia de esta release reside en la optimización para CPU sin GPU. El autor reporta entre 80 y 100 tokens por segundo en un procesador x86-64 de 12 hilos con AVX-512, usando un recetario de cuantización mixta calibrado específicamente sobre distribuciones de paths Bezier, colores y XML de SVG. Además, incorpora la plantilla de chat oficial en formato `plain` dentro de los metadatos del GGUF, lo que evita el fallo habitual de clientes OpenAI y `llama-server` que, al no encontrar plantilla, aplican ChatML y corrompen la cabecera del SVG.

El repositorio ocupa 9,1 GB e incluye tres variantes del modelo de lenguaje (MaxQ, MaxQ-4bit y Q8_0) más dos proyectores visuales (F16 y BF16). La licencia es MIT, tanto en el modelo base como en esta cuantización. No hay datos publicados de benchmarks estándar como MMLU o HumanEval, ya que el modelo está especializado en una única tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: encoder SAM-ViT-B + CLIP-L, decoder MoE de 12 capas (estilo DeepSeek-V2) |
| Parametros totales | 2.934.734.080 |
| Parametros activos | Aproximadamente 0,5B (MoE) |
| Longitud de contexto | Hasta 32.768 tokens en `llama-modchip`; 16.384 en las pruebas de CPU reportadas |
| Tipos de cuantizacion | Q5_K, Q8_0, IQ4_NL, F32, F16, BF16 (recetario mixto MaxQ) |
| Idiomas soportados | No disponible (la tarea es de imagen a SVG; el prompt es mínimo) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal de imagen a texto especializado en vectorización. La parte visual la forman dos codificadores: SAM-ViT-B para la segmentación y comprensión de estructura de la imagen, y CLIP-L para la alineación semántica. La salida de ambos se proyecta hacia un decodificador de mezcla de expertos (MoE) de 12 capas con arquitectura inspirada en DeepSeek-V2, con aproximadamente 0,5B parámetros activos de un total de 2,93B.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card de esta cuantización no los detalla y no se han consultado fuentes adicionales. La innovación técnica de esta release no está en el entrenamiento, sino en la cuantización: el autor aplica una matriz de importancia (imatrix) calibrada sobre un corpus de validación de SVG disjunto, protegiendo a Q8_0 todas las proyecciones de atención, los expertos compartidos, la capa densa 0, los embeddings y el `lm_head`. El recetario MaxQ alcanza un KLD medio de 0,0069 frente a BF16 con un 93,3 % de coincidencia en el token top-1.

## Capacidades

- Trazado de imágenes raster a SVG: genera XML válido con paths, colores y agrupaciones semánticas a partir de una imagen de entrada.
- Entrada multimodal imagen-texto: acepta una imagen y un prompt corto de instrucción.
- Generación de XML estructurado: el autor reporta salida SVG válida al 100 % con la plantilla `plain` incluida y `llama-server --jinja`.
- Razonamiento de estructura visual: identifica formas geométricas, logotipos, diagramas de flujo y emblemas.
- Ejecución en CPU sin GPU: entre 76 y 100 tok/s según la variante.
- Compatibilidad con tooling OpenAI: endpoints `/v1/chat/completions` mediante `llama-server`.
- Decodificación especulativa sin draft model: `--spec-type routecrack2` en `llama-modchip` alcanza un 71,4 % de aceptación en marcas SVG repetitivas.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código general ni audio.

## Casos de uso

- Vectorización de logotipos corporativos: se introduce el PNG o JPG del logotipo y el modelo devuelve un SVG editable con paths agrupados. La validación reportada sobre el logotipo de Baidu ERNIE generó 23 paths con correlación de luminancia de 0,8288, suficiente para redibujar marcas simples.
- Conversión de diagramas de flujo y esquemas técnicos: un flowchart de 600×600 se procesó en 7,31 s con 24,53 dB de PSNR y 9 paths, lo que permite integrar la herramienta en pipelines de documentación técnica que necesiten SVG escalables.
- Digitalización de emblemas y sellos: los emblemas geométricos de 1024×1024 alcanzaron 25,70 dB de PSNR y 0,9918 de correlación de luminancia, un caso adecuado para digitalizar escudos o sellos institucionales.
- Automatización de assets en diseño gráfico: el modelo puede ejecutarse en CPU dentro de un servicio interno que reciba imágenes de clientes y devuelva SVG normalizados, sin coste de GPU y con latencia de 7 a 22 s por imagen.
- Preprocesado para impresión y corte láser: la salida SVG con paths agrupados semánticamente facilita la separación por capas de color y la preparación de ficheros para plotters o cortadoras.
- Servicio de conversión por lotes en servidores sin GPU: con 4,83-5,58 GiB de pico de memoria y 80-100 tok/s, un servidor de 8 GB de RAM puede procesar colas de imágenes sin acelerador hardware.
- Herramienta de accesibilidad y documentación: convertir capturas de pantalla de diagramas en SVG vectoriales que se puedan escalar sin pérdida en manuales y wikis internas.

## Benchmarks y rendimiento

El autor publica métricas de cuantización y de reconstrucción visual, no benchmarks estándar de NLP. Se reproducen a continuación.

| Fichero | Receta | Tamano | KLD medio vs BF16 | Top-1 igual | Velocidad CPU (tg) | Pico VmHWM (+ mmproj) |
|---|---|---|---|---|---|---|
| MaxQ | Q5_K gate/up + Q8_0 down/attn/shexp/L0/embd/out | 2,22 GiB | 0,0069 | 93,30 % | 85,0-93,1 tok/s | 5,23-5,58 GiB |
| MaxQ-4bit | IQ4_NL routed exps + Q8_0 attn/shexp/L0/embd/out | 1,78 GiB | 0,0227 | 89,18 % | 92,7-100,3 tok/s | 4,83-5,17 GiB |
| Q8_0 | Q8_0 uniforme | 2,91 GiB | 0,0033 | 95,46 % | 76,8-81,8 tok/s | 5,94-6,30 GiB |

| Imagen de prueba | Resolución | SVG válido | Tokens | Vision + prefill | Decode | Tiempo total | PSNR | Correlación luminancia |
|---|---|---|---|---|---|---|---|---|
| Emblema geométrico | 1024×1024 | PASS (9 paths) | 481 | 4,80 s | 86,6 tok/s | 10,40 s | 25,70 dB | 0,9918 |
| Flowchart de arquitectura | 600×600 | PASS (9 paths) | 470 | 2,12 s | 90,8 tok/s | 7,31 s | 24,53 dB | 0,9684 |
| Logotipo Baidu ERNIE | 600×600 | PASS (23 paths) | 1.655 | 2,11 s | 85,0 tok/s | 21,59 s | 21,04 dB | 0,8288 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el caso principal, ya que el modelo está pensado para CPU. En GPU, el pico de memoria del proceso se sitúa entre 4,83 y 6,30 GiB sumando el proyector visual.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar la variante MaxQ-4bit con proyector; una RTX 4060 Ti de 8 GB o superior es suficiente. Para mayor margen, RTX 4090, A100 o H100.
- Consumer GPU: sí, cabe en GPUs de 8 GB o más, aunque el diseño prioriza CPU.
- CPU: el autor valida en x86-64 de 12 hilos con AVX-512. La versión F16 del proyector es la más compatible con AVX2, AVX-512, NEON, Metal, CUDA y Vulkan.
- Opciones de despliegue: `llama-modchip v3.3.0+` (soporte completo con preset `unlimited-svg`), `llama.cpp` upstream b12981+ y LM Studio con backend compatible con `deepseek2-ocr`.
- Latencia y throughput: 76,8-100,3 tok/s en CPU según variante; 7,31-21,59 s de tiempo total por imagen en los casos reportados.
- Contexto: hasta 32.768 tokens con `llama-modchip`; 16.384 en las pruebas con `-c 16384 -fa on`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-GGUF (esta ficha) | 2,93B totales / ~0,5B activos | 32.768 (modchip) | Imagen a SVG | MIT | GGUF en HF |
| baidu/Unlimited-SVG (base) | 2,93B totales / ~0,5B activos | No disponible | Imagen a SVG | MIT | Safetensors en HF |
| Alternativas de vectorización genérica | No disponible | No disponible | Imagen a SVG | Variable | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (vectorización raster a SVG) en la documentación consultada. La comparación más directa es con el modelo base en safetensors, del que esta release es una cuantización.

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo genera SVG a partir de imágenes; no es un modelo de propósito general y carece de capacidades documentadas de código, matemáticas o razonamiento textual.
- Calidad dependiente de la imagen: la correlación de luminancia cae a 0,8288 en el logotipo de Baidu ERNIE frente a 0,9918 en el emblema geométrico, lo que sugiere degradación en imágenes con detalles finos o texto.
- Riesgo de alucinación visual: como todo modelo generativo, puede inventar paths o colores no presentes en la imagen original; la validación XML no garantiza fidelidad semántica.
- Dependencia de la plantilla `plain`: sin la plantilla incluida en el GGUF, clientes que apliquen ChatML pueden corromper la cabecera ``. Es imprescindible usar `--jinja` en `llama-server`.
- Compatibilidad de runtime: requiere `llama-modchip v3.3.0+` o `llama.cpp` b12981+; versiones anteriores no soportan los tipos de tensor y la arquitectura del modelo.
- Idiomas: no se documenta soporte multilingüe; el prompt es una instrucción corta y la salida es XML, no texto natural.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `baidu/Unlimited-SVG` y de los codificadores SAM y CLIP incluidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas reportadas por el autor.
- Fecha de creación del repositorio (2026-12-04) posterior a la fecha actual de referencia; conviene confirmar la disponibilidad real de los ficheros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Synchopate/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Runtime llama-modchip v3.3.0: https://github.com/synchopate/llama-modchip/releases/tag/v3.3.0
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
