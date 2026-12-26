# zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned

## Resumen

zhiyi_zhen_uni_qwen2.5_0.5B_tuned es un conjunto de seis adaptadores LoRA entrenados sobre Qwen/Qwen2.5-0.5B para construir un método de entrada (IME) chino-inglés. Lo desarrolla Zhiyi IME y cubre tareas como conversión de frase completa, predicción de siguiente palabra, elección de candidatos, corrección ortográfica, ranking y gestión de notas. Todas las tareas comparten una sola cabeza de salida sobre un subconjunto de los tokens del vocabulario del modelo base.

El modelo resuelve un problema recurrente en los motores IME basados en modelos: en lugar de necesitar varios modelos completos, se descarga una vez el base de 0,5B parámetros y se intercambian adaptadores LoRA de bajo coste (141 MB cada uno). Soporta esquemas de entrada como pinyin, Wubi 86, Zhuyin (Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列), y también inglés, chino simplificado y tradicional.

Por su tamaño y formato (PEFT y GGUF), resulta relevante para desplegar corrección, predicción y ranking de candidatos en dispositivos de consumo y en producción de IME, además de incluir cabezas de borrador para decodificación especulativa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B) con adaptadores LoRA de rango 64 en todas las proyecciones de atención y MLP |
| Parametros totales | Base Qwen2.5-0.5B (0,5B); adaptadores LoRA de ~141 MB cada uno |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (base 676 MB y LoRA 37 MB cada uno); también safetensors/PEFT en precisión de entrenamiento |
| Idiomas soportados | Chino (simplificado y tradicional) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, out_head, draft_head) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se parte de Qwen/Qwen2.5-0.5B y se entrenan seis LoRA de rango 64 sobre todas las proyecciones de atención y MLP, compartiendo una única cabeza de salida (`out_head.safetensors`, 235 MB). Esa cabeza cubre 65.536 filas del vocabulario de Qwen: las primeras 49.152 (los tokens más frecuentes de los datos de tecleo, tokens byte y `<|endoftext|>`) son compartidas por los seis LoRA; otras 16.384 filas (todos los símbolos y emojis, y después los más frecuentes) se añadieron solo para `correct`.

Las tareas entrenadas son `compose` (conversión de frase completa), `predict` (siguiente palabra sin entrada), `choice` (puntuación de candidatos), `correct` (corrección y limpieza), `rerank` (ranking de notas, salida `是`/`否`) y `memory` (edición de notas con `加`, `改2`, `删3`, `无`). El prompt utiliza etiquetas especiales como `<|file_sep|>`, `<|fim_suffix|>`, `<|fim_prefix|>` y `<|fim_middle|>` para indicar esquema, contexto anterior y posterior al cursor y teclas introducidas. No se indican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

Como innovación destacada, el repositorio incluye cabezas de borrador (`draft_head/compose` de 252 MB y `draft_head/correct` de 311 MB) y `draft_head.py` para decodificación especulativa greedy con k=4, además de una función `score()` para puntuar candidatos mediante log P(candidato + `<|endoftext|>` | prompt).

## Capacidades

- Conversión de frase completa (`compose`): teclas introducidas a texto en chino simplificado o tradicional, manteniendo el inglés intercalado; también líneas en inglés, fórmulas o código.
- Predicción de siguiente palabra (`predict`) sin texto tecleado.
- Elección de palabra (`choice`): puntúa candidatos del motor IME y ordena el mejor primero.
- Corrección ortográfica y limpieza de texto hablado o desordenado con muletillas, repeticiones y autocorrecciones (`correct`).
- Ranking de notas (`rerank`) para decidir si una nota encontrada por búsqueda semántica es relevante.
- Gestión de notas (`memory`): generar operaciones de añadir, modificar o eliminar sobre las notas del usuario.
- Soporte de múltiples esquemas de entrada: pinyin (todos los estilos comunes, erratas y escritura por bloques), Wubi 86, Zhuyin (Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Uso de contexto: texto anterior y posterior al cursor, notas del usuario y palabras propias que coincidan con las teclas.
- Decodificación especulativa con cabezas de borrador para `compose` y `correct`.
- Salida restringida por tarea con `use(model, task)`, que aplica `suppress_tokens` a los ids no permitidos.

## Casos de uso

- Motor de entrada de escritorio o móvil: integrar `compose` para convertir secuencias de pinyin, Wubi, Zhuyin, Jyutping o Cangjie en frases completas, manteniendo términos en inglés intercalados.
- Predicción de siguiente palabra: usar `predict` antes de que el usuario teclee para sugerir una palabra según el contexto anterior, la nota activa y las palabras propias.
- Reordenación de candidatos IME: llamar a `score()` con `choice` sobre los candidatos del motor existente y colocar el de mayor log-probabilidad en primer lugar.
- Corrección automática en editores de texto: aplicar `correct` antes de guardar o enviar un texto para corregir erratas y eliminar muletillas y repeticiones.
- Asistente de notas personales: combinar `rerank` (decidir qué nota es relevante) y `memory` (añadir, cambiar o borrar notas) para mantener un gestor de notas reactivo al contexto de escritura.
- Procesamiento rápido y local: desplegar la versión GGUF Q8_0 con llama.cpp, ideal para entornos sin GPU o con recursos limitados donde se prioriza baja latencia.
- Generación acelerada en servidor: usar las cabezas de borrador con `draft_head.py` para reducir el número de pasos de decodificación en `compose` y `correct`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica tasas de preservación de símbolos e inglés para la tarea `correct`: conserva el 99,9% de los símbolos no ASCII dentro de las 49.152 filas compartidas y el 98,4% de 319 símbolos fuera de ellas, pero aproximadamente el 93% de las palabras en inglés fuera de esas filas (99,6% dentro).

## Requisitos de hardware

- El modelo base Qwen2.5-0.5B con LoRA cabe holgadamente en GPU de consumo de 8 GB o incluso inferiores en inferencia; la model card no publica cifras de VRAM.
- Los adaptadores LoRA ocupan ~141 MB cada uno en PEFT y ~37 MB en GGUF Q8_0; la base GGUF Q8_0 ocupa 676 MB.
- GPU recomendadas: cualquier RTX con 8 GB o más para ejecución local; A100/H100 solo si se busca alto throughput en servidor.
- Opciones de despliegue: PyTorch + transformers + peft + safetensors; llama.cpp con los GGUF; también es compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles. La decodificación especulativa con cabezas de borrador (k=4) está incluida para reducir el número de pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi_zhen_uni_qwen2.5_0.5B_tuned | Base 0,5B + 6 LoRA | No disponible | Sin benchmarks públicos | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible | Modelo generalista; no especializado en IME | Apache-2.0 | Hugging Face |
| Alternativas especializadas en IME chino | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cabeza de salida compartida cubre solo 65.536 filas del vocabulario de 151.936 tokens de Qwen. Los símbolos o palabras fuera de las filas permitidas por cada tarea pueden no salir tal como se escribieron: `correct` conserva ~93% de palabras en inglés fuera de las filas compartidas.
- Los adaptadores distintos de `correct` no deben usar las 16.384 filas adicionales; es obligatorio cambiar de tarea con `use(model, task)` en lugar de `model.set_adapter` y enmascarar los ids si se calculan logits manualmente.
- Los adaptadores `compose` y `choice` se actualizaron el 2026-12-25, y `predict`, `correct` y `rerank` el 2026-12-24; versiones anteriores están en commits concretos del repositorio. Verificar la versión usada.
- El modelo está orientado a chino e inglés; no hay evidencia de soporte multilingüe fuera de esos idiomas.
- Al ser un modelo de 0,5B, puede alucinar o producir correcciones incorrectas en contextos ambiguos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-0.5B.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned
- Repositorio GitHub del proyecto: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper referenciado: arxiv:2503.01840
