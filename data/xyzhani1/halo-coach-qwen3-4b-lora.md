# xyzhani1/halo-coach-qwen3-4b-lora

## Resumen

Halo Coach es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario xyzhani1 para la White Circle Halo Competition (diciembre de 2026). El adaptador convierte un mensaje entrante de un cliente a un negocio local de servicios del hogar (fontanería, climatización, tejados, electricidad, limpieza, daños por agua y una decena más de oficios) en un único objeto JSON estructurado con cuatro campos: servicio detectado, urgencia, información faltante y un borrador de respuesta.

El modelo resuelve un problema muy concreto de atención al cliente: clasificar y redactar respuestas que pidan exactamente los datos que faltan, inviten a reservar y, en emergencias, incluyan un paso de seguridad, sin citar precios ni prometer horas de llegada. No es un modelo generalista, sino un especialista de dominio entrenado con supervisión (SFT) mediante la herramienta Halo sobre una sola GPU H200.

Técnicamente es un adaptador de bajo rango (r 64, alpha 128) aplicado sobre todas las proyecciones de atención y MLP del transformer Qwen3-4B. El repositorio pesa 0,3 GB y la licencia es Apache 2.0. Su relevancia radica en demostrar un flujo completo de post-entrenamiento con datos sintéticos filtrados por un scorer determinista y una evaluación con separación estricta entre validación en distribución y test duro generado por otro modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de bajo rango (r 64, alpha 128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de longitud máxima de entrenamiento; contexto nativo del base no disponible en la información |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros. El LoRA usa rango 64 y alpha 128 sobre todas las proyecciones de atención y MLP, con entrenamiento en bf16. El entrenamiento fue SFT con la herramienta Halo (script `scripts/training/sft.py`, configuración `sft-qwen3-4b-halo-coach-lora-run2.yaml`): 2 épocas, 314 pasos, learning rate 1e-4 con decaimiento coseno, 10 pasos de warmup, batch 8, packing de secuencias, longitud máxima 2.048 y semilla 42, todo en una única GPU H200. El trabajo completo (entrenamiento más evaluaciones) tardó 574 segundos.

Los datos de entrenamiento son 3.723 leads sintéticos generados por plantilla con respuestas de profesor (`gpt-5.4-mini`) más 788 leads más difíciles escritos por un LLM. Cada respuesta del profesor fue filtrada por el mismo scorer usado en evaluación, lo que garantiza coherencia entre la señal de entrenamiento y la métrica. El dataset está publicado en `xyzhani1/halo-coach-leads`. La evaluación usa decodificación greedy y un scorer de 9 comprobaciones: JSON válido, servicio, urgencia, F1 de información faltante, petición de datos faltantes, llamada a la acción de reserva, ausencia de precio, ausencia de promesa de hora y longitud.

## Capacidades

- Clasificación de servicio entre más de una decena de oficios del hogar (fontanería, climatización, tejados, electricidad, limpieza, daños por agua, etc.).
- Detección de urgencia (por ejemplo, emergencia frente a consulta rutinaria).
- Extracción de información faltante (dirección, teléfono, etc.) en formato de lista.
- Generación de un borrador de respuesta que pide exactamente los datos faltantes e invita a reservar.
- Inclusión de un paso de seguridad en respuestas de emergencia (por ejemplo, cerrar la llave de paso).
- Restricción explícita de no citar precios ni prometer horas de llegada.
- Salida estructurada en un único objeto JSON con cuatro campos.
- Capacidad conversacional de un solo turno: lee un mensaje y devuelve una respuesta; no mantiene historial multi-turno por sí mismo.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de leads en negocios de servicios del hogar: el modelo recibe el mensaje del cliente por el canal de entrada y devuelve servicio, urgencia e información faltante, lo que permite enrutar el lead al equipo adecuado y priorizar emergencias.
- Borrador de primera respuesta para agentes humanos: el operador revisa y envía el `reply` generado, que ya pide los datos que faltan e invita a reservar, reduciendo el tiempo de primera respuesta.
- Detección de emergencias con paso de seguridad: ante un mensaje de fuga de agua o fallo eléctrico, el modelo clasifica como emergencia e incluye una instrucción de seguridad concreta antes de cualquier otra gestión.
- Automatización de formularios de contacto web: el JSON de salida se mapea directamente a campos de un CRM (servicio, urgencia, datos pendientes) sin post-procesado complejo.
- Control de calidad de respuestas: el scorer de 9 comprobaciones permite auditar respuestas generadas y detectar las que citan precios o prometen horas de llegada, que el modelo tiene instrucción de evitar.
- Filtrado y priorización en bandejas de entrada compartidas: con la etiqueta de urgencia y servicio, un sistema de tickets puede ordenar la cola y asignar oficio sin intervención manual.
- Prototipado rápido de asistentes verticales: al ser un adaptador LoRA de 0,3 GB sobre un base de 4B, se puede desplegar en una sola GPU consumer para pilotos y demos.

## Benchmarks y rendimiento

Resultados publicados en la model card, decodificación greedy, scorer de 9 comprobaciones (total = media de las 9):

| Modelo | Validación, 196 (en distribución) | Test duro, 307 | Línea de seguridad, test duro (129 emergencias) |
|---|---|---|---|
| Base Qwen3-4B-Instruct-2507 | 0,808 | 0,811 | 0,710 |
| Run 1 LoRA (solo datos de plantilla) | 1,000 | 0,975 | 0,884 |
| Run 2 LoRA (este adaptador) | 1,000 | 0,993 | 0,954 |

El test duro fue escrito por otro modelo (`gpt-5.5`) con estilos nunca vistos en entrenamiento, con etiquetas confirmadas por un segundo modelo (`gpt-5.4`) y sin solapamiento exacto ni cercano con el texto de entrenamiento. El autor advierte que el 1,000 en validación está inflado porque usa el mismo generador de plantillas que el entrenamiento.

## Requisitos de hardware

- El adaptador LoRA pesa 0,3 GB; el modelo base Qwen3-4B-Instruct-2507 en bf16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB.
- GPU de entrenamiento usada: una H200. El trabajo completo (entrenamiento más evaluaciones) tardó 574 segundos.
- Cabe en GPU consumer: una RTX 4090 (24 GB) o RTX 3090 (24 GB) ejecutan el base en bf16 con margen; tarjetas de 8-12 GB pueden ejecutarlo en cuantización de 4 bits.
- Despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el base; para servicio se puede fusionar el adaptador en los pesos y servir con vLLM o TGI. llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Reproducción de la evaluación: `bash halo-coach/eval/reproduce.sh xyzhani1/halo-coach-qwen3-4b-lora hard /tmp/hc` en una GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Coach (este adaptador) | 4B (LoRA) | 2.048 en entrenamiento | 0,993 en test duro | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la información | 0,811 en test duro | Apache 2.0 | Hugging Face |
| Run 1 LoRA (mismo autor, solo plantillas) | 4B (LoRA) | 2.048 en entrenamiento | 0,975 en test duro | Apache 2.0 | Hugging Face |

No se dispone de comparación con otros adaptadores especializados de atención al cliente en la información proporcionada.

## Limitaciones y advertencias

- Todos los datos de entrenamiento son sintéticos; los mensajes reales de clientes son más desordenados y pueden degradar el rendimiento fuera de la distribución de las plantillas.
- El modelo redacta borradores para que los envíe un humano; no conoce precios, horarios ni cobertura real de ningún negocio.
- Solo inglés y solo servicios del hogar al estilo estadounidense; no está validado para otros idiomas ni otros sectores.
- Riesgo de alucinación en la clasificación de servicio o urgencia ante mensajes ambiguos o muy alejados del formato de entrenamiento.
- La métrica de validación (1,000) está inflada por compartir generador de plantillas con el entrenamiento; el dato relevante es el test duro (0,993).
- El adaptador requiere el modelo base Qwen3-4B-Instruct-2507 y el system prompt y formato de usuario específicos (`Channel: <channel>\nCustomer message:\n"""\n<message>\n"""`); usarlo con otro prompt puede romper el formato JSON.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de la competición White Circle Halo y del dataset publicado antes de un uso comercial.
- No hay soporte documentado de tool calling, agentes multi-paso, visión ni audio; no debe asumirse ninguna de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xyzhani1/halo-coach-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/xyzhani1/halo-coach-leads
- Repositorio de código y configuraciones: https://github.com/xyzhani/halo (carpeta `halo-coach/`)
- Herramienta Halo: https://github.com/whitecircle/halo
- Aplicación de demostración (Lovable): https://halo-coach-app.lovable.app
