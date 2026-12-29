# zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned

## Resumen

`zhiyi-zhen-uni-0.5B-lora-tuned` es un conjunto de seis adaptadores LoRA sobre el modelo base Qwen2.5-0.5B, desarrollado por Zhiyi IME para construir un método de entrada (IME) bilingüe chino-inglés con inteligencia artificial integrada. En lugar de entrenar un modelo gigante para cada tarea, el proyecto reutiliza una única base de 0,5B parámetros y seis adaptadores de rango 64 (141 MB cada uno) más una cabeza de salida compartida de 235 MB, de modo que el usuario descarga el modelo base una sola vez y conmuta entre tareas.

Cada adaptador resuelve una necesidad concreta de un IME moderno: conversión de frase completa (`compose`), predicción de la siguiente palabra (`predict`), elección entre candidatos del motor (`choice`), corrección de erratas y limpieza de texto hablado (`correct`), clasificación de notas relevantes (`rerank`) y mantenimiento de notas del usuario (`memory`). Soporta esquemas de entrada como pinyin, Wubi 86, Zhuyin, Jyutping, Cangjie 5 y 3, Quick y Array 30, además de cambio de código chino-inglés y chino tradicional.

Es relevante ahora porque demuestra un patrón práctico de despliegue en el borde: modelos pequeños con adaptadores desacoplados, decodificación especulativa con cabezas draft dedicadas (252 MB y 311 MB) y una versión cuantizada en GGUF (base Q8_0 de 676 MB más LoRAs de 37 MB) para llama.cpp. La licencia Apache 2.0 y el tamaño reducido facilitan su integración en escritorios, portátiles y móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-0.5B) con adaptadores LoRA de rango 64 en todas las proyecciones de atención y MLP |
| Parametros totales | Modelo base 0.5B; cada adaptador LoRA 141 MB; cabeza de salida compartida 235 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificada en la información proporcionada) |
| Tipos de cuantizacion | Q8_0 (versión GGUF para llama.cpp); el resto de formatos no disponible |
| Idiomas soportados | Chino (simplificado y tradicional) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer de 0,5B parámetros con tokenizador de 151.936 tokens. Sobre esa base se entrenaron seis adaptadores LoRA (PEFT, rango 64, aplicados a todas las proyecciones de atención y MLP) que comparten una cabeza de salida común de 65.536 filas: 49.152 filas compartidas por los seis adaptadores y 16.384 filas adicionales reservadas únicamente a `correct`. `zhiyi_uni.load` mantiene la capa al tamaño completo de Qwen y `use(model, task)` enmascara mediante `generation_config.suppress_tokens` los identificadores que cada tarea no puede emitir.

El entrenamiento se realizó sobre datos específicos de IME: secuencias de teclas de pinyin, Wubi 86, Zhuyin (teclado Dachen), Jyutping, Cangjie 5 y 3, Quick y Array 30, con errores tipográficos, escritura por bloques de palabras y cambio de código chino-inglés. Cada adaptador tiene una tarea y un formato de salida distintos (frase para `compose` y `correct`, una palabra para `predict`, puntuación por candidato para `choice`, `是`/`否` para `rerank`, y `加 …`/`改2 …`/`删3`/`无` para `memory`). Se incluyen cabezas draft para decodificación especulativa (252 MB para `compose`, 311 MB para `correct`) que permiten generación greedy con `k=4`; sin la cabeza draft, `model.generate` produce el mismo texto.

## Capacidades

- Conversión de frase completa (`compose`): transforma teclas escritas en texto, con chino simplificado o tradicional y manteniendo el inglés en su sitio; también genera líneas de inglés, fórmulas y código.
- Predicción de la siguiente palabra (`predict`) sin entrada previa.
- Elección de palabra (`choice`): puntúa los candidatos que entrega el motor de IME y coloca el mejor primero; usa `log P(candidato + <|endoftext|> | prompt)`.
- Corrección de erratas (`correct`) y limpieza de texto hablado o desordenado (muletillas, repeticiones, autocorrecciones).
- Clasificación de notas (`rerank`): decide si una nota del usuario es relevante ahora, devolviendo `是` o `否`; la puntuación es `logit(是) − logit(否)`.
- Mantenimiento de notas (`memory`): propone ediciones a las notas del usuario (`加`, `改`, `删`) a partir de lo escrito.
- Soporte de múltiples esquemas de entrada: pinyin (todos los estilos comunes, errores tipográficos, escritura por bloques), Wubi 86, Zhuyin (Dachen), Jyutping, Cangjie 5 y 3, Quick y Array 30.
- Campos opcionales contextuales: notas del usuario, texto antes y después del cursor y palabras del usuario que coinciden con las teclas.
- Cambio de código chino-inglés y uso de chino simplificado y tradicional.
- Decodificación especulativa con cabezas draft para `compose` y `correct`.

## Casos de uso

- Escritura de texto en chino desde pinyin: `compose` convierte una secuencia de pinyin en una frase completa con el contexto dado, por lo que se usa directamente como motor de conversión en un escritorio con IME en pinyin.
- Reconocimiento de trazos/estructura por Wubi o Cangjie: `compose` interpreta teclas de Wubi 86, Cangjie 5 y 3, Quick y Array 30, útil para usuarios que escriben por componentes en lugar de por sonido.
- Elección de candidatos en el motor de IME: `choice` puntúa las opciones que devuelve el motor y las reordena, manteniendo el mejor candidato en primer lugar sin cambiar la interfaz del teclado.
- Predicción de texto asistida: `predict` sugiere la siguiente palabra antes de que el usuario escriba nada, útil para completar frases en móviles o en campo de búsqueda.
- Corrección automática de erratas y limpieza de dictado: `correct` arregla errores de tecleo y elimina muletillas o repeticiones de texto dictado, aplicable en editores o en post-procesado de voz.
- Asistente con memoria de notas: `rerank` filtra notas relevantes para el contexto actual y `memory` propone ediciones a las notas del usuario, útil como asistente ligero en la propia aplicación del IME.
- Soporte multilingüe chino-inglés y chino tradicional: `compose` conserva el inglés entre el chino y permite salida en tradicional, lo que sirve para usuarios bilingües en Hong Kong, Taiwán o entornos mixtos (Jyutping incluido).
- Despliegue local con llama.cpp: la versión GGUF (base Q8_0 de 676 MB más LoRAs de 37 MB) permite ejecutar el IME en equipos sin GPU, como portátiles o móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del paquete (base Q8_0 de 676 MB + LoRAs de 37 MB cada uno) sugiere un consumo ligeramente superior a 1 GB en GGUF, aunque la model card no publica una cifra exacta.
- GPU recomendadas: no disponible. La base es de 0,5B parámetros con adaptadores de 141 MB, por lo que no requiere GPUs de centros de datos (A100/H100); se apunta a ejecución en CPU o GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con más de 1 GB de VRAM en formato GGUF, aunque no se especifica el modelo exacto.
- Opciones de despliegue: llama.cpp mediante la carpeta `gguf/` (base Q8_0 y seis LoRAs); PyTorch con transformers + peft + safetensors mediante `zhiyi_uni.py`; decodificación especulativa propia con `draft_head.py`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA especializados en IME sobre un modelo base de 0,5B).

## Limitaciones y advertencias

- Cabeza de salida reducida: solo los 49.152 tokens compartidos (y 16.384 extra para `correct`) están cubiertos; un símbolo o palabra fuera de esas filas no puede emitirse tal cual. `correct` conserva el 99,9% de los símbolos no ASCII dentro de las 49.152 filas compartidas y el 98,4% de 319 símbolos (dato parcial en la model card).
- Conmutación de tareas: hay que usar `use(model, task)` en vez de `model.set_adapter`, y si se calculan logits manualmente hay que enmascarar los identificadores no permitidos por tarea.
- Alcance lingüístico: solo chino (simplificado y tradicional) e inglés; el resto de idiomas no está soportado.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas generativas (`compose`, `correct`) el modelo puede producir texto plausible pero incorrecto, por lo que en producción conviene validar la salida.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache 2.0, por lo que el uso comercial está permitido siempre que se cumplan las condiciones de la licencia; se recomienda revisar las obligaciones de atribución.
- Tamaño del repositorio: 15,3 GB, muy superior al peso de los adaptadores (141 MB cada uno) y de la cabeza de salida (235 MB), porque conserva en el historial las versiones anteriores (commits `1a59236`, `8fdb747`, `b8a6c40`, `e294805`, `c464034`, `d4832f3`); conviene descargar selectivamente.
- Contexto: no se publica la longitud de contexto efectiva, lo que limita su uso en documentos muy largos.
- Se trata de un modelo experimental de nicho (0 likes, ~2.293 descargas) con actualizaciones muy frecuentes (24-27 de diciembre de 2026); las interfaces y los pesos pueden cambiar entre commits.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Paper citado (arXiv:2503.01840): https://arxiv.org/abs/2503.01840
- Adaptadores: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned/tree/main/adapters
- Versión GGUF: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned/tree/main/gguf
