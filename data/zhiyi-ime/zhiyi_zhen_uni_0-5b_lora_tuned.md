# zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned

## Resumen

Zhiyi Zhen Uni 0.5B LoRA Tuned es un conjunto de seis adaptadores LoRA entrenados sobre Qwen/Qwen2.5-0.5B para construir un motor de método de entrada (IME) para chino y inglés. Lo desarrolla Zhiyi IME (repositorio github.com/dd1000001000/zhiyi_ime) y cubre tareas de conversión de frase completa, predicción de siguiente palabra, elección de palabra entre candidatos, corrección de erratas, ranking de notas del usuario y mantenimiento de notas.

El modelo no es un LLM generalista, sino un sistema especializado de inferencia para teclados: comparte una única cabeza de salida entre los seis LoRA y soporta esquemas de entrada como pinyin, Wubi 86, Zhuyin, Jyutping, Cangjie 5 y 3, Quick y Array 30. Su relevancia actual radica en que demuestra que un modelo de 0.5B parámetros puede ejecutar tareas de IME en local con latencia baja, incluyendo decodificación especulativa mediante cabezas draft dedicadas.

La arquitectura base es un transformer denso de Qwen2.5 con 0.5B parámetros; los adaptadores LoRA tienen rango 64 sobre todas las proyecciones de atención y MLP. El repositorio ocupa 13,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-0.5B) + adaptadores LoRA de rango 64 sobre proyecciones de atención y MLP |
| Parametros totales | 0.5B (modelo base Qwen2.5-0.5B); adaptadores LoRA de 141 MB cada uno |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | GGUF Q8_0 (base de 676 MB); adaptadores LoRA en PEFT y GGUF (37 MB cada uno) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento

El sistema se compone de un modelo base Qwen2.5-0.5B al que se le añaden seis adaptadores LoRA independientes, uno por tarea: `compose` (conversión de frase completa), `predict` (predicción de siguiente palabra), `choice` (puntuación de candidatos), `correct` (corrección de erratas y limpieza de texto), `rerank` (ranking de notas) y `memory` (edición de notas). Todos comparten una cabeza de salida común (`out_head.safetensors`, 235 MB) que cubre 65.536 ids de token de Qwen: 49.152 filas compartidas por los seis LoRA más 16.384 filas adicionales exclusivas de `correct`.

La innovación técnica destacable es la cabeza de salida restringida por tarea: `zhiyi_uni.load` mantiene la capa al tamaño completo de Qwen y `use(model, task)` coloca en `generation_config.suppress_tokens` todos los ids que la tarea no puede emitir. Además, se incluyen cabezas draft (`draft_head/compose` de 252 MB y `draft_head/correct` de 311 MB) para decodificación especulativa greedy, con `draft_head.py` implementando el bucle de generación. El reranker puntúa con `logit(是) − logit(否)` en la última posición del prompt, y `choice` puntúa cada candidato como log P(candidato + `<|endoftext|>` | prompt). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversión de frase completa (`compose`): teclas escritas a texto en chino simplificado o tradicional, manteniendo el inglés en su sitio; también líneas de inglés, fórmulas y código.
- Predicción de siguiente palabra (`predict`) sin nada escrito.
- Elección de palabra (`choice`): puntúa los candidatos que genera el motor de IME y ordena el mejor primero.
- Corrección de erratas (`correct`) y limpieza de texto hablado o desordenado (muletillas, repeticiones, autocorrecciones).
- Ranking de notas (`rerank`): decide si una nota del usuario es relevante ahora, devolviendo `是` o `否`.
- Mantenimiento de notas (`memory`): propone ediciones a las notas del usuario en formato `加 …` / `改2 …` / `删3` / `无`.
- Soporte de múltiples esquemas de entrada: pinyin (estilos comunes, erratas, escritura por bloques de palabra), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Code-switching chino-inglés y corrección ortográfica.
- Decodificación especulativa con cabezas draft para `compose` y `correct`.
- Campos opcionales de contexto: notas del usuario, texto antes y después del cursor y palabras del usuario que coinciden con las teclas.

## Casos de uso

- Motor de IME local en escritorio: el sistema convierte pulsaciones pinyin, Wubi o Cangjie a texto chino en tiempo real; el tamaño de 0.5B y la cuantización Q8_0 permiten ejecutarlo en CPU o GPU integrada sin conexión.
- Predicción de siguiente palabra en editores de texto: `predict` sugiere la siguiente palabra sin entrada previa, útil en barras de sugerencias de aplicaciones de escritura.
- Reordenación de candidatos en IME existentes: `choice` puntúa los candidatos del motor del sistema y coloca el más probable primero, integrándose como capa de reranking sobre un IME ya desplegado.
- Corrección automática de erratas en chats y correos: `correct` limpia texto escrito con prisa o dictado con muletillas y autocorrecciones antes de enviarlo.
- Gestión de notas personales asistida: `rerank` filtra qué nota es relevante para el contexto actual y `memory` propone altas, modificaciones o borrados sobre el almacén de notas del usuario.
- Asistente de escritura bilingüe chino-inglés: `compose` mantiene el inglés intercalado en frases chinas y maneja líneas completas en inglés, fórmulas o código, adecuado para desarrolladores que escriben documentación mixta.
- Decodificación acelerada en producción: las cabezas draft de `compose` y `correct` permiten decodificación especulativa greedy, reduciendo el número de pasadas del modelo base en generación de frases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tasas de retención de símbolos y palabras: `correct` conserva el 99,9% de los símbolos no ASCII dentro de las 49.152 filas compartidas y el 98,4% de 319 símbolos fuera de ellas, pero solo aproximadamente el 93% de las palabras en inglés fuera de esas filas (99,6% dentro).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen2.5-0.5B en Q8_0 ocupa 676 MB y cada LoRA GGUF 37 MB, por lo que el conjunto completo cabe holgadamente en menos de 1,5 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente, así como ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp con los GGUF incluidos (base Q8_0 más seis LoRA), PyTorch con transformers, peft y safetensors mediante `zhiyi_uni.py`, y endpoints compatibles según los tags del repositorio.
- Latencia y throughput estimados: no disponible; la decodificación especulativa con cabezas draft está pensada para reducir pasadas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Zhen Uni 0.5B LoRA Tuned | 0.5B + 6 LoRA | no disponible | IME chino-inglés especializado | Apache 2.0 | Hugging Face, GGUF y PEFT |
| Qwen2.5-0.5B (base) | 0.5B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Modelos de IME comerciales (p. ej. Rime) | no disponible | no disponible | IME basado en diccionarios y estadística | variable | repositorios abiertos |

El modelo se diferencia de Qwen2.5-0.5B en que sustituye la generación generalista por seis tareas de IME con cabeza de salida restringida y cabezas draft; frente a motores de IME clásicos basados en diccionarios, añade corrección contextual, ranking de notas y code-switching. No se dispone de comparativas de rendimiento publicadas frente a alternativas.

## Limitaciones y advertencias

- La cabeza de salida restringida implica que un símbolo o palabra fuera de las filas permitidas para una tarea puede no salir tal como se escribió; `correct` solo retiene aproximadamente el 93% de las palabras en inglés fuera de las 49.152 filas compartidas.
- Los otros cinco LoRA nunca se entrenaron con las 16.384 filas adicionales de `correct` y no deben usarlas; hay que cambiar de tarea con `use(model, task)` y no con `model.set_adapter`.
- Si se calculan logits manualmente, es obligatorio enmascarar los ids no permitidos por la tarea.
- Riesgo de alucinación en predicción y composición fuera de los dominios de entrenamiento (pinyin, Wubi, Zhuyin, Jyutping, Cangjie, Quick, Array 30); no se documentan sesgos específicos.
- Idiomas limitados a zh y en; no hay soporte declarado para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo base Qwen2.5-0.5B también es Apache 2.0.
- El repositorio pesa 13,4 GB por el histórico de commits y versiones anteriores de adaptadores; conviene descargar solo los archivos necesarios.
- Los adaptadores `compose` y `choice` se actualizaron el 2026-12-25 y `predict`, `correct` y `rerank` el 2026-12-24; versiones previas quedan en commits concretos (1a59236, 8fdb747, b8a6c40, d4832f3), lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del proyecto: https://github.com/dd1000001000/zhiyi_ime
- Paper referenciado (arxiv:2503.01840): https://arxiv.org/abs/2503.01840
- Adaptadores en el repositorio: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned/tree/main/adapters
- GGUF: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned/tree/main/gguf
