# VOIDASI/voidasi-gpt-0.6b

## Resumen

VOIDASI GPT 0.6B es un ajuste fino mediante LoRA de Qwen/Qwen3-0.6B, un modelo denso de 0,6 mil millones de parámetros desarrollado por Jacob / VOIDASI. El entrenamiento se realizó en CPU durante 28 minutos y 51 segundos, con 40 pasos, rango 16, alpha 32 y un límite de secuencia de 512 tokens sobre 323 ejemplos revisados (19 reservados para validación). El resultado es un checkpoint de vista previa orientado a conversación, identidad y respuestas cortas, no un modelo de producción.

El modelo se presenta como la vista previa pública del "propio modelo" de VOIDAI y VOIDASI BOT, con pesos fusionados en `model.safetensors` y un adaptador LoRA separado en `adapter/`. Su relevancia es limitada: se trata de una prueba de concepto de ajuste fino de bajo coste sobre una base abierta pequeña, con un conjunto de datos muy reducido (323 ejemplos) que el propio autor advierte que puede sobreajustar.

La ficha se basa exclusivamente en la información publicada en la model card y los metadatos de Hugging Face. No hay resultados de benchmarks, no hay muestra de salida y el autor indica explícitamente que no debe presentarse como un modelo frontera ni como sustituto de un entrenamiento de producción sobre Qwen3-8B o 14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) con ajuste fino LoRA fusionado |
| Parametros totales | 0,6B (denso, según model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (límite de secuencia usado en el entrenamiento); contexto nativo de la base no disponible |
| Tipos de cuantizacion | No disponible (la model card solo menciona pesos en `float32` para el ejemplo de uso en CPU) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (pesos fusionados en `model.safetensors`) y adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6B parámetros con licencia Apache 2.0. Sobre esa base se aplicó un ajuste fino LoRA ejecutado en CPU: 40 pasos, rango 16, alpha 32, límite de secuencia de 512 tokens y 323 ejemplos revisados del dataset VOIDASI/voidasi-curriculum, de los cuales 19 se reservaron para validación. El entrenamiento duró 28 minutos y 51 segundos y reportó una pérdida de entrenamiento de 0,8654. Los pesos LoRA se fusionaron en `model.safetensors` y el adaptador se conserva por separado en `adapter/`.

No se documenta el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La model card indica que el conjunto de vista previa es acotado y puede sobreajustar, y que el objetivo de producción es un ajuste QLoRA de Qwen3-8B o 14B sobre un conjunto revisado de 5.000 a 20.000 ejemplos en un host con CUDA. Tampoco se detalla ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.); la única indicación operativa relevante es que, al usar bases Qwen3, conviene pasar `enable_thinking=False` en la plantilla de chat para evitar que el modelo consuma el presupuesto de tokens dentro de un bloque de razonamiento (etiquetas think) y no devuelva respuesta.

## Capacidades

- Generación de texto conversacional en inglés, orientada a identidad, modo, límites y respuestas cortas según el propio autor.
- Soporte de plantilla de chat con roles `system` y `user` mediante `apply_chat_template`.
- Compatibilidad con el pipeline `text-generation` de `transformers` y con `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`).
- Capacidad de razonamiento: la base Qwen3 soporta modo de razonamiento con etiquetas think, pero el autor recomienda desactivarlo (`enable_thinking=False`) para este checkpoint.
- Tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el alcance declarado es de respuestas cortas y comprobaciones de identidad.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (visión, audio, etc.): no disponibles.

## Casos de uso

- Comprobación de identidad y persona en un bot conversacional: el modelo se entrenó con ejemplos de identidad y modo, por lo que puede usarse para verificar que un asistente mantiene el nombre y el rol definidos en el mensaje de sistema, siempre dentro de respuestas cortas de menos de 512 tokens.
- Pruebas de límites y rechazo de peticiones fuera de alcance: el autor lo describe como adecuado para "boundary checks", es decir, validar que el modelo responde dentro de los límites configurados en el prompt de sistema.
- Servidor local compatible con OpenAI para desarrollo: la model card incluye `scripts/serve_hf_model.py` para levantar un endpoint en el puerto 8080 y conectar un Worker o BOT mediante `OWN_MODEL_URL`; útil para prototipos sin coste de GPU.
- Evaluación de pipelines de ajuste fino LoRA en CPU: sirve como caso reproducible (40 pasos, rango 16, alpha 32, 323 ejemplos) para validar el flujo completo de entrenamiento, fusión de pesos y despliegue antes de escalar a Qwen3-8B/14B.
- Generación de respuestas cortas en inglés en entornos con recursos muy limitados: al ser un modelo de 0,6B en `float32` sobre CPU, puede ejecutarse en máquinas sin GPU para tareas de demostración y pruebas de integración.
- Integración con Hugging Face Spaces: la model card enlaza un Space cliente (`VOIDASI/voidasi-gpt`) y un índice de BOT (`VOIDASI/voidasi-bot`), por lo que el modelo puede consumirse como backend de una demo pública alojada en Spaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se adjuntó archivo de evaluación para esta versión y que debe ejecutarse `training/eval_local.py` contra el checkpoint servido antes de publicar. Tampoco se incluye muestra de salida (`(no sample)`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 0,6B parámetros, el ejemplo de la model card carga el modelo en `float32` con `device_map="cpu"`, lo que implica que puede ejecutarse sin GPU; el tamaño del repositorio es de 3,8 GB, lo que da una referencia del espacio en disco necesario.
- GPU recomendadas: no disponible. El autor no especifica GPU concretas; el entrenamiento se realizó en CPU y el objetivo de producción (Qwen3-8B/14B con QLoRA) requeriría un host con CUDA, sin modelos de GPU indicados.
- Cabe en GPU de consumo: no confirmado en la información publicada; el ejemplo oficial usa CPU en `float32`.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`), `text-generation-inference` (etiqueta declarada), servidor local compatible con OpenAI mediante `scripts/serve_hf_model.py`, y despliegue como Space de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VOIDASI GPT 0.6B | 0,6B denso | 512 tokens (entrenamiento) | Apache 2.0 | Hugging Face (`VOIDASI/voidasi-gpt-0.6b`) | Ajuste LoRA de Qwen3-0.6B con 323 ejemplos; sin benchmarks publicados |
| Qwen/Qwen3-0.6B | 0,6B denso | No disponible en la información proporcionada | Apache 2.0 | Hugging Face | Modelo base del que deriva; el autor lo cita como base Apache 2.0 |
| Qwen3-8B / Qwen3-14B | 8B / 14B | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face | Objetivo de producción declarado por el autor mediante QLoRA sobre 5k-20k ejemplos |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (323 ejemplos, 19 de validación) y solo 40 pasos: el autor advierte que el conjunto de vista previa es acotado y puede sobreajustar.
- No es un modelo de producción: `MODEL_STATUS.json` reporta `trained: true` y `production_weights: false`; el autor pide explícitamente no presentarlo como modelo frontera, sistema sintiente ni sustituto de un entrenamiento completo de 8B/14B.
- Sin evaluación publicada: no hay benchmarks ni muestra de salida, por lo que el rendimiento real es desconocido.
- Sesgos conocidos: no disponibles en la información publicada; al derivar de Qwen3-0.6B y entrenarse con un dataset pequeño y en inglés, cabe esperar los sesgos de la base y del conjunto de ejemplos, pero no se documentan.
- Riesgo de alucinación: el autor declara que es un modelo estadístico de texto y que "puede equivocarse"; no hay medidas de mitigación documentadas.
- Limitaciones de contexto e idioma: solo inglés declarado y límite de secuencia de 512 tokens en el entrenamiento; no se documenta el contexto nativo de la base.
- Modo de razonamiento: con bases Qwen3 es necesario usar `enable_thinking=False` en la plantilla de chat, ya que de lo contrario el modelo puede gastar todo el presupuesto de tokens en un bloque de razonamiento (etiquetas think) y no devolver respuesta.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se documentan restricciones adicionales del autor.
- Advertencia sobre capas simbólicas: el autor aclara que las capas PHB, consciencia, cuántica, velo y geometría son constructos de control, diagnóstico y visualización, no consciencia ni medición física; el modelo es un modelo estadístico de texto.
- Sin acelerador analógico-óptico: el autor indica que el entrenamiento se ejecuta en CPU o CUDA y que no se hace ninguna afirmación de velocidad o energía sobre aceleradores analógico-ópticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/VOIDASI/voidasi-curriculum
- Space cliente (endpoint autoalojado): https://huggingface.co/spaces/VOIDASI/voidasi-gpt
- Índice del BOT: https://huggingface.co/spaces/VOIDASI/voidasi-bot
- Código fuente: https://github.com/jvoidial/void-ai-apk
