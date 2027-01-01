# pavlovashkiv/qwen3.5-4b-freight-planner-lora

## Resumen

Qwen3.5-4B freight planner LoRA es un adaptador LoRA, desarrollado por pavlovashkiv, que se aplica sobre el modelo base Qwen/Qwen3.5-4B para convertir una consulta en lenguaje natural de un asistente de despacho de transporte de mercancías en un plan JSON ejecutable. El modelo no responde la pregunta: devuelve una secuencia de pasos con fuentes de datos, herramientas y argumentos que un backend ejecuta posteriormente. Está orientado a la planificación de consultas sobre bases de datos y documentos.

El adaptador se entrenó con QLoRA sobre 1.993 filas sintéticas de entrenamiento y 253 de validación, con rango 16 y 21 millones de parámetros entrenados (un 0,5 % del modelo base). En 100 preguntas de test selladas, los planes correctos pasaron de 79 en el modelo sin ajustar a 97 en la versión 2. El repositorio, de 0,2 GB, incluye los pesos del adaptador en safetensors, una versión en GGUF para llama.cpp, el prompt de sistema exacto con el que se entrenó y un script de ejemplo.

Su relevancia radica en que ejemplifica el ajuste fino con LoRA para tareas estructuradas acotadas con un coste muy bajo de entrenamiento (una T4 de Kaggle durante 3,4 horas) y en que expone con considerable honestidad sus límites: datos sintéticos generados por el mismo modelo que escribió los tests, una sola ejecución de entrenamiento y ausencia de evaluación de las respuestas finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA en entrenamiento) sobre un transformer Qwen3.5-4B |
| Parametros totales | 21 millones de parámetros entrenados en el adaptador; el modelo base Qwen/Qwen3.5-4B se descarga por separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama-server usa -c 16384) |
| Tipos de cuantizacion | Base de pesos en 4 bits durante el entrenamiento QLoRA; ejemplo de inferencia con Q8_0 del modelo base en llama.cpp; pesos del adaptador en 16 bits (versión 1 en 32 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) y GGUF (planner-lora.gguf) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo Qwen3.5-4B mediante PEFT y modifica siete módulos de atención y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento fue QLoRA con los pesos base en 4 bits, rango 16, alpha 32, dropout 0,05, learning rate 2e-4 y tamaño de lote 8; el autor indica que estos hiperparámetros son valores por defecto comunes, no el resultado de una búsqueda. Se entrenó con una sola GPU T4 de Kaggle durante 3,4 horas y 2 épocas, conservando el checkpoint de las 1,5 épocas porque allí la pérdida de validación era mínima (0,034). No se mencionan fases de RLHF ni DPO.

Los datos son 1.993 filas de entrenamiento y 253 de validación, todas sintéticas y redactadas por Claude siguiendo las mismas reglas; los tests y las etiquetas también tienen ese origen. El adaptador solo toca el adaptador; el modelo base y las herramientas de ejecución no se incluyen en el repositorio. El autor documentó la versión 2 como una corrección de huecos detectados en los errores de la versión 1 (por ejemplo, interpretar «más de 4.000 dólares» como un máximo) y advierte que los números de esas nuevas evaluaciones no son una puntuación global justa.

## Capacidades

- Planificación de consultas: transforma consultas en lenguaje natural de despacho de mercancías en un JSON estructurado con pasos, fuente de datos (`loads`), dependencias (`dependsOn`), herramienta (`tool`) y argumentos (`args`), más las claves `change` y `needsClarification`.
- Tool calling en forma de plan: selecciona y ordena hasta 11 herramientas de bases de datos descritas en el prompt de sistema fijo de unos 3.500 tokens incluido en el repositorio.
- Planes multi-paso con encadenamiento de dependencias: soporta referencias a resultados anteriores, como `{{s1.dest_city}}`.
- Control de modo de razonamiento: el autor recomienda desactivar las etiquetas think (`--reasoning off` o `enable_thinking=False`) y usar temperatura 0.
- Detección de peticiones que no requieren cambios (`change: false`) y de ambigüedades (`needsClarification`).
- Capacidad lingüística limitada al inglés.

## Casos de uso

- Enrutamiento de preguntas en un asistente de despacho: el adaptador convierte la pregunta del operador en un plan que el backend ejecuta contra las bases de datos de cargas, y el backend añade la respuesta final. Es adecuado porque el adaptador escribe planes ejecutables, no texto libre.
- Búsqueda encadenada sobre carga y ciudad: para preguntas como «qué hay disponible desde la ciudad donde descarga C10234», genera el paso `get_load_by_number` seguido de `search_loads` con origen enlazado a `dest_city`, lo que evita implementar esa lógica de resolución en código SQL o de aplicación.
- Filtrado por estado y disponibilidad: selecciona la fuente `loads` con filtros como `status: AVAILABLE`, útil en paneles internos donde las consultas del operador mezclan números de carga con condiciones de estado.
- Automatización de consultas recurrentes sobre documentos y base de datos: el plan resultante puede registrarse, auditarse y validarse antes de ejecutarse, lo que facilita la revisión de operaciones de despacho en producción.
- Prototipado rápido de asistentes sobre esquemas de datos pequeños: el adaptador puede servir para validar el diseño de un catálogo de herramientas en un entorno de pruebas sin entrenar un modelo desde cero.
- Recogida de datos para iteración: los planes generados pueden servir como sugerencias anotadas para construir un conjunto real de mensajes de despachadores y reajustar el adaptador.

## Benchmarks y rendimiento

Los resultados publicados son sobre 100 preguntas de test selladas (no publicadas), en una única ejecución por columna, a temperatura 0, con pesos base Q8_0 en llama.cpp sobre una T4.

| 100 preguntas selladas | sin ajustar | versión 1 | versión 2 |
|---|---|---|---|
| Plan correcto | 79 | 95 | 97 |
| Ejecutable | 95 | 98 | 100 |
| Fuentes correctas | 98 | 99 | 100 |

Un plan se considera correcto si es ejecutable y tiene las fuentes, herramientas y argumentos correctos. La versión 2 corrigió 5 preguntas de la versión 1 y rompió 3; el autor indica que la diferencia entre ambas puede ser casual (prueba exacta de McNemar, p = 0,73). En 50 preguntas abiertas de desarrollo el score pasó de 43 a 49 y en 38 preguntas extra sobre puntos débiles de 18 a 32, aunque el nuevo dato se redactó para esos huecos y el autor advierte que esas cifras no son una puntuación global justa. La versión 1 obtuvo 94 en un conjunto anterior de 100 preguntas selladas, frente a 73 sin ajustar. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en el repositorio; hay que sumarle el modelo base Qwen3.5-4B que se descarga por separado. No se dispone de cifras de VRAM publicadas para el modelo base.
- Entrenamiento: una única T4 de Kaggle durante 3,4 horas, con base en 4 bits y lote 8.
- Inferencia de referencia: llama.cpp con base Q8_0 y el adaptador en GGUF, servido con `-c 16384 -np 1` sobre una T4 (según los resultados del autor).
- Opciones de despliegue documentadas: llama.cpp (`llama-server -hf unsloth/Qwen3.5-4B-GGUF:Q8_0 --lora planner-lora.gguf`) y PEFT/Transformers (`PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-4B`), con la posibilidad de fusionar el adaptador para vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Uso | Licencia | Estado |
|---|---|---|---|---|
| Qwen3.5-4B freight planner LoRA v2 (este) | Adaptador LoRA sobre 4B | Planes JSON de consultas de despacho | Apache 2.0 | Disponible en HF |
| Qwen3.5-4B sin ajustar | Base 4B | Generación general | Apache 2.0 (según la model card) | Disponible en HF |
| Versión 1 del adaptador (`--revision v1`) | Adaptador LoRA sobre 4B | Igual, con pesos en 32 bits y métricas anteriores | Apache 2.0 | Disponible en HF |
| Otros adaptadores de planificación de consultas | No disponible | No disponible | No disponible | No disponible |

No se han identificado modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los tests, las etiquetas y los datos de entrenamiento fueron escritos por Claude con las mismas reglas, por lo que parte de la mejora consiste en aprender esas reglas; los mensajes de despachadores reales pueden puntuar peor.
- Solo se evaluaron planes, no se ejecutaron, de modo que se desconoce el efecto sobre las respuestas finales.
- Una sola ejecución de entrenamiento y una sola medición por conjunto.
- El comportamiento solo está medido con el prompt de sistema fijo de unos 3.500 tokens incluido en `system_prompt.txt`; con otros prompts u otras herramientas no se ha medido.
- Idiomas: solo inglés.
- Puntos débiles conocidos: expresiones temporales como «this Friday» cerca del final de mes y casos en los que se olvida el filtro `available`.
- Las herramientas y el backend que ejecuta los planes no están incluidos en el repositorio.
- Licencia Apache 2.0, la misma que el modelo base, sin restricciones comerciales adicionales indicadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pavlovashkiv/qwen3.5-4b-freight-planner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base en GGUF citado en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
