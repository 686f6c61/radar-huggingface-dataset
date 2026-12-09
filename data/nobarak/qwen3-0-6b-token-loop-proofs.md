# NobaraK/qwen3-0.6b-token-loop-proofs

## Resumen

El repositorio NobaraK/qwen3-0.6b-token-loop-proofs contiene un adaptador LoRA de investigación sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario NobaraK. No se trata de un modelo de propósito general, sino de un artefacto experimental que demuestra una técnica concreta: encadenar reglas memorizadas mediante la reescritura iterativa de un token del prompt a través de la propia tabla de tokens del modelo. El adaptador (10,1 millones de pesos, rango 16, alpha 32, aplicado en cada capa lineal de los 28 bloques del transformer) enseña al modelo a aplicar una regla almacenada por pasada, deteniéndose cuando la respuesta se repite.

La relevancia del artefacto es metodológica: sirve como prueba de concepto de que un adaptador pequeño puede inducir un comportamiento de razonamiento multi-paso (multi-hop) sobre una ontología inventada, sin modificar los pesos del modelo base. En las cadenas retenidas para test, el adaptador con bucle alcanza el 100% de acierto frente al 0,0% de un adaptador de control entrenado con los mismos datos pero sin bucle. El modelo base sin adaptador no conoce las reglas inventadas y falla por completo.

El modelo está pensado exclusivamente para reproducir el experimento descrito en el informe adjunto. No debe emplearse en conversación, generación libre ni tareas fuera del formato de prueba, ya que las reglas que aprende son deliberadamente absurdas y contradicen el conocimiento del mundo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre cada capa lineal de los 28 bloques |
| Parametros totales | Modelo base Qwen3-0.6B (0,6 mil millones) mas adaptador LoRA de 10,1 millones de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (float32 para adaptadores, base en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) en formato PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only con 28 bloques, cuyos pesos permanecen congelados en bfloat16. La innovación no reside en la arquitectura del modelo sino en el procedimiento de inferencia: el modelo responde con un único token, ese token se escribe sobre el token del sujeto en el prompt y el modelo vuelve a ejecutarse, deteniéndose cuando la respuesta se repite. Cada pasada aplica una regla almacenada. El bucle es una reescritura de prompt a través de la tabla de tokens del propio modelo, sin añadir componentes externos.

Los datos de entrenamiento son generados y no provienen de ningún conjunto externo. Consisten en 903 reglas sin sentido sobre sustantivos comunes, organizadas en 129 cadenas de siete categorías (por ejemplo, tranvía → cómoda → jarrón → maíz → caballo → daga → rancho). Cada regla se enseña como afirmación y como pregunta de un paso. Las preguntas multi-paso se extraen únicamente de 90 cadenas de entrenamiento; las 39 cadenas restantes se reservan para test y nunca ven preguntas multi-paso durante el entrenamiento. El entrenamiento usa AdamW (betas 0,9/0,98, sin weight decay), tasa de aprendizaje 2e-4, semilla 0, 2.500 pasos, 48 preguntas y 96 afirmaciones de regla por paso, con 7 pasadas por muestra (la cadena más larga más uno). No fluye gradiente de una pasada a la siguiente. La precisión en cadenas retenidas alcanzó el 100% en el paso 375; el adaptador publicado es el final.

## Capacidades

- Aplicación iterativa de reglas memorizadas sobre una ontología inventada de 903 reglas y 129 cadenas.
- Razonamiento multi-paso (2 a 6 pasos) sobre cadenas retenidas, con parada automática tras exactamente pasos + 1 iteraciones.
- Recuperación de reglas individuales como afirmación (100% de acierto en las reglas vistas).
- Respuesta a cadenas de entrenamiento (100% de acierto).
- Ejecución en CPU con float32 y decodificación greedy.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.
- No apto para generación de texto libre ni conversación.

## Casos de uso

- Reproducción de experimentos de razonamiento multi-paso: el adaptador permite replicar el bucle descrito en el informe mediante `loop.py --check`, verificando el 100% en las 195 preguntas de las 39 cadenas retenidas.
- Estudio de adaptadores LoRA en modelos pequeños: sirve para analizar cómo 10,1 millones de pesos pueden inducir un comportamiento de encadenamiento sin modificar el modelo base.
- Investigación sobre reescritura de tokens en prompts: el mecanismo de sustitución del token del sujeto por la respuesta permite estudiar cómo el modelo utiliza su propia tabla de tokens como memoria de trabajo.
- Comparación de estrategias de entrenamiento: el adaptador de control (`one_pass_control/`) permite contrastar el efecto del bucle frente al entrenamiento sin bucle con los mismos datos y pasos.
- Docencia y divulgación: el ejemplo `python loop.py corn` ilustra de forma reproducible cómo un modelo pequeño aplica reglas encadenadas paso a paso.
- Validación de infraestructura de inferencia en CPU: el script `loop.py` fusiona el adaptador en los pesos base sin necesidad de la librería `peft`, lo que permite probar el flujo en entornos sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card para las 39 cadenas retenidas (195 preguntas, longitudes de 2 a 6 pasos), en float32 y decodificación greedy:

| Configuracion | 1 paso | 2 a 6 pasos |
|---|---|---|
| Este adaptador, con bucle (parada al repetirse la respuesta) | 39/39 | 195/195 |
| Este adaptador, una sola pasada | 39/39 | 0/195 |
| Adaptador de control, una pasada | 23/39 | 0/195 |
| Qwen3-0.6B sin tocar, con bucle (`--adapter none`) | 0/39 | 0/195 |

En el experimento original con semilla 0, el adaptador con bucle alcanzó el 100% frente al 0,0% del adaptador de control. Dos semillas adicionales del mismo experimento reprodujeron el 100% frente al 0,0%. Con el bucle, todas las preguntas se detuvieron por sí solas tras exactamente pasos + 1 iteraciones (promedio de 2,00 a 7,00 para 1 a 6 pasos). El modelo sin adaptador detiene el bucle tras 2 pasadas en todas las preguntas con respuesta incorrecta.

Sobre MMLU (14.042 preguntas, zero-shot): el modelo base sin tocar obtuvo 39,6%; un adaptador de pruebas entrenado de esta forma durante 2.500 pasos obtuvo 33,9% (el dato del adaptador de control de una pasada queda truncado en la model card).

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB para el modelo base en bfloat16 o float32, más el adaptador de 10,1 millones de pesos (aproximadamente 40 MB en float32).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM; también funciona en CPU (el script `loop.py --check` se ejecutó en CPU con float32).
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: el repositorio incluye `loop.py`, que fusiona el adaptador en los pesos base sin necesidad de `peft`. La carga mediante `PeftModel.from_pretrained` debería funcionar por el formato PEFT estándar, aunque no fue probada por el autor. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El bucle requiere pasos + 1 ejecuciones del modelo por pregunta, lo que multiplica el coste de inferencia en función de la longitud de la cadena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NobaraK/qwen3-0.6b-token-loop-proofs | 0,6B base + 10,1M adaptador | No disponible | LoRA con bucle de reescritura de token sobre ontología inventada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en la informacion proporcionada | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Adaptador de control (`one_pass_control/`) | 0,6B base + adaptador equivalente | No disponible | Mismos datos y pasos, sin bucle | Apache 2.0 | Incluido en el mismo repositorio |

No se dispone de datos de benchmarks comparativos con otros adaptadores de razonamiento multi-paso en la información proporcionada.

## Limitaciones y advertencias

- Las reglas son absurdas y contradicen el conocimiento del mundo del modelo: con el adaptador activo, el modelo cree que un maíz es un caballo. No debe usarse para chat ni para nada fuera del formato de prueba.
- El adaptador degrada la capacidad general: en MMLU zero-shot, el modelo base obtiene 39,6% y un adaptador entrenado de esta forma durante 2.500 pasos obtiene 33,9%.
- Los prompts deben escribirse exactamente como en el entrenamiento: sin plantilla de chat, sin tokens especiales, con el nombre "Sam" y una categoría inicial de `chains.json`.
- El modelo solo admite inglés y no tiene capacidades multilingües.
- No soporta tool calling, agentes, visión ni audio.
- La carga mediante `PeftModel.from_pretrained` no fue probada por el autor; solo se validó la fusión manual en `loop.py`.
- El adaptador está pensado como artefacto de investigación; su uso en producción no está recomendado ni documentado.
- No se han publicado resultados de benchmarks comparativos con modelos de la misma categoría en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NobaraK/qwen3-0.6b-token-loop-proofs
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Informe completo: `report.pdf` incluido en el repositorio
- Ontología inventada: `chains.json` incluido en el repositorio
- Script del bucle: `loop.py` incluido en el repositorio
