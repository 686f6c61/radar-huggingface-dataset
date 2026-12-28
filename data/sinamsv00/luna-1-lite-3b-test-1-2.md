# sinamsv00/Luna-1-Lite-3B-Test-1

## Resumen

Luna 1 Lite 3B (Test 1) es un adaptador LoRA experimental publicado por el usuario sinamsv00 que ajusta Qwen2.5-Coder-3B-Instruct para tareas de codificacion agentica: leer la salida de una herramienta, elegir una herramienta y emitir la llamada correspondiente. El modelo base pertenece a la familia Qwen2.5-Coder de 3B de parametros y el adaptador se distribuye como pesos PEFT en formato safetensors (0,1 GB en el repositorio), por lo que no es un modelo autonomo sino una capa que debe cargarse sobre el base.

El entrenamiento se realizo con LoRA de rango 16 sobre el modelo base cuantizado en 4 bits mediante Unsloth en una GPU Colab T4 gratuita, con 600 pasos (aproximadamente 0,32 epocas) sobre 2.000 trayectorias de CoderForge-Preview troceadas en 7.494 ventanas de hasta 6.144 tokens, y una perdida final de validacion de 0,537. Su relevancia es principalmente como ejemplo reproducible de un pipeline de fine-tuning de bajo coste para agentes de codigo, no como un modelo listo para produccion: el propio autor lo etiqueta como lanzamiento de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B-Instruct) con adaptador LoRA de rango 16 |
| Parametros totales | 3B en el modelo base; adaptador LoRA de rango 16 (tamano exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con ventanas de hasta 6.144 tokens; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Base entrenado en 4 bits; pesos publicados en safetensors (cuantizacion a GGUF no disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3B de parametros. El ajuste se realizo con Unsloth sobre el modelo base cuantizado en 4 bits y una GPU Tesla T4 gratuita de Google Colab, lo que da una idea del coste computacional del experimento. Se ejecutaron 600 pasos de entrenamiento, equivalentes a unas 0,32 epocas sobre 2.000 trayectorias de CoderForge-Preview (split `filtered_reward1` de Together AI, filtrado a repositorios con licencias permisivas), que se trocearon en 7.494 ventanas de hasta 6.144 tokens y con salidas largas de herramientas truncadas.

La perdida se calculo unicamente sobre los turnos del asistente y se alcanzo un valor final de validacion de 0,537. El cambio mas destacable frente al base es de formato: el adaptador fue entrenado con etiquetas `tools` en lugar de las etiquetas `tool_call` nativas de Qwen, por lo que el prompt debe adaptarse antes de la generacion. No se aplicaron tecnicas de RLHF o DPO: el ajuste proviene de datos generados o evaluados con un modelo de recompensa filtrado dentro del dataset fuente.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones heredado del base Qwen2.5-Coder-3B-Instruct.
- Razonamiento agentico de un turno: leer el estado de una tarea, seleccionar una herramienta y emitir la llamada en formato JSON segun el esquema.
- Soporte de tool calling con el estilo de conjunto de herramientas de OpenHands, usando etiquetas `tools` en lugar de `tool_call`.
- Generacion de codigo como parte de las llamadas a herramientas (por ejemplo, comandos de shell en `execute_bash`).
- Interaccion en un solo turno de asistente en los experimentos reportados; no se documenta soporte verificable de planificacion multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Prototipado de agentes de codigo con proveedor local: el adaptador emite la llamada a herramienta en formato OpenHands para que un orquestador (por ejemplo, un sandbox personalizado) la ejecute en tareas de repositorio; es adecuado como prueba de concepto en una GPU T4 o equivalente.
- Investigacion sobre fine-tuning eficiente en recursos: sirve como plantilla reproducible de LoRA rango 16 sobre Qwen2.5-Coder-3B en una Colab T4, util para comparar curvas de perdida y tasas de seleccion de herramienta frente al base.
- Evaluacion de compliance de tool calling: dado que el autor reporta metrica de llamada parseada (34/40 frente a 24/40 del base), se puede usar como referencia en pruebas de deterioro de formato al cambiar el esquema de herramientas.
- Integracion en pipelines de CI/CD de bajo presupuesto para diagnosticar fallos de test en un repositorio concreto, siempre que las llamadas generadas se ejecuten en un sandbox y se revisen antes de aplicar cambios.
- Generacion de comandos de shell asistida: el modelo puede proponer comandos `execute_bash` para explorar un entorno testbed, aunque el resultado debe revisarse por riesgo de comandos incorrectos o destructivos.
- Benchmark interno de calidad de agentes: las metricas de deteccion de herramienta, parseo y coincidencia con referencia permiten montar evaluaciones rapidas sobre conjuntos de windows de validacion del mismo dataset.
- Educacion y demostracion de LoRA + PEFT: el codigo de ejemplo del README (transformers + peft + accelerate) sirve como punto de partida para ensenar a cargar adaptadores y adaptar plantillas de chat.

## Benchmarks y rendimiento

Evaluacion del autor sobre 40 ventanas de validacion, un turno de asistente por ventana comparado con el turno de referencia del dataset:

| Metrica | Modelo base | Luna-1-Lite-3B-Test-1 |
|---|---|---|
| Llamo a una herramienta | 29/40 | 34/40 |
| Llamada a herramienta parseada | 24/40 | 34/40 |
| Misma herramienta que la referencia | 10/40 | 17/40 |

El autor advierte que la muestra es pequena, no se comprobaron argumentos ni se ejecutaron herramientas y no se midio la tasa de exito de extremo a extremo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en FP16 ronda los 6 GB de pesos; en cuantizacion 4 bits baja a aproximadamente 2-3 GB, mas el overhead de activaciones y de la ventana de contexto.
- GPU recomendadas: el autor valido el entrenamiento y la inferencia en una Tesla T4 (16 GB) de Colab; en produccion local son razonables RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4 o superiores.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM usando base en FP16 (con margen para KV cache) o en 4-6 GB si se cuantiza el base.
- Opciones de despliegue: transformers junto con peft y accelerate (procedimiento del README); el adaptador puede fusionarse sobre el base para usar vLLM o TGI, aunque no se documenta una ruta oficial.
- Latencia y throughput estimados: no disponibles. El README solo indica que funciona en una T4 gratuita para generacion con `max_new_tokens=384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna-1-Lite-3B-Test-1 | 3B (adaptador LoRA rango 16) | Ventanas de entrenamiento hasta 6.144 tokens | Agentes de codigo, tool calling en formato OpenHands | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | No disponible en la informacion proporcionada | Code generation y chat con tool calling nativo en `tool_call` | Apache 2.0 (familia Qwen2.5-Coder) | Ampliamente disponible |
| Adapters agenticos de la comunidad sobre Qwen2.5-Coder-3B | 3B | Variable | Tool calling en distintos formatos | Variable segun autor | No se especifica ninguno comparable en la informacion disponible |

La comparativa directa con alternativas asentadas como DeepSeek-Coder-1.3B-Instruct o Qwen2.5-Coder-1.5B queda fuera del alcance de los datos proporcionados: no hay cifras de benchmark comunes para comparar.

## Limitaciones y advertencias

- Licencia restrictiva: deriva de Qwen2.5-Coder-3B-Instruct y se publica bajo Qwen Research License, de uso no comercial; no es apto para despliegue comercial sin licencia adicional.
- Es un modelo de prueba: el propio autor lo describe como no terminado, con 600 pasos y 0,32 epocas de entrenamiento.
- Formato de tool calling no estandar: usa etiquetas `tools` en lugar de las etiquetas `tool_call` nativas, lo que exige transformar el prompt antes de generar y dificulta la integracion con orquestadores que esperan el formato convencional.
- Evaluacion insuficiente: 40 ventanas manuales, sin validacion de argumentos, sin ejecucion real de herramientas y sin medida de exito de extremo a extremo.
- Rendimiento inferior en chat corto: entrenado sobre tareas largas de repositorio, puede comportarse mal en peticiones conversacionales cortas.
- Contexto de entrenamiento limitado a 6.144 tokens con salidas largas truncadas; ventanas mayores exceden lo visto durante el ajuste.
- Riesgo de alucinacion y codigo defectuoso o insegura: el modelo solo escribe la llamada; cualquier comando generado debe ejecutarse en un sandbox y revisarse antes de su uso (comandos potencialmente destructivos).
- Sesgos y calidad de datos: el dataset fuente CoderForge-Preview no declara licencia a nivel de conjunto, solo por repositorio, y el autor lo filtro a repositorios permisivos sin redistribuirlo.
- Solo ingles; no se documenta soporte multilingue.
- Idiomas reducidos y ausencia de mitigaciones de seguridad documentadas: no hay informes de red teaming ni filtros de contenido en el repositorio.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sinamsv00/Luna-1-Lite-3B-Test-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/togethercomputer/CoderForge-Preview
