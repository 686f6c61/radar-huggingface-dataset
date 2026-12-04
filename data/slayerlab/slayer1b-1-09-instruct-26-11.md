# SlayerLab/Slayer1B-1.09-Instruct-26.11

## Resumen

Slayer1B-1.09-Instruct-26.11 es un checkpoint de investigación de tipo instruct desarrollado por SlayerLab, obtenido mediante fine-tuning completo del modelo base Slayer1B-1.09. Se trata de un transformer de aproximadamente 1.074 millones de parámetros (1B), con 20 capas, dimensión oculta de 2048, 16 cabezas de atención y una ventana de contexto de 4096 tokens. Su propósito es demostrar que un modelo de tamaño reducido puede mantener una conversación en formato ChatML, seguir instrucciones de formato sencillas y ejecutar llamadas a herramientas dentro de un bucle de agente simple.

El modelo se distribuye bajo licencia Apache 2.0 y está orientado a los idiomas polaco e inglés. No es un modelo de razonamiento y el propio autor advierte de su debilidad en aritmética. Es el tercer ciclo de SFT (denominado internamente E3) de la serie, e incorpora datos de matemáticas, lógica, conocimiento, seguridad y uso de herramientas multi-paso que no estaban presentes en las iteraciones anteriores.

Su relevancia actual reside en que sirve como banco de pruebas abierto para investigar el comportamiento de agentes y tool calling en modelos pequeños, con métricas publicadas de cada iteración (E1, E2, E3) y una arquitectura propia no compatible con `transformers`, lo que lo convierte en un caso útil para estudiar pipelines de inferencia personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio (no `transformers`): 20 capas, d=2048, 16 cabezas, RoPE θ=5e5 intercalado, QK-norm, value residual, embeddings atados |
| Parametros totales | 1.073.912.851 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, `head.weight` atado a `tok.weight` y no almacenado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 20 capas con dimensión 2048 y 16 cabezas de atención, que emplea RoPE con θ=5e5 en disposición intercalada, QK-norm, value residual y embeddings atados entre la cabeza de salida y el embedding de tokens. El tokenizador tiene un vocabulario de 32k entradas. No es una arquitectura nativa de `transformers`: requiere el código del modelo (`research/common/slayer_model.py` del repositorio `slayerlabs/benchmarks-fabryka-ai`) para cargarse.

El fine-tuning fue completo (todos los pesos), durante 1 época y 1.605 pasos de optimizador con 262k tokens por paso, lo que supone aproximadamente 378 millones de tokens, de los cuales 185 millones fueron supervisados (solo tokens del asistente). El dataset s3 consta de 712k conversaciones e incorpora datos de matemáticas y lógica (unos 31 millones de tokens supervisados con soluciones de GSM8K, AQuA y MATH L1-3 en inglés y polaco, problemas generados y aritmética programática), además de datos de conocimiento, seguridad, instrucción, comprensión lectora y uso de herramientas multi-paso. El schedule de learning rate fue WSD (warmup, constante y decaimiento lineal a 0 en el último 25%) con lr 5e-5. Cada paso de optimizador incluye al menos un ejemplo de tool calling. El formato de chat es ChatML con herramientas estilo Hermes y etiquetas `tool_call` y `tool_response`.

## Capacidades

- Generación de texto conversacional multi-turno en polaco e inglés con formato ChatML.
- Seguimiento de instrucciones de formato simples y cierre correcto del turno del asistente (69% en la evaluación del autor).
- Tool calling / function calling con emisión de bloques `tool_call` en JSON y consumo de resultados en `tool_response`.
- Bucles de agente de un solo paso: llamada a herramienta, uso del resultado y respuesta final (63% end-to-end, 76% con inicio forzado de `tool_call`).
- Reintroducción de herramientas correctamente (92% de acierto en la réplica de llamadas retenidas).
- Razonamiento matemático básico y lógica elemental tras la incorporación de datos específicos en E3, aunque el autor lo describe como débil en aritmética.
- No dispone de modo de razonamiento extendido, visión, audio ni capacidades multimodales.
- No es un modelo de razonamiento: no genera cadenas de pensamiento largas ni verificación interna.

## Casos de uso

- Prototipado de agentes de tool calling: el modelo permite construir y depurar bucles de llamada a funciones en un entorno controlado, con herramientas reales, gracias a su formato ChatML/Hermes documentado y a las métricas de referencia publicadas por el autor.
- Investigación sobre comportamiento de agentes en modelos pequeños: sirve para estudiar cuándo un modelo decide llamar a una herramienta y cuándo no (67% de acierto en "no se necesita herramienta" en E3), un problema clásico en sistemas agénticos.
- Asistentes conversacionales de dominio restringido en polaco e inglés: con temperatura 0.3, top-p 0.9 y penalización de repetición 1.1, el modelo mantiene conversaciones multi-turno dentro de la ventana de 4096 tokens, adecuado para tareas de soporte acotadas.
- Generación de respuestas con formato estructurado: útil para pipelines que necesitan salidas JSON o bloques delimitados, siempre que la aplicación valide la salida antes de ejecutarla.
- Banco de pruebas para evaluación de alineamiento y seguridad: al no estar ajustado en seguridad, permite estudiar fallos de rechazo y comportamientos indeseados en modelos de 1B, comparando con iteraciones anteriores (E1, E2).
- Educación e investigación académica: modelo ligero y de licencia permisiva que puede ejecutarse en hardware modesto para experimentos de fine-tuning, ablaciones de datos o comparación de schedules de entrenamiento.
- Integración en pipelines de CI para validar tool calling: su formato de llamada determinista permite escribir tests que comprueben que el modelo emite herramientas válidas y argumentos correctos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación propia, 60 casos de agente en PL/EN con herramientas ejecutables, 385 réplicas de llamadas retenidas y 300 prompts de chat):

| Metrica | base 95k | E1 | E2 | E3 (este modelo) |
|---|---:|---:|---:|---:|
| Cierre correcto del turno de chat | 2% | 44% | 41% | 69% |
| Réplica de tool call (herramienta correcta, argumentos válidos) | 0% | 79% | 80% | 92% |
| Bucle de agente end-to-end | 0% | 48% | 56% | 63% |
| Bucle de agente con inicio forzado de `tool_call` | 0% | 48% | 57% | 76% |
| No se necesita herramienta → responde directamente | 83% | 0% | 100% | 67% |

Resultados de decodificación sobre 37 sondas, 40 problemas de GSM8K y 12 bucles de herramientas:

| Decodificacion | Palabras clave en sondas | Bucles de repeticion | Limite de tokens alcanzado | Bucle de herramientas e2e |
|---|---:|---:|---:|---:|
| greedy | 79% | 8% | 7% | 80% |
| greedy + penalización 1.1 | 75% | 3% | 4% | 80% |
| T 0.3, top-p 0.9, penalización 1.1 | 88% | 1% | 1% | 80% |
| T 0.7, top-p 0.9, penalización 1.05 | 54% | 0% | 1% | 70% |
| T 0.7, top-p 0.9 | 67% | 8% | 5% | 70% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K absoluto) fuera de las métricas internas del autor en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4,3 GB solo para pesos (1.074M parámetros × 4 bytes), más overhead de activaciones y KV cache para 4096 tokens de contexto.
- En cuantización a 8 bits: alrededor de 1,1 GB de pesos; en 4 bits: alrededor de 0,6 GB. No obstante, el autor no publica pesos cuantizados, por lo que habría que generarlos a partir del checkpoint fp32.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) puede alojar el modelo en fp32 o cuantizado; para entrenamiento o fine-tuning completo se recomienda A100 o H100 por el tamaño del estado del optimizador.
- Cabe en GPU consumer: sí, en todas las RTX de 8 GB o superior, e incluso en GPUs integradas con suficiente memoria compartida si se cuantiza.
- Opciones de despliegue: no es compatible con vLLM, TGI ni llama.cpp de forma nativa, ya que no es una arquitectura `transformers`. Requiere el código propio del autor (`slayer_model.py`) y un servidor de inferencia personalizado. Ollama no lo soporta sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido sugiere latencias bajas en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Idiomas |
|---|---|---|---|---|---|
| Slayer1B-1.09-Instruct-26.11 | 1,07B | 4096 | Sí (Hermes/ChatML) | Apache 2.0 | pl, en |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k | Sí | Apache 2.0 | multilingüe |
| Llama-3.2-1B-Instruct | 1,2B | 128k | Sí | Llama 3.2 Community | multilingüe |
| SmolLM2-1.7B-Instruct | 1,7B | 8k | Limitado | Apache 2.0 | en (principalmente) |

La comparación con alternativas comerciales o de mayor tamaño no está disponible en la información proporcionada. Slayer1B destaca por su soporte explícito de polaco y por publicar métricas detalladas de tool calling, pero carece de la compatibilidad de ecosistema (`transformers`, vLLM) de Qwen, Llama o SmolLM.

## Limitaciones y advertencias

- Modelo de investigación experimental: el autor lo describe como no apto para decisiones médicas, legales, financieras o de seguridad.
- No está ajustado en seguridad: puede generar instrucciones dañinas y no rechaza peticiones peligrosas de forma fiable.
- Alucinación: afirma hechos falsos con confianza y comete errores aritméticos; no es un modelo de razonamiento.
- Tool calling poco fiable en los bordes: a veces llama a herramientas innecesarias (p. ej., ante un simple "gracias") o responde de memoria en lugar de llamar a la herramienta (caso de clima en polaco). Las llamadas emitidas deben validarse en la aplicación anfitriona antes de ejecutarse.
- Repetición: sin penalización de repetición, el modo greedy entra en bucles en aproximadamente el 8% de las respuestas; se recomienda temperatura 0.3, top-p 0.9 y penalización 1.1.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas limitados a polaco e inglés; el rendimiento en castellano no está documentado.
- Compatibilidad restringida: no funciona con `transformers`, vLLM, TGI ni llama.cpp sin adaptación; requiere el código del autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue directo a usuarios finales sin salvaguardas propias.
- El repositorio ocupa 17,2 GB, muy por encima de lo esperable para 1B en fp32, probablemente por artefactos de entrenamiento incluidos; conviene revisar qué ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.09-Instruct-26.11
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.09
- Checkpoints de preentrenamiento: https://huggingface.co/SlayerLab/Slayer1B-1.09-checkpoints
- Repositorio de código y benchmarks: https://github.com/slayerlabs/benchmarks-fabryka-ai (referenciado en la model card como `slayerlabs/benchmarks-fabryka-ai`)
