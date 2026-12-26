# SupreetBhat/functiongemma-270m-shop-tools

## Resumen

FunctionGemma 270M Shop Tools es un ajuste fino (fine-tuning) del modelo `google/functiongemma-270m-it` desarrollado por el usuario SupreetBhat, publicado en Hugging Face. Resuelve un problema acotado de enrutamiento de intenciones en atención al cliente de comercio electrónico: dado un mensaje de un cliente, el modelo selecciona una de cinco acciones predefinidas (`track_order`, `cancel_order`, `return_item`, `exchange_item`, `talk_to_human`) y emite una llamada a función en el formato nativo de FunctionGemma.

El interés practico reside en que demuestra que un modelo de solo 268 millones de parámetros, tras un ajuste fino con 798 mensajes sintéticos mediante TRL, eleva la precisión de selección de herramienta del 26,6% (modelo base) al 94,8% en un conjunto de prueba de 995 mensajes sintéticos, superando además a un clasificador clásico TF-IDF con regresión logística (90,5%). Es un ejemplo reproducible de especialización de un modelo pequeño para tool calling restringido, con código y datos publicados en un repositorio GitHub.

El modelo es de tipo `gemma3_text`, con pesos en safetensors, licencia Gemma y soporte exclusivo de inglés. No implementa razonamiento abierto ni capacidades generales: únicamente nombra la acción, no la ejecuta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 Text (transformer decoder-only, `gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos safetensors en precisión original; admite cuantización estándar al ser arquitectura Gemma) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (librería `transformers`, repositorio de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del base `google/functiongemma-270m-it`, un transformer decoder-only de 268 millones de parámetros diseñado específicamente para function calling. Sobre esa base, SupreetBhat realizó un ajuste fino supervisado con Hugging Face TRL durante 8 épocas, con una tasa de aprendizaje de 5e-5. El conjunto de entrenamiento consistió en 798 mensajes sintéticos de clientes de comercio electrónico etiquetados con una de cinco acciones. En la model card se indica que la época 5 fue la que mejor puntuación obtuvo sobre 200 mensajes de validación separados, y que esa es la versión publicada. No se documentan fases de RLHF, DPO ni composición detallada del dataset más allá del número de ejemplos.

La innovación técnica practica es la fijación de la interfaz: las descripciones y nombres de las cinco funciones deben mantenerse exactamente como se publican, porque el modelo fue entrenado con ese prompt concreto (rol `developer` con la frase «You are a model that can do function calling with the following functions» y tool definitions sin parámetros). El autor extrae la acción mediante expresión regular sobre el token `call:<nombre>` y acepta la salida solo si aparece una única llamada válida; en caso contrario devuelve `None`. Esta restricción convierte la generación en una tarea de clasificación de cinco clases encubierta.

## Capacidades

- Selección de una única acción de entre cinco funciones predefinidas para mensajes de clientes de tienda online.
- Emisión de llamadas a función en el formato de chat template de Gemma con bloque `tools` (function calling nativo del modelo base).
- Manejo de mensajes informales y con errores tipográficos en inglés (ejemplo documentado: «wheres my parcel its been a week» → `track_order`).
- Descarte controlado: si la salida no contiene exactamente una llamada reconocible, el código de referencia devuelve `None`, evitando acciones espurias.
- No soporta generación de texto libre, razonamiento multi-paso, agentes con múltiples herramientas encadenadas, visión, audio ni inglés distinto de mensajes de atención al cliente.
- No ejecuta la acción: solo proporciona el nombre de la función.

## Casos de uso

- Enrutamiento de tickets en atención al cliente: clasificar cada mensaje entrante en una de las cinco categorías (seguimiento, cancelación, devolución, cambio, derivación a humano) antes de que lo procese un sistema de gestión de tickets, con latencia muy baja dado el tamaño de 268M parámetros.
- Automatización de bandeja de entrada de soporte: filtrar correos o chats y asignar automáticamente la cola correspondiente, usando el modelo como primera etapa de un pipeline de triaje.
- Preprocesado de APIs de pedidos: conectar la salida `call:<accion>` a un backend que consulta el estado del pedido o inicia una devolución, dejando la ejecución real al servicio de la tienda.
- Derivación proactiva a agentes humanos: la acción `talk_to_human` cubre mensajes con dos peticiones distintas, objetos rotos sin petición explícita o solicitudes fuera del catálogo, útil para escalar sin reglas manuales.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 268M parámetros, puede ejecutarse en CPU o GPU consumer para volúmenes moderados de mensajes, reduciendo costes frente a LLMs de mayor tamaño para esta tarea acotada.
- Investigación y reproducción de fine-tuning: el repositorio GitHub del autor incluye código, datos y respuestas guardadas, por lo que sirve como plantilla para especializar FunctionGemma 270M en otros dominios de negocio.
- Comparación metodológica con clasificadores clásicos: el autor mide el modelo frente a TF-IDF + regresión logística (90,5% frente a 94,8%), lo que permite evaluar cuándo un modelo generativo pequeño justifica su coste frente a un clasificador lineal.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 995 mensajes sintéticos no usados en entrenamiento:

| Modelo | Precisión | Intervalo de confianza al 95% |
|---|---|---|
| FunctionGemma 270M original (`google/functiongemma-270m-it`) | 26,6% | 24,0% – 29,5% |
| Este modelo (`SupreetBhat/functiongemma-270m-shop-tools`) | 94,8% | 93,2% – 96,0% |
| Clasificador simple (TF-IDF + regresión logística) | 90,5% | 88,5% – 92,1% |

No se han publicado resultados de benchmarks en MMLU, HumanEval, GSM8K ni otros estándares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32/bf16 según tamaño de pesos: aproximadamente 1,1 GB en bf16 (coherente con el tamaño del repositorio de 1,1 GB) y alrededor de 0,5–0,6 GB en cuantización de 4 bits (estimación no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; modelos como RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100 son suficientes y sobredimensionados para esta tarea.
- Cabe holgadamente en GPU consumer e incluso puede ejecutarse en CPU con `transformers` en bf16 o cuantizado, con latencias del orden de decenas de milisegundos por mensaje.
- Opciones de despliegue: la model card usa `transformers` (`AutoModelForCausalLM` con `generate` greedy, `max_new_tokens=64`, `do_sample=False`). Los tags del Hub indican compatibilidad con Text Generation Inference (`text-generation-inference`, `endpoints_compatible`). No se documenta uso con vLLM, llama.cpp u Ollama, aunque al ser un modelo Gemma los pesos pueden convertirse a GGUF con herramientas estándar.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SupreetBhat/functiongemma-270m-shop-tools` | 268M | no disponible | 94,8% en 995 mensajes sintéticos | Gemma Terms of Use | Hugging Face |
| `google/functiongemma-270m-it` (base) | 268M | no disponible | 26,6% en la misma prueba | Gemma Terms of Use | Hugging Face |
| Clasificador TF-IDF + regresión logística | no aplica | no aplica | 90,5% en la misma prueba | no disponible | Repositorio GitHub del autor |

Frente al modelo base, el ajuste fino multiplica por más de tres la precisión en la tarea acotada. Frente al clasificador lineal, gana 4,3 puntos con un modelo generativo de 268M parámetros, a cambio de mayor coste de inferencia y de la rigidez del prompt de funciones. No hay comparaciones publicadas con otros modelos de tool calling de tamaño similar en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado solo con 798 mensajes sintéticos; el propio autor advierte de que los clientes reales pueden escribir de forma distinta y recomienda probarlo con datos propios antes de usarlo.
- Solo entiende inglés; los mensajes en otros idiomas no están cubiertos.
- Está acoplado a los nombres y descripciones exactas de las cinco acciones; cambiar textos o añadir funciones invalida el comportamiento aprendido.
- Solo clasifica; no ejecuta acciones ni genera respuestas al cliente. La ejecución y cualquier confirmación deben gestionarse fuera del modelo.
- Riesgo de alucinación: el modelo puede emitir llamadas a funciones inexistentes o múltiples llamadas; el código de referencia mitiga esto devolviendo `None` si no hay exactamente un `call:<accion>` válido.
- El modelo base FunctionGemma está sujeto a los Gemma Terms of Use, que incluyen restricciones de uso de la Sección 3.2 y la Prohibited Use Policy; el uso comercial está condicionado a esos términos, cuya copia se incluye en `GEMMA_TERMS.txt`.
- Repositorio con 0 descargas y 1 like en la fecha de creación; no existe evidencia de uso en producción ni de validación independiente.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos puede reflejar la distribución artificial de esos mensajes y fallar ante casos atípicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SupreetBhat/functiongemma-270m-shop-tools
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio con código, datos y respuestas: https://github.com/supreetbhat/shop-tool-selection
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
