# zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned

## Resumen
zhiyi-zhen-uni-0.5B-lora-tuned es un conjunto de seis adaptadores LoRA (formato PEFT, rango 64) sobre el modelo base Qwen/Qwen2.5-0.5B, desarrollado por Zhiyi IME para tareas de método de entrada (IME) en chino y en inglés. El paquete cubre seis tareas distintas sobre la misma base y una cabeza de salida compartida: conversión de frase completa a partir de las teclas pulsadas (`compose`), predicción de la siguiente palabra (`predict`), elección de palabra entre candidatos del motor (`choice`), corrección de erratas y limpieza de texto hablado (`correct`), clasificación de notas del usuario como relevantes o no (`rerank`) y mantenimiento de notas (`memory`).

El modelo incorpora además dos cabezas de borrador (`draft_head`) para decodificación especulativa y una versión en GGUF para llama.cpp (base Q8_0 de 676 MB más cada LoRA de 37 MB), lo que permite ejecutarlo en hardware modesto. Resulta relevante ahora porque demuestra un patrón poco habitual: seis adaptadores que comparten una única cabeza de salida restringida a 65.536 tokens de los 151.936 del vocabulario de Qwen, con soporte declarado para pinyin, Wubi 86, Zhuyin, Jyutping, Cangjie 5 y 3, Quick y Array 30.

La model card advierte explícitamente de que el autor ha detectado «problemas funcionales graves» en los LoRA y está reentrenándolos, por lo que debe tratarse como una publicación en revisión activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B) con seis adaptadores LoRA PEFT de rango 64 sobre todas las proyecciones de atención y MLP |
| Parametros totales | No disponible de forma verificada; el tag indica 0.5B (recuento sin verificar). Cada adaptador pesa 141 MB en PEFT |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; se publica una base en GGUF con cuantización Q8_0 (676 MB) y LoRA GGUF de 37 MB |
| Idiomas soportados | zh (chino, incluidas formas de entrada tradicionales y cantonés vía Jyutping) y en |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT (safetensors) y GGUF; cabeza de salida en safetensors (235 MB) y cabezas de borrador en safetensors (252 MB `compose`, 311 MB `correct`) |

## Arquitectura y entrenamiento
Se trata de una arquitectura transformer correspondiente al modelo base Qwen/Qwen2.5-0.5B, sobre la que se entrenan seis adaptadores LoRA independientes de rango 64 aplicados a todas las proyecciones de atención y MLP. Los seis adaptadores comparten una única matriz de salida (`out_head.safetensors`, 235 MB), restringida a un subconjunto de los 151.936 tokens del vocabulario de Qwen: 49.152 filas compartidas por los seis LoRA y 16.384 filas adicionales utilizables solo por `correct`. Las otras cinco tareas no deben usar esas filas extra, lo que constituye una restricción de decodificación específica del entrenamiento.

La publicación incluye utilidades de inferencia en PyTorch (`zhiyi_uni.py` con funciones `load`, `use` y `score`, y `draft_head.py` con generación greedy especulativa) además de la conversión a llama.cpp. Los adaptadores `compose` y `choice` se actualizaron el 2026-12-25, `predict`, `correct` y `rerank` el 2026-12-24, y el 2026-12-26 se actualizaron `compose`, `correct`, `memory`, `choice`, `predict` y ambas cabezas de borrador. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Existe una referencia a arXiv (2503.01840) en los tags del repositorio, pero su contenido no se detalla.

## Capacidades
- Conversión de frase completa (`compose`): a partir de las teclas pulsadas, genera texto en chino simplificado o tradicional manteniendo el inglés en su posición; también maneja líneas de inglés, fórmulas y código.
- Predicción de la siguiente palabra (`predict`) sin que el usuario haya escrito nada.
- Selección de palabra entre candidatos del motor de IME (`choice`), devolviendo una puntuación logarítmica por candidato.
- Corrección de erratas sobre una frase tecleada y limpieza de texto dictado o desordenado (muletillas, repeticiones, autocorrecciones).
- Clasificación de relevancia de notas del usuario (`rerank`): responde `是` (sí) o `否` (no).
- Gestión de notas (`memory`): produce ediciones en forma `加 …` / `改2 …` / `删3` / `无`.
- Soporte de esquemas de entrada declarados: pinyin (todos los estilos habituales, con erratas y escritura por bloques de palabras), Wubi 86, Zhuyin (teclado Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Contexto opcional con las notas del usuario, el texto anterior y posterior al cursor y las palabras propias del usuario que coinciden con las teclas.
- Decodificación especulativa mediante cabezas de borrador dedicadas para `compose` y `correct`.
- Etiquetas `think`: la model card no las menciona.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Motor de entrada para chino con conversión de frase completa: el adaptador `compose` transforma una secuencia de pinyin, Wubi o Cangjie directamente en una frase en chino simplificado o tradicional conservando términos en inglés, lo que reduce el número de selecciones manuales del usuario.
- Cancelación de erratas en dictado o tecleado rápido: el adaptador `correct` elimina muletillas, repeticiones y autocorrecciones, útil como paso de posprocesado en aplicaciones de voz a texto antes de enviar el mensaje.
- Reordenación de candidatos del IME: integrar `choice` en el motor existente para puntuar cada candidato con `log P(candidato + <|endoftext|> | prompt)` y colocar primero el de mayor probabilidad, manteniendo los candidatos que cubren todas las teclas pulsadas.
- Asistente de escritura con memoria de notas: los adaptadores `rerank` y `memory` permiten decidir si una nota del usuario es relevante en el contexto actual y generar ediciones incrementales sobre ella (añadir, modificar la segunda entrada, borrar la tercera).
- Autocompletado sin entrada previa: `predict` propone la siguiente palabra sin que el usuario haya tecleado nada, útil en barras de búsqueda y campos de chat con historial.
- Despliegue local en equipos poco potentes: los LoRA en GGUF (37 MB cada uno más una base Q8_0 de 676 MB) permiten ejecutar las seis tareas con llama.cpp en CPU o GPU de consumo, lo que facilita distribuir un IME con IA en clientes de escritorio.
- Integración con decodificación especulativa en servicios de escritura: las cabezas de borrador (`draft_head/compose`, `draft_head/correct`) y `draft_head.py` permiten acelerar la generación greedy en despliegues con baja latencia como los de un IME interactivo.
- Corrección ortográfica bilingüe: `correct` mantiene el inglés en su sitio y corrige errores en chino, útil en mensajería de equipos con terminología técnica mixta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. La model card no detalla requisitos de memoria y el recuento de parámetros está sin verificar; no conviene inferirla a partir del tamaño del repositorio (15,5 GB), que incluye histogramas, adaptadores, cabezas y GGUF.
- Tamaño de artefactos publicados: cada LoRA PEFT ocupa 141 MB; la cabeza de salida 235 MB; las cabezas de borrador 252 MB y 311 MB; la base GGUF Q8_0 676 MB y cada LoRA GGUF 37 MB.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de la base Qwen2.5-0.5B y las cuantizaciones GGUF Q8_0publicadas, el despliegue con llama.cpp está pensado para equipos modestos, incluidos CPU, aunque no hay datos verificados de VRAM.
- Opciones de despliegue: PyTorch + `transformers` + `peft` + `safetensors` (script `zhiyi_uni.py` y `example.py`), y llama.cpp mediante el directorio `gguf/`. No se mencionan vLLM, Ollama ni TGI en la documentación.
- Latencia y throughput: no disponibles. Se incluye soporte de decodificación especulativa greedy con `draft_head.py` y tamaño de borrador k configurable (ejemplo con `k=4`), lo que sugiere un objetivo de reducción de latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| zhiyi-zhen-uni-0.5B-lora-tuned | 0,5B (base Qwen2.5-0.5B, sin verificar) | No disponible | Apache 2.0 | Seis LoRA para IME chino/inglés con cabeza compartida y GGUF |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible | Apache 2.0 | Modelo base generalista de texto; no incluye adaptadores de IME |
| Alternativas específicas de IME con IA | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la información proporcionada |

La comparación de rendimiento frente a otros sistemas de IME no está disponible porque no se han publicado benchmarks.

## Limitaciones y advertencias
- La propio model card indica: «We've identified some serious functional issues with our LoRA and are currently retraining it». No debería usarse en producción hasta que el autor publique el reentrenamiento.
- La cabeza de salida compartida restringe el vocabulario a 49.152 tokens para cinco adaptadores y a 65.536 para `correct`; usar los LoRA fuera de ese conjunto invalida el entrenamiento. `score()` realiza la división de tokens fuera de las 49.152 filas tal como se hizo en entrenamiento.
- Riesgo de alucinación no cuantificado y sin benchmarks que permitan estimarlo; en tareas de conversión y predicción de palabra, los errores se manifiestan directamente en el texto del usuario.
- Sesgos: no hay información sobre sesgos del modelo base ni de los adaptadores.
- Limitaciones de idioma: la ficha solo declara chino e inglés; el cantonés aparece únicamente vía Jyutping y no se detalla cobertura de otros dialectos o escrituras.
- El recuento de parámetros está marcado como no verificado y el tamaño del repositorio (15,5 GB) es desproporcionado respecto a la base de 0,5B, por lo que no debe usarse para dimensionar despliegues.
- Licencia Apache 2.0, que permite uso comercial, pero sujeta a las condiciones de la misma y a la licencia del modelo base Qwen2.5-0.5B, también Apache 2.0.
- Historial de versiones: hay pesos antiguos en los commits 1a59236, 8fdb747, b8a6c40, e294805, c464034, ac2cd1d y d4832f3; mezclar adaptadores y cabezas de distintas fechas puede degradar el comportamiento.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio de código Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Referencia arXiv incluida en los tags: https://arxiv.org/abs/2503.01840
- Adaptadores LoRA: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned/tree/main/adapters
- Versión GGUF para llama.cpp: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned/tree/main/gguf
