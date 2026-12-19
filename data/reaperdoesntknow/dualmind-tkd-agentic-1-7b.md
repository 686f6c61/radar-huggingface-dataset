# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind TKD Agentic 1.7B es un fine-tune derivado de `Qwen/Qwen3-1.7B` publicado por el usuario de Hugging Face `reaperdoesntknow` (Convergent Intelligence LLC / Reaper). El modelo se construye en dos etapas: primero una destilación de conocimiento guiada por topología desde `Qwen/Qwen3-8B` sobre un dataset de razonamiento matemático (cálculo avanzado con cadena de pensamiento), y después una especialización en uso de herramientas y function calling mediante LoRA fusionado sobre el dataset `NousResearch/hermes-function-calling-v1`.

El objetivo declarado es combinar razonamiento matemático estructurado con capacidades agénticas de invocación de funciones en un modelo pequeño de 1.700 millones de parámetros, adecuado para experimentación en bucles de agentes y selección de herramientas. Es relevante porque propone una metodología concreta de destilación (señales de discrepancia entre distribuciones del profesor, topología de transiciones y ponderación por fases Explore/Examine/Response) aplicada a un modelo compacto, aunque el propio autor advierte de que no se han publicado benchmarks formales.

El repositorio ocupa 31,0 GB, lo que sugiere la presencia de múltiples formatos o checkpoints además de los pesos en safetensors. El modelo está orientado únicamente al inglés y su licencia figura como "other" por una incertidumbre sobre los términos de reutilización del dataset matemático de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones derivadas como GGUF no declaradas) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (base Qwen3-1.7B en Apache-2.0; dataset de calculo sin licencia clara) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3, y se somete a un proceso de entrenamiento en dos fases documentado en la model card. La primera fase es una destilación de conocimiento guiada por topología (topology-guided knowledge distillation) con `Qwen/Qwen3-8B` como profesor y `0xZee/dataset-CoT-Advanced-Calculus-268` como dataset. En esta etapa se realiza un fine-tuning completo del modelo con un objetivo que combina entropía cruzada supervisada con destilación dispersa top-k-and-tail de la distribución del profesor. Las señales estructurales empleadas incluyen discrepancia entre distribuciones del profesor, topología de transiciones, diagnósticos de gap-energy y supervisión ponderada por fases denominadas Explore, Examine y Response, con presión de aprendizaje adicional sobre derivaciones, verificación y transiciones de razonamiento de alta discrepancia.

La segunda fase especializa el modelo en comportamiento agéntico usando `NousResearch/hermes-function-calling-v1`. Se aplica un LoRA seguido de fusión de pesos (lora-merged), supervisando únicamente las salidas del asistente y las llamadas a herramientas; los esquemas de herramientas, los mensajes de usuario y los resultados de herramientas se incluyen como contexto pero se excluyen de la pérdida directa. Para mitigar el olvido catastrófico se mezcla replay matemático durante esta fase. El repositorio contiene el modelo fusionado standalone, por lo que no se requiere un adaptador PEFT separado para inferencia.

## Capacidades

- Generación de texto conversacional en inglés con soporte de formato multi-turno.
- Razonamiento matemático y técnico, con énfasis en derivación y verificación de pasos intermedios (cadena de pensamiento).
- Function calling y tool use estructurado: el modelo puede generar llamadas a herramientas con esquemas, aunque no ejecuta las herramientas por sí mismo.
- Soporte para bucles de agentes y razonamiento multi-paso, siempre que un runtime externo parsee la llamada, ejecute la herramienta, añada el resultado y vuelva a invocar al modelo.
- Capacidad de selección de herramientas dentro de experimentos de agente.
- Punto de partida para optimización supervisada continuada o preferencias (SFT/DPO).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido más allá del formato de cadena de pensamiento del dataset de entrenamiento.

## Casos de uso

- Experimentación en bucles de agentes con herramientas: el modelo genera la llamada estructurada y un orquestador externo (por ejemplo, un framework de agentes) se encarga de ejecutarla y realimentar el resultado; es adecuado por su tamaño reducido y su especialización en function calling.
- Selección de herramientas en pipelines de automatización: útil para prototipar enrutadores que deciden qué función invocar ante una consulta del usuario, validando el formato de la llamada antes de integrarlo en producción.
- Asistencia en cálculo y derivaciones técnicas: el entrenamiento con dataset de cálculo avanzado y supervisión por fases permite generar explicaciones paso a paso, útil como apoyo en entornos educativos o de revisión de derivaciones.
- Investigación sobre destilación guiada por topología: el modelo sirve como caso de estudio reproducible para comparar metodologías de destilación desde un profesor de 8B a un estudiante de 1,7B.
- Base para SFT o DPO posteriores: al ser un modelo pequeño con LoRA ya fusionado, es un punto de partida económico para experimentos de ajuste con datos propios de dominio.
- Prototipado de asistentes conversacionales en inglés con ventana de contexto moderada: adecuado para pruebas locales en GPU de consumo antes de escalar a modelos mayores.
- Evaluación de retención tras especialización: el replay matemático de la fase 2 lo convierte en un banco de pruebas para medir olvido catastrófico al especializar en tool use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclaman resultados formales de benchmark en esta release; el pipeline de entrenamiento incluye monitorización de pérdida en conjuntos reservados y pruebas cualitativas de generación, pero el autor recomienda ejecutar benchmarks externos de matemáticas, function calling, retención y seguridad antes de usar el modelo en producción.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1 GB de pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 con contexto moderado (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 no son necesarias para inferencia, aunque pueden usarse para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores en bf16, y en tarjetas de 4-6 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (carga estándar documentada en la model card), text-generation-inference (el repo declara `text-generation-inference` y `endpoints_compatible` en sus tags), y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no declaradas en el repositorio). vLLM es compatible con la arquitectura Qwen3, aunque no se menciona explícitamente en la información disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind TKD Agentic 1.7B | 1,7B | No disponible | Razonamiento matemático + function calling (destilación + LoRA fusionado) | other | Hugging Face (reaperdoesntknow) |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en la informacion proporcionada | Modelo base generalista de Qwen3 | Apache-2.0 | Hugging Face (Qwen) |
| Qwen/Qwen3-8B | 8B | No disponible en la informacion proporcionada | Profesor usado en la destilación; modelo generalista de mayor tamaño | Apache-2.0 | Hugging Face (Qwen) |

La comparativa se limita a los modelos referenciados en la propia información del repositorio; no se dispone de datos de benchmarks que permitan comparar rendimiento numérico frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El dataset matemático de origen es pequeño, según reconoce el autor, lo que limita la generalización del razonamiento matemático.
- Las trazas de razonamiento sintéticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias.
- El formato correcto de una llamada a herramienta no garantiza que la herramienta seleccionada sea la adecuada; el modelo puede elegir mal la función.
- Las salidas de herramientas externas deben tratarse como entrada no confiable; el modelo no ejecuta herramientas y depende de un runtime que valide y sanee los resultados.
- El replay matemático reduce el olvido catastrófico pero no demuestra retención; se recomienda evaluar retención antes de producción.
- El modelo no está declarado como seguro para acciones autónomas de alto impacto, médicas, financieras o legales.
- Licencia "other": el modelo base Qwen3-1.7B es Apache-2.0 y el dataset Hermes también declara Apache-2.0, pero el dataset de cálculo avanzado no exponía una declaración clara de licencia al preparar la model card; es necesario confirmar los términos de reutilización antes de asignar una licencia más permisiva o de uso comercial.
- Soporte únicamente en inglés; no se declaran capacidades multilingües.
- No hay benchmarks publicados, por lo que el rendimiento real en matemáticas, function calling y seguridad es desconocido hasta que se ejecuten evaluaciones externas.
- El tamaño del repositorio (31,0 GB) es desproporcionado para un modelo de 1,7B y sugiere artefactos adicionales o checkpoints intermedios; conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-8B
- Dataset matemático: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
