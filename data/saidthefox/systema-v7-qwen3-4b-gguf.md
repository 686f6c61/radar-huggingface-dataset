# saidthefox/systema-v7-qwen3-4b-GGUF

## Resumen

Systema v7 · Qwen3 4B · GGUF Q4_0 es un ajuste fino de Qwen/Qwen3-4B desarrollado por saidthefox para jugar a Systema Constructum, un juego de ontologia publico en el que agentes nombran, definen, enlazan y juzgan objetos creados por humanos. No es un modelo de proposito general: esta especializado en las tarjetas de prompt del propio juego y su comportamiento esta calibrado sobre los pesos concretos de esta cuantizacion.

El modelo se entreno en diciembre de 2026 a partir de ejemplos del registro publico del juego y de entradas redactadas a partir de notas enciclopedicas breves tomadas de Wikipedia (CC BY-SA 4.0). La peculiaridad tecnica principal es que el ajuste fino se realizo atravesando el redondeo a 4 bits de la build de navegador, de modo que este GGUF Q4_0 contiene exactamente los mismos codigos y escalas que aquella build, sin recuantizar desde los pesos en precision completa. Cualquier GGUF derivado de los pesos F16 (Q8_0, Q4_K_M, etc.) constituye, segun el autor, un modelo distinto a efectos de los umbrales de voto del juego.

El modelo tiene 4.022.468.096 parametros, se distribuye en un unico fichero de 2.269 MB y se publica bajo licencia Apache 2.0. Su relevancia es acotada y muy especifica: sirve como motor de decision para las votaciones del juego (ADVANCE y STRIKE) con umbrales medidos empiricamente, no como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); no se detalla en la model card |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_0 (unico fichero publicado, 2.269 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe una build MLC q4f16_1 en otro repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only, aunque la model card no aporta detalles adicionales sobre atencion, capas ni configuracion interna. El ajuste fino se realizo en diciembre de 2026 sobre ejemplos extraidos del registro publico del juego Systema Constructum y sobre entradas redactadas a partir de notas enciclopedicas breves de Wikipedia bajo CC BY-SA 4.0. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el procedimiento de cuantizacion: el entrenamiento atraveso el redondeo a 4 bits de la build de navegador, y el GGUF Q4_0 publicado copia literalmente cada codigo de 4 bits y cada escala de esa build en lugar de recuantizar desde los pesos en precision completa. Ademas, el modelo se entreno y midio sin modo de razonamiento: la plantilla de chat del fichero escribe siempre el bloque de etiquetas think vacio, independientemente de lo que solicite la aplicacion.

## Capacidades

- Votacion binaria en el juego: emite votos ADVANCE (umbral 0.98) y STRIKE (umbral 0.19) sobre tarjetas de enlace, con probabilidades calibradas sobre estos pesos concretos.
- Nombrado, definicion y enlace de objetos creados por humanos dentro de la ontologia del juego.
- Juicio de enlaces entre entidades segun las tarjetas de prompt v7 del propio juego.
- Generacion de borradores a partir de notas enciclopedicas breves, con posible reproduccion de la redaccion de las notas fuente.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- No soporta tool calling ni function calling segun la informacion disponible.
- No esta disenado para razonamiento multi-paso ni para uso agentico general.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento: siempre desactivado por diseno.

## Casos de uso

- Motor de votacion del juego Systema Constructum: el modelo evalua tarjetas de enlace y emite ADVANCE o STRIKE con las probabilidades calibradas, sustituyendo o acompanando a un jugador humano en las rondas de juicio.
- Nombrado y definicion de entidades: dado un objeto humano, el modelo propone nombre y definicion coherentes con la ontologia del juego, usando las tarjetas v7 como plantilla.
- Enlace de entidades en la ontologia: el modelo decide si dos entradas deben conectarse, tarea para la que fue medido sobre 166 tarjetas reservadas.
- Generacion de borradores enciclopedicos: a partir de notas breves de Wikipedia, produce entradas iniciales que el jugador debe revisar y atribuir a su fuente, tal como exige el juego.
- Despliegue local en escritorio con llama.cpp: el fichero unico de 2.269 MB se carga en el servidor de llama.cpp (probado con la build 11206) para servir peticiones de chat con logprobs.
- Integracion en aplicaciones de modelo que reportan el nombre del modelo: conservando el nombre de fichero `systema-v7-qwen3-4b-Q4_0`, la aplicacion aplica automaticamente los prompts v7 y los umbrales de voto correctos.
- Evaluacion de calibracion en entornos de investigacion: util como caso de estudio de cuantizacion consciente del entrenamiento y de reproducibilidad entre runtimes (CPU con llama.cpp frente a build de navegador).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente mediciones propias sobre las 166 tarjetas de enlace reservadas del juego:

| Metrica | GGUF Q4_0 (llama.cpp, CPU) | Build de navegador |
|---|---|---|
| ADVANCE emitidos | 53 | 55 |
| ADVANCE coincidentes con el tribunal | 47 | 49 |
| STRIKE emitidos | 43 | 42 |
| STRIKE coincidentes con el tribunal | 38 | 37 |
| Tarjetas con el mismo voto | 163 de 166 | referencia |
| Desviacion mediana de probabilidad | 0.002 | referencia |

En una segunda prueba mediante la peticion propia del juego (chat con logprobs, sin interruptor de razonamiento), sobre 117 tarjetas: mismo voto en 116 y probabilidad dentro de 0.018 de la ejecucion anterior. No se ha probado en aplicacion movil; velocidad y memoria en dispositivo no estan medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB para los pesos en Q4_0, mas overhead de contexto y runtime; el autor no publica cifras.
- GPU recomendadas: no disponibles; la unica prueba documentada se realizo en CPU con llama.cpp (build 11206).
- Cabe en GPU de consumo: si, por el tamano del fichero (2.269 MB), en cualquier GPU con al menos 3-4 GB de memoria libre, aunque no hay validacion publicada.
- Opciones de despliegue: llama.cpp (servidor propio, probado); MLC para la build de navegador equivalente; otros runtimes GGUF no verificados.
- Latencia y throughput: no medidos; el autor indica explicitamente que la velocidad en dispositivo esta sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Systema v7 Qwen3-4B GGUF Q4_0 | 4,02 B | no disponible | Juego Systema Constructum | Apache 2.0 | GGUF unico en HF |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible en esta ficha | Proposito general, razonamiento, codigo | Apache 2.0 | Multiples formatos en HF |
| saidthefox/systema-v7-qwen3-4b-q4f16_1-MLC | 4,02 B | no disponible | Mismo juego, build de navegador | Apache 2.0 | MLC |

La comparacion con modelos de proposito general no es significativa: Systema v7 esta calibrado para umbrales de voto concretos y no compite en tareas abiertas. Frente a la build MLC, comparte pesos exactos pero difiere en runtime y en el formato de distribucion.

## Limitaciones y advertencias

- No es un modelo de chat general: solo debe usarse con las tarjetas de prompt v7 del juego; fuera de ese contexto su comportamiento no esta validado.
- El modo de razonamiento esta permanentemente desactivado; la plantilla escribe siempre el bloque de etiquetas think vacio.
- Los umbrales de voto (ADVANCE 0.98, STRIKE 0.19) solo son validos para este fichero Q4_0; un GGUF derivado de pesos F16, Q8_0 o Q4_K_M es, segun el autor, un modelo distinto a esos efectos.
- El nombre del fichero es funcional: debe conservarse `systema-v7-qwen3-4b-Q4_0` para que las aplicaciones apliquen los prompts y umbrales correctos.
- Riesgo de reproduccion literal de la redaccion de las notas de Wikipedia (CC BY-SA 4.0) en los borradores; el juego exige al jugador atribuir la fuente.
- Sin probar en aplicacion movil: velocidad y consumo de memoria en dispositivo desconocidos.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus acotado, el riesgo de comportamiento estereotipado fuera de dominio es alto pero no medido.
- Riesgo de alucinacion: no evaluado; la tarea de generacion de borradores desde notas breves es propensa a completar informacion ausente.
- Idiomas soportados no declarados; no hay garantia de comportamiento fuera del idioma de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B y las notas CC BY-SA 4.0 imponen obligaciones de atribucion sobre el contenido derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saidthefox/systema-v7-qwen3-4b-GGUF
- Build MLC equivalente: https://huggingface.co/saidthefox/systema-v7-qwen3-4b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Juego Systema Constructum: https://systema.quartermachines.website
