# YTan2000/Muse-Glimmer-30B-TQ3_4S

## Resumen

Muse-Glimmer-30B-TQ3_4S es una cuantización GGUF del modelo Muse-Glimmer-30B (familia de modelos multimodales con capacidades de visión, publicada originalmente por meta-models bajo licencia Apache-2.0), distribuida por el usuario YTan2000. El modelo está pensado para inferencia local en GPU de consumo y emplea un formato de cuantización propietario denominado TurboQuant TQ3_4S (four-scale turbo quant) con una receta "out6k" que preserva las capas de salida y de embedding en precisión q6_K.

Su relevancia radica en que comprime un modelo de ~27.850 millones de parámetros hasta 13,78 GiB (4,25 bits por peso) manteniendo un contexto nativo de 131.072 tokens y soporte de entrada de imagen mediante un proyector de visión separado (mmproj, 2,0 GiB). El principal inconveniente es operativo: requiere runtimes específicos con soporte TurboQuant (tqLLM 3.2.0+ o el fork llama.cpp-tq3), ya que las compilaciones estándar de llama.cpp no pueden cargarlo.

La ficha se centra en la versión cuantizada distribuida, pero incluye los datos de rendimiento publicados por el autor y las advertencias derivadas de la dependencia de un runtime no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna detallada no disponible en la información proporcionada |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (nativo); las configuraciones de ejemplo usan 16.384 o 32.768 |
| Tipos de cuantizacion | TurboQuant TQ3_4S (four-scale turbo quant, 4,25 bpw) con receta out6k (salida y embeddings en q6_K); proyector de visión en Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (sujeta además a la licencia del modelo base y a los términos del runtime) |
| Formato de pesos | GGUF (13,78 GiB modelo principal + 2,0 GiB mmproj de visión) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-30B, publicado por meta-models con licencia Apache-2.0 y del que la versión GGUF de referencia es `unsloth/Muse-Glimmer-30B-GGUF`. La model card disponible no documenta en detalle la arquitectura interna (tipo de atención, número de capas, dimensiones ocultas, uso de MoE o de atención lineal), ni el número de tokens de entrenamiento, la composición del dataset o si hubo etapas de RLHF/DPO. Estos datos deben considerarse no disponibles en la información proporcionada.

La innovación técnica relevante de esta distribución concreta es la cuantización TurboQuant TQ3_4S, una cuantización de cuatro escalas a 4,25 bits por peso que reduce el peso del modelo a 13,78 GiB y permite, según el autor, ejecutarlo en una RTX 3090 de 24 GB con contexto de 8K-32K. Se menciona además soporte opcional de decodificación especulativa DFlash (requiere un modelo drafter separado, con `--spec-type draft-dflash` y `n_max=3`), que según las mediciones del autor incrementa la velocidad de decodificación alrededor de un 20%.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento activable (la card menciona etiquetas think y `--reasoning-format deepseek`).
- Capacidades de visión: entrada de imagen mediante el proyector `mmproj-Muse-Glimmer-30B-Q8_0.gguf` (pipeline image-text-to-text).
- Generación de código y matemáticas: el autor publica resultados en HumanEval, HumanEval+, MBPP y MBPP+, así como en suites de razonamiento matemático (reasonmath).
- Soporte de tool calling / function calling: evaluado en la suite `toolcall` (11/15 aprobados).
- Seguimiento de instrucciones: suite `instructfollow` con 14/15 aprobados.
- Extracción de datos estructurados: suite `dataextract` con 9/15 aprobados.
- Contexto largo: ventana nativa de 131.072 tokens, útil para documentos extensos y conversaciones multi-turno largas.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso tras servidor compatible con API de chat (llama-server / tqserve con formato OpenAI).

## Casos de uso

- Asistente de código local en estación de trabajo: con 13,78 GiB de pesos cabe en una GPU de 24 GB, y los resultados publicados (HumanEval 93,3 pass@1) lo hacen adecuado para autocompletado y generación de funciones en un IDE con llama-server o tqLLM sin depender de la nube.
- Atención al cliente automatizada multi-turno: la ventana nativa de 131.072 tokens permite mantener historiales largos y documentos de referencia (FAQ, políticas) en contexto; la suite instructfollow (96,7) respalda el seguimiento de instrucciones en conversaciones.
- Extracción de información de documentos e imágenes: combinando el modelo con el mmproj Q8_0 se pueden procesar capturas, formularios o facturas escaneadas y devolver campos estructurados (suite dataextract, 82,8).
- Agentes con tool calling: la suite toolcall (80,0) y el soporte de formato de razonamiento `deepseek` permiten construir agentes que llamen a APIs externas, aunque conviene validar el esquema de herramientas en producción por la tasa de fallo observada (4 de 15).
- Razonamiento matemático asistido: la suite reasonmath (80,0) lo hace viable para resolución de problemas paso a paso con modo thinking activado, por ejemplo en herramientas educativas o de análisis financiero.
- Despliegue en entornos con requisitos de privacidad: al ser Apache-2.0 y ejecutarse íntegramente en local, encaja en escenarios donde los datos no pueden salir de la infraestructura (sanidad, banca, administración pública).
- Evaluación comparativa de cuantizaciones: la disponibilidad de un formato TQ3_4S frente a GGUF estándar permite medir el impacto de la cuantización en calidad (HumanEval, MBPP) y velocidad (43-53 tok/s en RTX 3090).

## Benchmarks y rendimiento

Mediciones publicadas por el autor en NVIDIA RTX 3090 24 GB, build `turbo-tan/llama.cpp-tq3` `f755f1ac1`, thinking ON, temperatura 0.

| Benchmark | pass@1 |
|---|---:|
| HumanEval | 93,3 |
| HumanEval+ | 89,0 |
| MBPP | 89,7 |
| MBPP+ | 74,6 |

| Benchmark | Resultado |
|---|---:|
| Hard86 | 74/86 (86,0 %) |

| Suite | Puntuación | Tasa de aprobados |
|---|---:|---|
| instructfollow | 96,7 | 14/15 |
| coding | 87,5 | 10/12 |
| dataextract | 82,8 | 9/15 |
| reasonmath | 80,0 | 12/15 |
| toolcall | 80,0 | 11/15 |
| speed | 70,8 | 9/9 |

| Configuración | Resultado |
|---|---:|
| llama-bench pp2048 | 1.155 tok/s |
| llama-bench tg128 | 43,3 tok/s |
| Decode 8K, sin drafter | 44,6 tok/s |
| Decode 8K, DFlash drafter (n_max=3) | 53,7 tok/s (+20 %) |
| Throughput durante las suites de tareas | 47,9 tok/s |
| Prefill con tqLLM 3.2.0 (RTX 3090, prompt corto/largo) | 489 / 1.397 tok/s |
| Decode con tqLLM 3.2.0 (RTX 3090, prompt corto/largo) | 52,9 / 51,3 tok/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 13,78 GiB (modelo) + 2,0 GiB (mmproj de visión); con contexto de 8K-32K y overhead de KV cache, el total se sitúa aproximadamente entre 16 y 19 GiB en modo texto y algo más con visión.
- GPU recomendadas: RTX 3090 24 GB (configuración de referencia del autor), RTX 4090 24 GB, A100 40/80 GB, H100; también cabría en GPUs de 16 GB solo con contexto reducido y sin visión.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (3090, 4090) con contexto de 8K-32K; en 16 GB requeriría recortar contexto o prescindir del mmproj.
- Opciones de despliegue: tqLLM 3.2.0 o superior (`pip install tqllm`, imagen Docker `ytan2000/tqllm:latest` o instalador `tqllm.com/install.sh`) y el fork `turbo-tan/llama.cpp-tq3` (llama-server). Las builds estándar de llama.cpp sin soporte TurboQuant no pueden cargar el archivo.
- Latencia y throughput: 43-53,7 tok/s de decodificación en RTX 3090 según configuración (con o sin drafter), 1.155 tok/s de prefill en pp2048 con llama-bench y 489-1.397 tok/s de prefill con tqLLM.
- Advertencia de runtime: el modelo se ejecuta con un solo slot (`--np 1`) en tqLLM 3.2.0; no se ha documentado soporte multi-slot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-TQ3_4S (este) | 27,85 B | 131.072 | Apache-2.0 | GGUF TQ3_4S / tqLLM o llama.cpp-tq3 | 13,78 GiB, visión vía mmproj, requiere runtime con TurboQuant |
| unsloth/Muse-Glimmer-30B-GGUF (base) | 27,85 B | 131.072 (según base) | Apache-2.0 | GGUF estándar / llama.cpp | Modelo del que deriva esta cuantización; no se dispone de sus benchmarks en la información proporcionada |
| meta-models/Muse-Glimmer-30B | 27,85 B | 131.072 (según base) | Apache-2.0 | Pesos originales (formato no disponible) | Modelo base de la familia; datos de arquitectura no disponibles |
| Otras cuantizaciones TQ3_4S de la misma familia | 27,85 B | 131.072 | Apache-2.0 | GGUF TQ3_4S | No se dispone de listado ni comparativa en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otros autores de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Dependencia de runtime no estándar: las builds oficiales de llama.cpp no cargan el tipo de tensor TQ3_4S; es obligatorio usar tqLLM 3.2.0+ o el fork llama.cpp-tq3, lo que complica el despliegue en entornos gestionados.
- Idioma: la model card declara únicamente inglés (`en`); el rendimiento en castellano no está documentado y no debería asumirse.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al tratarse de un modelo entrenado principalmente en inglés, es esperable sesgo cultural y lingüístico hacia ese idioma.
- Alucinación: no hay datos publicados sobre tasas de alucinación; las suites muestran una tasa de fallo del 20 % en tool calling y del 40 % en extracción de datos, lo que exige validación en producción.
- Cuantización agresiva: 4,25 bits por peso puede degradar tareas sensibles a precisión; los benchmarks publicados se midieron con thinking activado y temperatura 0, por lo que no reflejan necesariamente el uso conversacional.
- Licencia: Apache-2.0 permite uso comercial, pero el uso queda sujeto además a la licencia del modelo base y a los términos del runtime (tqLLM / llama.cpp-tq3), que deben revisarse por separado.
- Un solo slot en tqLLM 3.2.0: limita el despliegue concurrente; para servir a varios usuarios habría que levantar varias instancias o usar el fork de llama.cpp.
- Contexto efectivo: aunque el contexto nativo es de 131.072 tokens, las configuraciones de ejemplo y las mediciones se hicieron con 8K-32K; el rendimiento y la calidad más allá de 32K no están verificados en la información disponible.
- Visión: requiere cargar el mmproj Q8_0 adicional (2,0 GiB) y el pipeline image-text-to-text; no se documentan benchmarks de visión.
- Fecha de actualización: el repositorio se actualizó en diciembre de 2026 y el runtime recomendado cambió en esa misma fecha; conviene fijar versiones concretas de tqLLM para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Muse-Glimmer-30B-TQ3_4S
- Modelo base GGUF (unsloth): https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF
- Modelo base original (meta-models): https://huggingface.co/meta-models/Muse-Glimmer-30B
- Runtime tqLLM: https://github.com/turbo-tan/tqllm
- Fork llama.cpp con soporte TQ3: https://github.com/turbo-tan/llama.cpp-tq3
- Instalador tqLLM: https://tqllm.com/install.sh
- Imagen Docker tqLLM: https://hub.docker.com/r/ytan2000/tqllm
