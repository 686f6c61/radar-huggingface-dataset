# YCH0924/llama2-7b-chat-humpback-lima

## Resumen

`YCH0924/llama2-7b-chat-humpback-lima` es un adaptador LoRA (PEFT) publicado por el usuario YCH0924 sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador de aproximadamente 0,6 GB que debe cargarse junto al modelo base original para poder utilizarse. El autor no documenta el propósito del ajuste fino, el conjunto de datos empleado ni los objetivos perseguidos, por lo que su aplicabilidad práctica es difícil de evaluar a priori.

El modelo hereda la arquitectura transformer decoder-only de Llama 2, con 7.000 millones de parámetros, contexto nativo de 4.096 tokens y licencia Llama 2. El ajuste se realizó con PEFT 0.22.0, Transformers 5.27.0 y PyTorch 2.11.0, usando el optimizador paged AdamW de 8 bits durante 3 épocas con una tasa de aprendizaje de 2e-4 y un tamaño de lote efectivo de 16.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación sin descargas ni validación comunitaria, con una model card generada automáticamente por el Trainer y sin resultados de evaluación. Resulta útil únicamente como ejemplo de flujo de trabajo de ajuste fino con LoRA sobre Llama 2 o como posible base para experimentación, nunca como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), adaptador LoRA sobre el modelo base |
| Parametros totales | 7.000 millones (modelo base); el adaptador LoRA ocupa ~0,6 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada del modelo base Llama 2) |
| Tipos de cuantizacion | No disponible en el repositorio; el adaptador se distribuye en safetensors. El modelo base admite cuantización estándar (4/8 bits) mediante herramientas externas |
| Idiomas soportados | No disponible (el modelo base Llama 2 está entrenado mayoritariamente en inglés, con soporte limitado de otros idiomas) |
| Licencia | Llama 2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con 2 billones de tokens y posteriormente alineado mediante RLHF (SFT más optimización con recompensa humana). El adaptador LoRA congela los pesos originales e introduce matrices de baja dimensión en determinadas capas, aunque la model card no especifica el rango (r), el alpha ni las capas objetivo del adaptador.

El entrenamiento se llevó a cabo durante 3 épocas con un lote efectivo de 16 (batch de 4 con 4 pasos de acumulación de gradiente), tasa de aprendizaje 2e-4, planificador coseno con 1 paso de calentamiento, semilla 42 y paged AdamW de 8 bits. No se documenta el conjunto de datos ("None dataset" en la model card), ni el número de tokens de entrenamiento, ni si hubo evaluación intermedia. Tampoco se indica si el ajuste incluyó RLHF, DPO u otra técnica de alineación adicional. La ausencia de información sobre datos y metodología impide evaluar si el adaptador conserva o degrada las capacidades del modelo base.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 Chat.
- Razonamiento básico de múltiples pasos y respuesta a instrucciones, en la medida en que el ajuste no lo haya degradado (no verificado).
- Generación de código y resolución de problemas matemáticos elementales, capacidades propias de Llama 2 7B Chat.
- Soporte de conversaciones multi-turno mediante la plantilla de chat de Llama 2 (`[INST] ... [/INST]`).
- Capacidades multilingües limitadas, mayoritariamente orientadas al inglés.
- No se documenta soporte específico de tool calling, function calling ni razonamiento agéntico.
- No se documenta modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso

- Experimentación académica con LoRA: el adaptador sirve como ejemplo reproducible de ajuste fino con PEFT sobre Llama 2, útil para comparar hiperparámetros o validar pipelines de entrenamiento.
- Pruebas de integración de PEFT en producción: permite verificar la carga de adaptadores junto al modelo base en frameworks como Transformers o vLLM antes de desplegar adaptadores propios.
- Generación de texto conversacional en entornos controlados: puede emplearse para prototipos de chatbots internos, siempre que se valide la calidad de las respuestas frente al modelo base original.
- Investigación sobre olvido catastrófico: al ser un ajuste corto (3 épocas) sobre datos desconocidos, resulta útil para estudiar cómo afecta el ajuste LoRA a las capacidades del modelo base.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para un segundo ajuste con datos propios, reduciendo el coste computacional frente a partir del modelo completo.
- Docencia y formación: ejemplo práctico de flujo de trabajo con PEFT, Transformers y paged AdamW de 8 bits para explicar ajuste eficiente de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del repositorio declara una entrada vacía (`results: []`), y la model card no incluye métricas de evaluación.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,6 GB en disco; el modelo base Llama 2 7B requiere espacio adicional según la cuantización (aproximadamente 13-14 GB en fp16, 7-8 GB en int8, 4-5 GB en 4 bits).
- VRAM estimada para inferencia en fp16: en torno a 14-16 GB, incluyendo overhead de activaciones y caché KV.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con margen; RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) solo con cuantización int8 o 4 bits.
- Cabe en GPU de consumo: sí, con cuantización 4 bits en GPUs de 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070) y en fp16 en GPUs de 24 GB.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. En una RTX 4090 con vLLM y fp16 se puede esperar un throughput del orden de decenas de tokens por segundo por petición, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YCH0924/llama2-7b-chat-humpback-lima | 7B (base) + adaptador LoRA | 4.096 | Llama 2 | Hugging Face, 0 descargas | Sin evaluación publicada, model card automática |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | Llama 2 | Hugging Face, ampliamente usado | Modelo base oficial de Meta, con evaluación publicada |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Apache 2.0 | Hugging Face | Contexto mucho mayor y licencia permisiva |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8.192 | Llama 3 | Hugging Face | Sucesor de Llama 2 con mejor rendimiento y contexto ampliado |

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos, el objetivo del ajuste ni los resultados, lo que impide evaluar su calidad.
- No hay benchmarks ni evaluaciones publicadas; no se puede garantizar que el adaptador conserve las capacidades del modelo base.
- Riesgo de alucinación y de degradación de la instrucción heredado del modelo base Llama 2 7B Chat, potencialmente agravado por un ajuste no documentado.
- Sesgos conocidos del modelo base (género, raza, religión, orientación sexual), sin que se documente ningún trabajo de mitigación en el adaptador.
- Contexto limitado a 4.096 tokens, insuficiente para tareas de documentación larga o análisis de repositorios completos.
- Soporte multilingüe limitado, especialmente fuera del inglés.
- Licencia Llama 2: permite uso comercial con restricciones (límite de 700 millones de usuarios mensuales, obligación de atribución y de incluir la licencia, restricciones de uso aceptable). Requiere aceptar los términos de Meta.
- El adaptador no es autónomo: requiere descargar el modelo base `meta-llama/Llama-2-7b-chat-hf`, sujeto a su propia licencia y a la aceptación de condiciones en Hugging Face.
- Sin descargas ni validación comunitaria: no hay evidencia de que el adaptador funcione correctamente en producción.
- No recomendado para uso en producción sin una evaluación exhaustiva previa y sin comparación con el modelo base original.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/YCH0924/llama2-7b-chat-humpback-lima
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
- PEFT (librería de adaptadores): https://github.com/huggingface/peft
- Transformers: https://github.com/huggingface/transformers
- vLLM (soporte de LoRA): https://github.com/vllm-project/vllm
- llama.cpp (conversión a GGUF): https://github.com/ggerganov/llama.cpp
