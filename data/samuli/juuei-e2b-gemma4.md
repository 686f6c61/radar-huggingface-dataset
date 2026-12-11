# samuli/juuei-E2B-gemma4

## Resumen
juuei-E2B-gemma4 es un modelo de decisión ("system one") para finlandés, desarrollado por el usuario samuli y publicado en Hugging Face. No genera texto: recibe un estado (un caso, un documento, un registro) junto con una o varias preguntas tipadas (`choice`, `noul` y `score`) y, en un único forward pass, devuelve una probabilidad calibrada para cada opción. Está afinado a partir de Strands Decider E2B v2, que a su vez deriva de google/gemma-4-E2B-it.

El modelo resuelve un problema concreto: la clasificación y puntuación de decisiones administrativas finlandesas con probabilidades calibradas y baja latencia, evitando la generación autoregresiva de un LLM. Se entrenó sobre decisiones tipadas de acceso abierto: resoluciones de autoridades y juntas de apelación, recomendaciones de organismos de reclamación, concesiones de subvenciones y permisos, y tareas de habilidad finlandesas.

Técnicamente es un Gemma 4 de 2.3B parámetros efectivos (5.1B contando embeddings) con un cabezal de decisión y una atención propias, servido exclusivamente por el runtime strands-decider. Su relevancia actual radica en el formato compartido de "decision models" propuesto en Hugging Face, con endpoint `POST /v1/systemone`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con cabezal de decisión y atención específicos (runtime strands-decider) |
| Parametros totales | 5.123.178.051 (5,1B con embeddings) |
| Parametros activos | 2,3B efectivos |
| Longitud de contexto | 8.192 tokens por pregunta (estado y pregunta juntos); el modelo base admite 32.768, pero este se entrenó y validó hasta 8.192 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el runtime soporta CPU en fp32 y GPU en bf16) |
| Idiomas soportados | Finés (entrenamiento y evaluación); otros idiomas no medidos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10,3 GB en bf16) |

## Arquitectura y entrenamiento
El modelo parte de Strands Decider E2B v2, un fine-tune de google/gemma-4-E2B-it. Sobre esa base se añaden un cabezal de decisión y una atención propias que permiten leer una distribución de probabilidad sobre opciones dadas en un solo forward pass, sin decodificación de texto. Por eso checkpoints genéricos como vLLM, llama.cpp (GGUF) o `transformers serve` no lo soportan: lo interpretarían como un Gemma 4 plano y perderían el readout de decisión y la atención específica.

El ajuste fino se realizó sobre decisiones tipadas finlandesas de acceso abierto: resoluciones de autoridades y juntas de apelación, recomendaciones de organismos de reclamación, decisiones de subvenciones y permisos, y tareas de habilidad finlandesas (lectura, clasificación, relevancia). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades
- Clasificación con elección entre 2 y 255 opciones (`choice`), devolviendo probabilidad calibrada por opción y un valor de confianza.
- Preguntas de sí/no (`noul`) con probabilidad asociada.
- Puntuación en escala ordenada de 2 a 10 niveles (`score`).
- Respuesta en un único forward pass, sin generación de texto, lo que reduce latencia frente a un LLM.
- Probabilidades calibradas, aptas para umbrales y revisión humana.
- Procesamiento de estados de hasta 8.192 tokens por pregunta; las peticiones más largas se rechazan.
- Capacidades multilingües: solo finlandés medido; otros idiomas no evaluados.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes: es un modelo de decisión, no un agente.

## Casos de uso
- Triaje de resoluciones administrativas: enviar el texto de una resolución como estado y preguntar por el área competente (`choice`) y si constituye un procedimiento concreto (`noul`), aprovechando el contexto de 8.192 tokens.
- Enrutado de reclamaciones y quejas: clasificar cada reclamación entrante hacia el organismo o unidad correspondiente con probabilidades calibradas para derivar los casos de baja confianza a revisión humana.
- Puntuación de relevancia documental: usar preguntas `score` de 2 a 10 niveles para priorizar expedientes o documentos según su relevancia para un trámite.
- Concesión de subvenciones y permisos: evaluar solicitudes con preguntas tipadas (por ejemplo, si cumple un criterio) y usar la probabilidad como señal previa a la decisión del funcionario.
- Control de calidad y auditoría: comprobar de forma masiva si decisiones ya tomadas cumplen criterios definidos, con un coste por inferencia bajo al no generar texto.
- Extracción de señales para pipelines de datos: integrar el endpoint `POST /v1/systemone` en procesos ETL para etiquetar lotes de documentos finlandeses con categorías y niveles ordenados.
- Experimentación local: servir el modelo con `strands-decider serve` en una GPU o CPU para prototipar flujos de decisión antes de desplegarlos.

## Benchmarks y rendimiento
| Metrica | juuei-E2B-gemma4 | Modelo base (Strands Decider E2B v2) |
|---|---|---|
| Exactitud macro en casos retenidos de tipos entrenados | 0,653 | 0,559 |
| Exactitud macro en tipos nunca entrenados | 0,632 | 0,611 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware
- VRAM estimada: los pesos en bf16 ocupan 10,3 GB, por lo que se necesita algo más de 10 GB de VRAM en GPU para inferencia en bf16; en CPU se ejecuta en fp32 con `--device cpu`.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, encaja en GPUs con al menos 12-16 GB de VRAM (por ejemplo, RTX 4090 o A100/H100 para mayor throughput).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 12 GB o más de VRAM, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: únicamente el runtime strands-decider (CLI, Python y servidor HTTP en `POST /v1/systemone`). vLLM, llama.cpp (GGUF) y `transformers serve` no soportan este checkpoint a fecha de diciembre de 2026.
- Latencia y throughput: no disponibles de forma agregada; la model card indica que el servidor devuelve `latency_ms` por petición y que las cifras difieren ligeramente entre CPU en fp32 y GPU en bf16.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| juuei-E2B-gemma4 | 5,1B totales (2,3B efectivos) | 8.192 tokens | Decisión tipada en finlandés | Apache 2.0 | Runtime strands-decider |
| juuei-0.8B-d3-lite | no disponible | no disponible | Decisión tipada en finlandés | no disponible | vLLM y llama.cpp; menos preciso |
| Strands Decider E2B v2 | 5,1B totales (2,3B efectivos) | no disponible | Decisión tipada | no disponible | Runtime strands-decider |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias
- Solo se ha entrenado y evaluado en finlandés; el rendimiento en otros idiomas no está medido.
- El límite de entrada es de 8.192 tokens por pregunta; las peticiones más largas se rechazan, aunque el modelo base admita 32.768.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso, por lo que no sirve como sustituto de un LLM conversacional.
- El servidor HTTP de strands-decider se enlaza a 127.0.0.1 y no tiene autenticación; debe usarse solo para experimentos locales.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de un modelo de clasificación, el riesgo se traslada a probabilidades mal calibradas en dominios alejados del entrenamiento.
- La exactitud macro en tipos de decisión no entrenados (0,632) es solo ligeramente superior a la del base (0,611), lo que limita su generalización a nuevas categorías.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones de los datos de entrenamiento originales, no detalladas.
- Dependencia de un runtime específico: la falta de soporte en vLLM, llama.cpp y transformers complica su integración en infraestructuras estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/samuli/juuei-E2B-gemma4
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-E2B-gemma4-v2-2611
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Modelo hermano ligero: https://huggingface.co/samuli/juuei-0.8B-d3-lite
- Runtime strands-decider: https://github.com/strands-labs/strands-decider
- Blog sobre decision models en Hugging Face: https://huggingface.co/blog/decision
