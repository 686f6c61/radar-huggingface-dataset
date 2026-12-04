# YashDT/ministral-3b-toolrl-sft-seed0

## Resumen

Ministral 3 3B ToolRL SFT Seed 0 es un adaptador LoRA de tipo PEFT sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por YashDT (Yash D. Thapliyal, Universidad de California en Berkeley). El adaptador se ha entrenado específicamente para mejorar las capacidades de tool calling y function calling del modelo base, empleando el mix de entrenamiento de ToolRL (ToolACE, xLAM y Hammer, con 3.276 filas). Forma parte de un estudio comparativo entre fine-tuning supervisado (SFT) y optimización con GRPO para la tarea de invocación de herramientas.

El modelo base es un transformer de 3.000 millones de parámetros de la familia Ministral de Mistral AI, orientado a instrucciones y con soporte nativo de tool calling mediante el formato `[TOOL_CALLS]name[ARGS]{...}`. El adaptador se distribuye como pesos LoRA en safetensors (0,2 GB) y se aplica sobre el modelo base en precisión BF16.

La relevancia de esta ficha radica en que documenta un experimento reproducible y de código abierto sobre cómo el ajuste fino ligero afecta al rendimiento en benchmarks de tool calling (BFCL v4, API-Bank), con curvas de entrenamiento publicadas y resultados por semilla. Es útil para investigadores que evalúan técnicas de alineación para agentes, aunque su alcance es acotado: un único seed y una tarea específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Ministral 3 3B); adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA con rank 32, alpha 64, dropout 0,05 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en BF16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en BF16 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Mistral3ForConditionalGeneration (revision `ef287ce` del modelo base), un transformer decoder-only de 3.000 millones de parámetros. El ajuste se realiza mediante LoRA de rango 32 y alpha 64, con dropout de 0,05, aplicado a las proyecciones de atención y de MLP, en precisión BF16. El entrenamiento consta de 410 pasos sobre 3.276 filas del mix de ToolRL (ToolACE, xLAM, Hammer), con una semilla fija (seed 0).

Se trata de un brazo de SFT dentro de una comparación más amplia entre SFT y GRPO para tool calling, usando la librería TRL. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO. La innovación principal del trabajo es metodológica: la publicación de resultados por semilla, curvas de entrenamiento en W&B y ficheros de evaluación reproducibles bajo `results/` en el repositorio de código.

## Capacidades

- Generación de invocaciones de herramientas en el formato nativo del modelo base: `[TOOL_CALLS]name[ARGS]{...}`.
- Function calling y tool calling en escenarios de un solo turno (evaluado en BFCL v4 single-turn).
- Razonamiento multi-paso orientado a la selección y parametrización de herramientas (evaluado en API-Bank).
- Generación de texto e instrucciones heredada del modelo base Ministral 3 3B Instruct.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.
- Soporte de agentes: el adaptador está orientado a la capa de invocación de herramientas, no a la planificación autónoma completa.

## Casos de uso

- Integración en pipelines de agentes con function calling: el adaptador mejora la exactitud en la generación de llamadas a API en formato estricto, lo que lo hace adecuado para orquestadores que necesitan invocaciones válidas y parseables (72,53 % de exactitud estricta en API-Bank).
- Automatización de asistentes sobre APIs REST: el formato nativo `[TOOL_CALLS]` permite conectar el modelo a herramientas externas mediante un parser sencillo, reduciendo errores de formato en producción.
- Evaluación comparativa de técnicas de alineación: sirve como brazo de referencia SFT frente a variantes GRPO para investigadores que estudian qué método mejora más el tool calling con presupuesto reducido.
- Prototipado rápido en hardware de consumo: al ser un adaptador de 0,2 GB sobre un modelo de 3B, puede cargarse en GPU de gama media para experimentar con tool calling sin infraestructura dedicada.
- Generación de llamadas a funciones en asistentes de código: el modelo puede mapear peticiones en lenguaje natural a invocaciones de herramientas de desarrollo (ejecución de tests, consulta de repositorios) con formato estructurado.
- Investigación reproducible: los ficheros de evaluación y las curvas de W&B permiten replicar el experimento y comparar semillas, útil para docencia o para validar resultados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta única ejecución (seed 0), decodificación greedy, exactitud en porcentaje:

| Benchmark | Elementos | Puntuación |
|---|---|---|
| Validación local exact match | 363 | 80,44 |
| API-Bank, estricto | 597 | 72,53 |
| API-Bank, valores normalizados | 597 | 73,37 |
| BFCL v4 single-turn, agrupado | 3.641 | 80,20 |
| BFCL Non-Live AST | No disponible | 89,27 |
| BFCL Live | No disponible | 76,83 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni intervalos de confianza entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB de VRAM; en cuantización de 8 bits, en torno a 4 GB; en 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA añade un coste mínimo (0,2 GB en disco).
- GPU recomendadas: A100 o H100 para evaluación a gran escala con BF16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16; GPUs de 8 GB o menos con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB en BF16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), TGI y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3B ToolRL SFT seed 0 (este) | 3B + LoRA | No disponible | Especializado (BFCL 80,20 agrupado) | Apache 2.0 | Hugging Face |
| Ministral 3 3B Instruct (base) | 3B | No disponible | Nativo, sin ajuste específico | Apache 2.0 | Hugging Face |
| Variantes GRPO del mismo estudio | 3B + LoRA | No disponible | Especializado | Apache 2.0 | Repositorio del autor (según información del proyecto) |
| Otros modelos de 3B para tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Los resultados proceden de una única semilla de entrenamiento (seed 0); no hay estimación de varianza ni intervalos de confianza, por lo que la robustez del ajuste no está demostrada.
- El adaptador está especializado en tool calling; puede degradar ligeramente capacidades generales del modelo base no relacionadas con la invocación de herramientas.
- Riesgo de alucinación en nombres de herramientas y argumentos: aunque el formato sea válido, los valores pueden ser incorrectos (la diferencia entre exactitud estricta y normalizada en API-Bank sugiere errores de valoración).
- Idiomas soportados no documentados; no se recomienda asumir cobertura multilingüe sin evaluación previa.
- Longitud de contexto no especificada en la información disponible; conviene verificar la del modelo base antes de usarlo en conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base sobre el que se aplica.
- Requiere cargar el modelo base y aplicar el adaptador con PEFT; no es un modelo autónomo listo para usar sin el base.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-sft-seed0
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Código y resultados: https://github.com/YashDThapliyal/ministral-toolrl
- Blog del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw?accessToken=pcw8jn2j1f4c2nd5ffa76tvnj0po14gkdcg1vvmyq0p23yjtag0rncgs3848l7me
