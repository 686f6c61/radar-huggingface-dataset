# zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned

## Resumen

zhiyi-zhen-uni-0.5B-lora-tuned es un conjunto de cinco adaptadores LoRA (PEFT) entrenados sobre el modelo base Qwen/Qwen2.5-0.5B por Zhiyi IME, orientados a tareas de método de entrada (IME) para chino y inglés. En lugar de publicar cinco modelos completos, el repositorio comparte un único backbone de 0,5B parámetros y una cabeza de salida común sobre un subconjunto de 49.152 tokens de Qwen, con 16.384 filas adicionales reservadas únicamente para la tarea de corrección.

Las cinco tareas cubiertas son: conversión de frase completa (compose), selección de palabra y predicción de siguiente palabra (select), corrección de erratas y limpieza de texto dictado (correct), reranking de candidatos y notas (rerank) y gestión de notas del usuario (memory). El modelo admite múltiples esquemas de entrada —pinyin, Wubi 86, Zhuyin, Jyutping, Cangjie, Quick y Array 30— y está pensado para ejecutarse en local con decodificación especulativa mediante cabezas draft específicas.

Su relevancia radica en que demuestra un enfoque de IME neuronal ligero (0,5B parámetros) con adaptadores intercambiables de 141 MB cada uno, lo que permite cambiar de tarea sin recargar el modelo base. La model card lo marca explícitamente como experimental: la aplicación Zhiyi IME todavía no utiliza estos modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptadores LoRA PEFT (rango 64, todas las proyecciones de atención y MLP) |
| Parámetros totales | 0,5B en el modelo base; adaptadores LoRA de 141 MB cada uno |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; los campos de entrenamiento admiten hasta 512 caracteres antes del cursor, 128 después, 256 claves/caracteres de entrada y hasta 10 notas de 64–256 caracteres |
| Tipos de cuantización | no disponible (pesos en safetensors; la cuantización dependería de las herramientas de despliegue) |
| Idiomas soportados | chino (simplificado y tradicional) e inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) + `out_head.safetensors` + cabezas draft en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5B parámetros, y añade cinco adaptadores LoRA de rango 64 aplicados a todas las proyecciones de atención y MLP. Todos los adaptadores comparten una única cabeza de salida (`out_head.safetensors`, 235 MB) que cubre un subconjunto de los 151.936 tokens de Qwen: 49.152 filas compartidas por las cinco tareas (los tokens de salida más frecuentes de los datos de tecleo, tokens de byte y `<|endoftext|>`) y 16.384 filas adicionales para `correct` (símbolos, emojis y otros tokens frecuentes). Las otras cuatro LoRA nunca se entrenaron con esas filas adicionales y no deben usarlas.

El entrenamiento se realizó sobre datos de tecleo de métodos de entrada en varios esquemas (pinyin con estilos comunes y erratas, Wubi 86, Zhuyin, Jyutping, Cangjie 5 y 3, Quick y Array 30), con campos opcionales de notas del usuario, texto antes y después del cursor y palabras propias del usuario. El formato de entrada es una cadena única sin plantilla de chat, con etiquetas especiales (`<|file_sep|>`, `<|fim_suffix|>`, `<|fim_prefix|>`, `<|fim_middle|>`, etc.). Se recomienda decodificación greedy (beam search para el n-best de `select`). Para acelerar la inferencia se incluyen cabezas draft (`draft_head/compose` de 252 MB y `draft_head/correct` de 311 MB) que permiten decodificación especulativa greedy con `draft_head.py`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversión de frase completa (`compose`): transforma las teclas pulsadas en texto en chino simplificado o tradicional, manteniendo el inglés en su sitio.
- Selección de palabra (`select`): devuelve la primera palabra de las teclas para la barra de candidatos; sin teclas, realiza predicción de siguiente palabra.
- Corrección de erratas (`correct`): corrige errores tipográficos en una frase tecleada y limpia texto dictado o desordenado (muletillas, repeticiones, autocorrecciones).
- Reranking (`rerank`): evalúa si una frase candidata encaja con las teclas y el contexto, o si una nota del usuario es relevante en ese momento; devuelve `是` o `否`.
- Gestión de notas (`memory`): a partir de lo tecleado, genera ediciones sobre las notas del usuario con el formato `加 …`, `改2 …`, `删3` o `无`.
- Soporte multilingüe chino-inglés con code-switching.
- Soporte de múltiples esquemas de entrada: pinyin, Wubi 86, Zhuyin (Dachen), Jyutping, Cangjie 5 y 3, Quick y Array 30.
- Decodificación especulativa mediante cabezas draft específicas para `compose` y `correct`.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Motor de IME local para escritorio: el modelo convierte las teclas pulsadas en frases completas en chino simplificado o tradicional, manteniendo palabras en inglés, con una ventana de contexto de hasta 512 caracteres antes del cursor y 128 después, adecuada para documentos largos.
- Barra de candidatos y predicción de siguiente palabra: la LoRA `select` devuelve la primera palabra de las teclas para la barra de candidatos y, sin teclas, predice la siguiente palabra, integrándose en un IME con beam search para obtener el n-best.
- Corrección automática en edición de texto: la LoRA `correct` corrige erratas tipográficas y limpia texto dictado o desordenado (muletillas, repeticiones, autocorrecciones), útil en herramientas de transcripción o edición asistida.
- Reranking de candidatos y notas: la LoRA `rerank` puntúa si una frase candidata encaja con las teclas y el contexto, o si una nota del usuario es relevante, mediante la diferencia `logit(是) − logit(否)` en la última posición del prompt.
- Gestión automática de notas del usuario: la LoRA `memory` genera ediciones (`加`, `改`, `删`, `无`) a partir de lo que el usuario teclea, permitiendo mantener notas personales sin intervención manual.
- Despliegue en equipos con recursos limitados: al ser un modelo de 0,5B parámetros con adaptadores de 141 MB, puede ejecutarse en local y cambiar de tarea con `use(model, task)` sin recargar el backbone, lo que facilita su integración en aplicaciones de escritorio.
- Investigación en IME neuronal: el repositorio incluye `zhiyi_uni.py`, `draft_head.py` y `example.py`, lo que permite reproducir las cinco tareas y experimentar con decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí aporta métricas de fidelidad de la cabeza de salida compartida: `correct` conserva el 99,9 % de los símbolos no ASCII dentro de las 49.152 filas compartidas y el 98,4 % de 319 símbolos fuera de ellas, pero solo aproximadamente el 93 % de las palabras en inglés fuera de esas filas (99,6 % dentro).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base es de 0,5B parámetros y los adaptadores LoRA ocupan 141 MB cada uno; la cabeza de salida añade 235 MB y las cabezas draft 252–311 MB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU consumer: no se especifica, pero por el tamaño del backbone (0,5B) es previsible que quepa en GPU consumer; no se indica cuáles.
- Opciones de despliegue: PyTorch con `transformers`, `peft` y `safetensors` (scripts `zhiyi_uni.py`, `draft_head.py`, `example.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El modelo se distingue por ser un conjunto de LoRA especializados en IME sobre Qwen2.5-0.5B con cabeza de salida compartida y cabezas draft para decodificación especulativa, una configuración poco habitual frente a modelos de IME monolíticos.

## Limitaciones y advertencias

- Modelo marcado como experimental: la aplicación Zhiyi IME todavía no utiliza estos modelos.
- La cabeza de salida compartida cubre solo 49.152 de los 151.936 tokens de Qwen (más 16.384 para `correct`); un símbolo o palabra fuera de esas filas puede no salir tal como se escribió. Se recomienda comparar la salida con la entrada y reponer símbolos y palabras latinas perdidas.
- Las cuatro LoRA distintas de `correct` no deben usar las 16.384 filas adicionales; es necesario cambiar de tarea con `use(model, task)` en lugar de `model.set_adapter`, y enmascarar los ids no permitidos si se calculan logits manualmente.
- La fidelidad en palabras en inglés fuera de las filas compartidas cae a aproximadamente el 93 %.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Restricciones de licencia: apache-2.0, sin restricciones comerciales conocidas más allá de las del modelo base Qwen2.5-0.5B.
- Idiomas limitados a chino e inglés; no se documenta soporte de otros idiomas.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Paper referenciado (arXiv:2503.01840): https://arxiv.org/abs/2503.01840
