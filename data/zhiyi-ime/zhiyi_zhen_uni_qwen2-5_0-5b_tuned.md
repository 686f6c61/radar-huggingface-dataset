# zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned

## Resumen

`zhiyi_zhen_uni_qwen2.5_0.5B_tuned` es un conjunto de seis adaptadores LoRA entrenados por Zhiyi IME sobre el modelo base Qwen2.5-0.5B de Alibaba. Su propósito es el procesamiento de entradas para un método de entrada (IME) chino-inglés: conversión de pulsaciones a texto completo, predicción de siguiente palabra, elección de palabra entre candidatos del motor, corrección ortográfica, ranking de notas y mantenimiento de notas del usuario. Los seis adaptadores comparten una única matriz de salida reducida a 65.536 identificadores de token (49.152 compartidos más 16.384 exclusivos de `correct`), en lugar de los 151.936 identificadores nativos de Qwen.

El modelo resuelve varios problemas prácticos de un IME moderno en un solo base model de 0,5B parámetros: conversión de frase completa en chino simplificado o tradicional preservando inglés, esquemas de entrada pinyin (todos los estilos comunes, con errores tipográficos), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列). Adicionalmente incluye dos cabezas de borrador (*draft heads*) para decodificación especulativa codiciosa (`compose` y `correct`), lo que reduce el número de pasos de generación.

Es relevante porque demuestra un patrón de despliegue eficiente para IME: un único modelo base de 0,5B con seis LoRA de rango 64 intercambiables en tiempo de inferencia, con versión GGUF para llama.cpp. La model card advierte explícitamente de problemas funcionales graves detectados en los LoRA y de un reentrenamiento en curso, por lo que los pesos actuales deben considerarse inestables para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5-0.5B con adaptadores LoRA (PEFT) y matriz de salida compartida reducida |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B; cada LoRA es de rango 64 sobre todas las proyecciones de atención y MLP, 141 MB) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B, sin especificar en la model card) |
| Tipos de cuantizacion | GGUF Q8_0 (base) para llama.cpp; adaptadores LoRA en PEFT/FP; el resto de cuantizaciones no disponibles |
| Idiomas soportados | Chino (simplificado y tradicional) e inglés; tags adicionales para esquemas de entrada (pinyin, wubi, zhuyin, jyutping, cangjie, quick, array 30) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT + `out_head.safetensors`, `draft_head/`), GGUF (llama.cpp) |

Tamaños de artefacto declarados: cada LoRA 141 MB; `out_head.safetensors` 235 MB; `draft_head/compose` 252 MB; `draft_head/correct` 311 MB; `gguf/` base 676 MB + 37 MB por LoRA. Tamaño total del repositorio: 15,5 GB (incluye historial de commits con pesos anteriores y modelos fusionados retirados).

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atención causal. Sobre ese base se entrenan seis adaptadores LoRA de rango 64 aplicados a todas las proyecciones de atención y MLP, cada uno especializado en una tarea del IME: `compose` (conversión de frase completa), `predict` (predicción de siguiente palabra), `choice` (puntuación de candidatos), `correct` (corrección de erratas y limpieza de texto hablado), `rerank` (ranking de notas) y `memory` (edición de notas del usuario, con comandos de salida `加 …`, `改2 …`, `删3`, `无`).

Los adaptadores comparten una matriz de salida de 65.536 filas: 49.152 filas comunes a los seis LoRA y 16.384 adicionales reservadas exclusivamente a `correct`. Todos los LoRA, salvo `memory`, aceptan las mismas entradas opcionales: notas del usuario, texto antes y después del cursor y palabras propias del usuario que coinciden con las teclas pulsadas. Las entradas se estructuran con marcadores especiales (`<|file_sep|>`, `<|fim_suffix|>`, `<|fim_prefix|>`, `<|fim_middle|>`), así como el identificador de esquema de entrada. La tarea `choice` puntúa candidatos no escritos en el prompt mediante log P(candidato + `<|endoftext|>` | prompt), con soporte para compartir caché KV entre candidatos con prefijo común.

La decodificación especulativa se implementa mediante dos cabezas de borrador (`draft_head/compose` y `draft_head/correct`) en Python (`draft_head.py`), con generación codiciosa especulativa que reduce el número de pasos respecto a la generación sin borrador.

No se especifica en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Las actualizaciones documentadas (24, 25, 26, 27 y 29 de diciembre de 2026) indican iteración continua con pesos recuperables en commits concretos (`1a59236`, `8fdb747`, `b8a6c40`, `e294805`, `c464034`, `ac2cd1d`). El entrenamiento se atribuye al proyecto Zhiyi IME en GitHub (`dd1000001000/zhiyi_ime`) y se asocia al paper de arXiv 2503.01840.

## Capacidades

- Conversión de frase completa de pulsaciones a texto (simplificado o tradicional), preservando el inglés intercalado.
- Conversión de líneas de inglés, fórmulas y código en modo `compose`.
- Predicción de siguiente palabra sin pulsaciones (tarea `predict`, anteriormente `select`).
- Puntuación de candidatos del motor de IME (tarea `choice`), devolviendo un log-probabilidad por candidato.
- Corrección ortográfica de frases escritas y limpieza de texto hablado o desordenado (muletillas, repeticiones, autocorrecciones).
- Ranking binario de notas: determina si una nota del usuario es relevante en el contexto actual (`是` / `否`).
- Mantenimiento de notas del usuario mediante comandos estructurados (`加`, `改`, `删`, `无`).
- Esquemas de entrada: pinyin (todos los estilos comunes, errores tipográficos y escritura por bloques de palabra, con ü escrita como `v`), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Decodificación especulativa codiciosa mediante dos cabezas de borrador para `compose` y `correct`.
- Serialización con caracteres especiales `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>` y etiquetas think según la documentación de ejemplo (el texto de la model card no detalla su uso).
- Soporte de llamadas a herramientas y agentes: no disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- **Conversión de frases en un IME de escritorio o móvil**: las pulsaciones del usuario se pasan a `compose` con el identificador de esquema de entrada y el contexto anterior y posterior al cursor; el modelo devuelve la frase completa en chino simplificado o tradicional, manteniendo en su sitio las palabras en inglés. Adecuado por ser un único base model de 0,5B con seis LoRA intercambiables.
- **Autocompletado y predicción de siguiente palabra**: `predict` genera una palabra siguiente sin entrada del usuario, útil en barras de sugerencias de móvil. Funciona con el mismo base model, sin un segundo modelo de generación.
- **Desambiguación de candidatos del motor**: `choice` puntúa los candidatos construidos por el motor del IME mediante log P(candidato + `<|endoftext|>` | prompt), ordenando el mejor primero. Se puede reutilizar la caché KV cuando los candidatos comparten prefijo, lo que reduce el coste en listas largas.
- **Corrección de erratas y limpieza de dictado**: `correct` transforma una frase con errores tipográficos o con muletillas y autocorrecciones del habla a texto limpio, apto para integración con entrada por voz o dictado.
- **Búsqueda semántica sobre notas del usuario combinada con `rerank`**: tras un filtro por embeddings, el modelo decide cuáles de las notas candidatas son relevantes (`是`/`否`). Se ejecuta con un prompt de una sola pasada y logit(是) − logit(否), lo que permite evaluar notas con coste muy bajo.
- **Gestión automática de notas durante la escritura**: `memory` genera ediciones estructuradas (`加 …`, `改2 …`, `删3`, `无`) a partir del texto tecleado y de las notas existentes, integrable en un asistente de notas que mantenga una libreta viva del usuario sin intervención manual.
- **Re-ranking en pipelines de búsqueda o autocompletado**: la misma interfaz `rerank` admite cualquier lista de candidatos textuales, no solo notas, como reordenador binario de bajo coste en entornos donde no se quiere desplegar un cross-encoder de mayor tamaño.
- **Investigación sobre LoRA multi-tarea**: el patrón de seis adaptadores sobre un base model de 0,5B con matriz de salida reducida (65.536 filas) sirve como referencia metodológica para trabajar con vocabularios efectivos reducidos sobre Qwen2.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base Qwen2.5-0.5B: no disponible en la model card. El patrón de pesos anunciado (base 0,5B + LoRA de 141 MB + `out_head.safetensors` de 235 MB) sugiere que el base cabe sobradamente en GPU de consumo, pero no se han publicado medidas concretas de VRAM.
- GPU recomendadas: no disponible. Por tamaño del base (0,5B) es esperable que funcione en GPUs de consumo tipo RTX 3060/4060 o superiores, aunque el autor no lo documenta.
- Cabida en GPU de consumo: no se indica explícitamente; los pesos GGUF Q8_0 (base 676 MB + 37 MB por LoRA) y el modelo base de 0,5B son compatibles con GPU de consumo típicas, pero no hay cifras verificadas.
- Opciones de despliegue: PyTorch + Transformers + PEFT + safetensors (`zhiyi_uni.py`, `example.py`), y llama.cpp mediante los GGUF incluidos (`gguf/`, Q8_0 base + seis LoRA). vLLM, TGI, Ollama no están documentados.
- Cabezas de borrador para decodificación especulativa: `draft_head/compose` (252 MB) y `draft_head/correct` (311 MB), con generación codiciosa especulativa a través de `draft_head.py`; la model card indica que sin draft head, `model.generate(input_ids=ids)` produce el mismo texto.
- Latencia y throughput: no disponibles.
- Se advierte que `choice` puede compartir caché KV entre candidatos con prefijo común, lo que reduce el coste cuando el motor del IME devuelve listas con prefijos compartidos.

## Comparativa con modelos similares

No se dispone de model cards ni benchmarks comparables en la información proporcionada. Los modelos de la misma categoría (conversores de IME entrenados por LoRA sobre base models de alrededor de 0,5B) no están documentados en la ficha, por lo que la comparación cuantitativa no está disponible.

| Modelo | Base | Parametros totales (LoRA) | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| zhiyi_zhen_uni_qwen2.5_0.5B_tuned | Qwen2.5-0.5B | 6 LoRA rango 64 (141 MB c/u) | No disponible | Apache 2.0 | Este modelo |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponibles en la informacion |

## Limitaciones y advertencias

- La model card incluye un aviso explícito: "We've identified some serious functional issues with our LoRA and are currently retraining it. These issues will be fixed in the next update." El propio autor recomienda no usar los pesos actuales en producción sin verificación previa.
- Se han publicado múltiples actualizaciones en días consecutivos (24, 25, 26, 27 y 29 de diciembre de 2026) con pesos recuperables en commits concretos: `1a59236`, `8fdb747`, `b8a6c40`, `e294805`, `c464034`, `ac2cd1d`. El comportamiento entre revisiones no es estable.
- El repositorio ocupa 15,5 GB e incluye historial con cuatros modelos fusionados retirados (commit `d4832f3`) y múltiples versiones de LoRA. Hay que fijar el commit exacto en integraciones.
- La matriz de salida compartida cubre 65.536 filas de las 151.936 de Qwen2.5-0.5B: la primera mitad (49.152) es común a los seis LoRA y las 16.384 restantes están reservadas a `correct`. Otros LoRA no deben usar estas últimas filas. La función `score` de `choice` reparte los tokens fuera de las 49.152 filas tal y como se hizo en entrenamiento; usos impropios de la matriz pueden degradar la salida.
- Los adaptadores están entrenados para tareas del IME y no son un modelo conversacional generalista; las capacidades de razonamiento, matemáticas o código fuera de los esquemas documentados no están verificadas.
- Idiomas declarados: chino e inglés. Otros idiomas no están soportados; los esquemas de entrada adicionales (Wubi, Cangjie, Jyutping, etc.) comparten los mismos idiomas de salida.
- Riesgo de alucinación: no hay métricas publicadas; conviene limitar la generación a las tareas específicas del IME y usar etiquetas o marcadores de tarea.
- El `rerank` solo evalúa una nota por pasada (`是` / `否`); el filtrado previo por embeddings debe realizarse por el usuario.
- Sesgos conocidos: los autores no documentan sesgos específicos; la naturaleza del dataset de entrenamiento no está detallada.
- No se especifican capacidades de llamada a herramientas, razonamiento multi-paso ni agentes. La documentación de ejemplo muestra etiquetas think, pero la model card no las describe como capacidad general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; se debe respetar la licencia del base model Qwen2.5-0.5B (Apache 2.0) y la del proyecto Zhiyi IME.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Paper asociado (arXiv:2503.01840): https://arxiv.org/abs/2503.01840
- Archivos LoRA en el repositorio: `adapters/compose`, `adapters/predict`, `adapters/choice`, `adapters/correct`, `adapters/rerank`, `adapters/memory`
- Scripts y utilidades: `zhiyi_uni.py`, `draft_head.py`, `example.py`, `draft_head/compose`, `draft_head/correct`
- Versión GGUF para llama.cpp: carpeta `gguf/` del repositorio
- Commits de pesos históricos: `1a59236`, `8fdb747`, `b8a6c40`, `e294805`, `c464034`, `ac2cd1d`, `d4832f3`
