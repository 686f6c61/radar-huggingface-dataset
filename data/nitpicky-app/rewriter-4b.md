# nitpicky-app/rewriter-4b

## Resumen

Nitpicky Rewriter 4B es un modelo de reescritura de texto en inglés, desarrollado por nitpicky-app, obtenido mediante ajuste fino de Qwen/Qwen3.5-4B. Su objetivo es reescribir pasajes para que se lean con más claridad manteniendo la voz del autor original, una tarea para la que no existen benchmarks estándar y que el autor aborda con un conjunto de comprobaciones automáticas propias. El modelo solo reescribe cuando se le pide explícitamente y está pensado para ejecutarse en local sobre CPU con llama.cpp.

Con 4.205.751.296 parámetros y distribuido como un único archivo GGUF cuantizado en 8 bits de 4,5 GB, el modelo prioriza la portabilidad frente a la velocidad: según el autor, procesa 100 palabras en 44,7 segundos en CPU, unas cuatro veces más lento que su variante de 2B. La tasa de reescrituras "utilizables" (mejor de hasta cuatro intentos) es del 82,4% en 250 pasajes de desarrollo, frente al 80,0% del modelo de 2B. Es relevante ahora porque demuestra que un modelo de 4B ajustado específicamente puede superar en una tarea concreta de estilo a modelos generalistas mucho mayores, como Gemma 4 26B-A4B instruct (35,5% de reescrituras utilizables en una prueba anterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits, archivo de 4,5 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (`nitpicky-rewriter-4b-rs4d.Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer del modelo base; la model card no detalla capas, dimensiones ni mecanismos de atención específicos. El autor indica que el modelo aprende a reescribir "solo cuando se le pide", mediante un formato de prompt fijo con instrucción explícita ("Rewrite this text so it reads more clearly, in the writer's own voice:") y parada en el primer salto de línea.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona que el modelo Smaug-Humanizer 12B actuó como "teacher" (profesor) en el proceso, lo que sugiere destilación o generación de datos de entrenamiento a partir de ese modelo. El autor también señala que las comprobaciones automáticas usadas para evaluar están próximas a las empleadas para filtrar los datos de entrenamiento.

## Capacidades

- Reescritura de texto en inglés para mejorar la claridad manteniendo la voz del autor.
- Preservación de nombres propios, números, negación y significado, verificada mediante comprobaciones automáticas del autor.
- Eliminación de frases típicas de IA ("overused AI phrases") según los criterios de evaluación del autor.
- Modo conversacional declarado en los metadatos del Hub (`conversational`).
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp (build 12855 o superior).
- Control de intensidad de la reescritura mediante el campo `Change:` del prompt (el ejemplo usa `mid`; no se detallan otros niveles).
- No se documentan capacidades de razonamiento multi-paso, tool calling, visión, audio ni agentes.

## Casos de uso

- Edición de manuscritos y textos literarios: el modelo reescribe pasajes de libros de dominio público manteniendo el estilo del autor, como muestran los ejemplos de la model card con textos de Robert Louis Stevenson, Arthur Conan Doyle y Louisa May Alcott. Es adecuado porque está entrenado específicamente para conservar la voz original.
- Integración en el editor de escritorio Nitpicky: la aplicación para Windows permite seleccionar texto y elegir "Rewrite", pidiendo hasta cuatro versiones y mostrando la mejor que supera sus comprobaciones. El modelo es el motor de la opción "Best quality".
- Corrección de estilo en documentación técnica o académica en inglés: se puede usar para reformular frases largas o poco claras preservando nombres y cifras, gracias a las comprobaciones de integridad de datos que el autor aplica en su evaluación.
- Procesamiento por lotes en CPU sin GPU: al distribuirse como un único GGUF Q8_0 de 4,5 GB y ejecutarse con llama.cpp, permite reescribir textos en máquinas sin acelerador gráfico, a un coste de unos 44,7 segundos por 100 palabras.
- Humanización de texto generado: la comparativa del autor frente a Smaug-Humanizer 12B (37,5% de reescrituras utilizables frente al 68,0% de su versión 1.7B) sugiere su uso para reducir marcas estilísticas de texto generado por IA.
- Servicio local vía API HTTP: el ejemplo con `llama-server` y una petición `curl` a `/completion` permite integrarlo en un pipeline propio que envíe el prompt con el prefijo `Change: mid` y corte en el primer salto de línea.

## Benchmarks y rendimiento

Evaluación propia del autor sobre 250 pasajes de desarrollo (un rewrite es "utilizable" si cambia realmente la redacción y supera comprobaciones automáticas de nombres, números, negación, significado, estilo y frases de IA):

| Metrica | Rewriter 2B | Rewriter 4B |
|---|---:|---:|
| Utilizables, mejor de hasta cuatro intentos | 80,0% | 82,4% |
| Utilizables, un intento y un reintento | 72,8% | 75,6% |
| Segundos por 100 palabras (CPU) | 10,8 | 44,7 |
| Descarga | 2,0 GB | 4,5 GB |

Comprobación de preservación de significado con dos jueces basados en modelos de lenguaje sobre 920 pasajes:

| Modelo | Juez 1 | Juez 2 | Muestra |
|---|---:|---:|---|
| Rewriter 2B | 6,8% | 7,6% | 920 pasajes |
| Rewriter 4B | 5,6% | 6,6% | muestra más pequeña |

Comparativa del autor con otros modelos (prueba antigua de 200 pasajes con una versión anterior y más pequeña de su rewriter):

| Modelo | Utilizables | Fallos de comprobación de significado | Segundos por 100 palabras |
|---|---:|---:|---:|
| Ours, 1.7B (con un reintento) | 68,0% | 13,5% | 12,2 |
| Smaug-Humanizer 12B (su teacher) | 37,5% | 18,5% | 61,7 |
| Qwen3-1.7B sin ajuste fino | 36,5% | 16,5% | 8,7 |
| Gemma 4 26B-A4B instruct | 35,5% | 5,5% | 24,3 |
| Qwen3.5-2B sin ajuste fino | 18,5% | 10,0% | no medido |

El propio autor advierte de que estas comprobaciones favorecen a sus modelos, que no miden si una reescritura se lee bien y que no ha habido comparación humana. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/tamaño en disco: el archivo GGUF Q8_0 ocupa 4,5 GB; no se publican requisitos de VRAM para otras cuantizaciones.
- Ejecución en CPU: el autor indica que funciona con llama.cpp en CPU (build 12855 o superior) y mide 44,7 segundos por 100 palabras en su entorno de prueba (hardware concreto no especificado).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no se especifica; por tamaño de pesos (4,2B parámetros en 8 bits) sería compatible con GPUs de 8 GB o más, pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: llama.cpp (`llama-server`), la aplicación de escritorio Nitpicky para Windows y endpoints compatibles con el Hub; no se mencionan vLLM, Ollama ni TGI.
- Latencia/throughput: 44,7 segundos por 100 palabras en CPU según el autor; sin datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reescrituras utilizables | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nitpicky Rewriter 4B | 4,2B | No disponible | 82,4% (mejor de 4 intentos) | CC-BY-SA-4.0 | GGUF en HF |
| Nitpicky Rewriter 2B | no disponible | No disponible | 80,0% (mejor de 4 intentos) | no disponible | GGUF en HF, 2,0 GB |
| Smaug-Humanizer 12B | 12B | No disponible | 37,5% (prueba antigua) | no disponible | no disponible |
| Qwen3.5-2B sin ajuste | 2B | No disponible | 18,5% (prueba antigua) | no disponible | no disponible |
| Gemma 4 26B-A4B instruct | 26B totales (MoE) | No disponible | 35,5% (prueba antigua) | no disponible | no disponible |

Los porcentajes de los tres últimos modelos proceden de una prueba anterior del autor con 200 pasajes y una versión más pequeña de su propio rewriter, no directamente comparable con la evaluación de 250 pasajes del 4B. El autor señala además que, en comparación directa sobre los mismos pasajes, el 2B y el 4B estaban "demasiado cerca para decidir".

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El modelo en bruto no incluye las comprobaciones de la aplicación: el autor recomienda leer cada reescritura antes de usarla porque se cuelan más errores.
- Riesgo de cambio de significado: los jueces automáticos detectaron cambios de significado en el 5,6% y el 6,6% de los casos (dos jueces, muestra pequeña), cifras que el autor califica de aproximadas.
- Las métricas de evaluación son del propio autor, favorecen a sus modelos y no han sido validadas por personas ni por terceros.
- Las pruebas se hicieron sobre pasajes que ayudaron a elegir entre versiones del modelo, por lo que el rendimiento en texto nuevo será algo menor.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- La model card no documenta sesgos, longitud de contexto oficial ni el proceso de entrenamiento con detalle.
- El rendimiento en CPU es lento (44,7 segundos por 100 palabras), lo que limita su uso interactivo sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitpicky-app/rewriter-4b
- Colección de rewriters del autor: https://huggingface.co/collections/nitpicky-app/rewriting-6b328166162a2412661f5516
- Aplicación Nitpicky (GitHub): https://github.com/nitpicky-app/nitpicky
- Descargas de la aplicación: https://github.com/nitpicky-app/nitpicky/releases/latest
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
