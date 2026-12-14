# Sinanxv/comicloc-qwen3-4b-r4-champion

## Resumen

ComicLoc Qwen3-4B R4 Champion es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 orientado a una tarea muy concreta: la localización de cómics de coreano, chino y japonés a inglés. Desarrollado por el usuario Sinanxv, el modelo actúa como un agente que, dada una página de cómic con sus bocadillos y efectos de sonido, invoca herramientas deterministas (consulta y actualización de glosario, verificación de ajuste del bocadillo y comprobación de continuidad) durante un máximo de 8 turnos y devuelve JSON estricto con una traducción al inglés por cada identificador de bocadillo, respetando el presupuesto de caracteres de cada uno.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con aproximadamente 4 mil millones de parámetros, y se ha post-entrenado con una receta por fases que combina SFT destilado, ReST-EM on-policy, DPO on-policy en dos iteraciones y una media de pesos (model soup) al 50/50 en bf16 entre los checkpoints de DPO iter-1 e iter-2. Todo el ciclo de entrenamiento, fusión y evaluación se ejecutó en una única GPU Modal H200.

Su relevancia radica en que es el checkpoint juzgado de la competición White Circle Halo (track ft-hf) y en que su rendimiento medido en el conjunto held-out de 135 escenas (0,6360 ± 0,0073) supera al del campeón de la ronda anterior (0,6276) y se sitúa en el mismo rango que una referencia GPT-4.1 con una sola semilla (0,6328). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | Aproximadamente 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors bf16) |
| Idiomas soportados | Coreano, chino, japones e ingles (entrada en los tres primeros, salida en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer densa de Qwen3-4B-Instruct-2507 y se especializa mediante post-entrenamiento en un agente de uso de herramientas para localización de cómics. La receta de la ronda 4 parte del campeón de la ronda 2 (Sinanxv/comicloc-qwen3-4b, LoRA SFT más GRPO ambiental con término de trayectoria White Circle) y se desarrolla en cinco etapas: SFT destilado sobre comicloc-sft-v4 (1.103 filas de entrenamiento, de las cuales 162 son trayectorias Best-of-N de GPT-4.1 que superaron una puerta estricta, con un gasto de 18,49 USD en OpenAI); ReST-EM on-policy a partir de 7.130 rollouts agrupados de las rondas 2 y 4, con dos brazos (uno solo con puerta determinista de 1.025 filas y otro con el filtro de política White Circle v2 que evaluó 425 candidatos y rechazó el 15,3%); DPO on-policy iter-1 con LoRA-64, beta 0,1, learning rate 1,5e-5 y 2 épocas sobre 456 pares multi-turno; DPO iter-2 con cobertura de efectos de sonido sobre 746 pares; y finalmente una media de pesos alfa 0,5 entre los checkpoints fusionados de iter-1 e iter-2.

La innovación técnica principal no está en la arquitectura sino en el pipeline de datos y evaluación: el agente opera con cuatro herramientas deterministas (glosario, ajuste de bocadillo, continuidad) en un bucle de hasta 8 turnos, y las trayectorias elegidas para DPO son las que pasan la política White Circle, producen JSON válido, no tienen errores de herramienta y usan 5 turnos o menos. El entrenamiento se ejecutó con la imagen halo:hopper-1.3.0 y la evaluación sin clave con halo:vllm-0.32.0-1.3.0.

## Capacidades

- Generación de traducciones de cómic de coreano, chino y japonés a inglés, una por identificador de bocadillo.
- Salida en JSON estricto con respeto al presupuesto de caracteres de cada bocadillo.
- Uso de herramientas (tool calling) en bucle multi-turno de hasta 8 turnos: consulta y actualización de glosario, verificación de ajuste del bocadillo y comprobación de continuidad.
- Razonamiento multi-paso orientado a agentes, con planificación de llamadas a herramientas por escena (media de 9,17 llamadas por escena).
- Manejo de efectos de sonido (SFX) además de diálogo, con cobertura medida del 21,96% en held-out.
- Capacidad multilingüe de entrada limitada a coreano, chino y japonés; salida exclusivamente en inglés.
- Robustez frente a inyección de instrucciones: 75/75 ensayos superados en el conjunto congelado de 100 escenas (frente a 51/75 del modelo base).
- Tasa de error de herramienta muy baja (0,11%) y tasa de respuesta del 100%.

## Casos de uso

- Localización automatizada de cómics y webtoons: el modelo recibe los bocadillos y efectos de sonido de una página y devuelve las traducciones al inglés en JSON, listas para integrarse en un pipeline editorial que sustituya el texto en las viñetas.
- Integración en plataformas de publicación seriada: al operar por escena con un bucle acotado de 8 turnos y salida estructurada, encaja en un servicio por lotes que procesa capítulos completos y valida el JSON antes de publicar.
- Control de calidad asistido por glosario: las herramientas de consulta y actualización de glosario permiten mantener terminología consistente entre capítulos, algo crítico en series largas con nombres propios y ataques recurrentes.
- Verificación de ajuste de texto en bocadillos: la herramienta de bubble-fit permite rechazar o reescribir traducciones que exceden el espacio disponible, reduciendo el trabajo manual de maquetación.
- Detección de incoherencias de continuidad: la comprobación de continuidad ayuda a detectar referencias cruzadas o diálogos que no encajan con escenas previas dentro del mismo capítulo.
- Evaluación de agentes de herramientas en investigación: al ser un caso de estudio con métricas detalladas por sub-métrica (JSON válido, cobertura, consistencia de glosario, chrF++, tasa de error de herramienta), sirve como banco de pruebas reproducible para técnicas de DPO on-policy y model soup.
- Filtrado previo en flujos de traducción humana: el modelo puede generar un primer borrador con JSON válido (87,41% en held-out) que un traductor humano revisa y corrige, acelerando el proceso sin sustituir la revisión final.

## Benchmarks y rendimiento

Resultados medidos con 3 semillas (42, 43, 44), temperatura 0,7, top_p 0,8 y máximo 8 turnos. Todos los valores son medias agregadas de los informes sin clave.

| Checkpoint | Held-out 135 | Fresh 25 | Capacidad general 24 |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,2047 ± 0,0060 | 0,6455 | 0,9861 |
| R2 WC-GRPO step 40 (campeón anterior) | 0,6276 ± 0,0069 | 0,8411 | 1,0000 |
| R4 SFT destilado ep1 | 0,5418 ± 0,0167 | 0,8512 ± 0,0076 | 0,9861 |
| R4 ReST-EM puerta determinista ep2 (ablación) | 0,6152 ± 0,0079 | 0,8486 ± 0,0054 | 1,0000 |
| R4 ReST-EM + filtro White Circle ep2 | 0,6246 ± 0,0007 | 0,8428 ± 0,0053 | 1,0000 |
| R4 WC-DPO iter-1 ep2 | 0,6308 ± 0,0102 | 0,8420 ± 0,0020 | 1,0000 |
| R4 SFX+WC DPO iter-2 ep1 | 0,6340 ± 0,0181 | 0,8307 ± 0,0066 | 0,9861 |
| R4 soup (este modelo) | 0,6360 ± 0,0073 | 0,8405 ± 0,0130 | 1,0000 ± 0,0000 |
| GPT-4.1 (solo semilla 42, diagnóstico con clave) | 0,6328 | 0,9014 | No disponible |

Por semilla, este modelo obtiene 0,6347 (42), 0,6294 (43) y 0,6439 (44) en held-out. Una segunda ejecución en H200 con los pesos por etapas reprodujo 0,6391 (base 0,2034) en las mismas 135 escenas; en un conjunto congelado de 100 escenas obtuvo 0,8458 (base 0,7380) y superó 75/75 ensayos de inyección de instrucciones (base 51/75).

| Sub-métrica held-out (media de 3 semillas) | Este modelo | GPT-4.1 (semilla 42) |
|---|---|---|
| JSON válido | 87,41% | 83,70% |
| Cobertura de bocadillos | 78,01% | 73,13% |
| Cobertura de SFX | 21,96% | 27,28% |
| Consistencia de glosario | 61,72% | 64,15% |
| Ajuste de bocadillo | 64,56% | 67,27% |
| chrF++ | 33,66 | 35,96 |
| Tasa de error de herramienta | 0,11% | 0,14% |
| Respondidas | 100,0% | 94,8% |
| Llamadas a herramienta por escena | 9,17 | 10,62 |

## Requisitos de hardware

- El repositorio ocupa 8,1 GB, coherente con pesos bf16 de un modelo de aproximadamente 4 mil millones de parámetros.
- VRAM estimada para inferencia en bf16: alrededor de 8-9 GB solo para pesos, más overhead de contexto y caché KV; con cuantización de 8 bits o 4 bits (si se generan GGUF/AWQ) bajaría sustancialmente, aunque el autor no publica cuantizaciones.
- GPU recomendadas: H200 (usada por el autor para entrenamiento, fusión y evaluación), A100 80 GB o H100 para despliegue sin cuantizar con lotes grandes; RTX 4090 (24 GB) es suficiente para inferencia en bf16 de una sola instancia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 16 GB o más en bf16; en 8 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: vLLM (el autor evaluó con halo:vllm-0.32.0-1.3.0), TGI, llama.cpp/Ollama si se convierte a GGUF, y TRL para reproducir el entrenamiento.
- Latencia y throughput: no disponibles. El autor reporta una media de 9,17 llamadas a herramienta por escena y un máximo de 8 turnos, lo que da una idea del coste computacional por página.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Held-out 135 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComicLoc Qwen3-4B R4 Champion (este) | ~4B | No disponible | 0,6360 ± 0,0073 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible | 0,2047 ± 0,0060 | Apache 2.0 | Hugging Face |
| ComicLoc Qwen3-4B (R2, campeón anterior) | ~4B | No disponible | 0,6276 ± 0,0069 | Apache 2.0 | Hugging Face |
| GPT-4.1 (referencia cerrada) | No disponible | No disponible | 0,6328 (1 semilla) | Propietaria | API OpenAI |

La comparación con GPT-4.1 no es directa: la referencia usa una sola semilla y una evaluación con clave, mientras que este modelo se mide con tres semillas y evaluación sin clave. El autor señala que la diferencia está dentro de una desviación estándar por semilla.

## Limitaciones y advertencias

- Especialización muy estrecha: el modelo está entrenado para localización de cómics de coreano, chino y japonés a inglés; su rendimiento fuera de esa tarea no está caracterizado y la capacidad general medida (1,0000 en 24 escenas) no garantiza un comportamiento correcto en dominios ajenos.
- Cobertura de efectos de sonido limitada: 21,96% en held-out frente al 27,28% de GPT-4.1; el autor dedicó la iteración DPO-2 precisamente a cubrir esta carencia.
- Consistencia de glosario (61,72%) y ajuste de bocadillo (64,56%) por debajo de GPT-4.1, lo que implica que una fracción relevante de traducciones requerirá revisión humana.
- chrF++ de 33,66 frente a 35,96 de GPT-4.1: la calidad de traducción medida es inferior a la referencia cerrada.
- Riesgo de alucinación no cuantificado en la información disponible; la tasa de JSON válido del 87,41% implica que aproximadamente una de cada ocho salidas no es parseable directamente y necesita validación o reintento.
- Dependencia de herramientas externas: el comportamiento correcto asume la disponibilidad de las cuatro herramientas deterministas; sin ellas, el agente no puede completar su flujo.
- Sesgos lingüísticos y culturales no evaluados; la información proporcionada no incluye análisis de sesgo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se documentan garantías ni soporte del autor.
- El modelo es el checkpoint juzgado de una competición; las rondas 5 y 6 posteriores alcanzaron 0,6335 y 0,6375 respectivamente, esta última con una ganancia dentro del ruido estadístico, por lo que no hay evidencia de que exista una versión claramente superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sinanxv/comicloc-qwen3-4b-r4-champion
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Campeón de la ronda 2: https://huggingface.co/Sinanxv/comicloc-qwen3-4b
- Dataset comicloc-scenes: https://huggingface.co/datasets/Sinanxv/comicloc-scenes
- Dataset comicloc-sft-v4: https://huggingface.co/datasets/Sinanxv/comicloc-sft-v4
- Dataset comicloc-rest-em-v4-det: https://huggingface.co/datasets/Sinanxv/comicloc-rest-em-v4-det
- Dataset comicloc-rest-em-v4-wc: https://huggingface.co/datasets/Sinanxv/comicloc-rest-em-v4-wc
- Dataset comicloc-dpo-v4-wc: https://huggingface.co/datasets/Sinanxv/comicloc-dpo-v4-wc
- Dataset comicloc-dpo-v4-iter2-wc: https://huggingface.co/datasets/Sinanxv/comicloc-dpo-v4-iter2-wc
- Dataset comicloc-dpo-v5-sonnet-sfx-wc (ronda 5): https://huggingface.co/datasets/Sinanxv/comicloc-dpo-v5-sonnet-sfx-wc
- Dataset comicloc-dpo-v6-tightfit-wc (ronda 6): https://huggingface.co/datasets/Sinanxv/comicloc-dpo-v6-tightfit-wc
