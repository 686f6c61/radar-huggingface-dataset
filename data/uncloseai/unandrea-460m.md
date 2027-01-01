# uncloseai/unANDREA-460M

## Resumen

unANDREA-460M (v2) es una variante de pesos del modelo ANDREA-460M de russellbal, publicada por uncloseai bajo licencia AGPL-3.0. Se trata de un transformer denso de 20 capas con Grouped Query Attention (GQA) y 456,8 millones de parametros totales, entrenado y distribuido en formato safetensors con codigo personalizado (`trust_remote_code`).

Su rasgo distintivo es la arquitectura de profundidad recurrente ("depth-recurrent" o "looped transformer"): en lugar de anadir parametros, el modelo permite reejecutar determinados bloques de capas (bandas) un numero variable de veces `K` en tiempo de inferencia, lo que constituye una forma de computo adicional en test-time (test-time compute). La variante v2 propone una programacion por defecto de cuatro bandas (L03-04, L07-08, L12-13 y L16-17) y recomienda `K = 2`, que segun la model card mejora ligeramente las metricas internas de evaluacion respecto a `K = 1` sin incrementar el numero de parametros.

Es relevante porque demuestra que es posible mejorar el rendimiento de un modelo pequeno (~457M) incrementando la profundidad efectiva en inferencia mediante un runtime externo (`unloop_runtime.py`), sin reentrenar ni ampliar los pesos. El modelo esta orientado al ingles, es de proposito general y su uso en produccion esta condicionado por la licencia AGPL-3.0 y por el marcado caracter experimental de la publicacion (88 descargas y 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 20 capas con Grouped Query Attention (GQA), con soporte de ejecucion depth-recurrent (looped transformer) en bandas de capas |
| Parametros totales | 456.798.720 (~456,8M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors, bfloat16 segun el ejemplo de uso; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AGPL-3.0 (GNU Affero General Public License v3.0) |
| Formato de pesos | safetensors (con `custom_code` / `trust_remote_code`), mas script de runtime `unloop_runtime.py` |

Otros datos del repositorio: tamano del repo 2,7 GB, modelo base `russellbal/ANDREA-460M`, creado el 2026-12-28 y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

El modelo es un transformer denso de 20 capas con GQA de 456,8M de parametros, derivado por finetune del modelo `russellbal/ANDREA-460M`. La innovacion de la variante publicada por uncloseai consiste en la ejecucion "depth-recurrent": identifican cuatro bandas de capas (en la programacion por defecto, L03-04, L07-08, L12-13 y L16-17) que pueden ejecutarse repetidamente `K` veces durante la inferencia. Con `K = 1` y la ruta nativa `model(input_ids)`, la salida coincide bit a bit con la del modelo base (diferencia absoluta maxima de `0.000000e+00`). Para `K >= 2` se emplea el script `unloop_runtime.py`, que aplica la funcion `forward_bands(model, ids, bands=[...], alpha, beta)`.

La model card no proporciona informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se utilizaron tecnicas de RLHF, DPO o similares en el modelo base. Tampoco se describen mecanismos adicionales como decodificacion especulativa o atencion lineal. El unico detalle de entrenamiento documentado es que la variante es un finetune del modelo base y que la evaluacion interna se realizo con un holdout emparejado de `n = 1.000` preguntas construido a partir de ARC-Easy, ARC-Challenge, PIQA y HellaSwag, mas cuatro fragmentos de prosa de Wikipedia.

## Capacidades

- Generacion de texto autoregresiva en ingles con un modelo causal de ~457M de parametros.
- Razonamiento y matematicas basicas: la model card reporta un 36,0% en una escalera interna de 100 items de razonamiento, matematicas e instrucciones de dificultad alta.
- Computo adicional en test-time: permite ejecutar bandas de capas `K` veces (por ejemplo `K = 2` o `K = 3`) para mejorar ligeramente las metricas a costa de mas calculo, sin mas parametros.
- Evaluacion de opciones multiple-choice y respuesta a preguntas (ARC-Easy, ARC-Challenge, PIQA, HellaSwag en la evaluacion interna).
- Capacidad de seguir formatos de prompt sencillos: la model card muestra prompts del tipo `Question: ...\nAnswer:` y `activity_label:`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del Hub; no se reportan resultados en otros idiomas.

## Casos de uso

- Experimentacion academica con transformers recurrentes en profundidad: el modelo sirve como banco de pruebas para estudiar el efecto de `K` (numero de repeticiones de bandas) sobre la perplejidad y las metricas de tarea sin necesidad de reentrenar. Es adecuado porque expone un runtime explicito (`unloop_runtime.py`) y una comparacion directa con `K = 1` identica al modelo base.
- Evaluacion de tecnicas de test-time compute en modelos pequenos: investigadores que comparan el coste/beneficio de repetir capas frente a otras estrategias (self-consistency, beam search) pueden usar un modelo de 457M que cabe en una GPU de consumo.
- Clasificacion y respuesta a preguntas de opcion multiple en ingles: para tareas tipo ARC, PIQA o HellaSwag en pipelines de evaluacion automatica, el modelo ofrece una linea base ligera y reproducible con prompts `Question:/Answer:`.
- Prototipado rapido de asistentes de texto en ingles con presupuesto de VRAM reducido: dado su tamano, puede desplegarse en una unica GPU consumer para demos internas de generacion de texto y preguntas y respuestas.
- Investigacion sobre eficiencia de inferencia: comparar latencia y throughput entre `K = 1`, `K = 2` y `K = 3` en el mismo hardware permite medir el coste real del computo extra en profundidad.
- Educacion y formacion en arquitecturas de transformers: el modelo y su script de runtime son un ejemplo concreto y ejecutable de transformador "looped" con GQA, util en cursos o talleres.
- Filtrado y puntuacion de textos en ingles (scoring con logits): al exponer logits por token, puede usarse para calcular probabilidades de secuencias o BPB en conjuntos de validacion propios, como se hace en la evaluacion de Wikipedia incluida en la model card.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los de la evaluacion interna de la model card: un conjunto emparejado de `n = 1.000` preguntas (250 de ARC-Easy test, 250 de ARC-Challenge test, 250 de PIQA validation con formato `Question:/Answer:` y 250 de HellaSwag validation con prefijo `activity_label:`), mas 4 fragmentos de prosa de Wikipedia para medir BPB.

| Configuracion | Raw (/1000) | Normalizado por longitud (/1000) | BPB en Wikipedia |
|---|---:|---:|---:|
| unANDREA-460M v2 (K = 1, nativo) | 423 | 456 | 0,9157 |
| unANDREA-460M v2 (K = 2, 4 bandas) | 440 | 458 | 0,9193 |
| unANDREA-460M v2 (K = 3, 4 bandas) | 441 | 454 | 0,9257 |
| unANDREA-460M v2 (K = 2, 3 bandas) | 431 | 452 | 0,9201 |

Otras metricas reportadas en la model card:

| Prueba | Resultado |
|---|---|
| Escalera interna de razonamiento, matematicas e instrucciones (100 items) | 36,0% (+13,0 puntos sobre la release previa de 57B citada por el autor) |
| Suite interna de fiabilidad (100 sondas) | 42/100 con K = 1; 45/100 con K = 2 |
| Respuestas no solicitadas en formato lista | 0/99 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible, ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 456,8M de parametros y pesos en bfloat16, se necesitan aproximadamente 0,9 GB solo para los pesos; sumando activaciones, cache KV y overhead del runtime, el consumo realista ronda 1,5-3 GB.
- En cuantizacion de 8 bits los pesos ocuparian ~0,45 GB; en 4 bits, ~0,23 GB (estimacion a partir del numero de parametros, ya que la model card no publica variantes cuantizadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para `K = 1`; para `K = 2` o `K = 3` el coste de computo y la cache aumentan, por lo que se recomienda al menos 6-8 GB. GPU de datacenter como A100 o H100 no son necesarias, aunque pueden usarse para barridos de `K` y evaluacion por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; tambien en GPUs integradas o CPU con suficiente RAM si se convierte a formatos ligeros, aunque esto ultimo no esta documentado por el autor.
- Opciones de despliegue: el flujo documentado usa `transformers` con `trust_remote_code=True` y `dtype=torch.bfloat16`, mas el script `unloop_runtime.py` descargado con `hf_hub_download` para `K >= 2`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el requisito de codigo personalizado y de un runtime externo complica el despliegue en servidores de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Cualitativamente, `K = 2` implica ejecutar dos veces las bandas seleccionadas, con el consiguiente aumento de latencia proporcional al numero de capas repetidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unANDREA-460M v2 | 456,8M | No disponible | 440/1000 raw (K = 2) en evaluacion interna propia; 36,0% en escalera interna | AGPL-3.0 | Hugging Face, requiere `trust_remote_code` y `unloop_runtime.py` |
| russellbal/ANDREA-460M (modelo base) | 456,8M | No disponible | Identico a unANDREA con K = 1 (diferencia maxima 0,0) | AGPL-3.0 (segun la model card derivada) | Hugging Face |
| Alternativas de ~400-500M en ingles (por ejemplo la familia de modelos pequenos de tipo SmolLM o Qwen) | ~400-500M | No disponible en esta ficha | No comparable con los datos disponibles: las metricas de unANDREA son internas y no estandar | Variables segun modelo | Hugging Face |

No se dispone de datos publicados de benchmarks estandar que permitan una comparacion rigurosa con modelos de la misma categoria; la unica comparacion documentada por el autor es contra su propia "release previa de 57B", sin detallar que modelo es.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso en servicios en red obliga a ofrecer el codigo fuente correspondiente a los usuarios, lo que puede ser incompatible con productos comerciales cerrados. Revisar `LICENSE` y `NOTICE` del repositorio.
- Idioma: el modelo solo declara soporte de ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: es un modelo de ~457M de parametros; su fiabilidad factuatica es limitada y la propia model card reporta un 36,0% en su escalera interna de razonamiento y matematicas, lo que indica un rendimiento bajo en tareas complejas.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que impide planificar usos con contexto largo sin probarlo empiricamente.
- Dependencia de codigo personalizado: requiere `trust_remote_code=True` y el script `unloop_runtime.py` para `K >= 2`; esto anade superficie de ataque y complica el despliegue y la auditoria en produccion.
- Naturaleza experimental: 88 descargas y 1 like en el Hub, publicacion reciente (diciembre de 2026) y metricas autoinformadas sobre conjuntos internos no replicados externamente.
- El comportamiento con `K = 2` o `K = 3` degrada ligeramente el BPB en Wikipedia (0,9193 y 0,9257 frente a 0,9157 con `K = 1`), por lo que el computo extra no mejora todas las metricas.
- No se documentan sesgos especificos, pero al ser un modelo entrenado en ingles y de escala reducida es esperable un sesgo hacia contenido en ingles y una cobertura limitada de temas especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncloseai/unANDREA-460M
- Modelo base: https://huggingface.co/russellbal/ANDREA-460M
- Script de runtime citado en la model card: `unloop_runtime.py` (descargable desde el repositorio del modelo en Hugging Face)
- Paper, blog, repositorio de codigo adicional y demo: no disponibles en la informacion proporcionada.
