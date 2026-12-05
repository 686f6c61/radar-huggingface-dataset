# offmonreal/Qwen3.8-27B-MaxQuality-iMatrix-GGUF

## Resumen

Qwen3.8-27B MaxQuality iMatrix GGUF es una cuantización en formato GGUF del modelo denso Qwen3.8-27B, publicada por el usuario offmonreal para su uso con llama.cpp. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un checkpoint de 27.320.697.856 parámetros (unos 27,3 mil millones) que upstream se distribuye como modelo de visión y lenguaje, pero esta conversión es exclusivamente de texto: el conversor extrae únicamente el bloque `text_config` y descarta por completo la torre de visión (aproximadamente 333 tensores), verificado con cero tensores de imagen o vídeo en el archivo final.

La relevancia de esta release está en su enfoque en eficiencia sobre hardware de consumo. Se ofrecen tres cuantizaciones K-quant calibradas con iMatrix (Q2_K, Q3_K_M y Q4_K_M) pensadas para caber completas en una GPU de 16 GB, evitando el offload parcial a CPU que degrada drásticamente el throughput. Además, el modelo conserva su cabeza nativa de predicción multi-token (MTP, `mtp_num_hidden_layers: 1`), lo que habilita decodificación especulativa integrada mediante `--spec-type draft-mtp` sin necesidad de injertar cabezas externas.

La ficha se centra en los datos verificables de la model card: recetas de cuantización, rendimiento medido en una RTX 5060 Ti de 16 GB, barridos de longitud de borrador especulativo y comandos de lanzamiento recomendados. No se dispone de información sobre benchmarks de calidad (MMLU, HumanEval u otros) ni sobre composición del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin MoE) con cabeza nativa de predicción multi-token (MTP); base multimodal con torre de visión descartada en esta conversión |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens con Q2_K en GPU completa; 60.000 con Q3_K_M; 128.000 con Q4_K_M (requiere offload de 30 de 64 capas a CPU) |
| Tipos de cuantizacion | Q2_K (3,18 BPW, 10,12 GiB), Q3_K_M (3,95 BPW, 12,57 GiB), Q4_K_M (4,92 BPW, 15,66 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,3 mil millones de parámetros, sin mezcla de expertos, por lo que no existe maquinaria `_exps` ni `--n-cpu-moe` en el despliegue: el offload a CPU, cuando se usa, apunta a tensores `ffn_gate`, `ffn_up` y `ffn_down` por índice de capa. Upstream se distribuye como `Qwen3_5ForConditionalGeneration`, un checkpoint visión-lenguaje; esta conversión elimina la torre de visión y conserva solo el decodificador de texto. El modelo incorpora de forma nativa una capa MTP (`mtp_num_hidden_layers: 1`) como bloque transformer adicional (`blk.64`), que se cuantiza y viaja por el pipeline como cualquier otra capa, habilitando decodificación especulativa real sin injertos.

En cuanto al proceso de cuantización, las tres variantes se calibraron con el mismo pipeline iMatrix (`calibration_datav5.txt`, 802 fragmentos) y sin anulaciones manuales por tensor: el preset K-quant estándar ya aplica una mezcla dependiente de la posición que protege las capas iniciales y finales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en un modelo denso de 27,3 mil millones de parámetros.
- Razonamiento y respuesta multi-turno, con soporte de plantilla de chat vía `--jinja`.
- Decodificación especulativa nativa mediante la cabeza MTP integrada (`--spec-type draft-mtp`), con aceptación de borradores medida entre el 24 % y el 81 % según la profundidad del borrador y la cuantización.
- Ejecución íntegra en VRAM en configuraciones Q2_K y Q3_K_M sobre GPU de 16 GB, sin offload a CPU.
- Caché KV cuantizada en formato `turbo3` para K y V, que permite sostener contextos de hasta 131.072 tokens en 16 GB.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue mediante `llama-server`.
- Capacidad de visión: no disponible en esta conversión (torre de visión descartada).

## Casos de uso

- Asistente conversacional local en estación de trabajo con GPU de 16 GB: con Q2_K y `--n-gpu-layers 99` el modelo completo reside en VRAM y sostiene contextos de 131.072 tokens, lo que permite mantener historiales largos sin degradación por offload.
- Procesamiento de documentos extensos: la ventana de 131.072 tokens de Q2_K admite resumir o consultar contratos, informes o bases de código completas en una sola pasada, con caché KV en `turbo3` para contener el consumo de VRAM.
- Generación de código asistida en local: el modelo denso de 27B puede integrarse en flujos de autocompletado o revisión de parches mediante `llama-server` expuesto como endpoint compatible, sin depender de servicios en la nube.
- Servicio de inferencia de baja concurrencia: con `--parallel 1` y decodificación especulativa MTP, un único usuario obtiene entre 35 y 45 tok/s en Q2_K y Q3_K_M, adecuado para uso individual o equipos pequeños.
- Prototipado e investigación de decodificación especulativa: los barridos de `--spec-draft-n-max` publicados permiten reproducir y extender el análisis de aceptación de borradores sobre una cabeza MTP entrenada nativamente.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la incorporación del modelo en productos comerciales internos, siempre que se respeten las obligaciones de atribución.
- Evaluación comparativa de cuantizaciones K-quant con iMatrix: las tres variantes permiten medir el compromiso entre huella de VRAM, contexto utilizable y throughput en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son medidas de velocidad de generación y aceptación de borradores especulativos sobre una RTX 5060 Ti de 16 GB, Ryzen 9 5950X y 64 GB de RAM, con contexto de 10.000 tokens:

| Variante | Velocidad de generación | Contexto máximo cómodo | Offload a CPU |
|---|---:|---:|---|
| Q2_K (todo en GPU) | ~45 tok/s | 131.072 | ninguno |
| Q3_K_M (todo en GPU) | ~45 tok/s | 60.000 | ninguno |
| Q4_K_M (contexto 32K) | ~25 tok/s | 32.768 | 9 de 64 capas |
| Q4_K_M (contexto 128K) | ~12 tok/s | 128.000 | 30 de 64 capas |

Barrido de `--spec-draft-n-max` (contexto de 60.000, todo en GPU):

| Variante | n-max óptimo | Velocidad pico | Aceptación de borradores |
|---|---:|---:|---|
| Q2_K | 3 | 35,4 tok/s | 143/313 (45,7 %) |
| Q3_K_M | 2 | 37,7 tok/s | 136/225 (60,4 %) |
| Q4_K_M (128K, 30 capas en CPU) | 2 | 12,2 tok/s | 143/211 (67,8 %) |

En Q3_K_M, `n-max 3` es mediblemente más lento que `n-max 2`, y `n-max 6` provoca OOM de CUDA a mitad de generación. En Q4_K_M, `n-max 3` no llega a ejecutarse por falta de VRAM en el reparto de 30 capas en GPU.

## Requisitos de hardware

- VRAM estimada: 10,12 GiB para Q2_K, 12,57 GiB para Q3_K_M y 15,66 GiB para Q4_K_M, sin contar caché KV ni buffers de contexto.
- GPU recomendadas: RTX 5060 Ti de 16 GB verificada por el autor; cualquier GPU con 16 GB o más permite ejecutar Q2_K y Q3_K_M completos en VRAM. Para Q4_K_M con contexto largo se necesita más de 16 GB o aceptar offload a CPU.
- Cabe en GPU de consumo: sí, Q2_K y Q3_K_M en tarjetas de 16 GB; Q4_K_M requiere repartir capas a CPU en esa misma capacidad.
- Opciones de despliegue: `llama-server` de llama.cpp, en concreto el fork TheTom/llama-cpp-turboquant (commit `c26cbdffc`) necesario para `--cache-type-k turbo3` y `--cache-type-v turbo3`. También es compatible con otros frontends de llama.cpp, aunque sin las ventajas de la caché turbo.
- Latencia y throughput: entre 35 y 45 tok/s en Q2_K y Q3_K_M con todo el modelo en GPU; 12 tok/s en Q4_K_M con 30 capas en CPU y contexto de 128K. El rendimiento cae más de 4x en cuanto alguna capa se descarga a CPU, por el coste de los viajes por PCIe.
- Memoria de sistema: 64 GB de RAM en el equipo de referencia; el offload de Q4_K_M a 128K requiere RAM suficiente para alojar las capas desplazadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen3.8-27B MaxQuality iMatrix GGUF (Q2_K) | 27,3B denso | 131.072 | Apache 2.0 | GGUF | 10,12 GiB, ~45 tok/s en 16 GB, MTP nativo |
| Qwen3.8-27B MaxQuality iMatrix GGUF (Q4_K_M) | 27,3B denso | 128.000 | Apache 2.0 | GGUF | 15,66 GiB, requiere offload en 16 GB, ~12 tok/s |
| Modelo base Qwen3.8-27B (upstream) | 27,3B denso | no disponible | Apache 2.0 | safetensors | Incluye torre de visión; requiere FP16/BF16 y ~55 GB de VRAM |
| Otras cuantizaciones GGUF del mismo modelo base | 27,3B denso | según receta | Apache 2.0 | GGUF | No disponible en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar la calidad de esta cuantización frente a alternativas de otros autores.

## Limitaciones y advertencias

- Esta conversión es solo de texto: no conserva la torre de visión del modelo base, por lo que no puede procesar imágenes ni vídeo.
- No se han publicado evaluaciones de calidad (perplejidad, MMLU, HumanEval) para estas cuantizaciones; Q2_K a 3,18 BPW puede degradar tareas sensibles a precisión numérica o de código.
- El rendimiento se midió en un único equipo (RTX 5060 Ti, Ryzen 9 5950X, 64 GB RAM) y con un fork específico de llama.cpp; los valores de tok/s no son extrapolables a otro hardware.
- La caché KV en `turbo3` depende del fork TheTom/llama-cpp-turboquant; en builds estándar de llama.cpp el contexto máximo práctico será menor.
- El uso de decodificación especulativa con `n-max` demasiado alto provoca OOM de CUDA en Q3_K_M y Q4_K_M; conviene respetar los óptimos medidos (3 para Q2_K, 2 para Q3_K_M y Q4_K_M).
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta release.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; la model card no detalla cobertura lingüística.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución y conservación del aviso de licencia; conviene revisar los términos del modelo base upstream.
- La fecha de creación del repositorio (2026-08-15) y el reducido número de descargas (123) y likes (3) sugieren una release reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/offmonreal/Qwen3.8-27B-MaxQuality-iMatrix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork de llama.cpp utilizado: https://github.com/TheTom/llama-cpp-turboquant
- Apoyo al autor: https://ko-fi.com/I0U227MY23
