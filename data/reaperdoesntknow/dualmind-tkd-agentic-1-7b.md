# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind TKD Agentic 1.7B es un derivado en dos etapas del modelo Qwen/Qwen3-1.7B, publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC / Reaper). Combina una destilación de conocimiento matemático guiada por topología con una especialización posterior en comportamiento agéntico y function calling, integrada mediante LoRA fusionada en los pesos finales.

El modelo resuelve dos problemas concretos: transferir razonamiento matemático desde un profesor más grande (Qwen/Qwen3-8B) a un estudiante de 1.7B parámetros, y dotar a ese estudiante de la capacidad de emitir llamadas a herramientas estructuradas sin degradar el razonamiento matemático adquirido. Con 1.720.574.976 parámetros y un pipeline de text-generation, está pensado para investigación en bucles de agentes, experimentos de selección de herramientas y optimización supervisada continuada.

Su relevancia actual radica en la combinación de técnicas: destilación topológica con señales de discrepancia del profesor y supervisión ponderada por fases (Explore/Examine/Response), seguida de una etapa agéntica con replay matemático para mitigar el olvido catastrófico. Es un modelo pequeño, orientado a investigación, sin benchmarks formales publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; admite cuantizacion posterior por formato, pero no se declara) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (base Apache-2.0; dataset de calculo sin licencia clara) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se entrena en dos fases. La etapa 1 es una destilacion de conocimiento guiada por topologia a nivel de modelo completo: el estudiante (Qwen3-1.7B) aprende de un profesor (Qwen/Qwen3-8B) sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268. El objetivo combina entropia cruzada supervisada con destilacion dispersa top-k-and-tail de la distribucion del profesor. Las senales estructurales incluyen discrepancia entre distribuciones, topologia de transiciones, diagnosticos de gap-energy y supervision ponderada por fases Explore/Examine/Response, con presión adicional sobre derivaciones, verificacion y transiciones de razonamiento de alta discrepancia.

La etapa 2 especializa el modelo en comportamiento agentico usando NousResearch/hermes-function-calling-v1. Se aplica LoRA y se fusionan los pesos; la supervision se restringe a las salidas del asistente y de las llamadas a herramientas, mientras que los esquemas de herramientas, mensajes de usuario y resultados de herramientas se usan solo como contexto. Se mezcla replay matematico en esta etapa para reducir el olvido catastrofico. El repositorio contiene el modelo fusionado autonomo, sin necesidad de un adaptador PEFT separado. No se documenta el numero de tokens de entrenamiento ni la composicion completa del dataset, ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento matematico y tecnico, con enfasis en derivacion y verificacion.
- Function calling y tool use: emite llamadas a herramientas estructuradas, pero no ejecuta herramientas por si mismo.
- Soporte para experimentos de agent loops y seleccion de herramientas, con un runtime externo que parsea la llamada, la ejecuta, anade el resultado e invoca de nuevo el modelo.
- Supervision multilingue limitada al ingles.
- Capacidad especial de investigacion: destilacion guiada por topologia y destilacion convergente (convergent-intelligence / dualmind), orientada a estudiar transferencia de razonamiento.
- No declara vision, audio ni modo de pensamiento (thinking) como capacidades verificadas.

## Casos de uso

- Investigacion en destilacion de razonamiento: el modelo sirve como objeto de estudio para medir como las senales de topologia y discrepancia transfieren derivaciones matematicas desde un profesor de 8B a un estudiante de 1.7B.
- Experimentos de agent loops: en un runtime que parsea y ejecuta llamadas, el modelo actua como planificador en bucles multi-paso donde se añaden resultados de herramientas al contexto antes de reinvocarlo.
- Seleccion de herramientas en entornos controlados: util para probar politicas de eleccion de funcion con esquemas visibles como contexto pero sin incluirlos en la perdida.
- Generacion asistida de codigo y calculo tecnico: el componente matematico permite resolver derivaciones y comprobaciones simbolicas basicas en pipelines de documentacion tecnica.
- Replay y evaluacion de olvido catastrofico: el modelo es un candidato para estudios de retencion tras fine-tuning agéntico, dado que la etapa 2 incorpora replay matematico.
- Base para continuar supervised fine-tuning o preferencia: al ser un checkpoint fundido de 1.7B, puede servir como punto de partida para optimizacion posterior en tareas especificas de function calling.
- Prototipado de asistentes en ingles con llamadas a APIs: integrado con un orquestador, puede generar llamadas estructuradas para herramientas internas en pruebas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman resultados formales y que se recomienda ejecutar benchmarks externos de matematicas, function calling, retencion y seguridad antes de uso en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por tamano de pesos (1.72B) los pesos en FP16 ocupan aproximadamente 3.4 GB, por lo que la inferencia en cuantizaciones de 4-8 bits cabe en GPUs consumer de 8-16 GB, aunque no se declaran cuantizaciones soportadas.
- GPU recomendadas: no disponible en la documentacion; el despliegue tipico en este tamano es viable en RTX 3090, RTX 4090 o GPU de datacenter como A100/H100 para lotes grandes.
- Cabe en consumer GPU: si, segun el tamano de los pesos en FP16, en GPUs de 8 GB o mas con cuantizacion; no hay dato oficial.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag endpoints_compatible), y en general runtimes compatibles con safetensors; no se documenta soporte especifico de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind TKD Agentic 1.7B | 1.72B | No disponible | Sin benchmarks publicados | other | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |

La comparacion con modelos de la misma categoria (agentes de ~1.7B con function calling) no esta disponible en la informacion proporcionada. La unica comparacion documentada es con el modelo base Qwen3-1.7B y con el profesor Qwen3-8B usados en el entrenamiento.

## Limitaciones y advertencias

- El dataset de matematicas de origen es pequeno; las trazas de razonamiento sinteticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias.
- El formato de funcion correcto no garantiza la seleccion correcta de la herramienta.
- Las salidas de herramientas externas deben tratarse como entrada no confiable.
- El replay matematico reduce el olvido pero no prueba la retencion.
- El modelo no ha sido establecido como seguro para acciones autonomas, de alto impacto, medicas, financieras o legales.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de sesgo publicadas.
- Soporte de idiomas limitado al ingles.
- Licencia: el repositorio esta marcado como other porque el dataset 0xZee/dataset-CoT-Advanced-Calculus-268 no exponia una declaracion clara de licencia; la base Qwen3-1.7B y el dataset Hermes son Apache-2.0. Confirmar los terminos de reuso del dataset de calculo antes de asignar una licencia mas permisiva o de uso comercial.
- No hay benchmarks de retencion, matematica, function calling ni seguridad publicados; se recomienda evaluar antes de produccion.
- El modelo no ejecuta herramientas por si mismo; requiere un runtime que parsee, ejecute y reinvoque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de matematicas: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
