# pavlovashkiv/qwen3.5-4b-freight-planner-lora

## Resumen

`pavlovashkiv/qwen3.5-4b-freight-planner-lora` es un adaptador LoRA sobre el modelo base Qwen3.5-4B, publicado por el usuario pavlovashkiv el 29 de diciembre de 2026. Su proposito es convertir al modelo base en un planificador de consultas para un asistente de despacho de mercancias (freight dispatch): en lugar de responder a la pregunta del usuario, el modelo devuelve un plan JSON estructurado que un backend puede ejecutar contra 11 herramientas de base de datos y documentos.

El adaptador se entrenó con QLoRA sobre 1.823 filas sinteticas de entrenamiento y 226 de validacion, con un prompt de sistema fijo de unos 3.500 tokens que describe las herramientas y el formato de plan. Segun la model card, sobre 100 preguntas de test selladas los planes correctos pasaron de 73 a 94, y en 50 preguntas abiertas de desarrollo de 37 a 43.

Su relevancia es acotada: es un experimento especializado de query planning con tool calling, no un modelo generalista. La utilidad practica depende de reutilizar el prompt de sistema exacto con el que fue entrenado y de implementar aparte la ejecucion de las herramientas, que no se incluyen en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | Adaptador de 21 millones de parametros entrenados, 0,5 % del modelo base; parametros totales del modelo base fusionado no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como spec oficial; el ejemplo de despliegue en llama.cpp usa `-c 16384` y el prompt de sistema ocupa unos 3.500 tokens |
| Tipos de cuantizacion | Base en Q8_0 en llama.cpp (ejemplo oficial) y base en 4 bits durante el entrenamiento QLoRA; el adaptador GGUF se distribuye para usarse con el base sin modificar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT/Transformers) y `planner-lora.gguf` (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) de rango 16 y alpha 32 con dropout 0,05, aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de Qwen3.5-4B. El entrenamiento se hizo con QLoRA, con los pesos base en 4 bits, learning rate 2e-4 y tamano de batch 8; el autor indica que rango, alpha y learning rate son valores por defecto habituales y no el resultado de una busqueda de hiperparametros.

Los datos son completamente sinteticos: 1.823 filas de entrenamiento y 226 de validacion, generadas bajo unas mismas reglas, segun la model card, por Claude. Se entrenó durante 3 epocas en una unica GPU Kaggle T4 en 4,3 horas, conservando el checkpoint de la epoca 2 por tener la perdida de validacion mas baja (0,036). El adaptador anade 21 millones de parametros entrenables, el 0,5 % del modelo. No se menciona uso de RLHF, DPO ni innovaciones tecnicas adicionales mas alla del ajuste LoRA.

## Capacidades

- Generacion de planes JSON estructurados para consultas de datos, con pasos, dependencias, herramienta, argumentos y campos de control (`change`, `needsClarification`).
- Planificacion multi-paso: el ejemplo de la model card encadena dos pasos donde el segundo usa `{{s1.dest_city}}` como argumento.
- Tool calling / function calling sobre un conjunto fijo de 11 herramientas descritas en el prompt de sistema.
- Razonamiento de dependencias entre pasos (campo `dependsOn`) y resolucion de referencias entre resultados.
- Capacidad de marcar si una peticion requiere aclaracion (`needsClarification`).
- Modo thinking desactivado recomendado (`enable_thinking=False` o `--reasoning off`).
- No genera la respuesta final al usuario, solo el plan que el backend ejecuta.
- No soporta otros idiomas distintos del ingles ni herramientas distintas de las 11 del prompt de entrenamiento.

## Casos de uso

- Despacho de cargas en produccion: el modelo traduce preguntas de operadores como "que hay disponible desde la ciudad donde descarga C10234" en un plan de dos pasos (`get_load_by_number` y `search_loads`) que el backend ejecuta con SQL o APIs propias.
- Orquestacion de agentes con ejecucion externa: el plan JSON incluye pasos y dependencias, de modo que el sistema cliente puede ejecutarlos en orden, pasar el resultado de `s1` a `s2` y gestionar errores sin que el modelo toque la base de datos.
- Enrutado de preguntas ambiguas: el campo `needsClarification` permite devolver al usuario una peticion de aclaracion cuando la consulta no se puede mapear a una herramienta y argumentos validos.
- Asistentes de back-office logistico en ingles: consultas sobre estado de cargas, fechas, origenes y destinos dentro de una interfaz conversacional en ingles, encajando por tamano en una GPU consumer.
- Evaluacion de tecnicas de query planning con LoRA: el repositorio incluye datos de antes y despues en 100 preguntas selladas, util como referencia para comparar metodos de ajuste ligero sobre un base de 4B.
- Integracion en pipelines de tool calling con llama.cpp: gracias al GGUF del adaptador y al servidor local con `--lora`, se puede desplegar en entornos sin acceso a servicios gestionados.
- Prototipado de sistemas de despacho con herramientas simuladas: el backend de ejecucion se puede sustituir por mocks para validar el formato de planes antes de conectar bases de datos reales.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a 100 preguntas selladas, una ejecucion por columna, temperatura 0 y pesos base Q8_0 en llama.cpp. Un plan es correcto si es ejecutable y tiene las fuentes, herramientas y argumentos correctos.

| 100 preguntas selladas | Sin ajuste | Ajustado |
|---|---|---|
| Plan correcto | 73 | 94 |
| Ejecutable | 93 | 99 |
| Fuentes correctas | 91 | 98 |
| Herramienta correcta (80 preguntas requieren una) | 73 / 80 | 80 / 80 |
| Argumentos correctos | 61 / 80 | 76 / 80 |

En las 50 preguntas abiertas de desarrollo la puntuacion paso de 37 a 43. El analisis con test exacto de McNemar indica que el ajuste corrigio 24 preguntas y rompio 3 (p < 0,001). No se han publicado resultados de MMLU, HumanEval u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB en el repositorio; el modelo base Qwen3.5-4B se descarga aparte y es quien determina la memoria necesaria.
- Durante el entrenamiento se usó una Kaggle T4 con el base en 4 bits; la model card no publica el consumo de VRAM.
- Inferencia con el base en Q8_0 y el adaptador GGUF en llama.cpp: se recomienda una GPU con memoria suficiente para un modelo de 4B en 8 bits, aunque el autor no especifica la cifra exacta.
- El ejemplo oficial usa `llama-server -hf unsloth/Qwen3.5-4B-GGUF:Q8_0 --lora planner-lora.gguf --port 8081 -c 16384 -np 1 --reasoning off`.
- Opciones de despliegue documentadas: llama.cpp con el adaptador GGUF, y PEFT con Transformers o fusion de pesos para vLLM con `adapter_model.safetensors`.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como referencia interna del propio autor, el adaptador se compara unicamente con su modelo base sin ajustar (Qwen3.5-4B): 73 frente a 94 planes correctos sobre 100 preguntas selladas, con los mismos pesos base en Q8_0.

## Limitaciones y advertencias

- Las preguntas de test, las etiquetas y los datos de entrenamiento fueron escritos por Claude bajo las mismas reglas; parte de la mejora puede reflejar el aprendizaje de esas reglas y no generalizarse a mensajes de despachadores reales.
- Solo una ejecucion de entrenamiento y una medicion por split, sin intervalos de confianza publicados salvo el test de McNemar.
- Solo se evaluaron los planes, no su ejecucion, por lo que el efecto sobre las respuestas finales del asistente es desconocido.
- Solo ingles.
- El adaptador se entrenó con un prompt de sistema fijo de unos 3.500 tokens, incluido en `system_prompt.txt`; usar otro prompt u otras herramientas no esta medido y previsiblemente degrada el rendimiento.
- Puntos debiles conocidos: "mas de $X" puede convertirse en un maximo en lugar de un minimo, omision del filtro "available" y fechas o periodos incorrectos.
- Las herramientas no se incluyen en el repositorio: el modelo solo escribe el plan y el codigo del usuario debe ejecutarlo.
- Licencia Apache 2.0, igual que el base, sin restricciones adicionales para uso comercial segun la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/pavlovashkiv/qwen3.5-4b-freight-planner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF del base usado en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Archivos incluidos en el repositorio: `adapter_model.safetensors`, `adapter_config.json`, `planner-lora.gguf`, `system_prompt.txt`, `ask.py`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
