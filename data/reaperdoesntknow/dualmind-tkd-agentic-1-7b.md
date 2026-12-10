# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind TKD Agentic 1.7B es un modelo de lenguaje derivado de Qwen/Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (usuario de Hugging Face `reaperdoesntknow`). Se trata de un ajuste fino en dos etapas que combina destilación de conocimiento matemático guiada por topología con una especialización posterior en comportamiento agéntico y function calling. El modelo conserva la arquitectura transformer de Qwen3 con 1.720.574.976 parámetros y está pensado para investigación en razonamiento matemático y bucles de agente.

La relevancia del modelo reside en su metodología de entrenamiento: la primera etapa aplica destilación desde Qwen/Qwen3-8B sobre un dataset de razonamiento matemático (cálculo avanzado), usando señales estructurales como discrepancia de distribuciones del profesor, topología de transiciones y diagnósticos de energía de gap. La segunda etapa aplica LoRA sobre el dataset Hermes function-calling v1, con enmascaramiento de pérdida limitado a salidas del asistente y llamadas a herramientas, seguida de fusión de pesos.

El resultado es un modelo compacto orientado a experimentación con tool calling y razonamiento paso a paso, no a producción sin validación previa. El autor declara explícitamente que no se reclaman resultados formales de benchmarks y que el modelo no ha sido establecido como seguro para acciones autónomas de alto impacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (base Apache-2.0; dataset de calculo sin licencia clara) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de 1.720.574.976 parametros. El entrenamiento se estructura en dos etapas. La primera es una destilacion de conocimiento guiada por topologia: el estudiante (Qwen3-1.7B) aprende del profesor Qwen/Qwen3-8B sobre el dataset `0xZee/dataset-CoT-Advanced-Calculus-268`, con ajuste fino de todo el modelo y un objetivo que combina entropia cruzada supervisada con destilacion dispersa top-k-and-tail de la distribucion del profesor. Se incorporan senales estructurales como discrepancia de distribucion del profesor, topologia de transiciones, diagnosticos de energia de gap y supervision ponderada por fases Explore/Examine/Response, con presion adicional sobre derivacion, verificacion y transiciones de razonamiento de alta discrepancia.

La segunda etapa aplica especializacion agentica mediante LoRA sobre `NousResearch/hermes-function-calling-v1`, con supervision limitada a salidas del asistente y llamadas a herramientas (los esquemas de herramientas, mensajes de usuario y resultados de herramientas se ven como contexto pero quedan excluidos de la perdida). Se mezcla replay matematico para mitigar el olvido catastrofico y, tras el entrenamiento, los pesos LoRA se fusionan en el modelo base, de modo que el repositorio contiene el modelo standalone fusionado y no requiere un adaptador PEFT separado para inferencia.

## Capacidades

- Generacion de texto y razonamiento matematico y tecnico, con enfasis en derivacion, verificacion y trazas de calculo avanzado.
- Function calling estructurado y uso de herramientas (tool use), entrenado sobre Hermes function-calling v1.
- Generacion de llamadas a herramientas en formato estructurado, si bien la ejecucion debe realizarla un runtime externo.
- Soporte para bucles de agente multi-paso: el modelo emite la accion, el runtime ejecuta la herramienta, anade el resultado y reinvoca al modelo.
- Capacidades conversacionales multi-turno.
- Soporte de etiquetas think heredado de la familia Qwen3 (modo de razonamiento).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Investigacion en destilacion guiada por topologia: el modelo sirve como caso de estudio reproducible para analizar como las senales estructurales (topologia de transiciones, energia de gap) afectan al razonamiento matematico de un estudiante pequeno frente a un profesor mayor.
- Experimentacion con function calling: integrado en un runtime que parsee la llamada, ejecute la herramienta y reinvoque al modelo, permite evaluar la precision de seleccion de herramientas y el formateo de argumentos en tareas acotadas.
- Bucles de agente multi-paso en entornos controlados: el modelo puede encadenar seleccion de herramienta, interpretacion del resultado y siguiente accion, adecuado para prototipos de agentes de investigacion.
- Generacion de trazas de razonamiento matematico para anotacion o sintesis de datos: util para producir cadenas de pensamiento de calculo que luego se filtran y validan manualmente.
- Punto de partida para ajuste supervisado o preferencias adicional: al ser un modelo pequeno y fusionado, sirve como base para continuar entrenamiento con SFT o DPO en dominios especificos.
- Evaluacion comparativa de retencion tras especializacion: el replay matematico mezclado en la etapa 2 permite estudiar el olvido catastrofico en modelos pequenos al pasar de matemáticas a agentes.
- Prototipado de asistentes tecnicos con contexto de herramientas: en entornos de desarrollo donde se requiere un modelo ligero que emita llamadas estructuradas a APIs internas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reclaman resultados formales de benchmarks en esta release y que solo se realizaron monitorizacion de perdida en held-out y pruebas cualitativas de generacion. Se recomienda ejecutar benchmarks externos de matematicas, function calling, retencion y seguridad antes de cualquier uso en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,4 GB solo para pesos (1,72 B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,8-2 GB para pesos; en 4 bits: alrededor de 1-1,2 GB para pesos. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en bf16 o cuantizado. Para despliegue en servidor, A100, H100 o L40S ofrecen margen amplio para lotes mayores.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas en cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo), y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind TKD Agentic 1.7B | 1,72 B | No disponible | Destilacion matematica + agentica | `other` | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8 B | No disponible | Modelo generalista mayor | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada, por lo que la comparacion se reduce a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El dataset de matematicas de origen es pequeno, lo que limita la cobertura y profundidad del razonamiento aprendido.
- Las trazas de razonamiento sinteticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias.
- El formateo correcto de una llamada a herramienta no garantiza que la herramienta seleccionada sea la adecuada.
- Las salidas de herramientas externas deben tratarse como entrada no confiable.
- El replay matematico reduce el olvido pero no demuestra retencion; el autor lo advierte explicitamente.
- El modelo no ha sido establecido como seguro para acciones autonomas de alto impacto, ni para uso medico, financiero o legal.
- La licencia `other` se debe a que el dataset de calculo avanzado no exponia una declaracion clara de licencia al preparar la model card; debe confirmarse el termino de reutilizacion antes de asignar una licencia mas permisiva o de usar comercialmente el derivado.
- El modelo solo declara soporte de ingles, lo que limita su uso en castellano u otros idiomas sin validacion adicional.
- No se han publicado benchmarks externos; cualquier decision de produccion debe basarse en evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de matematicas: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
