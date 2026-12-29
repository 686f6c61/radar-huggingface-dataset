# Sposborn/agents-course-bonus1-function-calling-lora

## Resumen
Sposborn/agents-course-bonus1-function-calling-lora es un adaptador LoRA de PEFT entrenado sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct. Lo desarrolla el usuario Sposborn en el marco del curso AI Agents de Hugging Face (Bonus Unit 1) y su objetivo es dotar a un modelo de 135 millones de parametros de capacidad de function calling mediante la generacion de llamadas a herramientas en formato JSON delimitadas por etiquetas tool_call.

El adaptador anade tan solo 460.800 parametros entrenables (el 0,34 % del total del modelo base), con una perdida media de entrenamiento de 1,7640. Se distribuye como pesos PEFT en formato safetensors y requiere cargar el modelo base SmolLM2-135M-Instruct junto con el adaptador para su uso.

Su relevancia es fundamentalmente didactica y experimental: demuestra como un modelo pequeno puede aprender a emitir llamadas a funciones estructuradas con un coste de entrenamiento minimo, lo que resulta util para prototipar agentes ligeros en entornos con recursos muy limitados o para estudiar tecnicas de fine-tuning con LoRA en tareas de tool use.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer SmolLM2-135M-Instruct |
| Parametros totales | 460.800 parametros entrenables en el adaptador (0,34 % del base); parametros totales del base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Heredada del modelo base; no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de bajo rango aplicado sobre HuggingFaceTB/SmolLM2-135M-Instruct, un transformer decoder-only pequeno. El adaptador entrena 460.800 parametros, equivalentes al 0,34 % del modelo base, y se carga mediante la libreria PEFT de Hugging Face. El objetivo de entrenamiento es que el modelo emita llamadas a funciones en JSON delimitadas por etiquetas tool_call siguiendo el esquema de function calling empleado en el curso de agentes.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO, hiperparametros) no estan disponibles en la informacion proporcionada. El unico dato de entrenamiento publicado es la perdida media de entrenamiento de 1,7640.

## Capacidades
- Generacion de llamadas a herramientas en formato JSON delimitadas por etiquetas tool_call (function calling).
- Uso basico de herramientas (tool use) en el contexto del bucle de agentes del curso de Hugging Face.
- Generacion de texto del modelo base SmolLM2-135M-Instruct, limitada por su tamano.
- Razonamiento multi-paso y soporte de agentes: no disponible como capacidad verificada en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Prototipado de agentes ligeros: el adaptador permite probar un bucle de function calling con un modelo de 135 M de parametros, adecuado para validar pipelines de agentes en maquinas sin GPU dedicada.
- Educacion y formacion en PEFT: sirve como ejemplo reproducible de fine-tuning con LoRA para una tarea concreta (tool calling), con un numero de parametros entrenables muy bajo (460.800).
- Integracion en entornos embebidos o de bajo consumo: al requerir el modelo base de 135 M de parametros, puede desplegarse en CPUs o dispositivos con poca memoria para tareas de enrutamiento simple de llamadas a funciones.
- Investigacion sobre destilacion de comportamiento de function calling: permite comparar como un modelo pequeno aprende el formato de llamadas a herramientas frente a modelos mayores.
- Pruebas de pipelines de agentes en CI: se puede usar como modelo de juguete para ejecutar tests de integracion de frameworks de agentes sin coste de inferencia apreciable.
- Generacion de estructura JSON para invocacion de APIs simples: util en demos donde el modelo decide que funcion llamar y con que argumentos, siempre que el espacio de funciones sea reducido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: al ser un adaptador sobre un modelo base de 135 M de parametros, la inferencia en FP16 requiere del orden de decenas de cientos de MB de memoria; no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; el modelo puede ejecutarse incluso en CPU. No se especifican GPU concretas en la informacion proporcionada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer reciente (e incluso en CPU), dado el tamano del modelo base; no se confirma con mediciones en la informacion disponible.
- Opciones de despliegue: carga mediante la libreria PEFT de Hugging Face junto con el modelo base SmolLM2-135M-Instruct; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan verificadas en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sposborn/agents-course-bonus1-function-calling-lora | 460.800 entrenables (adaptador sobre base de 135 M) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (PEFT) |
| HuggingFaceTB/SmolLM2-135M-Instruct (modelo base) | ~135 M | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas equivalentes de function calling | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el comportamiento del modelo base SmolLM2-135M-Instruct, es previsible que presente sesgos similares a los de modelos pequenos entrenados con datos web, aunque no se documentan.
- Riesgo de alucinacion: elevado en modelos de 135 M de parametros; el adaptador puede emitir llamadas a funciones con argumentos inventados o mal formados en JSON.
- Limitaciones de contexto o idioma: no se documentan; la ventana de contexto y los idiomas soportados dependen del modelo base y no estan detallados.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Caveat de produccion: es un adaptador didactico del curso AI Agents con 0 descargas y 0 likes; la perdida media de entrenamiento (1,7640) no garantiza robustez en produccion. Se requiere cargar el modelo base SmolLM2-135M-Instruct y el adaptador PEFT de forma conjunta.
- El adaptador solo modifica un 0,34 % de los parametros, lo que limita la magnitud del cambio de comportamiento respecto al modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Sposborn/agents-course-bonus1-function-calling-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
