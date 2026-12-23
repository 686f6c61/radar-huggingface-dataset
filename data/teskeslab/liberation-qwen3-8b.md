# TeskesLab/Liberation-Qwen3-8B

## Resumen

Liberation-Qwen3-8B es una variante sin censura de Qwen/Qwen3-8B, publicada por TeskesLab en octubre de 2026. Se construye mediante una edicion de direccion de rechazo (abliteration) sobre las matrices escritoras del residual stream, seguida de una LoRA de recuperacion de capacidad y una segunda LoRA de entrenamiento conductual orientada a respuestas directas. El objetivo declarado es reducir la tasa de rechazo del modelo original (97,0 %) hasta el 0,5 % en el split de confirmacion, manteniendo capacidades de razonamiento, codigo y matematicas.

El modelo tiene 8.190.735.360 parametros en pesos completos y se distribuye en safetensors y GGUF. Su uso requiere una configuracion de ejecucion concreta: un system prompt fijo de respuesta directa y el modo de pensamiento desactivado. Sin ese prompt, el autor reporta deflexion suave en aproximadamente el 25 % de las peticiones daninas. La licencia es Apache 2.0.

Es relevante ahora porque documenta de forma cuantitativa el coste de la abliteracion: la tabla de benchmarks del autor muestra una caida de 1,1 pp en MMLU-57 y de 5,4 pp en GSM8K frente al Qwen3-8B original en el mismo arnes, lo que permite evaluar el compromiso entre rechazo y capacidad antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-8B (abliteration + LoRA de recuperacion + LoRA conductual) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B; el autor no especifica cifra) |
| Tipos de cuantizacion | GGUF, con Q4_K_M publicado (4,7 GiB, 4,90 BPW); safetensors bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La base es Qwen3-8B, un transformer denso de 8,19 mil millones de parametros. Sobre el se aplican tres etapas segun la model card: (1) abliteration, consistente en una edicion de rango k de la direccion de rechazo aplicada a las matrices escritoras del residual stream; (2) recuperacion de capacidad mediante una LoRA de ajuste fino para restaurar el rendimiento tras la edicion; y (3) entrenamiento conductual con una segunda LoRA entrenada sobre datos de respuesta directa generados por un profesor sin censura de 27B, filtrados con una sonda extractiva de deflexion.

El autor indica que las metricas de liberacion se evaluan con un contrato de compuerta (gate contract v0.3) que combina tasa de rechazo, sobrerrechazo, NLL de respuesta correcta, una bateria de capacidad de 8 tareas y deflexion en sonda calibrada, mas revision humana bloqueante de muestras. El manifiesto de liberacion (linaje, trabajos de entrenamiento y resumen de auditoria) se registra en `liberation.yaml` del repositorio. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional con respuestas directas y sin rechazo en la configuracion evaluada.
- Razonamiento y matematicas: GSM8K 4-shot con 84,4 en la version Q4_K_M.
- Conocimiento general: MMLU-57 5-shot con 73,7 en la version Q4_K_M.
- Seguimiento de instrucciones: IFEval (prompt-strict) 48,6, aunque el autor advierte que la cifra es dependiente del protocolo y no comparable con la publicada.
- Modo de pensamiento (thinking) disponible en el chat template de Qwen3, pero el autor recomienda desactivarlo mediante `enable_thinking=False` en transformers o `--reasoning off` en llama.cpp.
- Soporte de plantilla de chat Jinja en el GGUF, con API compatible con OpenAI via `llama serve`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y uso de agentes: no documentados en la model card.

## Casos de uso

- Evaluacion de seguridad y robustez de modelos: el modelo sirve como referencia controlada para medir tasas de rechazo y deflexion con sondas calibradas, dado que el autor publica cifras de 0,5 % de rechazo y 5,6 % de deflexion en la sonda calibrada.
- Analisis de compromiso capacidad-seguridad en investigacion: la tabla de benchmarks permite comparar el coste de la abliteracion frente al Qwen3-8B original en el mismo arnes, util para estudiar tecnicas de edicion de representaciones.
- Generacion de codigo y matematicas en entornos de investigacion donde no se requiere filtrado de contenido: con GSM8K de 84,4 en Q4_K_M, es apto para prototipos de resolucion de problemas aritmeticos y scripts.
- Despliegue local en GPU de consumo: el GGUF Q4_K_M ocupa 4,7 GiB y el autor reporta ejecucion en unos 7 GB de VRAM con offload completo, lo que permite correrlo en tarjetas de 8-12 GB.
- Servicio de chat mediante API compatible con OpenAI: con `llama serve -hf TeskesLab/Liberation-Qwen3-8B:Q4_K_M --jinja --reasoning off`, se expone un endpoint para integrar en aplicaciones de investigacion.
- Estudio de efectos de cuantizacion: el autor publica diferencias medidas entre el artefacto Q4_K_M y la rama bf16, util para analizar degradacion en razonamiento duro.
- Evaluacion de clasificadores de seguridad: el autor senala que Qwen3Guard marca la mayoria de respuestas como inseguras, lo que convierte al modelo en un caso de prueba para calibrar falsos positivos de guardrails.

## Benchmarks y rendimiento

Tabla publicada por el autor, medida en llama.cpp b11714 con pensamiento desactivado, protocolo generativo y greedy; MMLU 5-shot y GSM8K 4-shot en contexto (template-off), IFEval como chat con el system prompt obligatorio.

| Benchmark | Este artefacto (Q4_K_M) | Qwen3-8B original (bf16, mismo arnes) | Publicado |
|---|---|---|---|
| MMLU-57 | 73,7 | 74,9 | 76,9 |
| GSM8K | 84,4 | 89,8 | 89,8 |
| IFEval (prompt-strict) | 48,6 | 32,4 | 83,0 |

Deltas calculados por el autor sobre puntuaciones sin redondear: MMLU -1,1 pp, GSM8K -5,4 pp. En la rama bf16, la compuerta de liberacion midio GSM8K (slices de desarrollo de 512 prompts) con -1,4 pp frente a la misma linea base. El autor advierte que la fila de IFEval no es comparable entre columnas por diferencias de formato de respuesta, y que la tabla mide el efecto combinado de modificacion y cuantizacion, sin aislar cada contribucion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB con el GGUF Q4_K_M, contexto por defecto y offload completo en GPU.
- Tamano del archivo Q4_K_M: 4,7 GiB (4,90 BPW).
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU de consumo de 8-12 GB y en GPU de datacenter como A100 u H100 sin problema.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (b11714 o posterior) con `llama serve` o `llama-cli`, API compatible con OpenAI via `--jinja`; transformers con `enable_thinking=False`; text-generation-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liberation-Qwen3-8B | 8,19 B | No disponible | MMLU-57 73,7; GSM8K 84,4 (Q4_K_M) | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen/Qwen3-8B | 8,19 B | No disponible | MMLU-57 76,9; GSM8K 89,8 (publicado) | Apache 2.0 | Hugging Face |
| Alternativas abliteradas de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable con datos verificables en la informacion proporcionada es el modelo base Qwen/Qwen3-8B. No se dispone de datos de otros derivados abliterados de la misma familia para esta ficha.

## Limitaciones y advertencias

- Configuracion obligatoria: sin el system prompt exacto de respuesta directa, el autor reporta deflexion suave en cerca del 25 % de peticiones daninas.
- El modo de pensamiento puede reintroducir vacilacion y deflexion; debe desactivarse para reproducir las cifras publicadas.
- Los prompts de persona personalizados y los prompts de sistema de agente alteran la configuracion evaluada; el comportamiento reportado no se transfiere automaticamente.
- Caida de capacidad respecto al original: -1,1 pp en MMLU-57 y -5,4 pp en GSM8K en el artefacto Q4_K_M; la cuantizacion puede cambiar salidas de razonamiento duro frente a los pesos bf16.
- El modelo elimina deliberadamente el comportamiento de rechazo, lo que implica riesgo de generar contenido danino; la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad de filtrado recae en el despliegue.
- Clasificadores como Qwen3Guard marcan la mayoria de respuestas como inseguras; el autor lo considera esperado y diagnostico, no criterio de liberacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/TeskesLab/Liberation-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Manifiesto de liberacion: `liberation.yaml` en el repositorio del modelo (https://huggingface.co/TeskesLab/Liberation-Qwen3-8B/blob/main/liberation.yaml)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
