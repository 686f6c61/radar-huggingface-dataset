# nokeepai/Inkling-2-Mini-Honed-LoRA

## Resumen

Inkling-2-Mini-Honed-LoRA es un adaptador LoRA (PEFT) desarrollado por nokeepai sobre el modelo de razonamiento abierto de pesos abiertos Inkling-2-Mini de Thinking Machines Lab. El adaptador se entrena con aprendizaje por refuerzo para que el modelo base deje de "pensar en exceso" y termine las tareas antes: reduce la longitud del razonamiento, evita bucles repetitivos en el bloque de pensamiento y en las llamadas a herramientas durante sesiones de agente largas, y hace que en tareas de depuracion escriba codigo en lugar de solo hablar de el.

Es la version v1.1 del add-on "Prime": un ajuste de 20 pasos adicionales sobre el adaptador v1.0 orientado especificamente a reducir bucles. Segun la model card, la tasa de bucles en prompts reservados baja de un 1,6 % a un 0,8 % (diferencia emparejada de -0,8 puntos, IC 95 % [-1,9, +0,2]) a temperatura recomendada de 0,6. El repositorio contiene unicamente el adaptador y el script de fusion, no los pesos completos; para uso directo se recomienda descargar los modelos ya fusionados (Prime, Prime-GGUF o Unbound).

La relevancia practica radica en que permite aplicar el ajuste sobre una copia propia del modelo base o auditar el proceso de fusion byte a byte, algo util en entornos de investigacion y en despliegues que necesitan control fino del pipeline de pesos. El tamano del repositorio es de 2,9 GB, con 552 descargas y 12 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE (tags: `moe`) |
| Parametros totales | No disponible (el adaptador tiene rango 32 sobre pesos de atencion y de expertos; no se indica el numero de parametros del adaptador ni del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo fusionado dispone de version GGUF (nokeepai/Inkling-2-Mini-Prime-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling-2-Mini, un modelo de razonamiento de pesos abiertos de Thinking Machines Lab cuya arquitectura es de tipo Mixture of Experts (MoE), segun las etiquetas del repositorio (`moe`, `reasoning`). El LoRA tiene rango 32 y modifica pesos de atencion y de expertos; es un unico adaptador del mismo tamano y forma que la version v1.0, por lo que sustituye al archivo anterior y no se apila sobre el.

El entrenamiento se realizo con aprendizaje por refuerzo: el modelo intentaba tareas y recibia recompensa por completarlas correctamente sin razonamiento desperdiciado, y penalizacion por respuestas que se descontrolaban en longitud. Los 20 pasos adicionales de la v1.1 anaden penalizacion por pasajes repetidos en prompts proclives a bucles. Todos los prompts de entrenamiento fueron benignos (depuracion, matematicas, escritura y preguntas cotidianas), sin solicitudes daninas ni preguntas de benchmarks. Cada paso de entrenamiento incluyo tambien respuestas del propio modelo base para preservar la longitud y calidad originales. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Razonamiento con modo de pensamiento (etiquetas think) de longitud reducida y mas decisivo que el modelo base.
- Generacion de codigo en tareas de depuracion, con tendencia a escribir codigo ejecutable en lugar de limitarse a describir soluciones.
- Reduccion de bucles repetitivos en el bloque de razonamiento y de llamadas repetidas a la misma herramienta con los mismos argumentos.
- Soporte de sesiones de agente multi-paso largas, al disminuir el riesgo de agotar la ventana de contexto por repeticiones.
- Tareas de matematicas, escritura y preguntas cotidianas, segun los tipos de prompt usados en el entrenamiento.
- El adaptador no elimina los rechazos del modelo base: el modelo fusionado se niega aproximadamente con la misma frecuencia que el original, y la v1.1 es ligeramente mas cautelosa que la v1.0 en solicitudes sensibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Sesiones de agente largas con llamadas a herramientas: el ajuste reduce la probabilidad de que el modelo repita la misma llamada con los mismos argumentos, lo que disminuye el consumo de turnos y de contexto en pipelines automatizados de varios pasos.
- Depuracion asistida en entornos de desarrollo: en lugar de describir hipoteticos arreglos, el modelo tiende a escribir codigo, lo que permite integrarlo en flujos donde la salida se ejecuta o se revisa automaticamente.
- Control de coste por token en produccion: al acortar el razonamiento sin degradar la calidad, se reduce el numero de tokens generados por tarea, con impacto directo en facturacion de inferencia y latencia.
- Evaluacion y auditoria de adaptadores: el repositorio incluye el script de fusion, lo que permite reconstruir el modelo publicado byte a byte y comparar resultados, util en equipos de investigacion que validan tecnicas de RL sobre modelos MoE.
- Personalizacion sobre copias propias del modelo base: equipos que ya tienen un fork o una cuantizacion de Inkling-2-Mini pueden aplicar el adaptador mediante el script incluido en lugar de descargar los pesos fusionados.
- Despliegue local con version GGUF: aunque este repositorio contiene el adaptador PEFT, el modelo fusionado equivalente esta disponible en formato GGUF para llama.cpp, LM Studio u Ollama, lo que cubre escenarios de inferencia en maquina propia.
- Investigacion sobre mitigacion de bucles en modelos de razonamiento: la model card publica tasas de bucles con intervalos de confianza al 95 % y comparativas emparejadas entre v1.0 y v1.1, lo que sirve como referencia metodologica para experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta metricas internas de bucles:

| Metrica | Prime v1.0 | Prime v1.1 | Diferencia emparejada (IC 95 %) |
|---|---|---|---|
| Tasa de bucles en prompts reservados (temperatura 0,6) | 1,6 % [0,8; 2,9] | 0,8 % [0,3; 1,8] | -0,8 pts [-1,9; +0,2] |
| Regla de publicacion: tasa de bucles frente a v1.0 | — | -0,9 pts [-1,6; -0,2] | Reduccion fuera del ruido; una metrica de la release quedo por debajo de v1.0 mas alla del ruido |

La model card indica ademas que la v1.1 se publico con esa metrica declarada, y remite a la ficha de Inkling-2-Mini-Prime para la tabla completa de resultados.

## Requisitos de hardware

- VRAM para el adaptador: no disponible de forma aislada; el adaptador pesa dentro de un repositorio de 2,9 GB y se suma a la huella del modelo base Inkling-2-Mini, cuyo tamano de parametros no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles. La model card distingue entre despliegue "en un servidor GPU" (version Prime fusionada) y despliegue "en tu propio ordenador" (version Prime-GGUF para llama.cpp, LM Studio u Ollama).
- GPU de consumo: no se especifica que modelos concretos (RTX 4090, etc.) admitan el modelo fusionado; la existencia de una version GGUF indica que el proyecto contempla ejecucion local, pero sin cifras de VRAM publicadas.
- Opciones de despliegue: PEFT para aplicar el adaptador sobre el modelo base; llama.cpp, LM Studio y Ollama para la version GGUF fusionada.
- Latencia y throughput estimados: no disponibles. Cabe esperar una reduccion del numero de tokens por tarea derivada de la menor tasa de bucles y del razonamiento mas corto, aunque no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| nokeepai/Inkling-2-Mini-Honed-LoRA (este) | Adaptador LoRA v1.1 sobre Inkling-2-Mini | No disponible (rango 32, atencion y expertos) | No disponible | Apache 2.0 | Reduce bucles y razonamiento excesivo; requiere modelo base o fusion |
| nokeepai/Inkling-2-Mini-Prime (fusionado) | Modelo completo fusionado con el adaptador | No disponible | No disponible | Apache 2.0 | Version lista para usar en servidor GPU; recomendada para ejecucion directa |
| nokeepai/Inkling-2-Mini-Prime-GGUF | Version cuantizada en GGUF | No disponible | No disponible | Apache 2.0 | Para llama.cpp, LM Studio y Ollama |
| nokeepai/Inkling-2-Mini-Unbound | Modelo sin censura con adaptador integrado (carpeta `lora-v3.1/`) | No disponible | No disponible | Apache 2.0 | Variante sin censura; la v3.1 incorpora este add-on |
| thinkingmachines/Inkling-2-Mini | Modelo base MoE de razonamiento | No disponible | No disponible | No disponible | Punto de partida sin el ajuste; mayor tasa de bucles segun la model card |

## Limitaciones y advertencias

- Los bucles se reducen, pero no desaparecen: la model card cifra la tasa en un 0,8 % en prompts reservados a temperatura 0,6, con un intervalo de confianza que llega hasta el 1,8 %.
- La regla de publicacion frente a la v1.0 no se cumplio del todo: una metrica de la release quedo por debajo de la version anterior mas alla del ruido, y el proyecto decidio publicar la v1.1 declarandolo explicitamente.
- El modelo fusionado no es "sin censura": los rechazos son aproximadamente igual de frecuentes que en el modelo base, y la v1.1 es algo mas cautelosa en solicitudes sensibles que la v1.0.
- El repositorio contiene solo el adaptador y el script de fusion; no es un modelo autoejecutable. Para uso directo conviene descargar las versiones fusionadas.
- Es un unico adaptador: no se puede apilar sobre el v1.0. La v1.0 permanece accesible en la etiqueta `v1.0` del repositorio.
- No hay datos publicados sobre idiomas soportados, longitud de contexto ni cuantizaciones aplicables al adaptador, por lo que los despliegues multilingues o con contextos muy largos deben validarse empiricamente.
- Los prompts de entrenamiento no incluyeron preguntas de benchmarks ni solicitudes daninas; no se garantiza el comportamiento fuera de los dominios utilizados (depuracion, matematicas, escritura y preguntas cotidianas).
- No se publican resultados en benchmarks estandar, lo que dificulta la comparacion objetiva con otros modelos de razonamiento del mismo tamano.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed-LoRA
- Version fusionada para servidor GPU: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Version GGUF para uso local: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Variante sin censura con el add-on integrado: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Adaptador v1.0 (etiqueta del repositorio): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA/tree/v1.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Organizacion nokeepai en Hugging Face: https://huggingface.co/nokeepai
- Web de nokeep: https://nokeep.ai/?ref=huggingface
- API de nokeep: https://nokeep.ai/api?ref=hf-prime
- X de nokeepai: https://x.com/nokeepai
- X de nikshepsvn: https://x.com/nikshepsvn
- X de mad3man0: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Grafica de tasas de bucles v1.0 frente a v1.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/loops_prime_v31.png
- Grafica de comparativa Prime v1.1 frente al original: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/banner_prime_v31.png
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
