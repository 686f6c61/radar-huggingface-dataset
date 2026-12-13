# okqsna/gemma3-4b-targeted-sft

## Resumen

Gemma 3 4B Targeted SFT es un adaptador QLoRA publicado por el usuario okqsna sobre el modelo base `unsloth/gemma-3-4b-it-unsloth-bnb-4bit`, que a su vez es una versión cuantizada a 4 bits de Gemma 3 4B IT de Google. El adaptador está especializado en la resolución de problemas de matemáticas escolares ucranianas, con soluciones paso a paso y una respuesta final. No se trata de un modelo completo, sino de pesos LoRA que deben cargarse junto al modelo base.

El modelo surge como parte de una tarea académica (Homework 4) y continúa el entrenamiento desde un adaptador SFT previo (`gemma-3-4b-sft`). La relevancia es limitada: se trata de un experimento de ajuste fino dirigido, sin descargas ni validación externa, orientado a un dominio muy concreto (currículo matemático ucraniano) y con un idioma declarado único (ucraniano).

Técnicamente, el adaptador añade 29.802.496 parámetros entrenables (aproximadamente el 0,6883% del total reportado), lo que lo convierte en un ajuste muy ligero. Su interés práctico es demostrar cómo un modelo generalista de 4B parámetros puede especializarse en una tarea concreta con un conjunto de datos pequeño y sintético, alcanzando una precisión de validación del 97,39% en el conjunto de 306 problemas reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), adaptador LoRA sobre modelo base cuantizado a 4 bits |
| Parametros totales | No disponible (adaptador con 29.802.496 parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (longitud máxima de entrenamiento: 1.024 tokens) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `unsloth/gemma-3-4b-it-unsloth-bnb-4bit` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Gemma 3 4B IT, un transformer decoder-only de Google, cargado en formato cuantizado de 4 bits mediante Unsloth. El entrenamiento se realizó con QLoRA: se mantienen congelados los pesos del modelo base y se actualiza un adaptador LoRA de bajo rango. El entrenamiento partió de un adaptador SFT previo (`gemma-3-4b-sft`) y lo refinó con una mezcla de soluciones originales y ejemplos sintéticos.

Los datos de entrenamiento provienen de un conjunto que cubre 29 categorías de habilidades matemáticas, con una división fija entrenamiento/validación (semilla 42) y 306 problemas de validación estratificados. Se usaron 1.172 problemas originales con soluciones de profesor generadas por Qwen-3-4b (filtradas contra respuestas de referencia y deduplicadas) y 1.583 problemas sintéticos con soluciones detalladas, generados por plantillas Python para cuatro habilidades concretas (redondeo, MCD, fracciones mixtas y multiplicación/división por potencias de 10).

La configuración de entrenamiento fue: 1 época, learning rate 2e-5, batch efectivo de 4 en una sola GPU, optimizador AdamW de 8 bits, scheduler lineal con warmup del 0,05, weight decay 0,01, longitud máxima de secuencia de 1.024 tokens, pérdida supervisada solo en la completación, sin packing y con gradient checkpointing. Se usó precisión BF16 sobre una NVIDIA A100-SXM4 de 40 GB en Google Colab.

## Capacidades

- Resolución de problemas de matemáticas escolares ucranianas con solución paso a paso y respuesta final.
- Generación de texto conversacional heredada del modelo base Gemma 3 4B IT.
- Cobertura de 29 categorías de habilidades matemáticas del currículo ucraniano (redondeo, MCD, fracciones, operaciones decimales, entre otras).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el adaptador no lo documenta).
- Soporte de agentes y razonamiento multi-paso: limitado al razonamiento matemático de los problemas entrenados.
- Capacidades multilingües: solo se declara ucraniano; el modelo base soporta más idiomas, pero el adaptador no está validado para ellos.
- Capacidades especiales: no se documentan modo thinking, visión ni audio en el adaptador.

## Casos de uso

- Tutoría de matemáticas escolares en ucraniano: el adaptador genera soluciones paso a paso para problemas de primaria y secundaria, adecuado por su entrenamiento específico en 29 categorías del currículo.
- Corrección automática de ejercicios: dado un problema y una respuesta de referencia, el modelo puede producir la solución completa para comparar con la del alumno, gracias a la precisión del 97,39% en validación.
- Generación de material didáctico: creación de problemas resueltos de redondeo, MCD, fracciones y operaciones con potencias de 10, habilidades cubiertas con datos sintéticos.
- Asistente de estudio integrado en plataformas educativas ucranianas: el modelo puede responder consultas matemáticas concretas con explicaciones detalladas, aunque su ventana de entrenamiento de 1.024 tokens limita la longitud de las interacciones.
- Evaluación de modelos de razonamiento matemático: sirve como referencia de ajuste fino ligero (0,69% de parámetros entrenables) para comparar estrategias de SFT dirigido.
- Prototipado de asistentes educativos de bajo coste: al ser un adaptador sobre un modelo de 4B en 4 bits, puede desplegarse en hardware modesto para experimentos de tutoría en ucraniano.

## Benchmarks y rendimiento

| Checkpoint | Correctos / total | Precisión de validación |
|---|---:|---:|
| Adaptador SFT original (antes del entrenamiento dirigido) | 294 / 306 | 96,08% |
| Adaptador SFT dirigido publicado | 298 / 306 | 97,39% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base en 4 bits (Gemma 3 4B) requiere aproximadamente 3-4 GB de VRAM para los pesos, más overhead de contexto y activaciones.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100-SXM4 de 40 GB, pero para inferencia bastan GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares, al tratarse de un modelo de 4B en 4 bits.
- Opciones de despliegue: transformers con PEFT, vLLM (requiere conversión del adaptador), llama.cpp/Ollama (requiere conversión a GGUF del modelo base y fusión del adaptador), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| okqsna/gemma3-4b-targeted-sft | 4B base + LoRA (29,8M entrenables) | No disponible (entrenamiento a 1.024 tokens) | 97,39% en validación propia (306 problemas) | No disponible | Hugging Face, 0 descargas |
| gemma-3-4b-sft (adaptador previo) | 4B base + LoRA | No disponible | 96,08% en la misma validación | No disponible | Referenciado en la model card |
| Qwen-3-4b | 4B | No disponible | No disponible | No disponible | Usado para generar soluciones de profesor en el dataset |

No se dispone de datos de benchmarks estándar ni de comparativas con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Especialización muy estrecha: el adaptador está entrenado solo para matemáticas escolares ucranianas; su rendimiento en otras tareas o idiomas no está validado.
- Idioma único declarado (ucraniano); el modelo base es multilingüe, pero el ajuste puede degradar el rendimiento en otros idiomas.
- Ventana de contexto de entrenamiento de 1.024 tokens: los problemas o soluciones más largos pueden truncarse o degradar la calidad.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que verificar la licencia del modelo base Gemma 3 y del adaptador.
- Riesgo de alucinación: como todo modelo generativo, puede producir soluciones matemáticamente incorrectas con apariencia plausible, especialmente en problemas fuera de las 29 categorías entrenadas.
- Datos sintéticos generados por plantillas: la cobertura de habilidades sintéticas se limita a cuatro categorías (N-ROUND, N-GCD, F-MIXED, D-MUL10), lo que puede introducir sesgos hacia esos tipos de problema.
- Sin descargas ni validación externa: el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni replicación independiente.
- Requiere el modelo base cuantizado a 4 bits de Unsloth: no es un modelo autónomo y su despliegue depende de esa dependencia concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/okqsna/gemma3-4b-targeted-sft
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit
- Gemma 3 (Google): no disponible en la información proporcionada
- Paper o blog del adaptador: no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
