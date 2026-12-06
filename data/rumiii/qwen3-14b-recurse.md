# Rumiii/Qwen3-14B-Recurse

## Resumen

Qwen3-14B-Recurse es un ajuste fino (fine-tune) del modelo Qwen3-14B de Alibaba Qwen, publicado por el usuario Rumiii bajo licencia Apache 2.0. Su proposito especifico es mejorar la fiabilidad en el uso de herramientas (tool calling o function calling), con un enfasis particular en la recuperacion ante fallos: cuando una llamada a una funcion devuelve un error, el modelo es capaz de leer el mensaje, diagnosticar el problema y corregir los argumentos, cambiar de herramienta, reintentar o solicitar informacion adicional al usuario, en lugar de repetir el mismo error o abandonar la tarea.

El modelo conserva la arquitectura transformer causal densa del Qwen3-14B original, con 14.768.307.200 parametros totales (aproximadamente 14,8 mil millones) y una longitud de contexto nativa de 32.768 tokens. Mantiene el modo de razonamiento (thinking) de la familia Qwen3, en el que el modelo genera etiquetas think antes de actuar, y es compatible de forma directa con la plantilla de chat, el formato de llamadas a herramientas y las herramientas de despliegue del modelo base.

Es relevante ahora porque los flujos agenticos en produccion fallan con frecuencia no por falta de capacidad de razonamiento, sino por una gestion deficiente de los errores de las herramientas. Este ajuste aborda explicitamente ese punto debil, ademas de incorporar entrenamiento para resistir inyecciones de instrucciones ocultas en las salidas de las herramientas, algo critico en pipelines donde el modelo consume datos de fuentes externas no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3), fine-tune con LoRA fusionado en pesos bf16 |
| Parametros totales | 14.768.307.200 (aproximadamente 14,8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el modelo base Qwen3-14B admite cuantizaciones GGUF/AWQ/GPTQ, pero el autor no las detalla) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 29,5 GB, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer causal denso con atencion por cabezas de consulta agrupadas (GQA) y sesgo de atencion QK-Norm, entrenado originalmente por Alibaba Qwen con un corpus multilingue masivo y sometido a fases de post-entrenamiento con RLHF y aprendizaje por preferencias. Sobre esa base, Rumiii aplico un ajuste fino supervisado con LoRA que posteriormente fusiono en los pesos bf16, de modo que el resultado es un checkpoint denso estandar sin adaptadores separados. La libreria de referencia es transformers (se requiere la version 4.51.0 o superior para Qwen3) y el ajuste se realizo con Unsloth, segun las etiquetas del repositorio.

Los datos de entrenamiento declarados son dos conjuntos: `igidn/tool-failure-recovery`, orientado a escenarios donde una herramienta devuelve errores y el modelo debe recuperarse, y `Salesforce/xlam-function-calling-60k`, un corpus de referencia para function calling. El entrenamiento incluye el formato nativo de llamadas a herramientas de Qwen3 (bloques tool_call) con soporte para multiples llamadas en un mismo turno, y refuerza el modo thinking mediante las etiquetas think antes de la accion. La model card menciona ademas entrenamiento para ignorar instrucciones inyectadas en las salidas de las herramientas y para mantener la configuracion del sistema en confidencialidad. No se especifica el numero de tokens de entrenamiento ni la composicion exacta de las muestras.

## Capacidades

- Generacion de texto conversacional con saludos calidos y respuestas directas y enfocadas en la tarea.
- Function calling preciso en el formato nativo de Qwen3 (bloques tool_call), incluyendo multiples llamadas en un mismo turno.
- Recuperacion ante fallos de herramientas: lee el mensaje de error, corrige argumentos, cambia de herramienta, reintenta, solicita datos al usuario o declara que la tarea no puede completarse.
- Razonamiento en modo thinking (etiquetas think) antes de actuar, con conmutador `enable_thinking` heredado de Qwen3.
- Modo no-thinking para respuestas de menor latencia.
- Resistencia a inyeccion de instrucciones presentes en las salidas de las herramientas.
- Capacidades agenticas multi-paso dentro de un bucle de agente con herramientas y mensajes de tipo tool.
- Soporte de tool calling y function calling a traves de la plantilla de chat de transformers.
- Capacidad multilingue limitada al ingles segun la model card (el modelo base Qwen3-14B es multilingue, pero el autor solo declara en).
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Agentes de atencion al cliente con integracion de CRM: el modelo puede encadenar llamadas a herramientas (consulta de pedidos, gestion de devoluciones, envio de correos) y, cuando una API devuelve un error de validacion, corregir los parametros y reintentar sin escalar al humano, gracias al entrenamiento especifico en recuperacion de fallos.
- Automatizacion de operaciones con APIs externas: en pipelines donde las APIs cambian de esquema o devuelven errores transitorios, el modelo lee la respuesta de error y ajusta la llamada (por ejemplo, cambia el nombre de un campo o el tipo de un argumento) en lugar de fallar en silencio.
- Asistentes de ingenieria integrados en CI/CD: el modelo puede invocar herramientas de compilacion, ejecucion de tests y consulta de logs; si un comando falla, interpreta el mensaje de error y propone o ejecuta la correccion con argumentos distintos.
- Agentes de investigacion con acceso a buscadores y bases de datos: la ventana de 32.768 tokens permite mantener el historial de llamadas y resultados, y la resistencia a inyeccion reduce el riesgo de que contenido malicioso en una pagina web secuestre el comportamiento del agente.
- Automatizacion de soporte interno de TI: el modelo gestiona tickets invocando herramientas de directorio activo, gestion de inventario o sistemas de ticketing, y ante un error de permisos o de identificador inexistente solicita al usuario el dato correcto.
- Orquestacion de flujos financieros o de back office: llamadas a APIs de conciliacion, consulta de estado de pagos y reintentos controlados con correccion de argumentos, con trazabilidad del razonamiento en modo thinking para auditoria.
- Evaluacion y desarrollo de frameworks agenticos: al ser compatible de forma directa con Transformers, vLLM, SGLang, llama.cpp y Ollama, sirve como banco de pruebas para comparar estrategias de recuperacion de errores frente al Qwen3-14B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 29,5 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 32 GB de VRAM y 40-48 GB para contextos largos.
- VRAM estimada en cuantizacion de 8 bits: en torno a 16 GB de pesos, viable en GPUs de 24 GB con contexto moderado.
- VRAM estimada en cuantizacion de 4 bits (si se generan pesos GGUF/AWQ, no publicados por el autor): en torno a 8-9 GB de pesos, viable en GPUs consumer de 12-16 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para bf16 en produccion; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 8 bits o contextos reducidos.
- Cabe en GPU consumer: si, en configuraciones cuantizadas (8 bits en 24 GB; 4 bits en 12-16 GB), siempre que se generen o encuentren pesos cuantizados, ya que el repositorio solo publica safetensors en bf16.
- Opciones de despliegue: Transformers (4.51.0 o superior), vLLM, SGLang, llama.cpp y Ollama segun la model card; tambien text-generation-inference por la etiqueta del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-Recurse | 14,8B | 32.768 | Tool calling con recuperacion de fallos | Apache 2.0 | Hugging Face (Rumiii) |
| Qwen/Qwen3-14B | 14,8B | 32.768 | Proposito general, thinking y no-thinking | Apache 2.0 | Hugging Face (oficial) |
| Qwen3-8B | 8,2B (aproximado) | 32.768 | Proposito general, menor coste de inferencia | Apache 2.0 | Hugging Face (oficial) |
| Modelos especializados en function calling de la familia Llama o Mistral | variable | variable | Tool calling | licencias variables | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de benchmarks publicados para el modelo ajustado que permitan una comparacion de rendimiento. Frente al Qwen3-14B original, la diferencia principal es el entrenamiento especifico en recuperacion de errores de herramientas y en resistencia a inyeccion; frente a modelos de menor tamano como Qwen3-8B, ofrece mayor capacidad a costa de aproximadamente el doble de requisitos de memoria.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado y puede degradarse respecto al modelo base multilingue.
- Riesgo de alucinacion inherente a los modelos de 14B, especialmente en razonamientos largos en modo thinking; conviene validar las llamadas a herramientas antes de ejecutarlas en produccion.
- El modelo base Qwen3 puede presentar sesgos presentes en sus datos de entrenamiento; el ajuste fino no los corrige y puede reforzar sesgos de los datasets de function calling utilizados.
- Aunque se entrena para resistir inyeccion de instrucciones en salidas de herramientas, no es una garantia absoluta; se recomienda sandboxing y validacion de esquemas en el orquestador.
- El repositorio solo publica pesos en safetensors bf16 (29,5 GB); no hay cuantizaciones oficiales, lo que limita el despliegue en hardware modesto sin conversion previa.
- El uso comercial esta permitido por la licencia Apache 2.0, pero se recomienda revisar las condiciones del modelo base Qwen3-14B, tambien Apache 2.0, y de los datasets empleados en el ajuste.
- El modelo tiene un numero muy bajo de descargas (72) y ningun like en el momento de la consulta, por lo que carece de validacion comunitaria extensa; para produccion conviene evaluarlo contra el Qwen3-14B original en el dominio concreto.
- El bucle de agente debe acotarse (la propia model card limita a cinco iteraciones en el ejemplo) para evitar bucles infinitos de reintentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen3-14B-Recurse
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de recuperacion de fallos de herramientas: https://huggingface.co/datasets/igidn/tool-failure-recovery
- Dataset xLAM function calling: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Paper de referencia Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
