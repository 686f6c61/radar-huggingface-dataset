# zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned

## Resumen

zhiyi-zhen-uni-0.5B-lora-tuned es un conjunto de seis adaptadores LoRA sobre el modelo base Qwen/Qwen2.5-0.5B, desarrollado por Zhiyi IME, orientado específicamente a tareas de método de entrada (IME) para chino y inglés. El modelo resuelve problemas de conversión de texto mecanizado (pinyin, Wubi, Zhuyin, Jyutping, Cangjie, Quick y Array 30) a texto final, predicción de siguiente palabra, selección de candidatos, corrección de erratas, ranking de notas y gestión de memoria, todo sobre una única base y una única cabeza de salida compartida.

La arquitectura es un transformer de 0.5B parámetros con adaptadores LoRA de rango 64 en todas las proyecciones de atención y MLP, y una cabeza de salida personalizada sobre un subconjunto de tokens de Qwen. La relevancia actual radica en su enfoque unificado para múltiples esquemas de entrada chinos y su soporte de decodificación especulativa mediante cabezas draft, lo que reduce la latencia en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B base) + LoRA (rango 64, proyecciones de atención y MLP) |
| Parametros totales | 0.5B (base Qwen/Qwen2.5-0.5B) + adaptadores LoRA (141 MB cada uno) y cabeza de salida compartida (235 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B; no especificada en la información) |
| Tipos de cuantizacion | no disponible (GGUF Q8_0 disponible para llama.cpp) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo utiliza Qwen/Qwen2.5-0.5B como base y añade seis adaptadores LoRA entrenados para tareas específicas de IME: compose (conversión de frase completa), predict (predicción de siguiente palabra), choice (puntuación de candidatos), correct (corrección de erratas y limpieza de texto), rerank (ranking de notas) y memory (gestión de notas). Los LoRA se entrenaron contra una única matriz de salida compartida que cubre un subconjunto de los 151.936 ids de tokens de Qwen: los primeros 49.152 (tokens más frecuentes, bytes y endoftext) son compartidos por los seis adaptadores, y 16.384 adicionales (símbolos y emojis) se añadieron solo para correct.

El entrenamiento incluye soporte para múltiples esquemas de entrada (pinyin, Wubi 86, Zhuyin, Jyutping, Cangjie 5 y 3, Quick, Array 30), code-switching entre chino e inglés, corrección de erratas y campos opcionales como notas del usuario y texto antes y después del cursor. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de RLHF/DPO. Destaca el uso de cabezas draft para decodificación especulativa greedy en compose y correct, y un mecanismo de supresión de tokens por tarea (`suppress_tokens`) para garantizar que cada adaptador solo genere tokens permitidos.

## Capacidades

- Conversión de frase completa (compose): teclas mecanizadas → texto en chino simplificado o tradicional, con inglés conservado, y también líneas de inglés, fórmulas o código.
- Predicción de siguiente palabra (predict) sin texto mecanizado.
- Puntuación de candidatos (choice): asigna una puntuación logarítmica a cada candidato propuesto por el motor de IME y ordena el mejor primero.
- Corrección de erratas (correct): corrige frases mecanizadas y limpia texto hablado o desordenado (muletillas, repeticiones, autocorrecciones).
- Ranking de notas (rerank): determina si una nota del usuario es relevante en el contexto actual (salida "是"/"否").
- Gestión de notas (memory): genera ediciones a las notas del usuario a partir de lo mecanizado (añadir, modificar, eliminar).
- Soporte de múltiples esquemas de entrada: pinyin (todos los estilos comunes, erratas, escritura por bloques de palabras), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick y Array 30.
- Code-switching chino-inglés y corrección de erratas integrada.
- Decodificación especulativa mediante cabezas draft para compose y correct.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a zh y en.
- Capacidades especiales: etiquetas think no mencionadas; modo de pensamiento no disponible; visión y audio no disponibles.

## Casos de uso

- Motor de IME en escritorio: integrar los seis LoRA para convertir pinyin, Wubi, Zhuyin, Jyutping, Cangjie y Array 30 a texto chino en tiempo real, con corrección de erratas y code-switching inglés, aprovechando la ventana de contexto de Qwen2.5-0.5B y la cabeza compartida para reducir el número de tokens generados.
- Corrección automática de erratas en chats y correos: usar el adaptador correct para reparar frases mecanizadas con erratas y limpiar muletillas o repeticiones en texto dictado, útil en aplicaciones de mensajería que necesitan baja latencia (modelo de 0.5B).
- Predicción de siguiente palabra en editores de texto: emplear predict para sugerir la siguiente palabra sin que el usuario haya mecanizado nada, basándose en el contexto anterior y posterior al cursor y en las notas del usuario.
- Reordenación de candidatos en IME basado en motor existente: usar choice para puntuar los candidatos que devuelve un motor de IME y reordenarlos por probabilidad logarítmica, integrable mediante la función `score()`.
- Gestión de notas personales asistida: combinar rerank (decidir si una nota es relevante) y memory (añadir, modificar o eliminar notas) para un asistente que mantiene notas del usuario actualizadas a partir de lo que escribe.
- Despliegue en dispositivos con recursos limitados: usar la versión GGUF Q8_0 (676 MB base + 37 MB por LoRA) con llama.cpp para IME local en portátiles o dispositivos sin GPU dedicada, con latencia reducida gracias a la decodificación especulativa.
- Formación de texto con fórmulas o código: usar compose para convertir teclas mecanizadas en líneas de inglés, fórmulas o código, útil en entornos de programación con entrada mixta chino-inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 0.5B parámetros y los adaptadores LoRA ocupan 141 MB cada uno, con cabeza de salida de 235 MB. La versión GGUF Q8_0 ocupa 676 MB la base y 37 MB por LoRA.
- GPU recomendadas: no disponible en la información; por tamaño (0.5B) es compatible con GPU de consumo como RTX 4090, RTX 3060 o superiores, aunque no se especifican requisitos exactos.
- Si cabe en consumer GPU: sí, por tamaño del modelo (0.5B) y cuantización Q8_0 (676 MB), cabe en cualquier GPU de consumo con al menos 2-4 GB de VRAM; no se proporcionan cifras exactas.
- Opciones de despliegue: PyTorch con transformers, peft y safetensors (según `zhiyi_uni.py`); llama.cpp mediante GGUF Q8_0; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; se menciona decodificación especulativa con cabezas draft para compose y correct, que reduce pasos de generación, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-uni-0.5B-lora-tuned | 0.5B + LoRA | no disponible | no disponible | apache-2.0 | Hugging Face (peft, gguf) |
| Qwen/Qwen2.5-0.5B (base) | 0.5B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas de IME chino | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (IME chino con LoRA y múltiples esquemas de entrada) en la información proporcionada. El único comparable directo es el modelo base Qwen/Qwen2.5-0.5B, sobre el que se entrenan los adaptadores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información.
- Riesgo de alucinación: no se documenta explícitamente; al ser un modelo de 0.5B orientado a tareas de IME, la generación está restringida por supresión de tokens por tarea, pero fuera de ese marco puede producir texto incorrecto.
- Limitaciones de contexto o idioma: solo soporta zh y en; el contexto máximo no está especificado. La cabeza de salida compartida cubre solo 49.152 tokens para cinco adaptadores y 65.536 para correct; los tokens fuera de ese rango no pueden generarse como se espera (por ejemplo, `correct` conserva el 99,9% de símbolos no ASCII dentro de los 49.152, el 98,4% de 319 símbolos fuera, pero solo ~93% de palabras inglesas fuera frente al 99,6% dentro).
- Restricciones de licencia para uso comercial: licencia apache-2.0, permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: es obligatorio usar `use(model, task)` para cambiar de adaptador en lugar de `model.set_adapter`, y si se calculan logits manualmente hay que enmascarar los ids no permitidos. Los adaptadores `predict`, `correct` y `rerank` fueron reentrenados el 2026-12-24; `compose` y `choice` actualizados el 2026-12-25; `memory` sin cambios. Los pesos anteriores están en commits específicos (1a59236, 8fdb747, b8a6c40, d4832f3). El repositorio ocupa 13,4 GB, lo que puede afectar al despliegue. No se proporcionan métricas de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio GitHub: https://github.com/dd1000001000/zhiyi_ime
- Paper (arXiv): https://arxiv.org/abs/2503.01840
