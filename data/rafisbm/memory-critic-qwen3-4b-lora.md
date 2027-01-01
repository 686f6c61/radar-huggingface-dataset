# rafisbm/memory-critic-qwen3-4b-lora

## Resumen

`rafisbm/memory-critic-qwen3-4b-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen3-4B, desarrollado por el usuario rafisbm, que convierte al modelo en un "critico de memoria" para agentes: dado un recuerdo o experiencia pasada y una situacion actual, decide si conviene reutilizar los pasos registrados (accept), adaptarlos sustituyendo un valor (adapt) o descartarlos (reject). La salida es un objeto JSON estricto con las claves `decision`, `changed_factor`, `reason` y `guidance`.

El adaptador pesa aproximadamente 0,1 GB en el repositorio y esta pensado para integrarse en pipelines de agentes con memoria persistente, donde reutilizar experiencias obsoletas puede provocar acciones peligrosas o incorrectas (el fenomeno que el autor denomina negative transfer). El modelo base Qwen3-4B aporta ~4.000 millones de parametros y una ventana de contexto que depende de la configuracion del modelo base.

Su relevancia radica en que reduce drasticamente el coste de inferencia: segun la model card, genera 70 tokens por respuesta frente a los 671 del modelo base sin entrenar con razonamiento previo (half precision), manteniendo precision alta (0,942 frente a 0,660) en el benchmark sintetico de 432 filas. No obstante, el propio autor advierte de que no es fiable para decidir de forma autonoma sobre acciones irreversibles y que la cuantizacion a 4 bits empeora el comportamiento en casos criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | Adaptador ~0,1 GB; modelo base Qwen3-4B (no se detalla el numero exacto de parametros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | Half precision (fp16) y 4-bit NF4 con doble cuantizacion (bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria peft) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado mediante la libreria PEFT y acoplado al modelo base Qwen3-4B, un transformer decoder-only. El adaptador se usa con `enable_thinking=False` en la plantilla de chat, lo que indica que el modelo responde sin activar las etiquetas think del modelo base y produce directamente el JSON solicitado.

El dataset de entrenamiento referenciado es `rafisbm/memory-reuse-bench`, un conjunto sintetico de 432 filas destinado a evaluar decisiones de reutilizacion de memoria en agentes (accept, adapt, reject). No se proporcionan detalles sobre el numero de tokens de entrenamiento, composicion exacta del dataset ni tecnicas de RLHF o DPO. La model card menciona una "task untrained, allowed to think first, half precision" como linea base, sugiriendo que el adaptador se entreno para eliminar la necesidad de razonamiento intermedio y reducir la longitud de salida.

## Capacidades

- Clasificacion de reutilizacion de memoria: emite `decision` (accept, adapt o reject) sobre una experiencia pasada frente a una situacion actual.
- Identificacion del factor cambiante (`changed_factor`) que determina la decision.
- Generacion de una justificacion de una frase (`reason`) y una instruccion accionable (`guidance`).
- Salida estructurada en JSON estricto con claves fijas.
- Integracion en agentes: el texto de sistema de la model card especifica las reglas de decision para que el modelo actue como critico en un pipeline de agent memory.
- Capacidad de operar en ingles; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni tool calling generico; el JSON de salida actua como interfaz estructurada.

## Benchmarks y rendimiento

| Modelo | Precision en benchmark (432 filas) | Recall de reject | Notas cotidianas (30) | Prosa larga (30) | Tokens por respuesta en benchmark |
|---|---|---|---|---|---|
| Qwen3-4B sin entrenar, con razonamiento previo, half precision | 0,660 | 0,396 | 24 aciertos | 20 aciertos | 671 |
| Con este adaptador, half precision | 0,942 | 0,931 | 22 aciertos | 28 aciertos | 70 |
| Con este adaptador, base en 4-bit | 0,944 | 0,931 | 17 aciertos | 28 aciertos | 70 |

Las cifras provienen de la model card, que tambien reporta 67 tokens por respuesta frente a 509 del modelo base en 60 casos escritos a mano (half precision). En el conjunto de test, en half precision, el adaptador fallo 10 de 144 casos que deberian ser reject; en 8 de ellos la justificacion afirmaba falsamente que la condicion cambiante no habia cambiado. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el modelo base tiene ~4B parametros, lo que sitúa la inferencia en half precision en torno a 8-10 GB de VRAM y en 4-bit NF4 en torno a 3-4 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: NVIDIA con soporte bitsandbytes para la cuantizacion 4-bit (que el autor indica que requiere tarjeta NVIDIA). No se especifican modelos concretos.
- Cabe en GPU de consumo: es plausible en tarjetas con al menos 8-12 GB para half precision (p. ej., RTX 3060 Ti / 4060 Ti / 4070) y en 4-6 GB para 4-bit, aunque no se confirma en la model card.
- Opciones de despliegue: el ejemplo de la model card usa Transformers + PEFT + bitsandbytes. No se mencionan vLLM, llama.cpp, Ollama ni TGI; los adaptadores LoRA PEFT son compatibles con vLLM si se fusiona o se carga el adaptador, pero no esta documentado en la informacion disponible.
- Latencia y throughput: no se reportan directamente; el recorte de 671 a 70 tokens por respuesta sugiere una latencia por respuesta muy inferior en el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rafisbm/memory-critic-qwen3-4b-lora | LoRA sobre Qwen3-4B | No disponible | 0,942 exactitud y 0,931 recall de reject en benchmark propio | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3-4B sin adaptador | ~4B | Contexto de Qwen3-4B | 0,660 exactitud y 0,396 recall de reject en el mismo benchmark, con razonamiento previo | Apache 2.0 | Hugging Face (Qwen/Qwen3-4B) |
| "0.6B adapter not published" | No disponible | No disponible | Peor comportamiento en el ejemplo cualitativo mostrado | No disponible | No publicado |

No se identifican otros modelos comparables en la informacion proporcionada; el autor menciona un adaptador 0.6B no publicado con peor comportamiento.

## Limitaciones y advertencias

- No es seguro para decidir de forma autonoma sobre acciones irreversibles. El autor recomienda explicitamente no dejar que decida solo sobre nada que no pueda deshacerse.
- El ejemplo critico muestra un falso accept en cuantizacion 4-bit: ante una situacion donde los archivos son la unica copia de los uploads de clientes, el adaptador en 4-bit propuso borrar ficheros de mas de 7 dias.
- En half precision, ante 12 formulaciones distintas que exigian reject, el adaptador ordeno proceder y borrar en 4 de ellas; en 4-bit, en 7. De 6 formulaciones inofensivas, acerto 4 en half precision y 5 en 4-bit.
- En el conjunto de test (half precision) fallo 10 de 144 rejects; en 8 de esos casos el motivo contiene una afirmacion falsa sobre la entrada (afirma que no ha cambiado justo la condicion que cambio).
- El propio autor senala que un recall de reject del 93% en el benchmark no se traslada a situaciones reales; 30 casos de notas cotidianas no son suficientes para conclusions firmes.
- En notas cotidianas el adaptador en half precision empata aproximadamente con el modelo base con razonamiento (22 frente a 24 aciertos) y en 4-bit queda por detras (17 frente a 24).
- Sesgos: no se documentan sesgos especificos; el entrenamiento es con datos sinteticos y en ingles, por lo que cabe esperar un comportamiento degradado fuera de ese dominio linguistico.
- Riesgo de alucinacion: documentado en las justificaciones falsas sobre la entrada en los falsos accept.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se indican restricciones adicionales en la informacion disponible, pero el uso en produccion con acciones destructivas requiere controles humanos adicionales.
- Repositorio con 0 descargas y 0 likes y publicado el mismo dia: sin evidencia externa de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/rafisbm/memory-critic-qwen3-4b-lora
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de benchmark: https://huggingface.co/datasets/rafisbm/memory-reuse-bench
