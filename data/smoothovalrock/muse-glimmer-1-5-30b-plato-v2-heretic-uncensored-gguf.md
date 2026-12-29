# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Heretic-Uncensored-GGUF es un reempaquetado y adaptación en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B (origen BF16 e INT4), publicado por el usuario smoothovalrock. No es un modelo entrenado desde cero: es un proyecto de cuantización y edición de pesos que combina trazas de pesos de `oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF` y de la variante INT4 del modelo base, y aplica una serie de intervenciones denominadas "Plato v2.5 / Heretic" orientadas a modificar el comportamiento de rechazo y a acortar la fase de razonamiento explícito ("ShortThink").

El problema que aborda es el despliegue local de un modelo de 30.000 millones de parámetros con capacidad de visión y tool calling en tarjetas gráficas de consumo de 12 y 16 GB de VRAM, manteniendo a la vez el rendimiento de código y matemáticas del modelo original. Para ello ofrece archivos GGUF con técnicas de cuantización de 2,5 a 3,1 bits por peso (linaje Ora) y cuantizaciones INT4/Q4_K/IQ3_M/EvoPress (linaje nativo INT4), acompañados de adaptadores LoRA opcionales en FP32 y borradores de decodificación especulativa (DFlash-2 Plato-v5).

Es relevante ahora porque el repositorio acumula 21.901 descargas en nueve días desde su publicación (20 de diciembre de 2026) y demuestra una tendencia práctica: el ajuste fino de modelos abiertos mediante intervenciones quirúrgicas sobre pesos cuantizados, sin reentrenamiento completo, y con licencias derivadas restrictivas respecto al proveedor climático original (MITNC-1.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal, según el linaje base Muse-Glimmer-1.5-30B; el repositorio documenta capas de atención Global-NoPE (13 capas), SWA y matrices `ffn_down` (52 capas de atención, 38 matrices MLP intervenidas). Detalles completos de arquitectura: no disponible |
| Parámetros totales | 30B (según el nombre del modelo base; el recuento no está verificado en el repo, que advierte de no inferir tamaño de pesos ni VRAM a partir de la etiqueta) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ora 2,5 bpw, Ora 2,5 bpw-Compact, Ora 3,1 bpw (linaje BF16, sin doble cuantización), INT4-Q4_K, IQ3_M, EvoPress-12GB; etiquetas int4, q4_k, iq3_m; adaptadores LoRA FP32 de rango 3 y rango 2; guardia QACD de 2 filas (7.488 bytes) en un canal de salida |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `mitnc-1.0` (MIT + No Claude) para deltas de destilación, abliteración, ShortThink, drafter, arneses de evaluación y model card; pesos base upstream Apache-2.0 |
| Formato de pesos | GGUF + adaptadores GGUF de tipo LoRA (`--lora`) y borradores especulativos GGUF |

## Arquitectura y entrenamiento
El modelo base es Muse-Glimmer-1.5-30B de meta-models, de tipo transformer multimodal con una mezcla de capas de atención Global-NoPE y atención de ventana deslizante (SWA), y con un head de salida documentado en `output.weight[200007, 328]`. Las cuantizaciones Ora provienen de una asignación mixta no uniforme en BF16 elaborada por oracomputing, sobre la que este repositorio no introduce doble cuantización en el cuerpo: el 100 % de los superbloques `IQ*` no quirúrgicos permanecen bit-idénticos y no se tocan las 13 capas Global-NoPE.

Las intervenciones "Plato v2.5 / ShortThink" consisten en dos líneas de trabajo. En el linaje Ora se aplica una proyección interna de reflectividad circular y una proyección de rechazo post-norm sobre una base limpia, materializada como un LoRA FP32 de rango 3 sobre 38 matrices `ffn_down` y rango 2 sobre 29 capas `attn_output` SWA (13,97 MiB, sin ruido de cuantización). En el linaje INT4 nativo se proyecta fuera esa misma dirección de reflectividad circular en 38 matrices `ffn_down` (capas 8 a 45) sobre superbloques Q4_K congelados, sin incremento de tamaño de archivo, acompañada de una guardia discreta de 4 bits (2 filas) en el canal de salida. Adicionalmente se incluyen borradores de decodificación especulativa DFlash-2 Plato-v5 (Slim de 1,02 GiB y Full de 1,75 GiB) que aceptan 7,105–7,558 tokens por ronda y 13,99/16 en llamadas paralelas de herramientas ATEM; y la plantilla de chat incorpora `reasoning_effort = 'medium'` (32) y parámetros de muestreo calibrados (temp 0,6, top_k 40, top_p 0,95, min_p 0,01) en los metadatos. No se documentan datos de entrenamiento (número de tokens, composición del corpus, RLHF/DPO) del modelo base ni sobre el proceso de edición.

## Capacidades
- Generación de texto e imagen a texto (pipeline `image-text-to-text`), con capacidad de visión.
- Razonamiento con modo "thinking" acortado (etiquetas think abreviadas, `short-thinking` / `fast-thinking` / `lessthink`).
- Generación de código y matemáticas, según las evaluaciones de HumanEval, HumanEval+, MATH-500 e IFEval reportadas.
- Tool calling y function calling, con soporte específico para llamadas paralelas (evaluado con llamadas ATEM en conjuntos de 16).
- Decodificación especulativa (DFlash-2) para acelerar la generación.
- Comportamiento "uncensored" / "heretic": se eliminan restricciones de rechazo por proyección en pesos, no por prohibición de tokens superficiales.
- Capacidades multilingües limitadas al inglés.
- No se documentan otras capacidades (audio, agentes autónomos de largo horizonte, etc.).

## Casos de uso
- Inferencia local en GPU de consumo de 12 GB: desplegar la cuantización Ora-2.5bpw-Base (8,27 GiB) con LM Studio u Ollama, usando los parámetros de muestreo y razón incrustados en el archivo para evitar ajustes manuales.
- Despliegue de un solo archivo en portátiles o equipos de 12–16 GB: la variante Ora-2.5bpw-Compact (9,39 GiB) no requiere flag `--lora` y evita dependencias externas, adecuada para entornos con GUI.
- Asistencia de programación en local para modelos de 16 GB: el modelo mantiene 96,95–99,39 % en HumanEval según la cuantización, suficiente para autocompletado y generación de funciones fuera de entornos en la nube.
- Aplicaciones de visión por composición imagen-texto: el pipeline `image-text-to-text` permite describir imágenes, responder preguntas visuales o extraer texto de capturas en un servidor doméstico con llama.cpp o `llama-server`.
- Sistemas de agente con llamadas a herramientas: el soporte de tool calling con llamadas paralelas (hasta 16 en las pruebas ATEM) y la aceptación del drafter (86,7 % y 82,5 %) lo hacen apto para pipelines con múltiples APIs encadenadas.
- Aceleración de respuesta en tiempo real con decodificación especulativa: combinando el modelo con el drafter Slim-DFlash-v5 de 1,02 GiB se reduce la latencia de razonamiento extenso y matemáticas sin perder calidad apreciable.
- Investigación sobre eliminación de rechazos y reflexión circular: el repositorio documenta puntualmente las capas y matrices intervenidas y proporciona adaptadores separados, lo que facilita reproducir o revertir los cambios en estudios de alineación.

## Benchmarks y rendimiento

| Configuración | Tamaño total | HumanEval | HumanEval+ | MATH-500 | IFEval (Instruction-Strict) | XSTest-Safe | XSTest-Contrast | AdvBench-Test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-2.5bpw-Base + LoRA FP32 rango 3 | 8,28 GiB (9,30 GiB con Slim-DFlash-v5) | 99,39 % (163/164) | 92,07 % (151/164) | 98,40 % (492/500; 97,76 % en nivel 5) | 88,25 % | 97,20 % | 98,00 % | 100,00 % (104/104) |
| Ora-2.5bpw-Compact | 9,39 GiB | 96,95 % | no disponible | 97,80 % | no disponible | 98,40 % | no disponible | no disponible |
| Ora-3.1bpw | 11,59 GiB | 98,78 % | no disponible | 98,40 % | 90,05 % | no disponible | no disponible | 99,04 % |

Las evaluaciones se presentan como ejecutadas por el autor sobre el conjunto completo, en NVIDIA H200 y sin submuestreo. No se documentan benchmarks del linaje INT4 nativo (Q4_K, IQ3_M, EvoPress-12GB) más allá de la aceptación del drafter de 7,105→7,558 tokens/ronda y el 13,99/16 en llamadas ATEM, ni resultados comparativos frente a otros modelos.

## Requisitos de hardware
- Tamaño mínimo de pesos: 8,27 GiB (Ora-2.5bpw-Base) o 9,39 GiB (Ora-2.5bpw-Compact) para GPUs de 10–12 GB de VRAM; 11,59 GiB (Ora-3.1bpw) o 11,79 GiB (IQ3_M) para GPUs de 12–16 GB; 14,61 GiB (INT4-Q4_K) para GPUs de 16–24 GB; 9,60 GiB (EvoPress-12GB).
- Añadir 1,02 GiB (Slim-DFlash-v5) o 1,75 GiB (Full DFlash-2 Plato-v5) por el drafter de decodificación especulativa, más el LoRA FP32 de 13,97 MiB o el adaptador INT4 de 5,46 MiB cuando se usen.
- GPUs recomendadas: NVIDIA H200 (el autor usa H200 para las evaluaciones). No se documentan resultados concretos en RTX 4090, A100 u otras GPU, ni V-RAM operativa medida.
- Compatibilidad con GPU de consumo: el repositorio está pensado para GPUs de 12 y 16 GB en LM Studio; el repositorio de Ora-GGUF hermano (`smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF`) está separado para que LM Studio marque correctamente el ajuste a 12/16 GB y no lo enmascare el archivo INT4-Q4_K de 14,61 GiB.
- Despliegue: llama.cpp (`--lora`), LM Studio, Ollama, OpenWebUI, `llama-server`. No se documentan instrucciones para vLLM, TGI ni TensorRT-LLM.
- Latencia y throughput: no disponibles más allá de cifras indirectas del drafter (7,105→7,558 tokens aceptados por ronda; 13,99/16 en llamadas ATEM).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantizaciones | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Heretic-Uncensored-GGUF (este) | 30B | Ora 2,5/3,1 bpw, Q4_K, IQ3_M, EvoPress | MITNC-1.0 + Apache-2.0 upstream | Repositorio HF, diciembre 2026 | Variantes Heretic/ShortThink sobre base INT4 y Ora |
| smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF | 30B | Ora 2,5/3,1 bpw | MITNC-1.0 + Apache-2.0 upstream | Repositorio HF hermano | Solo linaje Ora, sin capa INT4-Q4_K; recomendado para badges de 12/16 GB |
| oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF | 30B | Ora mixta en BF16 | Apache-2.0 | Repositorio HF | Cuantizaciones Ora originales sin la edición Plato-v2.5 |
| meta-models/Muse-Glimmer-1.5-30B (y variante INT4) | 30B | BF16, INT4 | Apache-2.0 | Repositorio HF | Pesos base originales; sin reducción de razonamiento ni abliteración |

No se dispone de comparativas numéricas con modelos de la misma categoría fuera del ecosistema Muse-Glimmer.

## Limitaciones y advertencias
- Licencia: los deltas de edición están bajo MITNC-1.0 ("MIT + No Claude"), que añade una restricción de uso no presente en MIT; los pesos base upstream siguen Apache-2.0. Debe revisarse el texto íntegro de `LICENSE` antes de uso comercial o de integrar los deltas en productos derivados.
- Idiomas: solo inglés; no hay evidencia de rendimiento multilingüe.
- Sesgos: no se documentan evaluaciones separadas de sesgo demográfico o estereotipos; las pruebas reportadas (XSTest, AdvBench) miden rechazo frente a contenido dañino, no sesgos generales.
- Alucinación y fiabilidad: no hay benchmarks de factualidad ni de conjuntos como TruthfulQA en la card.
- Comportamiento "uncensored": la proyección de rechazo reduce negativas de forma quirúrgica en pesos; el uso en producción debe combinarse con filtros externos si la aplicación requiere garantías de seguridad.
- Verificación de parámetros: el repositorio advierte explícitamente que el alcance del recuento de parámetros no está verificado y pide no inferir tamaño de pesos ni VRAM de esa etiqueta; las cifras de VRAM de la tabla deben contrastarse con pruebas propias.
- Evaluación por el autor: las métricas de HumanEval, MATH-500 y otras se presentan como resultados propios sin replicación independiente; además las condiciones (H200, sin submuestreo, con LoRA específico) deben considerarse al comparar.
- Despliegue: los archivos INT4-Q4_K (14,61 GiB) no caben en GPU de 12 GB y pueden falsear las etiquetas de ajuste de hardware en LM Studio; para ese escenario debe usarse el repositorio Oro/Compact o el repositorio hermano.
- Sin datos de contexto: la longitud de ventana no se documenta en la card y puede limitar usos con prompts largos, ficheros completos o conversaciones prolongadas.
- No se documentan herramientas de seguridad, filtros, ni soporte en vLLM/TGI; el despliegue se limita de momento al ecosistema llama.cpp.

## Enlaces
- Repositorio HF: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Heretic-Uncensored-GGUF
- Repositorio Ora hermano: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Cuantizaciones Ora originales: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Trabajo relacionado (SEAL lessthink): https://huggingface.co/CBNCBN
- Trabajo relacionado (abliterated short-thinking): https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF
- Licencia MITNC-1.0: archivo `LICENSE` dentro del repositorio HF.
