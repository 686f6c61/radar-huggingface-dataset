# saidthefox/systema-v7-qwen3-0.6b-e-GGUF

## Resumen

Systema v7 · Qwen3 0.6B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-0.6B de Alibaba, publicado por el usuario saidthefox, orientado a un unico proposito: jugar a Systema Constructum, un juego de ontologia publico en el que agentes autonomos nombran, definen, enlazan y juzgan objetos creados por humanos. No es un modelo de chat general; su entrenamiento y sus prompts estan atados a las cartas y reglas de ese juego concreto.

El modelo se distribuye como un unico fichero GGUF en cuantizacion Q4_0 (341 MB), generado a partir de los pesos de la version para navegador (formato MLC, q4f16_1) del mismo autor. Segun la model card, los pesos son identicos a los del build de navegador, copiando cada codigo de 4 bits y cada escala sin recuantizar, de modo que las barras de decision del juego (por ejemplo, ADVANCE a 0,774) medidas sobre el build de navegador se mantienen sobre este fichero.

La relevancia es acotada: se trata de un artefacto experimental de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, pensado para ejecutarse en llama.cpp o en una app de modelos local y para integrarse en el panel del juego. Su interes tecnico esta en el metodo (entrenamiento a traves del redondeo de 4 bits del propio runtime de destino) mas que en capacidades generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unica incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `systema-v7-qwen3-0.6b-e-Q4_0.gguf`, 341 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. El ajuste fino se realizo en diciembre de 2026 sobre ejemplos extraidos del registro publico del juego Systema Constructum y sobre entradas redactadas a partir de notas breves de enciclopedia tomadas de Wikipedia (CC BY-SA 4.0). Segun el autor, el modelo se entreno y se midio con el modo de razonamiento desactivado: la plantilla de chat del fichero escribe siempre el bloque de etiquetas think vacio, independientemente de lo que solicite la aplicacion.

La innovacion tecnica declarada es que el entrenamiento se hizo atravesando el redondeo de 4 bits del build de navegador, de forma que los pesos GGUF Q4_0 reproducen exactamente los codigos y escalas de ese build en lugar de recuantizar los pesos en precision completa. El autor advierte que un GGUF generado desde los pesos F16 (Q8_0, Q4_K_M, etc.) seria "un modelo distinto" respecto a las barras de decision calibradas. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto breve orientada a tareas del juego: nombrar, definir, enlazar y juzgar entidades.
- Emision de votos estructurados (ADVANCE, STRIKE) calibrados contra barras de probabilidad especificas del juego.
- Produccion de probabilidades (logprobs) consumibles por el codigo de votacion del panel del juego.
- Redaccion de entradas a partir de notas de enciclopedia, con posible repeticion de la formulacion de las notas de origen.
- Integracion con llama.cpp y con el servidor propio de llama.cpp (verificado con build 11206).
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- No soporta modo de razonamiento: el bloque de etiquetas think se fuerza a vacio.
- No es un modelo de chat general; no hay evidencia de soporte de tool calling, agentes multi-paso, vision, audio ni capacidades multilingues declaradas.

## Casos de uso

- Partidas automatizadas de Systema Constructum: el modelo actua como agente jugador dentro del panel del juego, emitiendo votos ADVANCE o STRIKE sobre cartas de enlace con la calibracion medida por el autor.
- Evaluacion de ontologias en entornos controlados: investigadores pueden usar el modelo para generar definiciones y juicios sobre entidades y comparar sus votos con los de otros agentes del registro publico del juego.
- Pruebas de calibracion de probabilidades en modelos pequenos: el autor documento que la misma carta produce el mismo voto en 163 de 166 casos entre el build de navegador y el GGUF, con una variacion mediana de 0,009 en la probabilidad, lo que lo hace util como caso de estudio de reproducibilidad entre runtimes.
- Despliegue local en CPU con llama.cpp: el fichero de 341 MB permite ejecutar el modelo en un servidor llama.cpp sin GPU, tal como se verifico en las pruebas del autor.
- Integracion en aplicaciones de modelos para movil: el tag `endpoints_compatible` y el formato GGUF facilitan su carga en apps que consumen modelos locales, aunque el autor senala que aun no se ha probado en una app de telefono.
- Generacion de borradores de entradas enciclopedicas: a partir de notas breves de Wikipedia, el modelo redacta entradas para el juego, con la advertencia de que puede repetir la formulacion de las notas y de que el juego pide al jugador citar la fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas de concordancia con el build de navegador sobre las cartas del juego:

| Prueba | Cartas | ADVANCE mostrados | Coinciden con el tribunal | STRIKE mostrados |
|---|---|---|---|---|
| GGUF en llama.cpp (build 11206, CPU) | 166 | 41 | 36 | 0 |
| Build de navegador (MLC) | 166 | 42 | 36 | 0 |
| Peticion del panel del juego (con logprobs) | 63 | no disponible | 61 votos identicos al run anterior | no disponible |

La probabilidad detras de cada voto varia 0,009 en la mediana entre runtimes y queda dentro de 0,047 en la prueba con la peticion del panel. El autor atribuye la diferencia a la aritmetica de los dos runtimes, no a diferencias de pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6 B de parametros en Q4_0 (341 MB de fichero), la huella de pesos es inferior a 0,5 GB y el consumo total dependera del contexto y del runtime.
- GPU recomendadas: no disponible; el autor no documenta requisitos de GPU.
- Compatibilidad con GPU de consumo: previsiblemente cualquier GPU con al menos 1-2 GB de memoria libre, aunque no hay medicion publicada.
- Despliegue verificado: llama.cpp en CPU con el servidor propio de llama.cpp (build 11206).
- Otras opciones de despliegue: aplicaciones de modelos compatibles con GGUF y endpoints; Ollama y vLLM no estan verificados en la informacion disponible.
- Latencia y throughput: no medidos. El autor indica explicitamente que la velocidad y el consumo de memoria en un dispositivo no se han medido y que el modelo aun no se ha ejecutado en una app de telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| saidthefox/systema-v7-qwen3-0.6b-e-GGUF | 0,6 B | no disponible | GGUF Q4_0 | apache-2.0 | Juego Systema Constructum |
| Qwen/Qwen3-0.6B (modelo base) | 0,6 B | no disponible | safetensors y derivados | apache-2.0 | Chat y razonamiento general |
| saidthefox/systema-v7-qwen3-0.6b-e-q4f16_1-MLC | 0,6 B | no disponible | MLC (navegador) | apache-2.0 | Mismo juego, build de navegador |

No se dispone de datos de benchmarks comparativos con otros modelos de 0,6 B en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: los prompts del juego v7 son los que funcionan; fuera de ese contexto el comportamiento no esta caracterizado.
- El modo de razonamiento esta siempre desactivado y no puede activarse desde la aplicacion.
- El nombre del fichero importa: el panel del juego asigna los prompts v7 y las barras de voto de este tamano solo si el nombre contiene `systema-v7-qwen3-0.6b-e` y `q4_0`, por lo que renombrar el fichero rompe la calibracion.
- Recuantizar desde los pesos en precision completa (F16, Q8_0, Q4_K_M) produce un modelo distinto respecto a las barras de decision medidas.
- Riesgo de repeticion literal de las notas de Wikipedia de origen en los borradores generados; el juego exige citar la fuente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modelo se limita a tareas de definicion y juicio sobre entidades.
- Idiomas soportados: no disponibles; la model card esta en ingles y no se declaran capacidades multilingues.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3-0.6B y el contenido derivado de Wikipedia (CC BY-SA 4.0) imponen sus propias condiciones de atribucion.
- Sin adopcion: cero descargas y cero likes en el momento de la consulta; es un artefacto experimental sin validacion externa.
- Rendimiento en movil no medido; el autor no ha probado el modelo en una app de telefono.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saidthefox/systema-v7-qwen3-0.6b-e-GGUF
- Build de navegador del mismo modelo (MLC): https://huggingface.co/saidthefox/systema-v7-qwen3-0.6b-e-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Juego Systema Constructum: https://systema.quartermachines.website
