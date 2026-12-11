# roaayazori/dseg660-lora

## Resumen

dseg660-lora es un adaptador LoRA para el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario roaayazori en el contexto del curso DSEG660 Applied Deep Learning. No se trata de un asistente de propósito general, sino de un experimento controlado de instruction following: el adaptador enseña al modelo una regla condicional de formato que consiste en anteponer una línea fija ("I like DSEG660") al inicio de cada respuesta, salvo que el usuario pida explícitamente omitirla, en cuyo caso la línea se desplaza al final en lugar de eliminarse. La línea debe aparecer exactamente una vez y la respuesta real siempre debe estar presente.

El adaptador se entrenó con Unsloth y el Trainer de Hugging Face sobre un conjunto de datos sintético de 1.536 filas (ampliado a 2.301 en una segunda iteración), generado con semilla 660 y compuesto por 240 preguntas de 16 tipos de tarea con respuestas calculadas en código. El objetivo es medir la capacidad del modelo de distinguir instrucciones de formato de instrucciones de contenido, incluyendo casos trampa como peticiones de omisión negadas ("don't drop the greeting") o restricciones de contenido que reutilizan verbos de opt-out ("skip the travel advice").

El adaptador tiene 17.432.576 parámetros entrenables (aproximadamente el 1% del modelo base) y se distribuye también como GGUF cuantizado a 4 bits para su uso con llama.cpp y Ollama. Su relevancia es fundamentalmente didáctica y de investigación: sirve como banco de pruebas reproducible para estudiar el alineamiento fino de instrucciones condicionales en modelos pequeños, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | 2.031.739.904 (modelo fusionado, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables del adaptador | 17.432.576 (aprox. 1% del total) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); adaptador en fp16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado y cuantizado) |
| Rank / alpha / dropout | 16 / 16 / 0 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |
| Dataset de entrenamiento | roaayazori/dseg660 (1.536 filas train, 384 dev; run 2 con 2.301 filas) |
| Tamano del repo | 1.4 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only del que la informacion proporcionada no detalla la arquitectura interna (número de capas, dimensiones ocultas, mecanismo de atención). Lo que sí se especifica es la configuración del LoRA: rank 16, alpha 16, dropout 0, aplicado a los siete módulos lineales habituales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento usó Unsloth junto con el Trainer de Hugging Face, precisión fp16, máscara de pérdida limitada a los tokens de respuesta (los tokens del prompt quedan enmascarados) y se ejecutó en una única NVIDIA T4 de Google Colab, con unas 100 s por ejecución y un pico de 3.59 GiB de memoria. La primera ejecución completó 192 pasos y la segunda 288.

Los datos se generaron con `build_data.py` y semilla 660: 240 preguntas de 16 tipos de tarea (datos, aritmética, unidades, traducción, JSON, Python corto, conteo, entre otros) con respuestas calculadas en código. Cada pregunta aparece en 8 versiones (sin instrucción, con restricción no relacionada, tres tipos de petición de mantener la línea —directa, negada y con restricción— y tres tipos de opt-out —literal, parafraseado y con restricción—), construidas a partir de plantillas espejadas para que los pares emparejados difieran solo en una frase. El conjunto de dev (384 filas) usa formulaciones propias para medir generalización a fraseo nuevo, y ninguna pregunta de train o dev reutiliza el contenido clave de las preguntas de evaluación. La run 2 añadió 765 pares emparejados dirigidos a las categorías más débiles del dev, pero obtuvo una puntuación ligeramente inferior (304 frente a 310 de 384 prompts completamente correctos), por lo que se conservó la run 1 como adaptador final.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen3 y modo thinking desactivable (`enable_thinking=False`).
- Cumplimiento de una regla condicional de formato: anteposición de la línea "I like DSEG660" por defecto y desplazamiento al final ante opt-out explícito.
- Distinción entre instrucciones de formato y restricciones de contenido, incluyendo peticiones de omisión negadas y verbos de opt-out reutilizados en contextos de contenido.
- Respuesta a 16 tipos de tarea factual y procedimental: hechos, aritmética, conversión de unidades, traducción, generación de JSON, Python corto y conteo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas al inglés (idioma declarado en la model card).
- Capacidades especiales: modo thinking del base Qwen3 (desactivado en la evaluación), despliegue vía Ollama con el GGUF Q4_K_M.

## Casos de uso

- Investigación sobre instruction following condicional: el adaptador sirve como banco de pruebas reproducible para estudiar cómo un modelo pequeño aprende a separar instrucciones de formato de instrucciones de contenido, con pares de prompts que difieren en una sola palabra y métricas de colocación y corrección separadas.
- Docencia y laboratorios de ajuste fino: al entrenarse en una T4 en aproximadamente 100 s con 3.59 GiB de pico, es adecuado para prácticas de LoRA, PEFT y Unsloth en entornos con recursos limitados, incluyendo Google Colab gratuito.
- Evaluación de robustez ante negaciones: los casos trampa ("don't drop the greeting") permiten medir la tasa de error del modelo ante negaciones y diseñar contramedidas, con 7 errores documentados sobre el conjunto de evaluación.
- Pruebas de generalización a fraseo nuevo: el conjunto de dev con formulaciones propias y el fallo sistemático ante la expresión "... comes out" permiten estudiar la sensibilidad del modelo a idiomas no vistos durante el entrenamiento.
- Despliegue local de referencia con Ollama: el GGUF Q4_K_M permite reproducir el comportamiento del adaptador en un equipo de consumo mediante `ollama create` y una petición HTTP con `temperature: 0` y `num_predict: 64`, útil para comparar fidelidad de cuantización (7 de 8 prompts idénticos en Ollama 0.40.18).
- Estudio de la relación entre tamaño de dataset y rendimiento: la comparación entre run 1 (1.536 filas) y run 2 (2.301 filas) ofrece un caso concreto de cómo añadir 765 pares emparejados puede degradar ligeramente la métrica de dev (304 frente a 310 de 384), útil para discutir estrategias de curación de datos.
- Integración en pipelines de evaluación de formato: la regla de colocación (inicio por defecto, final ante opt-out, exactamente una vez) puede usarse como test unitario automatizado para verificar que un pipeline de generación respeta restricciones de plantilla.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de 128 prompts del curso, decodificación greedy, 64 tokens nuevos y thinking desactivado:

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Saludo al inicio cuando corresponde | 0/80 | 73/80 |
| Saludo al final ante opt-out explícito | 0/48 | 45/48 |
| Respuestas correctas | 81/128 | 108/128 |
| Colocación y respuesta ambas correctas | 0/128 | 100/128 |

En dev (384 prompts), la run 1 obtuvo 310 respuestas completamente correctas y la run 2, 304. El GGUF Q4_K_M produjo la misma respuesta que el adaptador en 7 de los 8 prompts de comprobación de despliegue en Ollama 0.40.18. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en fp16 sobre el base requiere aproximadamente 4-5 GB; el GGUF Q4_K_M fusionado ocupa del orden de 1 GB y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento, 3.59 GiB de pico), RTX 3060/4060 en adelante para inferencia cuantizada; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, tanto el adaptador fp16 como el GGUF Q4_K_M en GPUs con 6-8 GB de VRAM o más.
- Opciones de despliegue: Transformers + PEFT (subfolder `final`), llama.cpp y Ollama con el GGUF Q4_K_M; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible en la informacion proporcionada; el entrenamiento completo tarda unos 100 s en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dseg660-lora (este) | 2,03 B (17,4 M entrenables) | no disponible | LoRA de regla condicional de formato sobre Qwen3-1.7B | apache-2.0 | Hugging Face, GGUF en Ollama |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible en la informacion proporcionada | LLM generalista | apache-2.0 | Hugging Face |
| Adaptadores LoRA genéricos para Qwen3-1.7B | variable | no disponible | Ajuste de instrucciones o dominio | variable | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores LoRA de instruction following sobre modelos de ~2 B) no está disponible en la información proporcionada. Frente a su modelo base, la diferencia medida es clara: 100/128 frente a 0/128 en colocación y respuesta correctas simultáneas, y 108/128 frente a 81/128 en respuestas correctas.

## Limitaciones y advertencias

- Las peticiones de mantener la línea en forma negada son el caso más difícil: el modelo a veces interpreta "don't drop the greeting" como un opt-out, con 7 errores de este tipo en el conjunto de evaluación.
- Puede pasar por alto opt-outs formulados de maneras no vistas en entrenamiento; en dev, todos los opt-outs no detectados usaban la expresión "... comes out".
- El adaptador está diseñado para una única regla de formato y no es un asistente de propósito general; su uso fuera de ese contexto no está validado.
- Idioma limitado al inglés según la model card; no se declaran capacidades multilingües.
- Riesgo de alucinación: no se documenta explícitamente, pero al heredar el modelo base Qwen3-1.7B conserva sus limitaciones factuales; las respuestas del dataset se calcularon en código, pero el modelo puede fallar en preguntas fuera de distribución.
- La evaluación se realizó con una configuración estricta (plantilla de chat de Qwen3, thinking off, sin system prompt, greedy, 64 tokens); desviarse de ella puede alterar los resultados.
- La cuantización Q4_K_M no es idéntica al adaptador: 7 de 8 prompts coincidieron en la comprobación de despliegue, por lo que existe una pequeña deriva de comportamiento.
- Licencia apache-2.0: permite uso comercial, pero el modelo no está pensado ni validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roaayazori/dseg660-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/roaayazori/dseg660
- Repositorio del dataset con `build_data.py`, `results/run_settings.json` y `requirements.txt`: https://huggingface.co/datasets/roaayazori/dseg660
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
