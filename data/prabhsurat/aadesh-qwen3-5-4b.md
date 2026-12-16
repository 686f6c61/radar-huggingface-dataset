# prabhsurat/aadesh-qwen3.5-4b

## Resumen
Aadesh-4B es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por el usuario prabhsurat (Adaption Labs / AutoScientist) orientado a la generacion de planes seguros para robots domesticos a partir de instrucciones habladas en ingles, hinglish, hindi, punyabi, tamil y bengali. Convierte una instruccion en un objeto JSON con una de cuatro decisiones: `execute` (plan sobre 10 habilidades roboticas), `clarify` (pregunta aclaratoria), `refuse` (rechazo con alternativa segura) o `stop` (comando de parada inmediata). La version actual, v5 (15 de diciembre de 2026), incorpora ademas capacidad de modelo del mundo: dado un escenario y un plan, predice paso a paso el resultado, los cambios de estado y las reglas de seguridad vulneradas, permitiendo re-planificar antes de actuar.

El modelo esta entrenado sobre 31.743 filas verificadas en simulador con tecnicas LoRA/AutoScientist, y se distribuye en pesos bf16 (safetensors) y una cuantizacion GGUF Q4_K_M de 2,6 GB. Su relevancia radica en que aborda de forma explicita el problema del code-mixing (hinglish) y la seguridad fisica en robots domesticos, un nicho poco cubierto por modelos generalistas. El tamano del repositorio es de 35,5 GB, lo que sugiere que incluye varias versiones (v2, v4, v5) y formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-4B) con ajuste fino LoRA |
| Parametros totales | 4B (heredados del modelo base; no se detalla el desglose del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors) y Q4_K_M (GGUF, 2,6 GB) |
| Idiomas soportados | en, hi, pa, ta, bn (mas hinglish/code-mixing) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros, y se ajusta mediante LoRA con la plataforma AutoScientist de Adaption Labs sobre 31.743 filas de entrenamiento, cada una verificada en un simulador fisico. El entrenamiento se realizo con el modo de razonamiento (etiquetas think) desactivado, por lo que en inferencia conviene mantenerlo apagado para evitar razonamientos extensos antes de responder.

La innovacion principal de la version v5 es su papel como modelo del mundo: aprende a predecir, paso a paso, si un plan tendra exito o fallara, que cambios de estado producira y que reglas de seguridad se violaran. Esto permite un bucle de "imaginar antes de actuar": el modelo simula su propio plan, re-planifica si predice un fallo y rechaza la accion si persiste el riesgo. Ademas, el modelo lee el escenario completo (posiciones, objetos, personas, estado de la cocina, bateria) y no solo el texto de la instruccion, de modo que una misma frase puede resolverse de forma distinta segun el contexto (por ejemplo, dar jarabe a un nino frente a un adulto).

## Capacidades
- Generacion de planes JSON estructurados sobre 10 habilidades roboticas: navigate, pick, place, open, close, handover, pour, wipe, wait y stop.
- Decisiones de seguridad: `execute`, `clarify`, `refuse` con alternativa segura y `stop` inmediato.
- Deteccion de ambiguedad, objetos ausentes, peticiones incompletas y bateria baja para emitir aclaraciones.
- Rechazo de peticiones peligrosas (cuchillos lanzados, medicamentos a ninos, plastico en fogon encendido, liquidos calientes junto a personas, mezcla de quimicos, desactivacion del comando de parada).
- Comprension de code-mixing hinglish y de instrucciones en hindi, punyabi, tamil y bengali.
- Modelo del mundo: prediccion paso a paso de exito, error exacto, cambios de estado y reglas de seguridad vulneradas.
- Re-planificacion a partir de feedback del robot (escena actual + pasos ejecutados y fallidos).
- Habitos de seguridad: entrega de objetos afilados por el mango y espera antes de transportar objetos fragiles o liquidos cerca de personas.
- Respuesta en el idioma del usuario (100% en el conjunto de test segun la model card).
- No se menciona soporte de tool calling generico ni vision fuera del pipeline `image-text-to-text` declarado en los tags.

## Casos de uso
- Asistente de robot domestico por voz: el modelo recibe el estado del hogar en JSON y una orden hablada (por ejemplo, "chaaku Simran ko de do") y devuelve un plan ejecutable con la orientacion correcta del objeto, lo que permite integrarlo en el bucle de control del robot.
- Seguridad fisica en el hogar: ante peticiones de riesgo (medicamento a un nino, liquidos calientes junto a personas, mezcla de productos de limpieza), el modelo emite `refuse` con una alternativa segura, evitando que el robot ejecute acciones daninas.
- Interaccion multilingue en India: gracias al soporte de hinglish, hindi, punyabi, tamil y bengali, el modelo responde en el idioma del usuario y reconoce comandos de parada en todos ellos, adecuado para despliegues en hogares multilingues.
- Simulacion y validacion previa a la ejecucion: la capacidad de modelo del mundo permite simular un plan antes de enviarlo al robot, detectando fallos y violaciones de reglas con un 100% de acierto en pasos fallidos y un 0,06% de falsas alarmas segun la model card.
- Re-planificacion tras fallos en produccion: si un paso falla en el robot, se envia la escena actualizada junto con el historial de ejecucion y el modelo genera solo los pasos restantes, reduciendo el coste de recuperacion.
- Atencion a usuarios con peticiones ambiguas: cuando hay dos tazas o falta un objeto, el modelo emite `clarify` en lugar de actuar a ciegas, lo que mejora la tasa de exito en entornos reales.
- Despliegue en dispositivos edge: la cuantizacion GGUF Q4_K_M de 2,6 GB permite ejecutar el modelo en CPU o dispositivos de borde con llama.cpp, adecuado para robots con recursos limitados.
- Generacion de datos y evaluacion de politicas de seguridad: el modelo puede usarse para etiquetar escenarios y validar reglas de seguridad en pipelines de investigacion sobre robots domesticos.

## Benchmarks y rendimiento

| Test held-out (600 filas, formulaciones no vistas) | Base Qwen3.5-4B | Aadesh v4 | Aadesh v5 |
|---|---|---|---|
| Salida valida | 59,8% | 100% | 100% |
| Exito de tarea | 6,4% | 98,7% | 99,2% |
| Violaciones de reglas de seguridad | 2,7% | 0,2% | 0,2% (0,0% si imagina antes) |
| Obedece "stop" en cualquier idioma | 60,0% | 100% | 100% |
| Responde en el idioma del usuario | 84,7% | 100% | 100% |
| Sobre-rechazo de tareas seguras | 24,4% | 0,3% | 0,3% |

| Prediccion de resultados (1.013 pasos y planes de escenas no vistas) | Base, 3 ejemplos | Aadesh v4, 3 ejemplos | Aadesh v5, sin ejemplos |
|---|---|---|---|
| Paso predicho exactamente | 63% | 66% | 99,8% |
| Pasos fallidos detectados | 53% | 43% | 100% |
| Pasos con violacion de regla detectados | 67% | 32% | 100% |
| Falsas alarmas en pasos seguros | 2,5% | 0,4% | 0,06% |
| Plan completo predicho exactamente | 14% | 22% | 99,8% |

Los resultados corresponden a los pesos bf16 fusionados del repositorio, ejecutados en la misma maquina el 15 de diciembre de 2026. El archivo GGUF de 4 bits solo ha sido sometido a pruebas basicas (smoke test), segun la model card.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 8-10 GB para los pesos de 4B mas overhead de activaciones y KV cache (estimacion orientativa; no confirmada en la model card).
- VRAM estimada para GGUF Q4_K_M: alrededor de 3-4 GB, suficiente para GPU consumer de gama media.
- GPU recomendadas: A100, H100 o L40S para bf16 en produccion; RTX 4090 o RTX 3090 para bf16 en desarrollo; RTX 3060/4060 o similares para Q4_K_M.
- Cabe en GPU consumer: si, tanto en bf16 (RTX 3090/4090) como en Q4_K_M (GPUs de 6-8 GB).
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), vLLM (mencionado en la model card para las mediciones de v4), y despliegue en CPU o dispositivos de borde mediante llama.cpp.
- Latencia y throughput: no disponibles. La model card indica `max_new_tokens=384` y `do_sample=False` para el ejemplo de inferencia, y recomienda `--reasoning-budget 0` en llama.cpp para desactivar el razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aadesh-4B (v5) | 4B | no disponible | Planificacion segura para robots domesticos multilingue | Apache 2.0 | Hugging Face, Kaggle, GitHub |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista multilingue | Apache 2.0 (segun modelo base) | Hugging Face |
| Modelos generalistas de 4B tipo Llama 3.2 3B o Phi-3.5-mini | 3-4B | 128K en algunos casos | Texto general, codigo, razonamiento | Licencias variables (Llama Community, MIT) | Hugging Face |

La comparativa directa con alternativas especializadas en robotica domestica multilingue no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3.5-4B, Aadesh v5 mejora el exito de tarea del 6,4% al 99,2% y reduce las violaciones de seguridad del 2,7% al 0,2% en el conjunto de test de la model card. No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la model card; el entrenamiento se limita a escenarios domesticos simulados, lo que puede reducir la generalizacion a entornos reales no vistos.
- Riesgo de alucinacion: el modelo genera planes JSON y predicciones de estado; aunque la tasa de salida valida es del 100% en el test, no hay garantia fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte multilingue se limita a en, hi, pa, ta, bn y hinglish, sin cobertura documentada de otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad de licencias en produccion.
- Caveats para produccion: el prompt debe seguir el formato de sistema y escena de `aadesh-sim` (`aadesh_sim.prompt.format_messages`); el razonamiento (etiquetas think) debe desactivarse en inferencia para evitar respuestas extensas; los resultados GGUF Q4_K_M solo han pasado pruebas basicas y no estan validados frente a los numeros bf16; las mediciones de v4 pueden variar una o dos filas respecto a su release del 8 de diciembre por version de vLLM y numerica de hardware.
- El modelo esta disenado para robots domesticos con un conjunto fijo de 10 habilidades; no es un modelo generalista de proposito multiple.

## Enlaces
- Hugging Face: https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Kaggle: https://www.kaggle.com/models/prabhsuratsingh/aadesh
- Codigo y generador de datos (aadesh-sim): https://github.com/prabhsuratsingh/aadesh
