# YashDT/ministral-3b-toolrl-sft-grpo-seed1

## Resumen

Ministral 3 3B tool calling: SFT then GRPO, seed 1 es un adaptador LoRA para el modelo mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por YashDT y entrenado específicamente para tool calling y function calling. Forma parte de un estudio comparativo entre ajuste supervisado (SFT) y optimización por preferencias con GRPO aplicados a la misma tarea, y este repositorio concreto corresponde a la rama que combina ambas fases (SFT seguido de GRPO) con la semilla 1.

El modelo base es un transformer de 3.000 millones de parámetros de la familia Ministral de Mistral AI, en su revisión ef287ce y en precisión BF16. El adaptador no modifica los pesos del modelo base: se apila sobre él mediante PEFT, con rango LoRA 32, alpha 64, dropout 0,05 y proyecciones de atención y MLP entrenables. El conjunto de entrenamiento es la mezcla de ToolRL (ToolACE, xLAM y Hammer), con 3.276 filas y 819 pasos de entrenamiento.

Su relevancia es doble: por un lado, ofrece un adaptador ligero (0,2 GB) que mejora la capacidad de invocación de herramientas de un modelo de 3B desplegable en hardware modesto; por otro, documenta de forma reproducible (código, curvas de entrenamiento y ficheros de evaluación) el efecto de SFT frente a GRPO en una tarea concreta, lo que resulta útil para investigadores que quieran replicar o extender el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral3ForConditionalGeneration; rango 32, alpha 64, dropout 0,05, proyecciones de atencion y MLP |
| Parametros totales | Adaptador LoRA sobre un modelo base de 3.000 millones de parametros (tamano del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y publica en BF16; el base admite las cuantizaciones habituales de Mistral, no documentadas aqui) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-3B-Instruct-2512-BF16, un transformer decoder-only de 3B parámetros. El entrenamiento LoRA congela los pesos del base y entrena matrices de bajo rango en las proyecciones de atención y MLP, con rango 32, alpha 64 y dropout 0,05 en BF16. La rama aquí publicada parte del adaptador resultante de la fase SFT (results/sft_seed1/adapter) y continúa con GRPO; el repositorio subido apila ambos LoRA, de modo que el adaptador final incorpora el efecto acumulado de las dos fases.

La fase de RL utiliza una recompensa de tipo fine_grained al estilo ToolRL, que combina formato y corrección de la llamada a herramienta. El conjunto de datos son 3.276 filas de la mezcla ToolRL (ToolACE, xLAM y Hammer) y el entrenamiento consta de 819 pasos. La innovación principal no está en la arquitectura, sino en la metodología: un experimento controlado y reproducible (código, curvas en W&B y ficheros de evaluación en el repositorio) que compara SFT puro frente a SFT+GRPO para tool calling en un modelo pequeño, con semillas separadas para estimar la varianza.

## Capacidades

- Generación de llamadas a herramientas en el formato nativo del modelo: `[TOOL_CALLS]name[ARGS]{...}`.
- Function calling con argumentos estructurados en JSON.
- Interpretación de esquemas de herramientas y selección de la función adecuada a partir de la consulta del usuario.
- Razonamiento de varios pasos orientado a la resolución de tareas con herramientas (entrenado con recompensa de corrección, no solo de formato).
- Generación de texto general y seguimiento de instrucciones heredados del modelo base Instruct.
- Capacidades multilingües: no documentadas en la información disponible para este adaptador.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Agentes de atención al cliente con acceso a APIs internas: el adaptador mejora la selección de función y el formateo de argumentos, por lo que puede enrutar consultas a operaciones como consulta de pedidos o gestión de incidencias con menor tasa de errores de sintaxis.
- Automatización de tareas de back-office: invocación de herramientas de consulta y actualización de bases de datos a partir de instrucciones en lenguaje natural, aprovechando el formato nativo de tool calls para integrarse en orquestadores existentes.
- Asistentes de desarrollo integrados en IDE: llamadas a funciones de búsqueda de código, ejecución de tests o consulta de documentación, con salida JSON parseable directamente por el plugin.
- Pipelines de CI/CD con agentes: el modelo puede decidir qué herramienta de build, despliegue o monitorización invocar según el estado del pipeline, y el adaptador ligero permite desplegarlo en infraestructura modesta junto al runner.
- Investigación en RL para agentes: al ser un experimento reproducible con SFT y GRPO separados por semillas, sirve como línea base para estudiar recompensas de tool calling en modelos de 3B.
- Prototipado rápido en hardware de consumo: el adaptador de 0,2 GB se carga sobre el base en BF16 o cuantizado, lo que permite validar flujos de function calling en una estación de trabajo antes de escalar a modelos mayores.
- Enrutamiento de consultas en sistemas RAG con herramientas: el modelo decide si responde con conocimiento propio o invoca un buscador o base vectorial, reduciendo alucinaciones en dominios acotados.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta ejecución concreta (una sola semilla, decodificación greedy, precisión en %):

| Benchmark | Resultado |
|---|---|
| Validación local, exact match (363 elementos) | 80,17 |
| API-Bank, estricto (597 elementos) | 73,53 |
| API-Bank, valores normalizados | 74,71 |
| BFCL v4 single-turn, agrupado (3.641 elementos) | 77,40 |
| BFCL Non-Live AST | 83,71 |
| BFCL Live | 73,87 |

No se han publicado en la información disponible resultados comparativos frente a otros adaptadores o modelos en estos mismos benchmarks, ni intervalos de confianza entre semillas.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- En cuantización de 8 bits el base baja a unos 3-4 GB; en 4 bits, a unos 2 GB, lo que permite ejecutarlo en GPUs de consumo con 8 GB o más.
- GPU recomendadas: RTX 4090, RTX 3090, A10, L4 o A100 para mayor throughput; en GPUs de 8 GB (RTX 3060 Ti, RTX 4060 Ti) es viable con cuantización de 4 bits.
- Despliegue: transformers + PEFT (ruta oficial de la model card), con fusión del adaptador en el base para usar vLLM, TGI o llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral 3B + LoRA SFT+GRPO) | 3B (base) + LoRA | No disponible | Tool calling especializado | Apache 2.0 | Hugging Face, 14 descargas |
| Ministral-3-3B-Instruct-2512 (base) | 3B | No disponible | Instruct general | Apache 2.0 (según base) | Hugging Face, Mistral AI |
| Otros adaptadores del mismo estudio (SFT puro, GRPO puro, otras semillas) | 3B (base) + LoRA | No disponible | Tool calling, distintas fases | Apache 2.0 | Repositorio del autor |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los resultados proceden de una única semilla de entrenamiento; no hay estimación de varianza ni intervalos de confianza, por lo que las diferencias frente a otras ramas del estudio deben interpretarse con cautela.
- El adaptador está especializado en tool calling; su uso como modelo conversacional general puede degradar el rendimiento respecto al base Instruct sin adaptar.
- El entrenamiento se limita a 3.276 filas de la mezcla ToolRL, lo que puede producir sobreajuste a los formatos y dominios de ToolACE, xLAM y Hammer y peor generalización a esquemas de herramientas muy distintos.
- Riesgo de alucinación en nombres de funciones o argumentos cuando la herramienta solicitada no está en el contexto; se recomienda validación estricta del JSON de salida en producción.
- Idiomas soportados no documentados; el comportamiento multilingüe de este adaptador no está verificado.
- La licencia Apache 2.0 del adaptador no exime de comprobar las condiciones del modelo base y de los datasets de entrenamiento utilizados.
- El repositorio tiene un uso muy bajo (14 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de validación independiente.
- Para producción se recomienda fijar la revisión del base (ef287ce) y fusionar el adaptador antes de servir con vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-sft-grpo-seed1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Código y resultados: https://github.com/YashDThapliyal/ministral-toolrl
- Artículo del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe de entrenamiento en W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
