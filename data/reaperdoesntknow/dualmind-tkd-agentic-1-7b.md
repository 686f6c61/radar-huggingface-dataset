# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind TKD Agentic 1.7B es un modelo derivado de Qwen/Qwen3-1.7B desarrollado por Convergent Intelligence LLC (usuario de Hugging Face `reaperdoesntknow`). Se trata de un ajuste fino en dos etapas que combina destilación de conocimiento matemático guiada por topología (TKD, topology-guided distillation) con una especialización posterior en agentes y function calling. El objetivo declarado es transferir comportamiento de razonamiento matemático desde un profesor de 8B y, a continuación, dotar al modelo de capacidad de llamada estructurada a herramientas.

La primera etapa parte de Qwen3-1.7B como estudiante y Qwen3-8B como profesor, usando el dataset `0xZee/dataset-CoT-Advanced-Calculus-268` con ajuste completo del modelo. La segunda etapa aplica LoRA sobre `NousResearch/hermes-function-calling-v1` y fusiona los pesos, con supervisión limitada a turnos del asistente y llamadas a herramientas. El resultado es un checkpoint único, sin adaptador PEFT separado, listo para inferencia con transformers.

El modelo es relevante para quienes investigan destilación consciente de la estructura del razonamiento y para experimentos de agentes ligeros en entornos con recursos limitados. No obstante, el autor no reclama ningún resultado formal de benchmarks y advierte explícitamente de que debe evaluarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (aprox. 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; cuantizaciones GGUF/AWQ no declaradas) |
| Idiomas soportados | ingles (en) |
| Licencia | other (base Apache-2.0; dataset de calculo sin licencia clara) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B. El entrenamiento se organiza en dos fases. La etapa 1 es un ajuste completo del modelo con objetivo de entropía cruzada supervisada combinada con destilación del profesor Qwen3-8B mediante señales sparse top-k-and-tail. Se incorporan señales estructurales: discrepancia entre distribuciones del profesor, topología de transiciones, diagnósticos de gap-energy y supervisión ponderada por fases Explore/Examine/Response. El propósito es presionar especialmente las transiciones de razonamiento de alta discrepancia, la derivación y la verificación.

La etapa 2 aplica especialización LoRA sobre el dataset Hermes function-calling v1, con la pérdida restringida a salidas del asistente y llamadas a herramientas (los esquemas de herramientas, mensajes de usuario y resultados de herramientas se ven como contexto pero no contribuyen directamente a la pérdida). Se mezcla replay matemático para mitigar el olvido catastrófico y, tras el entrenamiento, los pesos LoRA se fusionan en el modelo base, por lo que el repositorio contiene un checkpoint autónomo sin necesidad de adaptador PEFT.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático y técnico, con énfasis en cálculo avanzado y cadenas de razonamiento (CoT) heredadas de la destilación.
- Function calling y tool use estructurado: genera llamadas a herramientas en el formato aprendido de Hermes.
- Soporte para bucles de agente de múltiples pasos, siempre que un runtime externo ejecute las herramientas y reinyecte los resultados.
- Selección de herramientas (tool selection) para experimentación.
- Capacidad de servir como base para ajuste supervisado adicional u optimización por preferencias.
- No ejecuta herramientas por sí mismo: solo emite la llamada; la ejecución corresponde al runtime circundante.
- Capacidades multilingües limitadas al inglés declarado.
- No se declara soporte de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente de cálculo y derivación paso a paso: el modelo puede generar cadenas de razonamiento matemático con verificación intermedia, aprovechando la destilación desde Qwen3-8B sobre el dataset de cálculo avanzado; útil en herramientas educativas o de apoyo a estudiantes.
- Enrutador de llamadas a herramientas en pipelines de agentes: dado un esquema de funciones y una consulta, el modelo emite la llamada estructurada correspondiente; encaja en arquitecturas tipo ReAct o toolformer donde un runtime ejecuta y devuelve resultados.
- Prototipado rápido de agentes en local: al ser un modelo de 1,7B, permite iterar sobre bucles de agente en una sola GPU consumer antes de escalar a modelos mayores.
- Experimentación en investigación sobre destilación topology-guided: sirve como checkpoint de referencia para reproducir o comparar variantes del pipeline TKD.
- Base para ajuste supervisado específico de dominio: su tamaño reducido y su licencia permisiva de base (Apache-2.0 en Qwen3) lo hacen adecuado como punto de partida para fine-tuning en tareas concretas.
- Evaluación de retención tras especialización: útil para estudiar olvido catastrófico al comparar rendimiento matemático antes y después de la etapa agéntica, dado que el autor mezcló replay matemático deliberadamente.
- Generación de esquemas de llamada en asistentes de código o de operaciones: puede proponer invocaciones a APIs internas a partir de lenguaje natural, siempre con validación externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que esta release no reclama resultados formales y que solo se realizaron monitorizaciones de pérdida en validación y pruebas cualitativas de generación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 4-5 GB.
- En cuantización de 8 bits: en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB, con margen adicional para contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4; también cabe en GPUs con 8 GB en cuantización de 8 o 4 bits.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (safetensors), text-generation-inference (el repo está marcado como endpoints_compatible), vLLM; para cuantización habría que generar GGUF/AWQ por cuenta propia, ya que no se publican en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind TKD Agentic 1.7B | 1,7B | no disponible | Destilacion matematica + agentica | other | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | no disponible | Modelo generalista mayor | Apache-2.0 | Hugging Face |
| NousResearch Hermes (variantes) | variable | no disponible | Function calling | Apache-2.0 (dataset) | Hugging Face |

La comparación directa con benchmarks no es posible porque el autor no publica métricas. Frente a Qwen3-1.7B, la diferencia esperable es mayor competencia en cálculo y en formato de llamadas a herramientas, a costa de posibles regresiones en conocimiento general no evaluadas. Frente a Qwen3-8B, el modelo es sustancialmente más pequeño y barato de servir, pero no se ha demostrado que iguale su calidad.

## Limitaciones y advertencias

- El dataset matemático de origen es pequeño, lo que limita la cobertura y profundidad del razonamiento aprendido.
- Las trazas de razonamiento sintéticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias.
- El formato correcto de una llamada a herramienta no garantiza que la herramienta seleccionada sea la adecuada; se requiere validación externa.
- Las salidas de herramientas externas deben tratarse como entrada no confiable (riesgo de inyección de prompts).
- El replay matemático reduce el olvido pero no demuestra retención; conviene medir antes de desplegar.
- El modelo no se ha establecido como seguro para acciones autónomas de alto impacto, médicas, financieras o legales.
- Licencia `other`: la base Qwen3-1.7B es Apache-2.0 y el dataset Hermes también, pero el dataset de cálculo avanzado no expone una licencia clara; debe confirmarse antes de uso comercial.
- Idioma limitado al inglés declarado; el rendimiento en castellano no está verificado.
- No se publican benchmarks externos de matemáticas, function calling, retención ni seguridad.
- El modelo no ejecuta herramientas: requiere un runtime que parsee, ejecute y reinyecte resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-8B
- Dataset matemático: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Perfil del autor: https://huggingface.co/reaperdoesntknow
