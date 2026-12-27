# nickname-xingxing/ReKey-v1-27B

## Resumen
ReKey-v1-27B es un adaptador LoRA publicado por el usuario de Hugging Face nickname-xingxing sobre el modelo base Qwen/Qwen3.5-27B. Forma parte del trabajo "ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation" (ICLR 2027), donde se presenta como el checkpoint de 27B reportado en la Tabla 1 del articulo. Su proposito es la reflexion agentica sobre fotogramas clave (keyframe reflection) en el contexto de la generacion de video: dado un keyframe candidato y, opcionalmente, el keyframe previo, el modelo evalua y reflexiona sobre la idoneidad del candidato.

El repositorio no contiene pesos completos, sino unicamente el adaptador LoRA original (rango 32, alpha 64, precision float32), de aproximadamente 0,9 GB, que debe aplicarse sobre el modelo base Qwen3.5-27B descargado por separado. La relevancia actual radica en que se publica junto a un benchmark especifico (ReKey-Bench) y permite reproducir los resultados del articulo, aunque el propio autor indica que los modelos mas potentes de la familia son ReKey-v2-27B y ReKey-v2-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-27B (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | No disponible (el adaptador tiene rango 32 y alpha 64; el tamano de pesos del adaptador es de unos 0,9 GB; parametros del base no indicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en float32; el modelo base se carga en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para el adaptador; el uso del modelo base se rige por la licencia de Qwen3.5 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El artefacto publicado es un adaptador LoRA de rango 32 y alpha 64 en float32, entrenado sobre Qwen/Qwen3.5-27B y gestionado mediante la libreria PEFT. El proposito declarado es la reflexion agentica sobre fotogramas clave dentro de un pipeline de generacion de video, tal como se describe en el articulo ReKey (ICLR 2027). El modelo base es multimodal de tipo imagen-texto a texto, segun el uso de `AutoModelForImageTextToText` y `AutoProcessor` en el ejemplo oficial.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion arquitectonica propia del adaptador mas alla del protocolo de inferencia especificado: un unico mensaje de usuario con las imagenes colocadas antes del texto (`[candidate]` para el keyframe de apertura y `[previous keyframe, candidate]` en adelante), `enable_thinking=False`, decodificacion greedy y `eos_token_id=[248046, 248044]`. Los prompts de reflexion de todas las tareas del benchmark se encuentran en el dataset ReKey-Bench (fichero `tasks_784.jsonl`, campo `prompt_text`).

## Capacidades
- Evaluacion y reflexion sobre fotogramas clave candidatos en tareas de generacion de video, en modalidad imagen-texto a texto.
- Procesamiento multimodal de imagenes: acepta uno o varios keyframes junto con el texto del prompt.
- Reflexion de un solo turno con formato de entrada fijo (imagenes antes del texto), orientada a la reproduccion del benchmark ReKey-Bench.
- Modo de pensamiento desactivado (`enable_thinking=False`) en la configuracion recomendada.
- Capacidades de generacion de texto, razonamiento o codigo heredadas del modelo base Qwen3.5-27B: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Reproduccion de resultados del articulo ReKey (ICLR 2027): el adaptador es el checkpoint exacto reportado en la Tabla 1 para Qwen3.5-27B, por lo que su uso principal es la replicacion experimental con el protocolo de inferencia descrito (imagenes antes del texto, decodificacion greedy, `eos_token_id` fijado).
- Evaluacion comparativa de modelos sobre ReKey-Bench: sirve como referencia de partida para investigaciones que midan nuevas variantes de reflexion o modelos base distintos dentro del benchmark.
- Seleccion de keyframes en pipelines de generacion de video: dado un candidato generado y el keyframe previo, el modelo puede puntuar o juzgar su idoneidad antes de fijarlo en la secuencia.
- Investigacion academica en agentes multimodales: punto de partida para experimentos de reflexion agentica de un solo paso sobre fotogramas clave.
- Analisis de errores de generacion de video: detectar keyframes incoherentes respecto al keyframe anterior en una secuencia.
- Formacion de otros investigadores: el prompt set de ReKey-Bench (`tasks_784.jsonl`) permite construir evaluaciones reproducibles con el mismo protocolo que el articulo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| ReKey-Bench (Tabla 1) | Accuracy / F1 | 0,872 / 0,800 |
| ReKey-Bench (Tabla 1) | S_rect^I / S_imp^V | 0,543 / 0,477 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numericas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible especificamente para el adaptador. El modelo completo debe cargarse en bfloat16 con `device_map="auto"` sobre el base Qwen3.5-27B; el autor no indica cifras de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada (el ejemplo usa `device_map="auto"`, sin GPU mencionada).
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el uso documentado es mediante `transformers==5.5.4`, `peft==0.19.1` y `AutoModelForImageTextToText` + `AutoProcessor`, aplicando `merge_and_unload()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|---|
| ReKey-v1-27B | Adaptador LoRA sobre Qwen3.5-27B | Adaptador r=32, alpha=64; base 27B (parametros exactos del base no disponibles) | No disponible | ReKey-Bench: Acc. 0,872 / F1 0,800 | Apache 2.0 (adaptador) | Checkpoint de reproduccion de la Tabla 1 |
| ReKey-v2-27B | Alternativa del mismo autor | No disponible | No disponible | No disponible | No disponible | Indicado por el autor como modelo mas potente de la familia |
| ReKey-v2-9B | Alternativa mas ligera del mismo autor | 9B (segun el nombre) | No disponible | No disponible | No disponible | Indicado por el autor como modelo mas potente de la familia |

No se dispone de datos de rendimiento ni de especificaciones de los modelos comparados; la informacion se limita a la existencia de los checkpoints enlazados por el autor.

## Limitaciones y advertencias
- El repositorio contiene solo el adaptador LoRA; no es un modelo autonomo. Es imprescindible descargar aparte Qwen/Qwen3.5-27B y aplicar el adaptador para poder usar el modelo.
- El autor indica que este checkpoint es para reproducir el articulo y no la version mas potente de la serie; recomienda ReKey-v2-27B y ReKey-v2-9B para el mejor rendimiento.
- El protocolo de inferencia es muy especifico (imagenes antes del texto, `enable_thinking=False`, decodificacion greedy, `eos_token_id=[248046, 248044]`); desviarse de el puede degradar la reproducibilidad de los resultados.
- El modelo esta orientado a la tarea concreta de reflexion sobre keyframes; no hay datos publicados sobre otros usos.
- El uso del modelo base queda sujeto a la licencia de Qwen3.5, distinta de la Apache 2.0 del adaptador; conviene revisar ambas antes de un despliegue comercial.
- No se han publicado datos de sesgos, riesgo de alucinacion, contexto soportado ni idiomas; se recomienda precaucion al integrarlo en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que supone poca validacion externa.
- Los requisitos de hardware no estan documentados, lo que dificulta estimar costes de despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nickname-xingxing/ReKey-v1-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Benchmark ReKey-Bench: https://huggingface.co/datasets/nickname-xingxing/ReKey-Bench
- Pagina del proyecto ReKey: https://lxh118.github.io/ReKey/
- Variante v2 27B: https://huggingface.co/nickname-xingxing/ReKey-v2-27B
- Variante v2 9B: https://huggingface.co/nickname-xingxing/ReKey-v2-9B
