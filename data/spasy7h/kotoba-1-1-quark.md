# Spasy7h/Kotoba-1.1-Quark

## Resumen
Kotoba 1.1 Quark es un modelo de lenguaje de 31,6 millones de parámetros entrenado desde cero y especializado exclusivamente en ruso, desarrollado por el usuario Spasy7h. Es una actualización de arquitectura y receta de entrenamiento de Kotoba 1.0 Quark sobre el mismo presupuesto de preentrenamiento (820 millones de tokens) y el mismo conjunto de datos de SFT, con el objetivo de mejorar la gramática y la coherencia de las historias infantiles que genera.

El modelo adopta la arquitectura de Qwen3 en una configuración muy reducida: 18 capas, dimensión de modelo 384 y atención con GQA 6/2, además de QK-Norm y FFN SwiGLU de 960. Su función principal es escribir cuentos infantiles cortos en ruso, saludar, presentarse y despedirse, rechazando de forma educada peticiones de código, preguntas factuales, insultos o texto incomprensible.

Es relevante porque demuestra que pueden obtenerse habilidades conversacionales y generativas básicas en un idioma concreto con un presupuesto de cómputo mínimo: el repositorio ocupa 0,2 GB, la cuantización Q8_0 pesa 34 MB y la inferencia no requiere GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Qwen3: 18 capas, d_model 384, GQA 6/2 (6 cabezas de consulta, 2 de clave/valor, head_dim 64), QK-Norm, FFN SwiGLU de 960, RoPE, pesos de entrada y salida compartidos |
| Parametros totales | 31.608.960 (31,61 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF F16 y Q8_0; pesos Transformers en fp32 |
| Idiomas soportados | Ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), GGUF (F16: 63,6 MB; Q8_0: 34,0 MB) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de Qwen3 con 18 capas, d_model 384, GQA con 6 cabezas de consulta y 2 de clave/valor (head_dim 64), QK-Norm y FFN SwiGLU de 960. El esquema GQA 6/2 reduce el número de parámetros en las capas de atención y permite dedicar ese presupuesto a más capas (18 frente a 16 en el mismo tamaño), además de reducir el KV-cache a la tercera parte. El tokenizador es SentencePiece BPE con 12 000 tokens y byte fallback, idéntico al de Kotoba 1.0 Quark.

El preentrenamiento cubre 820 millones de tokens (12 513 pasos de 64 × 1024). Se emplea inicialización escalada por profundidad en las proyecciones de salida (0,02 / sqrt(2L)), el optimizador Muon para matrices 2D (con escalado Moonlight y 5 iteraciones de Newton-Schulz) y AdamW para embebidos y normas. El learning rate es 2,5e-3 con calendario WSD: 3 % de calentamiento, tramo plano sobre la prosa de Taiga con signos de interrogación restaurados (unos 1,31 millones de caracteres «?») y un 15 % final de decaimiento «1−√» hasta el 1 % sobre una mezcla 40/40/20 de prosa, literatura infantil y cuentos sintéticos. El ajuste fino para chat usa 23 082 diálogos durante 3 épocas (2 121 pasos).

## Capacidades
- Generación de cuentos infantiles cortos en ruso, con posibilidad de especificar héroe, lugar, moraleja o diálogo.
- Conversación básica: saludo, presentación, despedida y respuestas corteses.
- Rechazo educado de peticiones fuera de su dominio (código, preguntas factuales, insultos, texto incomprensible).
- Formato de chat ChatML, con plantilla incluida en el GGUF y en `tokenizer_config.json`.
- Multilingüe: no disponible; está entrenado solo en ruso.
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles.

## Casos de uso
- Generación de cuentos infantiles personalizados: el modelo crea relatos cortos a partir de un héroe, un escenario y una moraleja indicados por el usuario, con en torno a 1024 tokens de contexto, lo que permite introducir esos elementos en el mensaje inicial.
- Aplicaciones educativas de lectura temprana: sirve para producir textos breves en ruso adaptados a un vocabulario y estructura sencillos, aprovechando que su ventana de 1024 tokens encaja con la extensión de un cuento infantil.
- Chatbot de demostración para un amigo o personaje ficticio: responde a saludos, presentaciones y despedidas con identidad propia («Меня зовут Котоба…»), útil como asistente conversacional mínimo en aplicaciones de juguete.
- Ejecución en dispositivos sin GPU: los pesos en GGUF Q8_0 (34 MB) permiten desplegarlo en CPU, incluso en Raspberry Pi o portátiles modestos, mediante llama.cpp o LM Studio.
- Integración en aplicaciones de escritorio o móviles: el formato GGUF y el tamaño reducido lo hacen apto para incluirlo embebido en clientes que generan texto offline en ruso.
- Estudio académico y pedagógico de entrenamiento desde cero: su receta documentada (Muon, WSD, mezcla de datos, SFT con 23 082 diálogos) sirve como referencia reproducible para investigar modelos de muy bajo parámetro en idiomas distintos del inglés.
- Generación de contenido para una biblioteca de relatos infantiles: puede usarse para producir borradores que después se revisen manualmente, dado que la coherencia de la trama es limitada y requiere supervisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card solo incluye una evaluación cualitativa mediante un juez ciego sobre una historia concreta («Напиши сказку. Главный герой — ослик по имени Уголёк…»), que obtuvo 7 sobre 10 (lógica 4/5, coherencia 5/5), frente a una puntuación típica de aproximadamente 3,4. No se han proporcionado cifras de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en cifras oficiales. Por tamaño de los archivos, la versión Q8_0 ocupa 34 MB y la F16 63,6 MB, por lo que el modelo cabe en memoria de cualquier GPU moderna o incluso en CPU.
- GPU recomendadas: no se indica ninguna. La model card afirma explícitamente que «Видеокарта не нужна» (no se necesita tarjeta gráfica).
- Cabe en GPU de consumo: sí, con cualquier GPU de consumo actual e incluso en CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf Spasy7h/Kotoba-1.1-Quark:Q8_0 --jinja`), LM Studio (buscando `Spasy7h/Kotoba-1.1-Quark`), Transformers con `AutoModelForCausalLM` y `AutoTokenizer`, y text-generation-inference / endpoints compatibles según las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles.
- Ajustes recomendados: temperatura 0,7, top_k 40, top_p 0,95, contexto 1024. La model card indica que Q8_0 no se diferencia en calidad de F16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Kotoba 1.1 Quark | 31,61 M | 1024 | Ruso | Apache 2.0 | Evaluación cualitativa: 7/10 en una historia, media 3,4 | HF: Spasy7h/Kotoba-1.1-Quark; GGUF incluido |
| Kotoba 1.0 Quark | 31,84 M | no disponible | Ruso | no disponible en la información proporcionada | Cuentos «menos gramaticales» que 1.1 Quark según la model card | HF: Spasy7h/Kotoba-1.0-Quark |
| Alternativas de 30-40M en ruso (SmolLM2-135M, Qwen3-0.6B, etc.) | mayores | mayores | multilingüe | según modelo | no disponible para comparación directa | no disponible |

Nota: la información proporcionada no incluye datos numéricos de benchmarks de Kotoba 1.0 Quark ni de terceros que permitan una comparación cuantitativa rigurosa. La diferencia entre 1.0 y 1.1 se describe cualitativamente: 1.1 Quark tiene cuentos «notablemente más correctos y coherentes» y una caída de gramática tras el SFT reducida a varias veces menos.

## Limitaciones y advertencias
- El modelo está entrenado exclusivamente en ruso, con un vocabulario de 12 000 tokens; no debe usarse en otros idiomas.
- La lógica de la trama falla con frecuencia: incluso en el ejemplo mejor valorado aparecen incoherencias (el lápiz que queda sin uso, un error de género en «под большой листом» sensu stricto, un desliz de concordancia).
- Rechaza preguntas factuales, código y peticiones fuera de su dominio; no tiene capacidad de razonamiento ni de knowledge factual.
- Riesgo de alucinación alto en cualquier petición fuera de la generación de cuentos y conversación trivial.
- Sesgos sistemáticos: al estar entrenado mayoritariamente con textos literarios infantiles y una única fuente de prosa (Taiga), el vocabulario y los temas quedan restringidos al registro infantil.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; no obstante, el modelo incluye datos de Taiga y de literatura infantil cuyas condiciones conviene verificar antes de distribuirlo en producción.
- Los ejemplos de la model card incluyen respuestas con emoticonos (✨, 😊); si se usa en aplicaciones formales conviene filtrarlos en postproceso.
- El modelo es demasiado pequeño para tareas de razonamiento, código, preguntas factuales o atención al cliente real; cualquier uso productivo requiere supervisión humana.

## Enlaces
- Hugging Face: https://huggingface.co/Spasy7h/Kotoba-1.1-Quark
- Modelo anterior, Kotoba 1.0 Quark: https://huggingface.co/Spasy7h/Kotoba-1.0-Quark
- Dataset de preentrenamiento: https://huggingface.co/datasets/cointegrated/taiga_stripped_proza
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
