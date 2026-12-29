# zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned

## Resumen

`zhiyi_zhen_uni_qwen2.5_0.5B_tuned` es un conjunto de seis adaptadores LoRA entrenados sobre Qwen/Qwen2.5-0.5B para construir un motor de método de entrada (IME) chino-inglés. Lo desarrolla el proyecto Zhiyi IME y está publicado en Hugging Face bajo licencia Apache 2.0. Resuelve tareas concretas de entrada de texto: conversión de teclas a frase completa (chino simplificado o tradicional, con inglés intercalado), predicción de siguiente palabra, selección de candidatos entre los que propone el motor del IME, corrección de erratas y limpieza de texto dictado, ranking de notas del usuario y mantenimiento de esas notas.

La relevancia del proyecto está en su enfoque de despliegue: en lugar de entrenar seis modelos separados, comparte una única cabeza de salida sobre un subconjunto de tokens de Qwen y cambia de tarea intercambiando el adaptador LoRA (rango 64 sobre todas las proyecciones de atención y MLP, 141 MB cada uno). Además incluye cabezas de borrador para decodificación especulativa y una versión en GGUF para llama.cpp, lo que permite ejecutarlo en hardware modesto dado el tamaño del modelo base (0,5B parámetros).

El modelo base es Qwen/Qwen2.5-0.5B, con contexto de 32.768 tokens según la especificación de la familia Qwen2.5. Soporta esquemas de entrada pinyin (todos los estilos comunes, con erratas y escritura por bloques de palabra), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B) con adaptadores LoRA PEFT (rango 64 en todas las proyecciones de atención y MLP) y cabeza de salida compartida |
| Parametros totales | No disponible de forma verificada (el recuento del Hub no está verificado); el modelo base Qwen2.5-0.5B tiene ~0,5B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No indicada en la model card; el modelo base Qwen2.5-0.5B soporta 32.768 tokens |
| Tipos de cuantizacion | Q8_0 (en la carpeta `gguf/`); el resto de cuantizaciones no disponible |
| Idiomas soportados | Chino (simplificado y tradicional) e inglés; la model card menciona esquemas de entrada para cantonés (Jyutping) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT + `out_head.safetensors` + cabezas de borrador) y GGUF para llama.cpp |

## Arquitectura y entrenamiento

Se trata de seis adaptadores LoRA de rango 64 aplicados sobre todas las proyecciones de atención y MLP de Qwen2.5-0.5B, todos compartiendo una única matriz de salida (`out_head.safetensors`, 235 MB) definida sobre un subconjunto de los 151.936 tokens de Qwen: 49.152 filas compartidas por las seis tareas y 16.384 filas adicionales reservadas solo para la tarea `correct`. Cada tarea restringe los identificadores de token que puede emitir mediante `suppress_tokens`, de modo que el cambio de tarea se hace con `use(model, task)` y no con `model.set_adapter`.

Las seis tareas son: `compose` (conversión de frase completa desde teclas, incluidas líneas en inglés, fórmulas y código), `predict` (predicción de siguiente palabra sin entrada), `choice` (puntuación de candidatos del motor del IME, con puntuación log P(candidato + fin de texto | prompt)), `correct` (corrección de erratas y limpieza de texto hablado o desordenado, con muletillas, repeticiones y autocorrecciones), `rerank` (¿importa ahora una de las notas del usuario?, respuesta `是` o `否`) y `memory` (ediciones a las notas: `加`, `改2`, `删3`, `无`). Los adaptadores leen campos opcionales comunes: notas del usuario, texto antes y después del cursor y palabras del usuario que coinciden con las teclas.

El repositorio incluye además dos cabezas de borrador (`draft_head/compose`, 252 MB, y `draft_head/correct`, 311 MB) para decodificación greedy especulativa con `k=4`, y scripts de carga (`zhiyi_uni.py`, `draft_head.py`) y ejemplo de uso (`example.py`). La model card no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO. Los adaptadores se actualizaron en distintas fechas entre el 24 y el 27 de diciembre de 2026, con los pesos anteriores conservados en commits concretos.

## Capacidades

- Conversión de frase completa desde teclas pulsadas a chino simplificado o tradicional, manteniendo el inglés en su sitio, además de líneas en inglés, fórmulas y código.
- Predicción de siguiente palabra sin entrada previa.
- Puntuación y reordenación de candidatos propuestos por el motor del IME (`choice`), con reutilización de caché KV para candidatos que comparten prefijo.
- Corrección ortográfica de frases tecleadas y limpieza de texto dictado o desordenado (muletillas, repeticiones, autocorrecciones).
- Ranking binario de relevancia de notas del usuario (`rerank`) y mantenimiento de notas (`memory`).
- Soporte de múltiples esquemas de entrada: pinyin (estilos comunes, erratas, escritura por bloques), Wubi 86, Zhuyin (Dachen), Jyutping, Cangjie 5 y 3, Quick y Array 30.
- Decodificación especulativa con cabezas de borrador para `compose` y `correct`.
- Capacidad de cambio de tarea en caliente mediante intercambio de LoRA sobre un único modelo base cargado en memoria.
- Capacidad de manejo de code-switching chino-inglés en la misma frase.

## Casos de uso

- Motor de IME de escritorio: integrar el adaptador `compose` para convertir teclas pinyin o Wubi en frases completas de chino simplificado o tradicional, manteniendo los términos en inglés tal como se escriben. Es adecuado porque cubre los principales esquemas de entrada del chino continental y Taiwán.
- Sugerencia contextual de próxima palabra: emplear `predict` para ofrecer una palabra siguiente cuando el usuario no ha tecleado nada, aprovechando el contexto anterior y posterior al cursor que el modelo acepta como campos opcionales.
- Desambiguación de homófonos en el motor del IME: usar `choice` para puntuar los candidatos que ya genera el motor y poner primero el más probable (por ejemplo, distinguir 公园 frente a 公元 o 公愿 en el contexto de una frase).
- Corrección automática de erratas y limpieza de dictado: aplicar `correct` sobre frases tecleadas o texto de reconocimiento de voz para eliminar muletillas, repeticiones y autocorrecciones antes de enviar el texto.
- Asistente de notas personales: usar `rerank` para decidir si alguna de las notas que ha recuperado una búsqueda por embeddings es relevante en el momento de la conversación, y `memory` para crear, modificar o borrar notas a partir de lo escrito por el usuario.
- Soporte de entrada multi-dialecto y multi-esquema: desplegar un mismo motor que atienda a usuarios de Cangjie, Zhuyin, Jyutping o Array 30 con solo seleccionar la etiqueta de esquema en el prompt, sin cambiar de modelo.
- Inferencia en equipos modestos: servir el motor en portátiles o edge devices mediante la versión GGUF Q8_0 (676 MB de base más 37 MB por LoRA) sobre llama.cpp, dado el tamaño de 0,5B del modelo base.
- Aceleración por decodificación especulativa en producción: incorporar las cabezas de borrador de `compose` y `correct` para reducir el número de pasadas del modelo en generación greedy con `k=4`.
- Prototipado rápido de tareas de IME: cargar una vez Qwen2.5-0.5B con `out_head.safetensors` y cambiar entre las seis LoRA para evaluar cada tarea sin duplicar el modelo base en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta dos cifras de cobertura de símbolos para la tarea `correct`: conserva el 99,9 % de los símbolos no ASCII dentro de las 49.152 filas compartidas y el 98,4 % de 319 símbolos (la cifra aparece truncada en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B con adaptadores de 141 MB y cabeza de salida de 235 MB cabe holgadamente en unos pocos GB en precisión nativa; la versión GGUF Q8_0 ocupa 676 MB de base más 37 MB por adaptador, por lo que la inferencia en Q8_0 cabe en menos de 1 GB de memoria para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, RTX 4060 Ti) es suficiente; también funciona en CPU de forma viable con llama.cpp; en GPU de centro de datos (A100, H100) el rendimiento estará limitado por cuello de botella de lanzamiento más que por memoria.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos unos pocos GB de VRAM, y en placas integradas modernas mediante llama.cpp con Q8_0.
- Opciones de despliegue: PyTorch con `transformers` + `peft` + `safetensors` (scripts `zhiyi_uni.py` y `draft_head.py`), llama.cpp mediante la carpeta `gguf/`, y cualquier framework compatible con pesos PEFT y Qwen2.5. No se menciona soporte explícito de vLLM, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles de forma medida. La decodificación especulativa con las cabezas de borrador (`k=4`) está pensada para reducir el número de pasadas del modelo en generación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-uni-0.5B (este) | Base ~0,5B + 6 LoRA de 141 MB | No indicada (base: 32.768) | Apache 2.0 | IME chino/inglés: compose, predict, choice, correct, rerank, memory | Hugging Face (PEFT + GGUF) |
| Qwen/Qwen2.5-0.5B | ~0,5B | 32.768 | Apache 2.0 | Modelo de lenguaje general | Hugging Face |
| Modelos de IME neuronal generalistas | No disponible | No disponible | No disponible | Conversión pinyin/chino y corrección | No disponible |

No se dispone de datos de benchmarks ni de modelos de IME abiertos directamente comparables en la información proporcionada. La principal diferencia frente al modelo base Qwen2.5-0.5B es la especialización en tareas de método de entrada y el diseño de múltiples adaptadores compartiendo cabeza de salida, que reduce el coste de almacenamiento frente a seis modelos completos.

## Limitaciones y advertencias

- La cabeza de salida compartida cubre solo un subconjunto de los 151.936 tokens de Qwen (49.152 filas compartidas y 16.384 adicionales solo para `correct`): un símbolo o palabra fuera de las filas permitidas para una tarea puede no emitirse tal como se escribió.
- Las cinco tareas distintas de `correct` no deben usar las 16.384 filas adicionales; si se calculan logits manualmente hay que aplicar el enmascarado correspondiente, y el cambio de tarea debe hacerse con `use(model, task)` y no con `model.set_adapter`.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni proceso de alineación, por lo que el riesgo de alucinación en las tareas generativas (`compose`, `correct`, `memory`) no está cuantificado.
- La cobertura de símbolos en `correct` no es completa: se conserva el 99,9 % de los símbolos no ASCII dentro de las 49.152 filas compartidas y el 98,4 % de 319 símbolos evaluados (cifra truncada en la información disponible).
- El rendimiento está acotado por el tamaño del modelo base (0,5B): tareas que requieran razonamiento complejo o contexto muy largo más allá de los 32.768 tokens del base no están cubiertas.
- El repositorio es grande (15,3 GB) por el historial de commits que conserva versiones anteriores de los adaptadores y las cabezas de borrador; conviene descargar solo los ficheros necesarios.
- La información disponible no detalla el proceso de entrenamiento ni métricas de evaluación, por lo que la fiabilidad en dominios especializados no puede verificarse a priori.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Qwen2.5-0.5B por si impusieran condiciones adicionales en despliegues comerciales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio GitHub del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Carpeta GGUF: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned/tree/main/gguf
- Adaptadores LoRA: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned/tree/main/adapters
- Paper citado en las etiquetas (arXiv:2503.01840): https://arxiv.org/abs/2503.01840
