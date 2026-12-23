# zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned

## Resumen

`zhiyi_zhen_uni_qwen2.5_0.5B_tuned` es un conjunto de cinco adaptadores LoRA (formato PEFT) entrenados sobre el modelo base Qwen/Qwen2.5-0.5B para construir un método de entrada (IME) chino-inglés. Lo desarrolla el proyecto Zhiyi IME y cubre tareas de conversión de frases completas, selección de palabras, corrección de erratas, reranking de candidatos y gestión de notas del usuario, todo con una única cabeza de salida compartida.

El interés practico reside en que unifica en un solo modelo base de 0,5B parámetros cinco tareas que normalmente requieren modelos separados, con soporte para múltiples esquemas de entrada (pinyin, Wubi 86, Zhuyin, Jyutping, Cangjie 5 y 3, Quick y Array 30) y para chino simplificado y tradicional. Incluye además cabezas de borrador (draft heads) para decodificación especulativa, lo que reduce la latencia en un escenario de escritura interactiva donde cada pulsación debe resolverse en milisegundos.

La model card advierte de que el proyecto es experimental y que el IME Zhiyi todavía no utiliza estos modelos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptadores LoRA (rango 64, todas las proyecciones de atención y MLP) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base Qwen2.5-0.5B tiene 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta 32.768 tokens; el formato de entrada limita el texto antes del cursor a 512 caracteres y después a 128) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantización del modelo base queda a criterio del usuario) |
| Idiomas soportados | Chino (simplificado y tradicional) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA de 141 MB cada uno; `out_head.safetensors` de 235 MB; draft heads de 252 MB y 311 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only, y añade cinco adaptadores LoRA de rango 64 aplicados a todas las proyecciones de atención y MLP. Los cinco comparten una única matriz de salida (`out_head.safetensors`) que cubre un subconjunto de los 151.936 token ids de Qwen: 49.152 filas compartidas por todos los adaptadores (los tokens de salida más frecuentes de los datos de tecleo, tokens de byte y `<|endoftext|>`) y 16.384 filas adicionales exclusivas del adaptador `correct` (símbolos, emojis y otros tokens frecuentes).

El entrenamiento se realizó sobre datos de tecleo con un formato de prompt propio sin plantilla de chat, que codifica mediante tokens especiales el esquema de entrada, las notas fijadas y recuperadas, el texto antes y después del cursor, la entrada tecleada, las palabras del diccionario del usuario y los candidatos. Cada adaptador se especializa en una tarea: `compose` (conversión de frase completa), `select` (selección de palabra o predicción de siguiente palabra), `correct` (corrección de erratas y limpieza de texto hablado), `rerank` (puntuación sí/no de candidatos) y `memory` (edición de notas del usuario). Se incluyen cabezas de borrador para decodificación especulativa greedy en las tareas `compose` y `correct`.

## Capacidades

- Conversión de frase completa desde teclas segmentadas a texto en chino simplificado o tradicional, manteniendo el inglés en su sitio.
- Selección de palabras para la barra de candidatos y predicción de siguiente palabra cuando no hay teclas.
- Corrección de erratas en frases tecleadas y limpieza de texto oral o desordenado (muletillas, repeticiones, autocorrecciones).
- Reranking de candidatos: evalúa si una frase candidata encaja con las teclas y el contexto, y si una nota del usuario es relevante en ese momento (salida `是`/`否`).
- Gestión de notas del usuario: genera ediciones (`加`, `改`, `删`, `无`) a partir de lo tecleado.
- Soporte de múltiples esquemas de entrada: pinyin (todos los estilos comunes, con erratas y tecleo por bloques de palabras), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Capacidad de code-switching chino-inglés.
- Decodificación especulativa con cabezas de borrador para reducir latencia.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Motor de conversión de pinyin a frase completa en un IME de escritorio: el adaptador `compose` recibe las teclas segmentadas junto con el contexto antes y después del cursor y devuelve la frase en chino simplificado o tradicional, manteniendo las palabras en inglés tal cual.
- Barra de candidatos y predicción de siguiente palabra: el adaptador `select` genera el primer candidato para la barra y, cuando no hay teclas, predice la siguiente palabra a partir del contexto previo, lo que permite sugerencias antes de que el usuario empiece a teclear.
- Corrección automática de erratas al escribir: el adaptador `correct` corrige frases con errores tipográficos y limpia texto dictado o desordenado eliminando muletillas y repeticiones, útil en editores de texto y campos de formulario.
- Reranking de candidatos en tiempo real: el adaptador `rerank` puntúa pares candidato-contexto con un score `logit(是) − logit(否)`, lo que permite ordenar la lista de candidatos del IME y descartar los que no encajan con las teclas ni con el contexto.
- Gestión automática de notas del usuario: el adaptador `memory` detecta cuándo el usuario está dictando o editando una nota y genera la operación correspondiente (`加`, `改`, `删`), integrándose en un gestor de notas personales dentro del IME.
- Soporte de chino tradicional y cantonés: con los esquemas Zhuyin, Cangjie, Jyutping y Quick, el modelo cubre usuarios de Taiwán, Hong Kong y Macao que escriben en chino tradicional o cantonés, con el mismo modelo base y cambiando solo el adaptador.
- Despliegue de bajo coste en dispositivos de escritorio: al ser un modelo de 0,5B con adaptadores de 141 MB y decodificación especulativa, puede ejecutarse en CPU o en GPU de gama baja con latencia compatible con la escritura interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de fidelidad de la cabeza de salida compartida: el adaptador `correct` conserva el 99,9 % de los símbolos no ASCII dentro de las 49.152 filas compartidas y el 98,4 % de 319 símbolos fuera de ellas, pero solo alrededor del 93 % de las palabras en inglés fuera de esas filas (99,6 % dentro). Los otros cuatro adaptadores solo pueden escribir tokens dentro de las 49.152 filas compartidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia, el modelo base Qwen2.5-0.5B en fp16 ocupa aproximadamente 1 GB de pesos; los adaptadores LoRA añaden 141 MB cada uno y la cabeza de salida 235 MB. La model card no proporciona cifras de VRAM.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente en fp16, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque no se confirma en la documentación.
- Opciones de despliegue: la model card proporciona scripts propios en PyTorch (`zhiyi_uni.py` para cargar base, cabeza y LoRA; `draft_head.py` para decodificación especulativa greedy; `example.py` como inicio rápido) con dependencias `torch`, `transformers`, `peft` y `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La decodificación especulativa con draft heads (k=4 en el ejemplo) está pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. Este modelo es un conjunto de adaptadores LoRA especializados en IME chino-inglés sobre Qwen2.5-0.5B, una categoría muy específica para la que no se dispone de alternativas documentadas en la búsqueda.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zhiyi_zhen_uni_qwen2.5_0.5B_tuned | 0,5B base + 5 LoRA | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental: la propia model card indica que el IME Zhiyi todavía no utiliza estos modelos, por lo que no hay validación en producción.
- Cabeza de salida restringida: los adaptadores solo pueden escribir tokens dentro de las 49.152 filas compartidas (más 16.384 adicionales solo para `correct`). Símbolos o palabras fuera de ese conjunto pueden no reproducirse tal cual; la model card recomienda comparar la salida con la entrada y restaurar símbolos y palabras latinas perdidas.
- Fidelidad limitada en inglés fuera del vocabulario compartido: `correct` conserva alrededor del 93 % de las palabras en inglés fuera de las filas compartidas, frente al 99,6 % dentro.
- Uso obligatorio de `use(model, task)` en lugar de `model.set_adapter`: cambiar de adaptador con `set_adapter` no aplica la máscara de tokens suprimidos y puede producir salidas inválidas.
- Riesgo de alucinación: no se documenta, pero al ser un modelo de 0,5B entrenado para tareas cerradas de IME, no debe usarse para generación abierta ni razonamiento general.
- Limitaciones de contexto: el formato de entrada limita el texto antes del cursor a 512 caracteres (256 en `rerank`) y el texto después a 128; las notas se entrenaron con 0-10 notas, la mayoría de hasta 64 caracteres y algunas de hasta 256.
- Idiomas: solo chino (simplificado y tradicional) e inglés; no hay soporte documentado para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-0.5B, que también es Apache 2.0.
- Sin benchmarks publicados: no hay datos de calidad ni de latencia que permitan evaluar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Paper referenciado (arXiv:2503.01840): https://arxiv.org/abs/2503.01840
