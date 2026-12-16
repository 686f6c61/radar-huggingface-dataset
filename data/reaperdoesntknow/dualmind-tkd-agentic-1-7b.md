# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind-TKD-Agentic-1.7B es un ajuste fino derivado de Qwen/Qwen3-1.7B, desarrollado por reaperdoesntknow (Convergent Intelligence LLC / Reaper). El modelo aplica un proceso de dos etapas: primero una destilación de conocimiento guiada por topología desde Qwen/Qwen3-8B sobre un dataset de razonamiento matemático (cálculo avanzado con cadena de pensamiento), y después una especialización en uso de herramientas y function calling mediante LoRA fusionado sobre el dataset hermes-function-calling-v1.

El resultado es un modelo de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) orientado a razonamiento matemático y ejecución estructurada de llamadas a herramientas, pensado para investigación en bucles de agentes y experimentos de selección de herramientas. Su relevancia radica en combinar destilación con señales estructurales (discrepancia de distribución del profesor, topología de transiciones, diagnóstico de energía de huecos) con especialización agéntica, todo en un tamaño que puede ejecutarse en hardware de consumo.

El modelo está etiquetado únicamente para inglés (`en`), con licencia `other` por incertidumbre sobre los términos de reutilización del dataset matemático de origen. No se han publicado resultados formales de benchmarks en esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other (base Apache-2.0; dataset matematico sin licencia clara) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. El entrenamiento se estructuró en dos etapas documentadas en la model card:

- **Etapa 1: destilación de conocimiento guiada por topología.** Estudiante Qwen/Qwen3-1.7B, profesor Qwen/Qwen3-8B, dataset `0xZee/dataset-CoT-Advanced-Calculus-268`. Ajuste fino de modelo completo con objetivo de entropía cruzada supervisada más destilación dispersa top-k-and-tail desde el profesor. Se usaron señales estructurales: discrepancia de distribución del profesor, topología de transiciones, diagnóstico de energía de huecos y supervisión ponderada por fases Explore/Examine/Response. El objetivo era transferir comportamiento de razonamiento matemático presionando especialmente derivación, verificación y transiciones de razonamiento de alta discrepancia.
- **Etapa 2: especialización agéntica.** Dataset `NousResearch/hermes-function-calling-v1`, con especialización LoRA seguida de fusión de pesos. La supervisión se limitó a salidas del asistente y de llamadas a herramientas; los esquemas de herramientas, mensajes de usuario y resultados de herramientas se incluyeron como contexto pero excluidos de la pérdida directa. Se mezcló *replay* matemático para reducir olvido catastrófico.

Los archivos del repositorio contienen el modelo fusionado independiente; no se requiere un adaptador PEFT separado para inferencia. El tamaño del repositorio es de 31,0 GB.

## Capacidades

- Generación de texto y razonamiento matemático y técnico (cálculo avanzado, derivación y verificación paso a paso).
- Generación de llamadas a herramientas estructuradas (function calling) y experimentos de selección de herramientas.
- Soporte para bucles de agentes: el modelo produce la llamada, pero la ejecución externa debe realizarla un runtime circundante (parsear la llamada, ejecutar, añadir el resultado y volver a invocar al modelo).
- Conversación multi-turno con mensajes de sistema, usuario, asistente y resultados de herramientas en el contexto.
- Capacidades multilingües: limitadas al inglés según la model card y los metadatos (`en`).
- Especialización en razonamiento matemático con supervisión por fases (Explore/Examine/Response) y mezcla de replay matemático en la etapa agéntica.

## Casos de uso

- **Investigación en bucles de agentes**: el modelo está entrenado específicamente para emitir llamadas a herramientas y consumir resultados, por lo que sirve como núcleo de agentes experimentales donde un runtime externo gestiona la ejecución y el reenvío de resultados.
- **Selección de herramientas en pipelines de automatización**: con el dataset hermes-function-calling-v1 como base, puede usarse para evaluar y comparar estrategias de selección de herramientas en entornos controlados.
- **Razonamiento matemático asistido**: la destilación desde Qwen3-8B con señales topológicas busca mejorar derivación y verificación; útil para prototipos de resolución de problemas de cálculo con trazas de razonamiento.
- **Generación de código con llamadas a funciones**: el modelo puede estructurar invocaciones a APIs en formato de tool call, integrándose en flujos donde un orquestador valida y ejecuta las llamadas.
- **Ajuste fino continuado**: al ser un modelo pequeño y con pesos fusionados, es adecuado como punto de partida para supervisión adicional o optimización por preferencias en dominios concretos.
- **Experimentación con destilación consciente de topología**: el modelo documenta su linaje de entrenamiento (señales de discrepancia, topología de transiciones, energía de huecos), lo que lo convierte en un caso de estudio reproducible para investigar estas técnicas.
- **Prototipado en hardware de consumo**: con 1,7 mil millones de parámetros, puede desplegarse en GPUs de gama media para pruebas rápidas de flujos agénticos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclaman resultados formales de benchmarks en esta versión; el pipeline de entrenamiento incluyó monitorización de pérdida en datos retenidos y pruebas cualitativas de generación, pero recomienda ejecutar benchmarks externos de matemáticas, function calling, retención y seguridad antes de uso en producción.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 1.720.574.976 parámetros, en fp16/bf16 se requieren aproximadamente 3,4 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 1,7-2 GB; en 4 bits, aproximadamente 1-1,5 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados por el autor.
- **GPU recomendadas**: el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; también en A100, H100 y L40S para despliegues con mayor throughput. No hay requisitos específicos publicados.
- **Despliegue**: compatible con `transformers` (carga estándar con `AutoModelForCausalLM` y `torch_dtype="auto"`, `device_map="auto"`). El tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de inferencia. No se documentan opciones de llama.cpp, Ollama o vLLM en la información proporcionada.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B | 1,72B | no disponible | Razonamiento matemático + function calling | other | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | no disponible | Modelo generalista de mayor escala | Apache-2.0 | Hugging Face |

La comparativa con otros derivados especializados en agentes o function calling de tamaño similar no está disponible en la información proporcionada. Frente a su base, DualMind añade destilación matemática y especialización agéntica, con la contrapartida de una licencia menos clara.

## Limitaciones y advertencias

- El dataset matemático de origen es pequeño, lo que limita la cobertura de razonamiento.
- Las trazas de razonamiento sintéticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias.
- El formato correcto de una llamada a herramienta no garantiza que la herramienta seleccionada sea la adecuada.
- Las salidas de herramientas externas deben tratarse como entrada no confiable.
- El *replay* matemático reduce el olvido catastrófico, pero no demuestra retención.
- El modelo no está establecido como seguro para acciones autónomas de alto impacto, médicas, financieras o legales.
- Licencia `other`: la base Qwen3-1.7B es Apache-2.0 y el dataset Hermes también declara Apache-2.0, pero el dataset de cálculo avanzado no exponía una licencia clara al preparar la model card; hay que confirmar los términos de reutilización antes de asignar una licencia más permisiva o usar comercialmente.
- Soporte de idiomas limitado al inglés.
- No se han publicado benchmarks formales; cualquier evaluación de rendimiento debe realizarse por el usuario antes de producción.
- El modelo genera llamadas a herramientas pero no las ejecuta; requiere un runtime externo que parsee, ejecute y reinyecte resultados.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor (etapa 1): https://huggingface.co/Qwen/Qwen3-8B
- Dataset matemático: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
