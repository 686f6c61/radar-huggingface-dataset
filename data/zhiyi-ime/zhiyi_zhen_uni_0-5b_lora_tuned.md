# zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned

## Resumen

Zhiyi Zhen Uni 0.5B LoRA Tuned es un conjunto de seis adaptadores LoRA publicados por Zhiyi IME sobre el modelo base Qwen/Qwen2.5-0.5B, orientados a construir un método de entrada (IME) para chino y hanzi con soporte de codificación en pinyin, Wubi, Zhuyin, Jyutping, Cangjie, Quick y Array 30. El proyecto no es un modelo de propósito general: es una familia de cabezas de tarea que comparten el mismo backbone de 0,5B y una matriz de salida común, de modo que el usuario descarga el modelo base una sola vez y conmuta adaptadores según la tarea.

Cada adaptador cubre una función concreta del IME: conversión de secuencias de tecleo a frases completas (`compose`), predicción de la siguiente palabra (`predict`), puntuación de candidatos del motor (`choice`), corrección de erratas y limpieza de texto dictado (`correct`), reordenación de notas del usuario (`rerank`) y edición de esas notas (`memory`). Es relevante ahora porque demuestra que con un modelo de 0,5B y LoRA de rango 64 se pueden cubrir tareas de IME con salida restringida a un subconjunto de tokens, decodificación especulativa mediante *draft heads* propios y distribución tanto en formato PEFT (safetensors) como en GGUF para llama.cpp.

La licencia Apache 2.0 y la disponibilidad de pesos en GGUF (base Q8_0 de 676 MB más adaptadores de 37 MB) lo sitúan como una alternativa desplegable en CPU y GPU de consumo para productos de entrada de texto en chino, con 2.293 descargas y soporte declarado de zh y en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptadores LoRA (PEFT) y matriz de salida compartida |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado); modelo base Qwen2.5-0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PEFT/safetensors en precision original; GGUF Q8_0 para el base en llama.cpp |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA y `out_head`), GGUF (base Q8_0 y LoRA) |

Detalles adicionales de artefactos publicados:

| Artefacto | Contenido | Tamano |
|---|---|---|
| `adapters/<task>/` | LoRA PEFT rango 64 en todas las proyecciones de atencion y MLP | 141 MB cada uno |
| `out_head.safetensors` | Matriz de salida compartida para 65.536 ids de Qwen (49.152 para todos; 16.384 adicionales solo para `correct`) | 235 MB |
| `draft_head/compose`, `draft_head/correct` | Cabezas de borrador para decodificacion especulativa | 252 MB, 311 MB |
| `gguf/` | Base Q8_0 y seis LoRA para llama.cpp | 676 MB + 37 MB cada uno |
| Repo completo | — | 15,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5B de parametros, y anade seis adaptadores LoRA de rango 64 aplicados a todas las proyecciones de atencion y MLP. Los adaptadores no se fusionan en el modelo publicado: se cargan dinamicamente y la tarea activa se selecciona mediante `use(model, task)`, que ademas ajusta `generation_config.suppress_tokens` para impedir que cada tarea escriba ids fuera de su subconjunto permitido.

Una innovacion tecnica destacable es la matriz de salida compartida (`out_head.safetensors`): las seis LoRA comparten las primeras 49.152 filas de la matriz de salida y solo `correct` dispone de 16.384 filas adicionales. El espacio de tokens de Qwen (151.936 ids) se restringe drasticamente, lo que reduce el coste de la cabeza y permite decodificacion especulativa con *draft heads* especificos para `compose` y `correct` (`draft_head.py` implementa decodificacion greedy especulativa con k=4). La tarea `choice` no escribe candidatos en el prompt: puntua cada candidato como log P(candidato + `<|endoftext|>` | prompt), y `rerank` devuelve la diferencia de logits entre `是` y `否`. El prompt utiliza campos estructurados como `before`/`after` del cursor, notas del usuario y palabras propias que coinciden con las teclas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. El repositorio referencia el paper arXiv:2503.01840 en sus metadatos.

## Capacidades

- Generacion de texto y conversion de secuencias de tecleo a frases completas (`compose`), en chino simplificado o tradicional, manteniendo el ingles intercalado, y soporte de lineas de ingles, formulas y codigo.
- Prediccion de la siguiente palabra sin texto tecleado (`predict`, antes llamado `select`).
- Puntuacion de candidatos generados por el motor de IME (`choice`) mediante log-probabilidades.
- Correccion de erratas en frases tecleadas y limpieza de texto dictado o desordenado (muletillas, repeticiones, autocorrecciones) via `correct`.
- Clasificacion binaria de utilidad de una nota del usuario (`rerank`): si importa ahora (`是`) o no (`否`).
- Edicion de notas del usuario (`memory`): operaciones de anadir (`加 …`), modificar (`改2 …`), borrar (`删3`) o ninguna (`无`).
- Esquemas de entrada soportados: pinyin (todos los estilos comunes, erratas y tecleado por bloques), Wubi 86, Zhuyin (disposicion Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Soporte de code-switching chino-ingles y de chino tradicional.
- Decodificacion especulativa con cabezas de borrador para `compose` y `correct`.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Vision, audio: no disponibles.

## Casos de uso

- Motor de IME de escritorio o movil: usar `compose` para convertir la secuencia de tecleo en una frase completa y `choice` para reordenar los candidatos que produce el motor nativo, manteniendo la matriz de salida restringida a 49.152 ids para acotar el coste de generacion.
- Autocompletado de la siguiente palabra: `predict` recibe el texto antes y despues del cursor y propone una palabra sin necesidad de tecleo adicional, util en editores y campos de busqueda.
- Correccion en linea de erratas: `correct` detecta errores en frases de pinyin o Wubi y devuelve la frase corregida, con 16.384 filas adicionales de salida dedicadas a esta tarea.
- Limpieza de dictado por voz: pasar transcripciones con muletillas, repeticiones y autocorrecciones por `correct`, que devuelve el texto depurado sin las marcas conversacionales.
- Gestion de notas personales con memoria: combinar una busqueda por embeddings con `rerank` (para decidir si una nota relevante aplica en el contexto actual) y `memory` (para aplicar anadir, modificar o borrar sobre esa nota).
- Deteccion de idioma y code-switching en entornos bilingues chino-ingles: `compose` conserva fragmentos en ingles cuando el usuario teclea mezclando ambos idiomas, y tambien admite lineas puras de ingles, formulas o codigo.
- Integracion en servidores de IME con llama.cpp: la variante GGUF Q8_0 de 676 MB mas los LoRA de 37 MB permite desplegar las seis tareas en CPU o GPU de consumo sin cargar el modelo completo en precision nativa.
- Priorizacion de notas en un asistente personal: `rerank` puntua con logit(是) − logit(否) en la ultima posicion del prompt, lo que permite ordenar candidatos con una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 15,5 GB pero incluye todos los adaptadores, cabezas de borrador y GGUF, por lo que el peso en ejecucion es muy inferior. El modelo base en GGUF Q8_0 ocupa 676 MB y cada LoRA GGUF 37 MB; los adaptadores PEFT ocupan 141 MB cada uno y `out_head.safetensors` 235 MB.
- GPU recomendadas: no disponible. Con los tamanos de artefacto publicados, cabe en GPU de consumo como RTX 4090 en todas las variantes; no se especifican requisitos para A100 u H100.
- Cabe en consumer GPU: si, segun los tamanos de GGUF y PEFT publicados; no se confirma con datos de benchmark del autor.
- Opciones de despliegue: llama.cpp mediante la carpeta `gguf/`; PyTorch + transformers + PEFT + safetensors mediante `zhiyi_uni.py`; decodificacion especulativa via `draft_head.py`. No se mencionan vLLM, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia de categoria, el modelo comparte base con Qwen/Qwen2.5-0.5B (licencia del base no indicada en la informacion; este repo es Apache 2.0) y se distingue por publicar adaptadores LoRA especializados en IME en lugar de un modelo generico.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| zhiyi_zhen_uni_0.5B_lora_tuned | Base 0,5B + 6 LoRA rango 64 | No disponible | apache-2.0 | IME chino-ingles con seis cabezas de tarea |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible en la informacion | No disponible en la informacion | Modelo base decoder-only general |
| Alternativas de IME con LLM | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para tareas de IME; no es un chat general ni soporta tool calling, vision ni audio segun la informacion disponible.
- Los adaptadores solo pueden escribir en subconjuntos restringidos de ids: 49.152 para todos y 16.384 adicionales solo para `correct`. Si se invoca `model.set_adapter` en lugar de `use(model, task)`, no se aplica la supresion de tokens y se pueden generar ids no entrenados.
- `choice` requiere pasar candidatos que cubran todas las teclas tecleadas; el scoring fuera de las 49.152 filas se divide por tokens como en el entrenamiento, por lo que resultados con candidatos raros no estan garantizados.
- Los pesos se actualizan con frecuencia (commits de 2026-12-24, 25, 26, 27 y 29); las versiones anteriores están en commits concretos (`e294805`, `c464034`, `ac2cd1d`, `b8a6c40`, `1a59236`, `8fdb747`), asi que conviene fijar una version en produccion.
- Idiomas soportados: solo zh y en; no hay cobertura declarada de otros idiomas.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, ni evaluaciones de calidad en produccion; el contexto maximo no esta documentado, lo que impide planificar prompts largos con garantias.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento de la licencia del modelo base Qwen/Qwen2.5-0.5B debe verificarse por separado, ya que no se detalla en la informacion proporcionada.
- El recuento de parametros del repo no esta verificado por Hugging Face, por lo que no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del proyecto: https://github.com/dd1000001000/zhiyi_ime
- Paper referenciado en metadatos: https://arxiv.org/abs/2503.01840
- Directorios internos del repo: `adapters/compose`, `adapters/predict`, `adapters/choice`, `adapters/correct`, `adapters/rerank`, `adapters/memory`, `gguf/`, `draft_head/compose`, `draft_head/correct`
