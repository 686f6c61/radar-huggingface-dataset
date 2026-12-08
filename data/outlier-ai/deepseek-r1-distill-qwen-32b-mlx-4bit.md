# Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-32B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo DeepSeek-R1-Distill-Qwen-32B, publicada por Outlier-Ai para su ejecución local en Apple Silicon. El modelo original, desarrollado por DeepSeek, es un destilado de razonamiento de la familia R1 que parte de la base Qwen2 de 32 000 millones de parámetros y ha sido entrenado para generar cadenas de pensamiento (chain-of-thought) antes de responder. Esta versión no altera los pesos originales: solo cambia el formato en disco a safetensors MLX 4-bit (group size 64, simétrico) y empaqueta tokenizer y plantilla de chat para su uso con `mlx-lm` 0.31.x.

La relevancia de esta conversión reside en que permite ejecutar un modelo de razonamiento de 32B en Macs con chip de la serie M, sin conexión a la nube y sin claves de API, manteniendo la licencia MIT del modelo base. Con 32 763 876 352 parámetros y un repositorio de 18,4 GB, el modelo está orientado a entornos de borde (edge AI) donde la privacidad y el coste cero por token son prioritarios. El contexto nativo del modelo base es de 131 072 tokens, aunque la model card de esta conversión no lo documenta explícitamente.

La ficha se centra en la conversión MLX 4-bit publicada por Outlier-Ai, que hereda las capacidades del modelo original: razonamiento multi-paso, matemáticas, generación de código y soporte multilingüe en diez idiomas, con etiquetas think para delimitar el razonamiento interno. No se han publicado resultados de benchmarks propios de esta conversión en la información disponible; las cifras que aparecen en la model card remiten a la página de benchmarks de Outlier, no incluidas aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2), destilado de razonamiento DeepSeek-R1 |
| Parametros totales | 32 763 876 352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card de esta conversión (el modelo base declara 131 072 tokens) |
| Tipos de cuantizacion | MLX 4-bit, group size 64, simétrica |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX 4-bit), `config.json`, tokenizer, `chat_template.jinja` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, con 32 763 876 352 parámetros. El modelo original DeepSeek-R1-Distill-Qwen-32B se obtiene por destilación de las capacidades de razonamiento de DeepSeek-R1 sobre la base Qwen2-32B: el entrenamiento del destilado enseña al modelo a producir cadenas de pensamiento largas antes de la respuesta final, delimitadas por etiquetas think, y a mantener ese comportamiento en tareas de matemáticas, lógica y código. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la información proporcionada.

La innovación de esta publicación concreta es exclusivamente de formato: la cuantización MLX 4-bit con group size 64 y simetría reduce el peso en disco a 18,4 GB y permite cargar el modelo con `mlx-lm` en Apple Silicon aprovechando Metal. No se modifican pesos, tokenizer ni plantilla de chat más allá del repaquetado, y la licencia MIT del modelo base se preserva. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o híbridos SSM en la información disponible.

## Capacidades

- Generación de texto con razonamiento explícito: produce cadenas de pensamiento antes de la respuesta final, delimitadas por etiquetas think, adecuadas para problemas de lógica, matemáticas y planificación.
- Razonamiento matemático y resolución de problemas verbales: los ejemplos de la model card incluyen problemas de máquinas y widgets, grids de lógica y problemas de encuentro de trenes.
- Generación de código: el modelo base está entrenado para tareas de programación, aunque la model card de esta conversión no aporta métricas específicas.
- Soporte de function calling / tool calling: incluido en las etiquetas del repositorio (`function-calling`), lo que permite integrarlo en pipelines con herramientas externas.
- Conversación multi-turno: pipeline `text-generation` con plantilla de chat (`chat_template.jinja`) y etiquetas `chat` y `conversational`.
- Capacidades multilingües: diez idiomas declarados (inglés, chino, francés, español, portugués, alemán, ruso, japonés, coreano y árabe).
- Ejecución local y offline: etiquetas `no-cloud`, `offline`, `on-device` y `private`, orientadas a uso sin conexión en macOS.
- Compatibilidad con `mlx-lm` 0.31.x y con la app Outlier para Mac, que puede cargar esta conversión desde su selector de modelos.

## Casos de uso

- Razonamiento matemático local en un Mac: el modelo puede resolver problemas verbales y de lógica paso a paso sin conexión, útil para estudiantes o investigadores que trabajan con datos sensibles y no quieren enviarlos a una API en la nube.
- Asistente de código en el portátil: con soporte de function calling y etiquetas de chat, se puede integrar en un flujo de edición de código local (por ejemplo, un plugin de editor que invoque `mlx-lm`) para autocompletar, explicar o refactorizar fragmentos sin salir del equipo.
- Análisis de documentos privados: gracias a la ejecución on-device y a la ventana de contexto del modelo base (131 072 tokens según el modelo original), se pueden resumir o extraer conclusiones de contratos, informes o artículos sin subirlos a un servicio externo.
- Prototipado de agentes multi-paso: las etiquetas `chain-of-thought` y `function-calling` permiten construir agentes que planifiquen, invoquen herramientas locales y razonen sobre los resultados, todo dentro de la máquina.
- Atención al cliente en entornos con requisitos de privacidad: un despliegue local sobre Mac mini o Mac Studio puede gestionar conversaciones multi-turno en español, inglés, francés o alemán sin que los datos del cliente abandonen la infraestructura de la organización.
- Evaluación de razonamiento en investigación: investigadores que comparan destilados de R1 pueden usar esta conversión para reproducir experimentos de chain-of-thought en hardware Apple sin depender de GPUs dedicadas.
- Traducción y generación multilingüe: con diez idiomas declarados, sirve para tareas de traducción o redacción en entornos offline, aunque la calidad por idioma no está cuantificada en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `outlier.host/benchmarks` para cifras de MMLU, HumanEval y tok/s en Macs de la serie M, pero esos datos no se incluyen en el material proporcionado y no se reproducen aquí para no inventar cifras.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 18,4 GB en disco en formato MLX 4-bit; la memoria unificada necesaria para inferencia es del orden de esa cifra más overhead de contexto y KV cache, por lo que se recomienda un Mac con al menos 24-32 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon de la serie M (M1, M2, M3, M4) con Metal; la model card menciona explícitamente MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- ¿Cabe en GPU de consumo? No aplica a GPUs NVIDIA/AMD de consumo en este formato; el formato MLX está pensado para Apple Silicon. Para GPUs de consumo habría que usar otras cuantizaciones (GGUF, AWQ, etc.) del modelo base.
- Opciones de despliegue: `mlx-lm` 0.31.x (CLI `python -m mlx_lm.generate` o API Python `mlx_lm.load` / `generate`), y la app Outlier para macOS arm64, que puede cargar esta conversión desde su selector de modelos.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a la página de benchmarks de Outlier para tok/s en Macs de la serie M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit | 32,76 B | no disponible en esta conversión (base: 131 072) | MLX 4-bit safetensors | MIT | Hugging Face, 868 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32,76 B | 131 072 (según modelo base) | safetensors BF16 | MIT | Hugging Face (modelo base) |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit | ~14 B | no disponible | MLX 4-bit safetensors | MIT | Hugging Face, 1 087 descargas |
| Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit | ~8 B | no disponible | MLX 4-bit safetensors | MIT | Hugging Face, 1 148 descargas |

La comparación se limita a la familia de destilados de R1 y a las conversiones MLX del mismo autor, que son las alternativas directamente documentadas en la información disponible. No se dispone de datos de rendimiento comparativo entre ellas en el material proporcionado.

## Limitaciones y advertencias

- La model card indica que las cifras de la página de benchmarks son de experimentos internos y no de tests de release; no deben tratarse como resultados oficiales.
- Esta conversión no se distribuye dentro de la app Outlier; es una publicación independiente del equipo, por lo que el soporte y las garantías de la app no aplican necesariamente.
- La cuantización 4-bit puede degradar la calidad del razonamiento en comparación con los pesos BF16 del modelo base, especialmente en cadenas de pensamiento largas; no se han publicado evaluaciones de esa degradación en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en tareas de razonamiento cuando la cadena de pensamiento contiene pasos incorrectos que el modelo no corrige.
- La longitud de contexto de esta conversión no está documentada explícitamente; debe verificarse en `config.json` antes de usarla con prompts largos.
- La calidad multilingüe no está cuantificada por idioma; el español figura entre los idiomas declarados, pero no hay métricas específicas.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene revisar la model card del modelo original para condiciones canónicas y posibles restricciones adicionales.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconvertir a otro formato.
- No se documentan sesgos específicos en la información proporcionada; deben asumirse los sesgos del dataset de entrenamiento del modelo base, no detallado aquí.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- App Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/benchmarks
- Conversión DeepSeek-R1-Distill-Qwen-7B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversión DeepSeek-R1-Distill-Llama-8B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Conversión DeepSeek-R1-Distill-Qwen-14B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
