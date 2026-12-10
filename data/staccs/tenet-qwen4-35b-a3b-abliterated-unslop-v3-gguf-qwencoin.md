# staccs/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin es una cuantizacion GGUF del fine-tune Tenet sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y 3.000 millones activos por token. El autor de la cuantizacion es staccs, mientras que el fine-tune original (abliterated y "unslop") lo firma mr-andrey-isachenko dentro del denominado ecosistema Tenet, con el motor TensorFold como herramienta de empaquetado.

El modelo parte de Qwen4-35B-A3B y le aplica un proceso quirurgico de de-refusal y de-slop mediante el motor Lancet, orientado a eliminar rechazos y respuestas excesivamente prolijas o "slop". Se distribuye en seis niveles de cuantizacion GGUF (IQ3_M a Q8_0) generados con una receta de precision mixta protegida por CKA en lugar de un pase uniforme de llama-quantize.

Es relevante porque combina una arquitectura MoE eficiente en computo con soporte multimodal (image-text-to-text), tool calling, modo agente y decodificacion especulativa, todo bajo licencia Apache 2.0. El contexto declarado en la configuracion del modelo base se usa en la tabla de ajuste de memoria a 8.192 tokens, aunque la longitud maxima de contexto no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal, MTP y decodificacion especulativa; vision (image-text-to-text) |
| Parametros totales | 139.264 (dato de safetensors); nominal 35B-A3B segun el nombre del modelo base |
| Parametros activos | 3B (A3B, segun el nombre del modelo base) |
| Longitud de contexto | no disponible (la tabla de memoria usa 8.192 tokens como referencia) |
| Tipos de cuantizacion | IQ3_M (27,04 GiB), IQ4_XS (30,15 GiB), Q4_K_M (34,34 GiB), Q5_K_M (38,77 GiB), Q6_K (48,17 GiB), Q8_0 (55,87 GiB) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo con safetensors adicionales (model-qwencoin-circuits.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal, mecanismo MTP (multi-token prediction) y decodificacion especulativa, ademas de capacidad de vision para entrada image-text-to-text. La variante Tenet aplica sobre esa base un fine-tune de de-refusal ("abliterated") y de-slop mediante el motor Lancet, con datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La cuantizacion GGUF se realizo con una receta de precision mixta protegida por CKA (CKA-GGUF) en lugar de un pase uniforme de llama-quantize, con el objetivo declarado de preservar el razonamiento y la salida JSON. El autor indica que cada escalon de cuantizacion se calibro y evaluo con vLLM OpenEvals sobre 3.566 prompts. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los nombres citados, por lo que esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo y tareas de programacion (tag coding).
- Tool calling y function calling (tag tool-use).
- Modo agente y razonamiento multi-paso (tag agentic).
- Capacidad multimodal de vision (image-text-to-text).
- Decodificacion especulativa y MTP para acelerar inferencia.
- Modo de razonamiento con etiquetas think (mencionado en la model card como "terse-think").
- Salida estructurada tipo JSON preservada por la receta de cuantizacion CKA.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en ingles, chino y ruso, con soporte de tool calling para consultar sistemas internos y con un perfil de respuesta conciso tras el proceso de de-slop.
- Generacion de codigo en produccion: su tag coding y su soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar y generar pruebas, con cuantizaciones Q4_K_M o Q5_K_M que caben en GPUs de 36 GB o en un Strix Halo de 128 GB.
- Agentes autonomos multi-paso: el tag agentic y el modo de razonamiento con etiquetas think lo hacen adecuado para orquestar tareas que requieren planificacion y llamadas a herramientas encadenadas.
- Analisis de documentos con vision: al ser image-text-to-text, puede extraer informacion de capturas, formularios o diagramas en flujos de digitalizacion.
- Razonamiento matematico y tutorizacion: con un 86,8% en MATH-500 y un 94,9% de accuracy en GSM8K, sirve para asistencia educativa y resolucion de problemas paso a paso.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ3_M e IQ4_XS caben en 36 GB de VRAM y permiten ejecutar el modelo en llama.cpp, Ollama, LM Studio o Jan sin infraestructura cloud.
- Investigacion sobre alineacion y refusal: al ser una variante abliterated, es util para estudiar el comportamiento de rechazo y los sesgos residuales en modelos abiertos.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals con vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,785582 |
| IFEval | Instruction-level Strict Accuracy | 0,85012 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,854435 |
| GSM8K | Accuracy | 0,949204 |
| GSM8K | Flexible Extract | 0,949204 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,69697 |
| MMLU-Pro | Accuracy | 0,764881 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (pesos + KV en fp16 a 8.192 tokens, 0,16 GiB): IQ3_M 27,20 GiB; IQ4_XS 30,31 GiB; Q4_K_M 34,50 GiB; Q5_K_M 38,93 GiB; Q6_K 48,33 GiB; Q8_0 56,03 GiB.
- GPU de 24 GB: ninguna cuantizacion cabe (todas superan los 24 GB).
- GPU de 36 GB: caben IQ3_M e IQ4_XS.
- GPU de 128 GB (Strix Halo con pool HIP medido de 107,87 GiB): caben todas las cuantizaciones.
- Consumer GPU: no cabe en tarjetas de 24 GB; requiere al menos 36 GB o un sistema con memoria unificada grande como Strix Halo.
- Despliegue: llama.cpp (>= b12971, PR #33626 con soporte nativo qwen4), Ollama, LM Studio, Jan; builds HIP, Vulkan y Metal. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y aun no ha generado tokens desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 (este) | 35B-A3B (139.264 safetensors) | no disponible | MATH-500 86,8%; GSM8K 94,9%; MMLU-Pro 76,5% | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible en la informacion | Apache 2.0 | safetensors en HF |
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 (sin cuantizar) | 35B-A3B | no disponible | mismas evals del autor | Apache 2.0 | safetensors en HF |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- Al ser una variante abliterated, se han eliminado mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el proceso de de-slop no lo elimina.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta documentado.
- La longitud maxima de contexto no se especifica; la tabla de memoria asume 8.192 tokens.
- Las cuantizaciones de baja precision (IQ3_M, IQ4_XS) pueden degradar el razonamiento y la salida JSON pese a la proteccion CKA.
- El soporte de TensorFold (ROCm, MLX, MPS) no esta operativo; solo llama.cpp y sus builds estan listos.
- El archivo model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto, lo que puede generar inconsistencias en el empaquetado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets empleados antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune original: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Cuantizacion GGUF del autor: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Perfil del autor del fine-tune: https://huggingface.co/mr-andrey-isachenko
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- DOI: https://doi.org/10.5281/zenodo.24705758
