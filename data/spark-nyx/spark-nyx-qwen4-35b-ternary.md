# Spark-NYX/Spark-NYX-Qwen4-35B-Ternary

## Resumen

Spark-NYX-Qwen4-35B-Ternary (denominado SparkQ1-Beta en la model card) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de `Qwen4-35B-A3B` con 256 expertos, cuantizado a `Q2_64` (2,50 bits por peso, cuantización asimétrica en bloques de 64 a partir de pesos `Q8_0`) en un fichero de 11,19 GB en formato propietario `.q4core`. Lo publica el usuario Spark-NYX en Hugging Face con licencia Apache 2.0 y está orientado a tareas de programación y uso agéntico con tool calling.

La relevancia técnica no reside tanto en el modelo base como en el binario de cuantización y en el motor de inferencia asociado, `q4engine-cuda` V6.1, que el autor distribuye en el propio repositorio. Dicho motor implementa kernels CUDA personalizados (`__dp4a`, deduplicación de pares de expertos, DeltaNet en 64 KB de memoria compartida, Split-K Flash-Decoding, caché KV híbrida `K8V4`), decodificación especulativa mediante la cabeza MTP integrada `blk.40` y un runtime anti-bucles orientado a agentes. El objetivo declarado es ejecutar un modelo MoE de 256 expertos con 65.536 tokens de contexto en GPUs de consumo de 8 GB.

Su peculiaridad más importante es de compatibilidad: no es un modelo estándar de Hugging Face en safetensors ni GGUF, sino un binario cerrado a su propio motor. No es utilizable con `llama.cpp`, Ollama ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido DeltaNet + QSA (`Qwen4-35B-A3B`), 256 expertos sin poda |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | A3B, aproximadamente 3B activos (según la nomenclatura del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens (`--ctx 65536 --kv-type k8v4`) |
| Tipos de cuantizacion | `Q2_64` (2,50 bpw, bloques asimétricos de 64, derivado de `Q8_0`); caché KV en `K8V4` (9,28 KiB/token), `q8` (748 MiB a 64K) o `q4` (440 MiB a 64K) |
| Idiomas soportados | Inglés e indonesio (`en`, `id` según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4core` propietario (`qwen4_35b_256e_q2_64_q8_0src.q4core`, 11,19 GB); no compatible con GGUF ni safetensors |

| Otro parametro | Valor |
|---|---|
| Tokenizador | BPE oficial de Qwen4 (`vocab.tsv` y `merges.txt`, 247.587 merges) |
| Cabeza especulativa | MTP integrada `blk.40` (tasa de aceptación del 85-91 %, rollback de KV en rechazo) |
| Motor requerido | `q4engine-cuda` V6.1 (código en `engine/` dentro del repositorio) |
| Tamano del repositorio | 12,0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen4-35B-A3B`, una arquitectura Mixture-of-Experts de 256 expertos con atención híbrida DeltaNet (recurrencia lineal) y QSA. Spark-NYX no entrena desde cero ni hace fine-tuning: toma los pesos en `Q8_0` del modelo base y los recuantiza a `Q2_64`, un esquema de 2,50 bits por peso con bloques asimétricos de 64 elementos. Afirma conservar los 256 expertos íntegros, sin poda, lo que explica que el fichero ocupe 11,19 GB pese a la cuantización agresiva.

La innovación principal está en el stack de inferencia, incluido como código fuente en el repositorio. `q4engine-cuda` V6.1 aporta una caché KV contigua por bloques de 32, alineada a 16 bytes, que elimina arrays de escalas separados; una variante `K8V4` con claves en INT8 y valores en 4 bits asimétricos (9,28 KiB/token) que permite 65.536 tokens en 8 GB de VRAM. A ello se suman Split-K Flash-Decoding con 64 bloques, prefill con GQA compartida (8 cabezas Q por cabeza KV en memoria compartida), muestreo Top-256 y penalización de repetición de 256 tokens ejecutados en GPU (reduce la transferencia de logits de unos 3 MB a 4 KB por paso), prefill troceado en bloques de 512 tokens, GEMM con tensor cores FP16 vía cuBLAS y DeltaNet en una sola pasada con 64 KB de memoria compartida.

No se publica información sobre el dataset de entrenamiento original de `Qwen4-35B-A3B`, número de tokens, composición ni si hubo RLHF o DPO. Tampoco se documenta ningún proceso de calibración de la cuantización `Q2_64` más allá de indicar que procede de `Q8_0`.

## Capacidades

- Generación de texto en inglés e indonesio, con pre-tokenizador BPE oficial de Qwen4 que reconoce más de 18.000 tokens nativos de código, CSS y rutas.
- Programación en Python y C++: la evaluación del autor reporta 8/12 en Coding Pass@1 (5/8 en Python y 3/4 en C++, compilado con `g++ -O2`).
- Depuración y parcheo de código: 5/5 en la evaluación propia.
- Tool calling / function calling con API compatible con OpenAI (`tools` y `tool_calls`) y coerción estricta de tipos JSON.
- Uso agéntico multi-paso con Prefix State Caching (`StateSnapshot`), pensado para bucles de agente con prefijos reutilizados.
- Modo razonamiento con etiquetas think y parámetros de muestreo oficiales de Qwen4 (`temp=0.60`, `top_p=0.95`, `top_k=20`, `min_p=0.05`), con cierre automático de la etiqueta think ante bucles literales de 16 tokens.
- Recuperación en contexto largo: 3/3 a aproximadamente 13.500 tokens en la prueba de agujas del autor.
- Decodificación especulativa integrada mediante MTP `blk.40`.
- Sin capacidades declaradas de visión, audio ni generación de imágenes.

## Casos de uso

- Asistente de programación en portátil con GPU de 8 GB: el modelo puede generar, parchear y depurar código Python y C++ manteniendo el contexto de un repositorio pequeño gracias a sus 65.536 tokens de ventana y a la caché KV `K8V4` de 594 MiB a 64K. Encaja en equipos sin acceso a GPUs de datacenter.
- Agente autónomo con herramientas: la API compatible con OpenAI (`tools`/`tool_calls`) y el `StateSnapshot` de caché de prefijo permiten ejecutar bucles de agente con múltiples llamadas encadenadas sin recomputar el prompt inicial en cada paso.
- Edición de código asistida con rangos de línea: la coerción estricta de enteros en `tc_read_range` (`start_line`/`end_line`) lo hace adecuado para tareas de lectura y sustitución de rangos concretos en ficheros, tipo refactor localizado.
- Análisis de documentos técnicos extensos en local: con 13.916 tokens de contexto activos mantiene 44,17 tok/s de decodificación y 100 % de recuperación literal en las pruebas del autor, lo que sirve para revisar manuales, especificaciones o ficheros de configuración largos en una única pasada.
- Generación de CSS y HTML en pipelines de front-end: el pre-tokenizador oficial de Qwen4 evita la fragmentación de tokens en selectores, rutas y nombres con guiones (`-family`, `-sizing`, `.css`, `/path`), lo que reduce el riesgo de errores sintácticos en salida de maquetación.
- Servidor local de desarrollo para pruebas de integración de herramientas: `q4_server_cuda` con `--vram-mb 5000` y 16K de contexto puede servir como endpoint compatible con OpenAI en una estación de trabajo para probar prompts de agente antes de pasar a modelos más grandes en producción.
- Experimentación con cuantización e inferencia de bajo nivel: el repositorio incluye el código fuente del motor, los kernels CUDA y el JSON de evaluación (`eval_v4_results.json`), lo que convierte al paquete en un banco de pruebas para técnicas de cuantización `Q2_64`, MTP y caché KV híbrida.

## Benchmarks y rendimiento

No se han publicado resultados estándar de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente una evaluación propia ejecutada en vivo con `q4_server_cuda` (`--vram-mb 5000 --ctx 16384`, `temperature=0.0`) y mediciones de velocidad en una RTX 4060 Laptop de 8 GB (`sm_89`).

| Categoria (evaluacion propia, `eval_v4_results.json`) | Puntuacion | Notas |
|---|---|---|
| Coding Pass@1 (Python y C++) | 8/12 (66,7 %) | 5/8 Python, 3/4 C++ con tests unitarios y `g++ -O2` |
| Depuracion y parcheo | 5/5 (100,0 %) | Errores Python y C++ corregidos al primer intento |
| Tool calling agentico (`tools`) | 6/8 (75,0 %) | 8/8 JSON válido tras corregir la coerción estricta de enteros |
| Recuperacion en contexto largo (~13,5K tok) | 3/3 (100,0 %) | Agujas al inicio, centro y final, coincidencia literal |
| Total | 22/28 (78,6 %) | Antes de la corrección de enteros: 21/28 (75,0 %) |

| Velocidad, prompt de 1.546 tok, Auto Max Speed (7.505,9 MiB VRAM, 56,8 % expertos en GPU) | Prefill | Decode | Aceptacion MTP | Cache Hit |
|---|---|---|---|---|
| V3 sin MTP | 603,4 tok/s | 52,83 tok/s | — | 83,1 % |
| V4 sin MTP | 620,5 tok/s | 57,30 tok/s | — | 83,5 % |
| V3 con MTP `blk.40` | 624,8 tok/s | 73,40 tok/s | 30/33 (90,9 %) | 92,1 % |
| V4 con MTP `blk.40` | 642,8 tok/s | 74,91 tok/s | 29/34 (85,3 %) | 91,5 % |

En modo Balanced (`--vram-mb 5000`, 34,4 % de expertos en GPU) el prefill con V4 y MTP alcanza 592,7 tok/s y la decodificación 55,37 tok/s. La model card también cita 98,29 tok/s de decodificación con prompt corto y MTP `blk.40`, y 44,17 tok/s a 13.916 tokens de contexto con `K8V4`. Todas estas cifras proceden del propio autor y no están verificadas de forma independiente.

## Requisitos de hardware

- VRAM en inferencia: el fichero de pesos ocupa 11,19 GB, por lo que no cabe completo en GPUs de consumo. Con el motor se reparten expertos entre VRAM y RAM del sistema: `--vram-mb 5000` deja aproximadamente el 34,4 % de expertos en GPU; 7.505,9 MiB permiten aproximadamente el 56,8 % (5.332 de 10.496 expertos residentes) más 64K de contexto. La caché KV ocupa 594 MiB a 64K con `K8V4`, 748 MiB con `q8` y 440 MiB con `q4`.
- GPU de referencia del autor: RTX 4060 Laptop de 8 GB GDDR6 (`sm_89`) con 15 GiB de RAM de sistema. El motor explota los 24 SM de esa GPU.
- Cabe en GPU de consumo: sí, ese es su diseño explícito (categoría de 8 GB). No se han publicado comprobaciones en otras tarjetas.
- RAM del sistema: imprescindible, ya que el resto de expertos se ejecuta fuera de la VRAM; el autor trabaja con 15 GiB.
- Opciones de despliegue: únicamente `q4engine-cuda` V6.1 (servidor `q4_server_cuda` incluido en `engine/`), con compilación para CUDA `sm_89` y uso de `__dp4a`, cuBLAS FP16 y memoria compartida del kernel. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 642,8 tok/s de prefill (21,1× frente a la línea base de 30,5 tok/s) y 74,91 tok/s de decodificación en prompt de 1.546 tokens con MTP; 44,17 tok/s de decodificación a 13.916 tokens de contexto.

## Comparativa con modelos similares

No hay en la información proporcionada cifras de modelos comparables directamente medibles contra este. A continuación se compara únicamente con el modelo base y con la vía estándar de inferencia a partir de los datos disponibles.

| Aspecto | Spark-NYX-Qwen4-35B-Ternary | `Qwen4-35B-A3B` en `Q8_0` (base) | `Qwen4-35B-A3B` en GGUF/MoE estándar |
|---|---|---|---|
| Parametros / expertos | 256 expertos, sin poda | 256 expertos | 256 expertos |
| Formato | `.q4core` propietario | safetensors (formato de origen) | GGUF (no confirmado para este modelo) |
| Tamano en disco | 11,19 GB (`Q2_64`) | mayor (pesos `Q8_0`) | no disponible |
| Contexto | 65.536 tokens en 8 GB VRAM | según hardware | no disponible |
| Motor | `q4engine-cuda` V6.1 exclusivamente | vLLM/TGI/Transformers | llama.cpp/Ollama |
| Licencia | Apache 2.0 | Apache 2.0 (heredada) | Apache 2.0 (heredada) |
| Rendimiento | 642,8 tok/s prefill / 74,91 tok/s decode en RTX 4060 Laptop 8 GB | no disponible | no disponible |

No se dispone de datos objetivos de modelos alternativos de la misma categoría (otras cuantizaciones de bajo bit para MoE de 35B) en la búsqueda web: los resultados devueltos corresponden a aplicaciones y proyectos denominados "Spark" sin relación con el modelo.

## Limitaciones y advertencias

- Dependencia total de un motor propietario: el formato `.q4core` solo funciona con `q4engine-cuda` V6.1. No hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que impide desplegarlo en infraestructuras estándar y limita su portabilidad.
- Compatibilidad de hardware no demostrada: las pruebas se han hecho en una RTX 4060 Laptop `sm_89`. No se documenta funcionamiento en A100, H100 u otras arquitecturas CUDA.
- Cuantización agresiva: 2,50 bits por peso con bloques asimétricos de 64 implica degradación esperable en tareas de razonamiento complejo y matemáticas; la única evidencia de calidad es una autoevaluación de 28 ítems (78,6 %), hecha por el autor, sin comparación con el modelo base en `Q8_0`.
- Riesgo de alucinación: no se han publicado mediciones de fidelidad factual ni evaluaciones externas; la tasa de recuperación literal del 100 % corresponde a una prueba sintética de agujas, no a uso real.
- Limitaciones de idioma: cobertura declarada únicamente en inglés e indonesio. El español no figura como idioma soportado, por lo que la calidad en castellano no está validada.
- Riesgo de bucles: la propia model card incluye un rompe-bucles de n-gramas a nivel de token y cierre forzado de la etiqueta think a los 16 tokens repetidos, lo que evidencia un comportamiento problemático observado en la práctica.
- Sesgos: no hay documentación sobre evaluación de sesgos, datos de entrenamiento ni filtros de seguridad.
- Reputación y adopción mínimas: 0 descargas, 1 like, creado el 15 de diciembre de 2026 y actualizado el 20 de diciembre de 2026. El proyecto es experimental y sin revisión de la comunidad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Qwen4-35B-A3B` y las condiciones del código del motor incluido en `engine/`.
- Requisito de memoria del sistema: aunque la VRAM sea de 8 GB, el reparto de expertos exige RAM suficiente; con menos de los 15 GiB del entorno de referencia el rendimiento caerá o la ejecución podría fallar.
- Las cifras de rendimiento son autorreportadas y no replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Spark-NYX/Spark-NYX-Qwen4-35B-Ternary
- No se han encontrado en la búsqueda web enlaces relevantes adicionales (papers, blogs, repositorios o demos) asociados a este modelo.
