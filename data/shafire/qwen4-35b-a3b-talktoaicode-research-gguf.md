# shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF

## Resumen

Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF es un fine-tune experimental de tipo LoRA, publicado por el usuario shafire, sobre el modelo cuantizado AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. Se distribuye como un único archivo GGUF de 31,34 GB que ya incorpora los pesos del ajuste, por lo que no requiere adaptador externo. Está orientado a generación de texto local y a flujos de trabajo con TalkToAI Code y Agent Zero, con instrucciones de uso de herramientas embebidas en la plantilla de chat.

El ajuste es muy acotado: 860.160 parámetros entrenados con LoRA de rango 4 y alpha 8, sobre 361 ejemplos del currículo de investigación OpenZero, con longitud máxima de secuencia de 512 y una única época. La validación se limita a 12 ejemplos retenidos, donde la log-verosimilitud negativa media de tokens de asistente baja de 2,923 a 1,706 frente al modelo base. Los parámetros de pesos completos declarados en los metadatos del Hub son 56.376.690.560.

Su relevancia actual es la de un caso de estudio reproducible sobre cuándo un modelo local debe dejar de invocar herramientas: el autor publica un paper con una evaluación pareada de 36 casos, en la que esta versión superó 19 casos en Windows y 18 en Kaggle, frente a 28 y 27 de la versión v2. La licencia es Apache 2.0 y la arquitectura y el contexto del modelo original Qwen4 no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de Qwen4; detalles de arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 860.160 parametros entrenados en el LoRA |
| Parametros activos | no disponible (el nombre del modelo sugiere 3B activos de 35B, sin confirmacion en la informacion disponible) |
| Longitud de contexto | no disponible (longitud maxima de secuencia durante el entrenamiento: 512) |
| Tipos de cuantizacion | GGUF cuantizado (origen AD-IQ3_S en el modelo base); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico fusionado, 31,34 GB) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo origen (transformer, mezcla de expertos, atención lineal, etc.): solo indica que se carga con un runtime llama.cpp compatible con Qwen4 y que el archivo GGUF es un merge. El nombre «Qwen4-35B-A3B» apunta a un diseño de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, pero la información disponible no lo confirma.

El procedimiento de entrenamiento está descrito con detalle inusual para un fine-tune comunitario: se partió de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, revisión 95e7771c7eddf10c46201b6f425bf03d353b175c, en cuantización AD-IQ3_S, es decir, pesos ya cuantizados antes del ajuste. Se entrenó un LoRA de rango 4 con alpha 8 y tasa de aprendizaje 0,0001 durante una época sobre 361 ejemplos del currículo OpenZero original (tras un piloto de dos pasos), con secuencia máxima de 512. Los cambios aprendidos se fusionaron en el GGUF. No se mencionan RLHF, DPO ni otra fase de alineamiento posterior, y la evaluación adicional se limita a una prueba de humo con el servidor local compatible con Qwen y 12 ejemplos de validación retenidos.

## Capacidades

- Generación de texto conversacional en local mediante llama.cpp.
- Conducción de flujos con herramientas: la plantilla de chat conserva las instrucciones de TalkToAI / Agent Zero, aunque las herramientas las debe proporcionar la aplicación anfitriona.
- Decisión sobre asignación de llamadas a herramientas: el paper adjunto separa elección de herramienta, uso de los datos devueltos y respuesta directa, y evalúa cuándo conviene cerrar el bucle de invocaciones.
- Respuestas directas sin pasar por el bucle de herramientas, según los resultados de la evaluación pareada de 36 casos.
- Modo experimental con «guía de inspiración cuántica» declarado en la model card, sin ejecución en hardware cuántico ni ventaja cuántica verificada.
- Capacidades de código, matemáticas, visión, audio y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Agentes locales con Agent Zero: el modelo hereda las instrucciones de Agent Zero en su plantilla de chat y puede ejecutarse como cerebro de un agente en una máquina con 32 GB de memoria, decidiendo cuándo invocar herramientas y cuándo responder directamente.
- Asistente de TalkToAI Code: la identidad de la model card apunta a este uso, con el GGUF cargado a través del código de proveedor de TalkToAI, que ya se validó en una prueba de humo de respuesta corta.
- Investigación replicable sobre política de herramientas: el repositorio incluye el paper y los artefactos para reproducir las puntuaciones de la suite pareada de 36 casos, por lo que sirve como línea base en estudios sobre cuándo detener las llamadas a herramientas.
- Experimentación con despliegue offline y redes limitadas: la distribución por BitTorrent, con semilla web fijada al release y ficha en Academic Torrents, facilita descargar 31,34 GB sin depender del ancho de banda de Hugging Face.
- Evaluación comparativa de fine-tunes LoRA mínimos: con 860.160 parámetros entrenados y una métrica de log-verosimilitud negativa de 2,923 a 1,706, es un ejemplo de cómo cuantificar un ajuste minúsculo antes de fusionarlo.
- Prototipado de servidores locales compatibles con OpenAI: la etiqueta endpoints_compatible indica que el modelo puede servirse en un runtime llama.cpp que exponga una API compatible.
- Pruebas de control de alucinación en currículos sintéticos: el currículo contiene material sintético que puede incluir errores, lo que lo hace útil como caso de estudio de propagación de errores en datos de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Log-verosimilitud negativa media (tokens de asistente, 12 ejemplos retenidos) | 2,923 base frente a 1,706 este modelo |
| Suite pareada de 36 casos, Windows | 19 casos superados |
| Suite pareada de 36 casos, Kaggle | 18 casos superados |
| Suite pareada de 36 casos, v2 (referencia en el mismo paper) | 28 en Windows y 27 en Kaggle |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 31,34 GB solo para el archivo GGUF.
- VRAM y memoria estimadas: no disponibles en la información proporcionada; la model card solo indica que 31,3 GB exige almacenamiento y memoria considerables.
- GPU recomendadas: no disponibles. Un único archivo GGUF cuantizado de ese tamaño requiere, por volumen de pesos, más memoria unificada o VRAM que la que ofrece una GPU de consumo de 24 GB estándar, salvo reparto entre memoria de sistema y VRAM.
- Cabe en GPU de consumo: no disponible; no hay confirmación de ejecución en tarjetas concretas en la información proporcionada.
- Despliegue: runtime llama.cpp compatible con Qwen4; la prueba de humo se hizo con un servidor local compatible con Qwen que devolvió una respuesta corta al código de proveedor de TalkToAI. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Resultado suite 36 casos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF (este) | 56.376.690.560 | no disponible | 19 (Windows) / 18 (Kaggle) | Apache 2.0 | GGUF en Hugging Face, 28.177 descargas |
| Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF | no disponible | no disponible | 28 (Windows) / 27 (Kaggle) | no disponible | repositorio propio en Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | no disponible | no disponible | no disponible como puntuación de la suite; NLL 2,923 | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Modelo experimental: el autor recomienda revisar las salidas, el código generado y las acciones de herramientas antes de usarlos.
- El ajuste se entrenó con 361 ejemplos sintéticos sobre una ventana de 512 tokens, lo que limita el alcance real de lo aprendido a ese dominio y a esa longitud.
- La validación declarada se basa en 12 ejemplos retenidos y una prueba de humo de una respuesta; no acredita mejoras generales de calidad, fiabilidad ni velocidad. La partición de evaluación congelada, separada, no se ha evaluado.
- Riesgo de alucinación: el propio currículo puede contener errores procedentes de datos sintéticos, según la model card.
- La base es un modelo cuantizado en AD-IQ3_S antes del ajuste, lo que introduce pérdida de precisión previa al entrenamiento y hace la cuantificación un factor adicional de variación.
- El modelo base pertenece a la familia «Uncensored»; no hay análisis de sesgos ni de seguridad en la información proporcionada.
- La guía de inspiración cuántica es experimental y no implica hardware cuántico ni ventaja cuántica verificada.
- Las herramientas no están integradas en el modelo: requieren una aplicación anfitriona.
- Proyecto independiente desarrollado con investigación de talktoai.org y conversaciones académicas con personal de la Universidad de Nottingham, sin respaldo oficial de esa institución.
- Licencia Apache 2.0 declarada, pero los idiomas soportados y las condiciones heredadas del modelo base no están documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF
- Repositorio de la versión v2: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Archivo GGUF: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF/resolve/5af6b1f5f87171b8709eb0854c038deb17b251ba/Qwen4-TALKTOAICODE-Research-Merged.gguf
- Torrent: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF/resolve/main/Qwen4-TALKTOAICODE-Research-Merged.gguf.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF/raw/main/Qwen4-TALKTOAICODE-Research-Merged.magnet.txt
- Academic Torrents: https://academictorrents.com/details/3ce22dd8667c7b33f1253709c55e9356f1a62012
- Paper (PDF): https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF/resolve/main/talktoai-qwen4-paired-evaluation-1.0.pdf
- Paper en GitHub: https://github.com/ResearchForumOnline/research/blob/main/papers/talktoai-qwen4-paired-evaluation-1.0.md
- Artefactos de reproducción: https://github.com/ResearchForumOnline/research/tree/main/artifacts/talktoai-qwen4-paired-evaluation-1.0
- Currículo OpenZero: https://github.com/ResearchForumOnline/research-datasets/blob/main/cards/openzero-original-research-v1.md
