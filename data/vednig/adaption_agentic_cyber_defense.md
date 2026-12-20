# vednig/adaption_agentic_cyber_defense

## Resumen

`vednig/adaption_agentic_cyber_defense` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario de Hugging Face `vednig` y ha sido generado con AutoScientist de Adaption Labs, una plataforma que automatiza el entrenamiento de adaptadores sobre modelos abiertos. El adaptador está orientado a tareas de defensa cibernética agéntica, aunque el dataset de entrenamiento declarado es de dominio mixto con predominio de tecnología (50%) y código (15%).

El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors, con librería `peft`. No es un modelo autónomo: requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador (o fusionarlo con `merge_and_unload()`). El entrenamiento se realizó en BF16 con pesos maestros en FP32, sin cuantización, y con rango LoRA 32 y alpha 64 sobre los módulos de proyección estándar del transformer.

Su relevancia es limitada pero ilustrativa: muestra el flujo típico de adaptación ligera de un modelo de 4B para un dominio concreto mediante LoRA, con hiperparámetros y distribución de datos documentados. No hay descargas ni likes registrados, ni benchmarks públicos más allá de una tasa de victoria del 34% frente al modelo base en el dominio "technology", lo que indica que el adaptador no supera de forma consistente al base en esa métrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador; el base es de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parámetros. La adaptación es un LoRA con rango 32, alpha 64 y dropout 0,05, aplicado a los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento fue SFT en formato chat, con 3 épocas, batch size máximo, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y `train_on_inputs` desactivado. Se realizaron 5 evaluaciones intermedias (`n_evals: 5`).

Los datos de entrenamiento consisten en 19.581 filas con la siguiente distribución por dominio: tecnología 50%, código 15%, gobernanza 10%, ciencia 7%, análisis y visualización de datos 5%, matemáticas 2%, how-to 2%, educación académica 2%, negocios corporativos 2% y redacción/edición/comunicación 2%. No se documenta el número total de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el método declarado es únicamente SFT. Los pesos entrenables se mantuvieron como maestros FP32 y se exportaron a FP32 sin cuantización, mientras que el entrenamiento se ejecutó en BF16 mixto.

## Capacidades

- Generación de texto en inglés heredada del modelo base Qwen3.5-4B.
- Adaptación específica a tareas de defensa cibernética agéntica, según el nombre y la intención declarada del adaptador.
- Soporte de conversaciones en formato chat (el entrenamiento usa `data_format: chat`).
- Razonamiento, código y matemáticas en la medida en que el modelo base los soporte; el adaptador no añade capacidades nuevas fuera de su dominio de ajuste.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Asistencia en triaje de alertas de seguridad: el adaptador puede generar resúmenes y clasificaciones preliminares de incidentes en inglés, aprovechando el ajuste sobre datos de tecnología y gobernanza; requiere validación humana por la ausencia de benchmarks sólidos.
- Generación de reglas y consultas de detección: dado el peso del dominio código (15%) y tecnología (50%), puede redactar consultas SIEM, expresiones regulares o reglas YARA como borrador inicial.
- Documentación de procedimientos de respuesta a incidentes: el adaptador puede producir runbooks y checklists en inglés a partir de descripciones de incidentes, útil como punto de partida para equipos SOC.
- Análisis de informes de vulnerabilidades: puede resumir avisos CVE y notas de parche, extrayendo impacto y mitigaciones, aunque la verificación factual debe ser obligatoria.
- Formación y concienciación: generación de escenarios de phishing y material didáctico en inglés para programas internos de seguridad, con revisión previa a su publicación.
- Prototipado de agentes de defensa: integrado en un pipeline con Qwen3.5-4B y herramientas externas, puede servir como componente de generación de texto en un agente de defensa, siempre que se añada validación y control de acciones.
- Evaluación comparativa de adaptadores LoRA: como ejemplo reproducible de configuración AutoScientist (hiperparámetros y distribución de datos documentados) para estudiar el efecto del ajuste ligero en dominios técnicos.

## Benchmarks y rendimiento

El autor publica una única métrica de tasa de victoria frente al modelo base en el conjunto de test de dominio:

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 34% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La tasa de victoria del 34% en tecnología indica que el adaptador pierde frente al base en aproximadamente dos de cada tres comparaciones en ese dominio, por lo que no hay evidencia de mejora consistente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB (estimación basada en el tamaño del base, no en datos del repositorio).
- GPU recomendadas: A100, H100 o L40S para servicio en producción; RTX 4090 o RTX 3090 para inferencia local en BF16; GPUs consumer de 8 GB o más con cuantización del base.
- Cabe en GPU consumer: sí, siempre que se cuantice el modelo base a 4 u 8 bits; el adaptador se fusiona tras cargar el base.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para inferencia más rápida), vLLM o TGI tras fusionar el adaptador en el base; llama.cpp u Ollama requieren convertir el modelo fusionado a GGUF, ya que el adaptador PEFT no se carga directamente en esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vednig/adaption_agentic_cyber_defense` | Adaptador LoRA sobre 4B | No disponible | Win rate 34% vs. base en tecnología; sin benchmarks estándar | other | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-4B` (base) | 4B | No disponible | Referencia del adaptador | Según el modelo base | Hugging Face |
| Adaptadores LoRA similares de 4B para dominios técnicos | Variable | Heredado del base | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única referencia directa es el modelo base Qwen3.5-4B, frente al cual el adaptador obtiene un 34% de victorias en el dominio tecnología.

## Limitaciones y advertencias

- El adaptador no supera al modelo base en el único benchmark publicado (34% de victorias en tecnología), lo que cuestiona su utilidad práctica frente a usar el base sin ajustar.
- Riesgo de alucinación: no hay evaluación de factualidad ni de seguridad; en un dominio de ciberseguridad, errores en procedimientos o reglas pueden tener consecuencias operativas.
- Sesgos conocidos: no documentados; el dataset de entrenamiento es mayoritariamente tecnológico y en inglés, lo que puede sesgar las respuestas hacia ese dominio.
- Limitación de idioma: solo inglés; no hay evidencia de rendimiento en castellano.
- Restricción de licencia: licencia "other" sin texto explícito en la información disponible; debe revisarse el repositorio antes de cualquier uso comercial.
- Requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador; no es desplegable de forma autónoma.
- No hay pipeline declarado, ni descargas, ni likes, ni evaluación externa; el modelo es un experimento reciente sin validación comunitaria.
- El adaptador se guarda en FP32, lo que aumenta el tamaño en disco respecto a una versión cuantizada, aunque sigue siendo pequeño (0,2 GB).

## Enlaces

- Hugging Face: https://huggingface.co/vednig/adaption_agentic_cyber_defense
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento (Adaption Labs): https://adaptionlabs.ai
