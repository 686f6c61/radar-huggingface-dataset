# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind-TKD-Agentic-1.7B es un derivado de dos etapas de Qwen/Qwen3-1.7B desarrollado por Convergent Intelligence LLC (usuario reaperdoesntknow). Combina una primera fase de destilacion de conocimiento matematico guiada por topologia (topology-guided distillation) desde Qwen/Qwen3-8B como profesor, con una segunda fase de especializacion agentica y de function calling mediante LoRA fusionada en los pesos. El resultado es un modelo de 1.720.574.976 parametros con arquitectura transformer tipo Qwen3, disenado para razonamiento matematico-tecnico y generacion de llamadas a herramientas en bucle de agente.

La relevancia del modelo reside en su enfoque metodologico: en lugar de un simple fine-tuning supervisado, aplica senales estructurales (discrepancia de distribuciones del profesor, topologia de transiciones, diagnosticos de gap-energy y ponderacion de fases Explore/Examine/Response) para presionar el aprendizaje en derivaciones y transiciones de razonamiento de alta discrepancia. Ademas, incorpora replay de datos matematicos durante la fase agentica para mitigar el olvido catastrofico. Es un modelo pequeno (1.7B) orientado a investigacion en destilacion y experimentos de agentes, no a produccion sin evaluacion previa. La model card declara explicitamente que no se reclaman resultados formales de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; se asume cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | en (ingles) |
| Licencia | other (base Qwen3-1.7B en Apache-2.0; dataset Hermes en Apache-2.0; dataset de calculo avanzado sin licencia clara) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7B parametros, y se entrena en dos etapas secuenciales. En la etapa 1 (destilacion guiada por topologia) se realiza fine-tuning completo del modelo usando Qwen/Qwen3-8B como profesor sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268. El objetivo combina entropia cruzada supervisada con destilacion dispersa top-k-and-tail del profesor. Las senales estructurales empleadas incluyen discrepancia de distribucion del profesor, topologia de transiciones, diagnosticos de gap-energy y supervision ponderada por fases Explore/Examine/Response, con presion extra sobre derivacion, verificacion y transiciones de razonamiento de alta discrepancia.

En la etapa 2 (especializacion agentica) se aplica LoRA sobre NousResearch/hermes-function-calling-v1, con supervision unicamente en salidas del asistente y llamadas a herramientas; los esquemas de herramientas, mensajes de usuario y resultados de herramientas se ven como contexto pero se excluyen de la loss directa. Se mezcla replay matematico para reducir olvido catastrofico. Los adaptadores LoRA se fusionan en los pesos, por lo que el repositorio contiene un modelo standalone sin necesidad de adaptador PEFT separado. El tamano del repositorio en el Hub es de 31.0 GB, lo que sugiere la presencia de multiples checkpoints o artefactos auxiliares ademas de los pesos finales.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y tecnico, especialmente calculo avanzado, con derivaciones paso a paso.
- Generacion estructurada de function calling / tool calls segun el formato de Hermes.
- Soporte de agentes: el modelo puede producir la siguiente accion en un bucle de agente, siempre que un runtime externo parsee la llamada, ejecute la herramienta y devuelva el resultado como contexto.
- Seleccion de herramientas en experimentos de tool-selection.
- Capacidad multilingue limitada: solo declarado ingles (en).
- No dispone de vision, audio ni modalidades adicionales.
- No dispone de modo thinking explicito mas alla del razonamiento CoT aprendido en la etapa 1.

## Casos de uso

- Experimentos de destilacion guiada por topologia: el modelo sirve como caso de estudio reproducible para investigar como las senales estructurales del profesor afectan el razonamiento del estudiante, comparando contra un fine-tuning supervisado estandar sobre el mismo base.
- Investigacion de bucles de agente: integrado en un runtime que parsee tool calls, ejecute la herramienta y reinyecte el resultado, permite estudiar seleccion de herramientas y comportamiento multi-paso en un modelo pequeno.
- Generacion de codigo asistida con herramientas: el modelo puede emitir llamadas a funciones (por ejemplo, ejecutores de codigo o calculadoras) en pipelines de asistencia al desarrollo, aunque requiere validacion externa de la seleccion.
- Prototipado de calculo simbolico o numerico asistido: en entornos de investigacion donde se necesita un asistente que razone sobre derivadas, integrales o series y delegue en una herramienta de computo via function calling.
- Base para optimizacion continuada: al ser un modelo pequeno y con pesos safetensors, es adecuado como punto de partida para SFT o DPO adicionales en dominios concretos antes de escalar.
- Evaluacion comparativa de metodologias de replay matematico: permite medir el impacto del replay en la retencion de capacidades matematicas tras la especializacion agentica.
- Docencia y demostraciones de function calling: util para ilustrar el ciclo completo de un agente en entornos controlados con herramientas simuladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se reclaman resultados formales de evaluacion y que solo se realizaron monitorizacion de loss en datos retenidos y pruebas cualitativas de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 3.5-4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica unos 4-6 GB en funcion de la longitud de contexto.
- VRAM estimada en cuantizacion 8-bit: aproximadamente 2 GB; en 4-bit: aproximadamente 1-1.5 GB (estimaciones basadas en el tamano de 1.72B parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4070, RTX 4090); en datacenter, A10, L4, A100 o H100 son sobradas para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas, dependiendo de la cuantizacion y la longitud de contexto.
- Opciones de despliegue: transformers (metodo indicado en la model card con AutoModelForCausalLM y device_map="auto"); text-generation-inference (tag text-generation-inference); endpoints compatibles segun el Hub; llama.cpp, Ollama y vLLM no estan declarados explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B | 1.72B | no disponible | sin benchmarks formales | other (base Apache-2.0) | Hugging Face |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en la informacion proporcionada | model card oficial de Qwen3 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor en la destilacion) | 8B | no disponible en la informacion proporcionada | model card oficial de Qwen3 | Apache-2.0 | Hugging Face |

Como referencia contextual, el modelo es un derivado directo de Qwen3-1.7B y utiliza Qwen3-8B como profesor; no se dispone de datos en la informacion proporcionada sobre otros modelos comparables de function calling de tamano similar.

## Limitaciones y advertencias

- El dataset matematico de origen es pequeno, por lo que la cobertura del razonamiento matematico es limitada.
- Las trazas de razonamiento sinteticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias; riesgo de alucinacion no cuantificado.
- El formato correcto de una llamada a herramienta no garantiza que la herramienta seleccionada sea la correcta.
- Las salidas de herramientas externas deben tratarse como entrada no confiable.
- El replay matematico reduce el olvido catastrofico pero no demuestra retencion de capacidades.
- No se ha establecido que el modelo sea seguro para acciones autonomas de alto impacto, medicas, financieras o legales.
- Idioma limitado a ingles; el uso en castellano no esta soportado oficialmente.
- Licencia "other": la base Qwen3-1.7B y el dataset Hermes declaran Apache-2.0, pero el dataset de calculo avanzado no exponia una licencia clara en el momento de redactar la model card; es necesario confirmar los terminos de reutilizacion antes de uso comercial o de relicenciar de forma mas permisiva.
- No se han ejecutado benchmarks externos de matematicas, function calling, retencion o seguridad, por lo que no debe desplegarse en produccion sin evaluacion propia.
- El modelo no ejecuta herramientas por si mismo: requiere un runtime externo que parsee, ejecute y reinyecte resultados.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset etapa 1: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset etapa 2: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Profesor de destilacion referenciado: https://huggingface.co/Qwen/Qwen3-8B (referencia derivada del identificador del modelo, no enlazado explicitamente en la model card)
