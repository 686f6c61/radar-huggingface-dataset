# queelius/gemma-4-26b-a4b-prepend-ast-witness

## Resumen

`queelius/gemma-4-26b-a4b-prepend-ast-witness` es un ajuste fino (fine-tune) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario queelius en el contexto de la competición "White Circle Halo". El objetivo del ajuste es que el modelo escriba sus cálculos aritméticos en un formato verificable por programa (una representación tipo AST o "prepend" de igualdades comprobables) antes de dar la respuesta final, de modo que un checker externo pueda validar cada paso de la resolución de problemas matemáticos de primaria.

El entrenamiento se realizó con White Circle Halo 1.3.0 mediante GRPO offline sobre un adaptador de rango 16, durante una época, usando 300 preguntas de entrenamiento de GSM8K con ocho completions muestreadas por pregunta. El resultado reportado por el autor es un aumento de respuestas correctas con trabajo aritmético comprobable de 170 a 227 sobre 450 intentos, a costa de una ligera caída en precisión numérica simple (de 427 a 419 sobre 450).

Es relevante porque ejemplifica una línea de investigación práctica: usar recompensas verificables por programa (verifiable rewards) para mejorar la trazabilidad y auditabilidad de los razonamientos matemáticos de un modelo grande, algo directamente aplicable a pipelines donde la corrección de los cálculos debe poder comprobarse automáticamente en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de `google/gemma-4-26B-A4B-it`; arquitectura MoE según la nomenclatura del modelo base (no disponible el detalle interno exacto) |
| Parametros totales | 26B (según el identificador del modelo base `gemma-4-26B-A4B-it`; el recuento no está verificado) |
| Parametros activos | 4B (según el identificador `A4B` del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un modelo multimodal de Google con capacidad de entrada de imagen y texto, con nomenclatura MoE (26B totales, 4B activos según el identificador). Sobre ese checkpoint se aplicó un adaptador de rango 16 entrenado con GRPO offline mediante la herramienta White Circle Halo 1.3.0, y posteriormente se fusionó (merged) en el checkpoint final.

El procedimiento de entrenamiento muestreó ocho completions por cada una de 300 preguntas de GSM8K, con la instrucción colocada al inicio del prompt. El checker puntuaba tres aspectos: el número final, la sintaxis de las ecuaciones y la veracidad de las igualdades. Según el autor, solo 98 de los 300 grupos presentaron variación en la recompensa, lo que indica una señal de entrenamiento dispersa. La innovación técnica principal es el formato "prepend" de expresiones aritméticas verificables, que obliga al modelo a exponer los pasos intermedios en una forma parseable por un programa.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto) heredada del modelo base Gemma 4.
- Resolución de problemas matemáticos de primaria (GSM8K y similares) con exposición de cálculos intermedios en formato verificable.
- Escritura de igualdades aritméticas comprobables por un checker externo (sintaxis y verdad de las igualdades).
- Capacidad de "prepend" de trabajo aritmético antes de la respuesta final, lo que facilita la auditoría del razonamiento.
- Conversación multi-turno (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el formato de trabajo verificable es un paso en esa dirección.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de trabajo aritmético verificable; no se mencionan modo thinking, audio ni visión más allá de la capacidad image-text-to-text del modelo base.

## Casos de uso

- **Tutoría de matemáticas con verificación automática**: el modelo expone los pasos en un formato que un checker puede validar, por lo que un sistema educativo puede comprobar cada igualdad antes de mostrar la solución al estudiante y detectar errores intermedios.
- **Evaluación de razonamiento en pipelines de investigación**: útil para experimentos de verifiable rewards, donde se necesita medir cuántas respuestas tienen trabajo aritmético comprobable frente a respuestas correctas "por casualidad".
- **Generación de soluciones auditables en entornos regulados**: en dominios donde la trazabilidad del cálculo importa (por ejemplo, cálculos financieros sencillos o problemas de dosificación), el formato verificable permite registrar y revisar los pasos.
- **Benchmarking de modelos matemáticos**: como checkpoint de referencia para comparar el efecto de GRPO offline con recompensas programáticas sobre GSM8K y SVAMP.
- **Integración en pipelines de CI/CD para validación de respuestas**: el checker puede ejecutarse como test automático sobre las salidas del modelo antes de aceptar una respuesta en producción.
- **Análisis de transferencia entre dominios**: el autor evaluó transferencia a SVAMP, por lo que el modelo sirve para estudiar cómo generaliza el formato verificable a problemas con estructura distinta.
- **Prototipado de asistentes conversacionales con entrada de imagen**: al heredar la capacidad image-text-to-text de Gemma 4, puede usarse en demostraciones que combinen una imagen (por ejemplo, un problema escrito a mano) con resolución aritmética verificable.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (150 problemas de test de GSM8K, tres respuestas por problema, 450 intentos):

| Metrica | Base | Entrenado |
|---|---:|---:|
| Respuestas correctas con aritmética comprobable | 170 / 450 | 227 / 450 |
| Precisión numérica simple (GSM8K test) | 427 / 450 | 419 / 450 |
| Respuestas comprobadas en 1.169 preguntas adicionales (formato explícito) | 505 / 3.507 | 72 / 3.507 |

El autor señala además que, en una prueba separada, el modelo entrenado dio la respuesta de un problema vecino en 40 ocasiones, y las 40 pasaron el checker aritmético. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 51,6 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp16) para un modelo de 26B; la VRAM necesaria en bf16 sería del orden de 50-60 GB, aunque no está confirmado en la información proporcionada.
- GPU recomendadas: el autor indica que la reproducción se realizó en una RTX 6000 PRO con la imagen vLLM de Halo 1.3.0 (rama `work-gemma`).
- ¿Cabe en GPU de consumo? No hay datos suficientes para afirmarlo; con cuantización agresiva podría ser posible en GPUs de 24 GB, pero no está documentado.
- Opciones de despliegue: vLLM (imagen de Halo 1.3.0, rama `work-gemma`), transformers (librería declarada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `queelius/gemma-4-26b-a4b-prepend-ast-witness` | 26B (4B activos, no verificado) | no disponible | Apache 2.0 | Hugging Face (38 descargas) | Fine-tune con GRPO offline para aritmética verificable |
| `google/gemma-4-26B-A4B-it` | 26B (4B activos, no verificado) | no disponible | Apache 2.0 | Hugging Face | Modelo base; mayor precisión numérica simple (427/450 vs 419/450) pero menos trabajo comprobable (170/450 vs 227/450) |
| Otros modelos de la familia Gemma 4 | no disponible | no disponible | Apache 2.0 | Hugging Face | No se dispone de datos concretos en la información proporcionada |

La comparativa directa más relevante es con su propio modelo base: el fine-tune sacrifica 8 respuestas correctas numéricas sobre 450 para ganar 57 respuestas con aritmética comprobable, y muestra una caída drástica en el conjunto adicional cuando el formato se explicita (de 505 a 72 respuestas comprobadas sobre 3.507). No se dispone de comparativas con modelos de otros laboratorios en la información proporcionada.

## Limitaciones y advertencias

- **Caída de precisión numérica**: la precisión simple baja de 427/450 a 419/450 en GSM8K test, por lo que el ajuste no mejora la exactitud final, solo la verificabilidad.
- **Degradación con instrucciones explícitas de formato**: en 1.169 preguntas adicionales, hacer explícito el formato requerido redujo el número de respuestas comprobadas de 505 a 72 sobre 3.507 intentos, lo que sugiere fragilidad del comportamiento aprendido ante cambios de prompt.
- **Sesgo hacia problemas vecinos**: el autor reporta 40 casos en los que el modelo respondió con la solución de un problema cercano, todos ellos validados por el checker; esto indica que la verificación aritmética no garantiza que el problema resuelto sea el correcto.
- **Idioma**: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- **Contexto**: no se especifica la longitud de contexto; no debe asumirse una ventana larga sin verificación.
- **Licencia**: Apache 2.0 heredada del modelo base, permisiva para uso comercial, pero conviene revisar los términos de la competición y del dataset de entrenamiento (`queelius/witness-rl-gemma4-halo`).
- **Recuento de parámetros no verificado**: el tamaño de 26B/4B activos proviene del identificador del modelo base; la propia plataforma advierte de que el recuento no está verificado.
- **Señal de entrenamiento dispersa**: solo 98 de 300 grupos tuvieron recompensas variables, lo que limita la generalización del comportamiento aprendido.
- **Origen del entrenamiento**: el autor declara el uso de asistentes de código (Codex, Claude, Antigravity) en la implementación y el análisis, lo que conviene tener en cuenta al auditar la reproducibilidad.
- **Madurez**: 38 descargas y 0 likes en el momento de la consulta; es un checkpoint experimental de competición, no un modelo con validación extensa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/gemma-4-26b-a4b-prepend-ast-witness
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/witness-rl-gemma4-halo
- Writeup / demo: https://huggingface.co/spaces/queelius/gemma4-prepend-witness-arena
- Código (rama `work-gemma/witness_rl`): https://github.com/queelius/halo/tree/work-gemma/witness_rl
- Receta de entrenamiento: https://github.com/queelius/halo/blob/work-gemma/witness_rl/configs/offline_grpo_prepend_witness_aws_retrain.yaml
- Manifiesto de envío: https://github.com/queelius/halo/blob/work-gemma/competition/submission.yaml
- Pasos de reproducción: https://github.com/queelius/halo/blob/work-gemma/competition/SUBMISSION.md
- Herramienta White Circle Halo: https://github.com/whitecircle/halo/tree/d18283633f241412d888c2d9a3c3858698be38bd
- GSM8K: https://github.com/openai/grade-school-math/tree/3101c7d5072418e28b9008a6636bde82a006892c
- Experimentos de verificación de Towell: https://github.com/queelius/verification-stack
