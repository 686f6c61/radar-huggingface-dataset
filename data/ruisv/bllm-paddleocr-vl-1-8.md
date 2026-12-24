# ruisv/bllm-paddleocr-vl-1.8

## Resumen
`ruisv/bllm-paddleocr-vl-1.8` no es un modelo entrenado desde cero, sino una compilación cuantizada en int8 y verificada en placa del reconocedor de 0,9B de `PaddlePaddle/PaddleOCR-VL-1.8`, publicada por el autor ruisv para las placas D-Robotics RDK S100P, S100 y S600. Empaqueta las dos mitades del modelo —torre de visión SigLIP-400M y decodificador ERNIE-4.5-0.3B— como grafos binarios para la NPU Nash (BPU) de D-Robotics y las ejecuta mediante BLLM (>= 0.13), un runtime on-device que no requiere GPU ni llamadas a la nube.

El problema que resuelve es desplegar OCR de documentos, tablas y fórmulas en hardware embebido con presupuestos de memoria de unos pocos gigabytes, algo imposible con el checkpoint en punto flotante. El repositorio ocupa 10,1 GB e incluye enormes binarios precompilados por generación de BPU (decodificador de 409 a 442 MB, torre visual de 586 MB a 3,40 GB), además de `embed_tokens.bin` y `pos_embed.bin` en f32 que se procesan en el host.

Es relevante ahora por su enfoque: no es un checkpoint cargable con `transformers`, sino un binario BPU con preprocesado de imagen reimplementado en C++ y validado bit a bit frente al procesador original. El autor publica además métricas propias sobre 145 elementos de layout de OmniDocBench (80 bloques de texto, 40 fórmulas, 25 tablas) medidas en una RDK S100P.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder NaViT (SigLIP-400M, 27 capas) + proyector con merge 2×2 + decodificador ERNIE-4.5-0.3B (18 capas, mrope) |
| Parametros totales | No disponible de forma explícita; el reconocedor del modelo base se describe como de 0,9B (la torre SigLIP-400M y el decodificador ERNIE-4.5-0.3B son los componentes citados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Pesos int8 por canal, activaciones int16, caché KV int8 en el decodificador |
| Idiomas soportados | Inglés, chino y multilingüe (etiquetas del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios compilados para BPU (`.hbm`), no safetensors ni GGUF; `embed_tokens.bin` y `pos_embed.bin` en f32; `tokenizer.json` |
| Hardware objetivo | D-Robotics RDK S100P (`nash-m`), S100 (`nash-e`), S600 (`nash-p`, 4 cores o 1 core) |
| Resolucion de imagen | Relación de aspecto preservada; hasta 1024 parches (unos 200k píxeles); `smart_resize` a lados múltiplos de 28 con biselado bicúbico |
| Runtime | BLLM >= 0.13 (pista nativa) |
| Modelo base | `PaddlePaddle/PaddleOCR-VL-1.8` |

## Arquitectura y entrenamiento
La arquitectura combina una torre de visión NaViT basada en SigLIP-400M de 27 capas, un proyector que aplica un merge 2×2 y un decodificador ERNIE-4.5-0.3B de 18 capas con mrope. El autor compila ambos componentes sobre el BPU Nash: la torre visual se compila para un tamaño único de 1024 parches (con relleno enmascarado en la atención cuando la imagen es menor y escalado a la baja si excede ese tamaño, equivalente a unos 200k píxeles frente al 1,0 M píxeles del modelo original) y el decodificador se compila con grafos de prefill troceado (chunk 256) y de decodificación, compartiendo pesos. Los grafos son específicos de cada generación de BPU y no cargan en otra, salvo el build de S100, que también funciona en S100P.

No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset o puntos de ajuste como RLHF/DPO) en la información disponible. Lo que sí documenta la ficha es el proceso de conversión y cuantización: pesos int8 por canal, activaciones int16 y caché KV int8. El preprocesado de imagen (`smart_resize` a múltiplos de 28 y biselado bicúbico de Pillow) se reimplementó en C++ y se verificó bit a bit frente a `PaddleOCRVLImageProcessor` de Hugging Face. Algunos builds de S600 de 4 cores usan memoria L2 on-chip (6 MiB por core) y requieren `export HB_DNN_USER_DEFINED_L2M_SIZES=6:6:6:6` cuando BLLM recurre a libdnn en lugar de bpurt.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre un único elemento de layout por llamada: párrafos, tablas o fórmulas, tal como los alimenta el pipeline de PaddleOCR tras la detección de layout.
- Reconocimiento de tablas con salida en OTSL (etiquetas ``, `<nl>`, etc.), igual que el modelo original.
- Reconocimiento de fórmulas y de gráficos, mediante los nombres de tarea del modelo (`OCR:`, `Table Recognition:`, `Formula Recognition:`, `Chart Recognition:`).
- Entrada imagen-texto en el pipeline `image-text-to-text` con preprocesado que conserva la relación de aspecto.
- Generación de texto a partir de la imagen mediante decodificación greedy (el ejemplo del autor fija `max_new=2048` para tablas).
- Capacidad multidioma: inglés, chino y multilingüe según los metadatos del repositorio.
- Ejecución completamente on-device mediante BLLM, sin GPU ni servicio en la nube.
- No se documentan otras capacidades como tool calling, agentes, razonamiento multi-paso, modo de pensamiento o audio en la información disponible.

## Casos de uso
- Digitalización de documentos en dispositivos embebidos: integrar el binario en una placa RDK S100P o S600 para leer párrafos, tablas y fórmulas desde la cámara o desde archivos sin salida a la nube, aprovechando que el modelo corre íntegramente en el BPU.
- Pipeline de extracción de tablas en facturación o contabilidad: usar la tarea `Table Recognition:` para convertir tablas en OTSL y postprocesar esa estructura a CSV o JSON, con la opción de aumentar `max_new` hasta 2048 tokens para tablas densas.
- Procesado de formularios y boletines científicos: delegar la tarea `Formula Recognition:` en el modelo tras un detector de layout y almacenar el resultado en LaTeX para bases de conocimiento técnicas.
- OCR en entornos sin cobertura o de baja latencia: desplegar en robots, vehículos o equipos de campo con RDK S100P, donde no hay GPU ni conectividad, usando el benchmark propio del autor (NED 0,059 en texto y 0,175 en fórmulas sobre 145 elementos de layout de OmniDocBench).
- Lectura de etiquetas, carteles y documentos escaneados en dispositivos de borde: en imagen de hasta unos 200k píxeles, la precisión en texto no cambió de forma apreciable frente a la referencia en punto flotante (0,0537 frente a 0,0536 de NED en el conjunto evaluado).
- Integración en una aplicación Python de borde: cargar el directorio con `bllm.load(".../s100p/ctx4k")` y llamar a `ocr.chat("OCR:", images=["line.png"])` desde un servicio local, que es el flujo mínimo documentado por el autor.
- Evaluación de modelos OCR en NPU: usar los builds por generación (S100P, S100, S600 con 1 o 4 cores) como referencia para comparar latencia y memoria en placas reales de D-Robotics.

## Benchmarks y rendimiento
El autor publica mediciones propias en una RDK S100P, greedy decoding, sobre 145 elementos de layout de OmniDocBench no utilizados en la calibración (80 bloques de texto, 40 fórmulas, 25 tablas), comparando este build int8 con el modelo en punto flotante ejecutado con el mismo límite de 1024 parches:

| Metrica | Texto | Formulas | Tablas |
|---|---|---|---|
| NED frente a ground truth, build int8 | 0.059 | 0.175 | No disponible en la tabla publicada |
| NED frente a ground truth, modelo float | 0.054 | 0.178 | No disponible en la tabla publicada |

El autor indica además que el límite de 1024 parches no cambió de forma medible el resultado frente al ground truth en texto (NED 0,0537 → 0,0536) ni en fórmulas (0,1813 → 0,1784) con el modelo float, mientras que en tablas grandes sí se aprecia (el 60 % de las 25 tablas se leyeron idénticas, con 1,1 % de NED de diferencia). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, OmniDocBench completo) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: BPU Nash de D-Robotics. Los grafos son específicos de generación: S100P (`nash-m`), S100 (`nash-e`) y S600 (`nash-p`), y salvo el build de S100 que también carga en un S100P, ninguno funciona en otra generación.
- Memoria del BPU citada para el S600: 1,2 GiB con el build de 1 core y 1,8 GiB con el de 4 cores (2,0 GiB con libdnn). El build de S600 de 4 cores usa 6 MiB de L2 on-chip por core, según se compiló.
- Tamaño de los binarios: decodificador de 415 MB (S100), 417 MB (S100P) y 409-442 MB (S600); torre visual de 3,40 GB (S100P/S100) y 586-626 MB (S600); `embed_tokens.bin` de 424 MB en f32 procesado en host.
- Requisitos de software: BLLM >= 0.13 instalado con `conda install -c https://mirrors.ruis.ai/conda -c conda-forge bllm`; en S100P o S100, `sw >= 4.0.5` y una ampliación del carveout ION (`hb_switch_ion.sh balanced` y reinicio); en S600 con 4 cores sobre bpurt >= 0.3.1 no hay que configurar nada, y con libdnn en bllm 0.13.0 hay que exportar `HB_DNN_USER_DEFINED_L2M_SIZES=6:6:6:6`.
- GPU: el modelo no está pensado para GPU; no se documentan requisitos de VRAM, GPUs compatibles, despliegue en vLLM, llama.cpp, Ollama o TGI, ni latencia o throughput estimados en la información disponible.
- No es un checkpoint cargable con `transformers`: el repositorio no ofrece widget de Inference API y la carga se hace con `bllm.load(...)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/bllm-paddleocr-vl-1.8` (este) | No disponible de forma explícita; reconocedor base de 0,9B | 4096 tokens | Binarios `.hbm` compilados para BPU Nash (RDK S100P/S100/S600), cuantización int8 | Apache-2.0 | Hugging Face (repositorio de 10,1 GB) y runtime BLLM |
| `PaddlePaddle/PaddleOCR-VL-1.8` (modelo base) | 0,9B (según la ficha del autor) | No disponible en la información proporcionada | Checkpoint original de PaddlePaddle, ejecutable en el ecosistema Paddle; el autor lo ejecuta como referencia float con límite de 1024 parches | Apache-2.0 | Hugging Face |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado es el modelo base. Frente a él, este repositorio sacrifica la portabilidad (grafos atados a una generación de BPU) y parte de la resolución de imagen (unos 200k frente a 1,0 M píxeles) a cambio de ejecución on-device sin GPU, con una caída de precisión medida de 0,054 a 0,059 de NED en texto y de 0,178 a 0,175 en fórmulas.

## Limitaciones y advertencias
- No es un checkpoint estándar: no se puede cargar con `transformers` y los `.hbm` no funcionan fuera de la generación de BPU para la que se compilaron (salvo S100 en S100P).
- El límite de 1024 parches reduce la imagen a unos 200k píxeles; en tablas grandes el efecto sí es apreciable (el 40 % de las 25 tablas evaluadas no salió idéntica, con 1,1 % de NED de diferencia).
- Procesa un solo elemento de layout por llamada: la lectura de páginas completas exige un detector de layout por delante, como el pipeline de PaddleOCR.
- El contexto está limitado a 4096 tokens, lo que restringe la salida de tablas muy extensas pese al `max_new=2048` del ejemplo.
- La cuantización int8/int16 introduce una pérdida de precisión frente al modelo float (NED 0,059 frente a 0,054 en texto en el conjunto evaluado); no hay garantía de que el error no crezca en dominios distintos de OmniDocBench.
- El preprocesado se reimplementó en C++ y escalado en el host; los binarios de embeddings en f32 (`embed_tokens.bin`, 424 MB) también consumen memoria y CPU del host, no solo del BPU.
- La configuración de memoria es delicada en S100P/S100 (software >= 4.0.5 y carveout ION ampliado) y en S600 de 4 cores con libdnn (variable de L2 obligatoria o fallo con `L2 memory not enough`).
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni restricciones comerciales más allá de la licencia Apache-2.0 del modelo base; no hay datos de evaluación en idiomas distintos del inglés y el chino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no publica evaluación independiente ni resultados de benchmarks estándar.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ruisv/bllm-paddleocr-vl-1.8
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Runtime BLLM: https://github.com/ruisv/bllm
- Canal de conda del autor: https://mirrors.ruis.ai/conda
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
