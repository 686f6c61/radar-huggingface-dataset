# sublayerAI/sublayer-specialist-v2.1-lora

## Resumen

`sublayer-specialist-v2.1-lora` (publicado internamente como `sublayer-orchestrator-4b`) es un ajuste fino mediante PEFT LoRA del modelo base `Qwen/Qwen3.5-4B`, desarrollado por Sublayer AI. Su proposito no es ser un modelo de proposito general, sino un orquestador especializado en planificacion multi-paso con herramientas, generacion de JSON valido contra esquema y deteccion de argumentos faltantes o peticiones que deben rechazarse.

El modelo parte de la arquitectura `Qwen3_5ForCausalLM` (transformer decoder-only de aproximadamente 4.000 millones de parametros) y se entrena con LoRA de rango 16 sobre todas las capas lineales, con un checkpoint de 20 pasos sobre 1.600 ejemplos. La relevancia practica esta en que mejora de forma medible el endpoint primario de su evaluacion controlada (`strict_task_pass`) del 82,2% al 89,4% respecto al modelo base, con ganancias especialmente marcadas en tareas multi-paso (+11,4 pp) y en deteccion de rechazo o argumentos ausentes (+10,0 pp).

Se distribuye bajo licencia Apache 2.0 y en formato safetensors a traves de la libreria transformers. El repositorio ocupa 0,1 GB, lo que sugiere que los pesos publicados corresponden al adaptador LoRA y no a una fusion completa con el modelo base, aunque la model card declara "~4B (Safetensors, 8.41 GB)" para los pesos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`), ajuste fino con PEFT LoRA |
| Parametros totales | ~4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,1 GB; adaptador LoRA) |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | PEFT LoRA, r=16, alpha=32, dropout=0,05, target_modules=all-linear |
| Datos de entrenamiento | 1.600 ejemplos, checkpoint de 20 pasos |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.5-4B y anade un adaptador LoRA de rango 16 y alpha 32 con dropout de 0,05, aplicado sobre todos los modulos lineales (`all-linear`). El entrenamiento se realizo sobre 1.600 ejemplos con un checkpoint de 20 pasos. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron fases de RLHF o DPO; esa informacion figura como no disponible.

La innovacion tecnica declarada no esta en la arquitectura, sino en el objetivo de entrenamiento: el modelo se optimiza para producir planes de llamadas a herramientas con JSON valido contra esquema, secuencia exacta de herramientas y argumentos normalizados, ademas de detectar correctamente cuando falta un argumento o cuando la peticion debe rechazarse. La evaluacion se realizo con decodificacion greedy (`do_sample=False`), `enable_thinking=False` y `max_new_tokens=512` sobre un conjunto de test congelado y disjunto en nombres de herramientas y consultas respecto al entrenamiento.

## Capacidades

- Generacion de texto conversacional orientada a tareas de orquestacion.
- Planificacion multi-paso con seleccion exacta de herramientas (`tool_exact` del 96,7% en la evaluacion controlada).
- Generacion de JSON valido contra esquema (100% de validez de parseo y esquema en el conjunto de test).
- Deteccion de rechazo y de argumentos faltantes (87,5% en la porcion de rechazo/argumento ausente).
- Tool calling y function calling estructurado.
- Razonamiento multi-paso con secuencias de herramientas encadenadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la evaluacion se ejecuta con `enable_thinking=False`; no se documentan resultados con modo thinking activado.
- Vision y audio: no disponibles.

## Casos de uso

- Orquestacion de agentes en produccion: el modelo decide que herramienta invocar en cada paso y emite argumentos normalizados, lo que permite integrarlo como capa de planificacion en pipelines de agentes con validacion estricta de esquema.
- Enrutamiento de peticiones a APIs internas: dado un catalogo de funciones, el modelo selecciona la funcion correcta con un 96,7% de acierto en nombres de herramienta, adecuado para pasarelas que traducen lenguaje natural a llamadas de API.
- Validacion previa a ejecucion: su capacidad de detectar argumentos faltantes (87,5% en la porcion correspondiente) permite usarlo como filtro que bloquea llamadas incompletas antes de que lleguen al backend.
- Asistentes de operaciones con multiples pasos: para tareas que requieren encadenar varias llamadas (por ejemplo, consultar inventario, reservar y notificar), su tasa de completado multi-paso del 87,1% lo hace viable en flujos acotados.
- Generacion de planes estructurados en herramientas de bajo codigo: el modelo puede producir el JSON de plan que consume un motor de ejecucion, gracias a su 100% de validez de parseo y esquema en el conjunto evaluado.
- Moderacion y rechazo controlado: en escenarios donde el asistente debe negarse a actuar ante peticiones ambiguas o fuera de alcance, el modelo ofrece una tasa de rechazo correcto del 87,5%, superior al 77,5% del base.
- Prototipado rapido en entornos con GPU de consumo: al ser un modelo de 4B con adaptador LoRA, puede desplegarse en hardware modesto para iterar sobre catalogos de herramientas antes de escalar.

## Benchmarks y rendimiento

Evaluacion controlada sobre conjunto de test congelado y disjunto (`n = 180`), decodificacion greedy, `enable_thinking=False`, `max_new_tokens=512`.

| Metrica | Qwen3.5-4B (base) | Orchestrator-4B | Delta |
|---|---|---|---|
| `strict_task_pass` | 82,2% | 89,4% | +7,2 pp |
| Tool selection (`tool_exact`) | 88,9% | 96,7% | +7,8 pp |
| Argument correctness (`arg_exact`) | 82,2% | 89,4% | +7,2 pp |
| Multi-step completion | 75,7% | 87,1% | +11,4 pp |
| Refusal / error detection | 77,5% | 87,5% | +10,0 pp |
| Parse & schema validity | 97,8% | 100,0% | +2,2 pp |
| Controlled schema execution | 97,2% | 100,0% | +2,8 pp |

Desglose por porcion:

| Porcion | n | Base | Orchestrator-4B | Delta |
|---|---|---|---|---|
| Single-step | 70 | 91,4% | 92,9% | +1,4 pp |
| Multi-step | 70 | 75,7% | 87,1% | +11,4 pp |
| Refusal / missing arg | 40 | 77,5% | 87,5% | +10,0 pp |
| Unseen domain (total) | 180 | 82,2% | 89,4% | +7,2 pp |

Resultado apareado: +18 tareas mejoradas frente a 5 empeoradas (net +13 victorias estrictas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de ~4B en precision completa (fp16) se requieren aproximadamente 8-9 GB, aunque la model card no confirma este dato.
- El repositorio de 0,1 GB sugiere que se publica el adaptador LoRA, por lo que la inferencia requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; por tamano del modelo base (4B) seria esperable en GPUs con 8 GB o mas en cuantizacion, pero no hay dato oficial.
- Opciones de despliegue: la model card solo documenta `transformers` con `AutoModelForCausalLM` y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sublayer-specialist-v2.1-lora | ~4B | no disponible | Orquestacion de herramientas (LoRA sobre Qwen3.5-4B) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Proposito general | no disponible en esta ficha | Hugging Face |
| Alternativas de orquestacion de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos cuantitativos disponible es contra el propio modelo base Qwen3.5-4B, que se incluye en la tabla de benchmarks. No se dispone de informacion sobre otros modelos especializados en orquestacion de herramientas de tamano comparable para establecer una comparativa adicional.

## Limitaciones y advertencias

- La evaluacion se limita a un unico conjunto de test congelado de 180 ejemplos; el propio autor lo describe como disjunto en nombres de herramienta y consultas, pero el tamano muestral es reducido.
- El modelo esta especializado en orquestacion; su rendimiento en tareas genericas de texto, codigo o matematicas no se ha evaluado en la informacion disponible.
- La evaluacion se realiza con `enable_thinking=False` y decodificacion greedy; el comportamiento con sampling o con modo thinking activado no esta documentado.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- No se detalla la composicion del dataset de entrenamiento ni posibles sesgos; no se pueden evaluar sesgos conocidos.
- Riesgo de alucinacion en la seleccion de herramientas o argumentos no cuantificado fuera del conjunto de evaluacion.
- El repositorio parece contener unicamente el adaptador LoRA (0,1 GB), mientras que la model card declara "~4B (Safetensors, 8.41 GB)"; conviene verificar que artefactos se descargan realmente antes de desplegar.
- La model card incluye un enlace placeholder (`YOUR-GITHUB-URL-HERE`) al informe de evaluacion, por lo que la referencia completa no esta disponible.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B conviene revisar tambien las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sublayerAI/sublayer-specialist-v2.1-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe de evaluacion controlada: enlace placeholder en la model card (`YOUR-GITHUB-URL-HERE`), no disponible
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada
