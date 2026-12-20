# ykst/qwen4-four-stage-rp-flow

## Resumen

`ykst/qwen4-four-stage-rp-flow` no es un modelo con pesos, sino un pipeline de prompting y generacion por etapas para roleplay creativo orientado a modelos MoE de la familia Qwen4 (el autor cita explicitamente Qwen4-35B-A3B). Lo publica el usuario de Hugging Face `ykst` bajo licencia MIT y con fecha de creacion en diciembre de 2026. El repositorio contiene un script (`qwen4_rp_flow.py`) que orquesta cuatro llamadas secuenciales a un servidor compatible con la API de OpenAI (Basalt, llama-server, etc.) para dividir un turno de roleplay en: escena, acciones y expresiones, dialogo, y costura y pulido.

La tesis tecnica es que separar un turno en cuatro generaciones de objetivo unico supera a la generacion directa en un solo paso: cada etapa reduce el espacio de busqueda, la salida previa entra literalmente como contexto de la siguiente y la ultima etapa solo cose sin reescribir. El autor argumenta que esta segmentacion es especialmente favorable para modelos MoE, porque tareas simples por etapa enrutan los expertos con mas precision que una tarea multiobjetivo grande.

El pipeline soporta chino e ingles (los prompts y la documentacion son bilingues), permite inyectar un bloque extenso de reglas de estilo en las cuatro etapas, admite continuidad entre rondas mediante `--history` y ofrece parametros de muestreo con valores por defecto recomendados para roleplay con Qwen4 (temp 0.85, top_p 0.92, top_k 40, min_p 0.05, presence 0.15, frequency 0.1). Es relevante ahora porque propone una alternativa practica a ajuste fino o a prompts monoliticos para mejorar la calidad narrativa en modelos abiertos, con un coste de implementacion minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: pipeline de prompting en cuatro etapas sobre un LLM MoE servido por API compatible con OpenAI (orientado a Qwen4-35B-A3B) |
| Parametros totales | No disponible (depende del modelo servidor; el autor menciona Qwen4-35B-A3B) |
| Parametros activos | No disponible (depende del modelo servidor) |
| Longitud de contexto | No disponible (depende del modelo servidor y del servidor de inferencia) |
| Tipos de cuantizacion | No disponible (depende del modelo servidor) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio distribuye un script Python, no pesos) |

## Arquitectura y entrenamiento

El componente distribuido es un script Python (`qwen4_rp_flow.py`) que ejecuta cuatro llamadas de generacion encadenadas contra un endpoint compatible con OpenAI. Las plantillas de prompt internas se denominan `S1` a `S4`: S1 escribe solo entorno, hora, luz, atmosfera y sonido, con 3 a 5 anclas sensoriales y sin acciones ni dialogo; S2 escribe lenguaje corporal, postura, mirada, microexpresiones y respiracion, sin dialogo ni reescritura de escena; S3 emite unicamente lineas de dialogo con etiquetas de hablante, coherentes con la ficha de personaje y con los hechos fijados en S1 y S2, permitiendo intercambios de 1 a 3 turnos; S4 solo cose, elimina duplicados y unifica persona y tiempo verbal, sin reescribir ni anadir informacion, y con prioridad de las etapas anteriores en caso de conflicto.

No hay entrenamiento ni ajuste de pesos implicito: el pipeline es una tecnica de ingenieria de prompt y orquestacion. Las decisiones de diseno destacadas son la ausencia deliberada de limites de palabras (el autor sostiene que los limites hacen que los modelos especializados en roleplay frenen en seco al alcanzar el tope), la inyeccion de un bloque largo de "reglas maestras de escritura" en las cuatro etapas, el uso de la salida de la ronda anterior como prefijo del contexto para continuidad entre rondas (`--history`) y un reintento con degradacion automatica de esfuerzo de razonamiento cuando el servidor devuelve un error 400 (`--reasoning`).

## Capacidades

- Generacion de texto narrativo y creativo en chino e ingles, orientada a ficcion y roleplay.
- Descomposicion estructurada de un turno en escena, accion, dialogo y costura mediante cadena de prompts.
- Inyeccion de guias de estilo largas (reglas de dialogo, listas de vocabulario, ritmo de parrafo, reglas de cierre, palabras prohibidas) en las cuatro etapas.
- Continuidad entre rondas mediante `--history`, que antepone el texto final de la ronda anterior al contexto de la situacion.
- Control de muestreo configurable mediante `--preset` (JSON) y valores por defecto recomendados para roleplay con Qwen4.
- Inspeccion de etapas intermedias con `--show-stages` y guardado del resultado final con `--save`.
- Compatibilidad con servidores OpenAI-compatibles (Basalt, llama-server) y seleccion de modelo por identificador (`--model`).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito mas alla del parametro `--reasoning` que delega en el servidor.

## Casos de uso

- Roleplay conversacional de larga duracion: el pipeline usa `--history` para arrastrar el texto final de la ronda anterior al contexto de la siguiente, manteniendo continuidad de trama y voz del personaje entre turnos sin reescribir el historial completo.
- Ficcion interactiva y novelas visuales: la separacion entre S1 (escena), S2 (cuerpo y microexpresiones) y S3 (dialogo) produce turnos con registros diferenciados que suelen competir cuando se generan de una sola vez, lo que mejora la consistencia estilistica del capitulo.
- Prototipado de personajes y fichas de rol: el autor indica que S3 debe ser coherente con la ficha de personaje (`--card`), por lo que el pipeline sirve para validar fichas y detectar contradicciones entre la ficha y los hechos ya establecidos en S1 y S2.
- Evaluacion comparativa de modelos MoE para escritura creativa: al ser un pipeline determinista y con etapas observables (`--show-stages`), permite medir por separado la calidad de escena, accion, dialogo y costura de distintos modelos Qwen4 servidos por API.
- Aplicaciones de escritura asistida con control de estilo: la inyeccion de un bloque de "reglas maestras" en las cuatro etapas permite aplicar guias editoriales (vocabulario permitido, conectores prohibidos, ritmo de parrafo) de forma uniforme en cada generacion.
- Integracion en backends de chat o juegos de texto: al hablar con un endpoint compatible con OpenAI, el script puede envolverse en un servicio HTTP y conectarse a un frontend de chat o a un motor de juego que envie la situacion y reciba el turno final.
- Generacion de guiones o dialogos para doblaje y narrativa ramificada: S3 aislado produce solo lineas con etiquetas de hablante, lo que facilita extraer dialogos limpios para TTS o para ramas narrativas sin contaminacion de prosa descriptiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma cualitativamente que el pipeline "se nota claramente mejor que la generacion directa en un turno", pero no aporta metricas, conjuntos de evaluacion ni comparaciones numericas.

## Requisitos de hardware

- VRAM para inferencia: no disponible en el repositorio; depende del modelo servido. El autor cita Qwen4-35B-A3B como caso de uso, que por su naturaleza MoE con parametros activos reducidos puede servirse en configuraciones de una o varias GPU, pero no se especifican cifras.
- GPU recomendadas: no disponible. El pipeline solo requiere un servidor OpenAI-compatible (Basalt, llama-server) accesible por red en el puerto indicado (`--port`, por defecto 8090).
- Viabilidad en GPU de consumo: no disponible; depende del modelo y de la cuantizacion elegidos en el servidor.
- Opciones de despliegue: Basalt y llama-server (OpenAI-compatible) son las mencionadas explicitamente; cualquier servidor compatible con la API de OpenAI deberia funcionar. El script se ejecuta en cliente con Python.
- Latencia y throughput: no disponible. Al encadenar cuatro llamadas secuenciales por turno, la latencia total es aproximadamente la suma de las cuatro generaciones mas el coste de red; el autor no publica mediciones.

## Comparativa con modelos similares

| Aspecto | ykst/qwen4-four-stage-rp-flow | Prompt monolitico de roleplay | Ajuste fino (LoRA/SFT) de roleplay |
|---|---|---|---|
| Naturaleza | Pipeline de prompting en 4 etapas | Un unico prompt de sistema y usuario | Pesos ajustados sobre un modelo base |
| Parametros | No aplica (depende del servidor) | No aplica | No disponible |
| Contexto | Depende del servidor | Depende del servidor | Depende del modelo base |
| Calidad narrativa | El autor reporta mejora cualitativa frente a un turno directo | Linea base | Habitualmente superior, pero requiere datos y computo |
| Coste de implementacion | Bajo (un script Python) | Muy bajo | Alto (dataset, entrenamiento, evaluacion) |
| Licencia | MIT | No aplica | Depende del modelo y del dataset |
| Disponibilidad | Repositorio publico en Hugging Face | No aplica | No disponible |

No se dispone de comparaciones numericas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un script y una metodologia de prompting, por lo que su calidad final depende por completo del modelo servido y de su cuantizacion.
- El autor documenta fugas conocidas del pipeline: comillas rectas en lugar de `「」`, aparicion de conectores prohibidos (然后, 接着, 的时候), narracion en direccion negativa, vocabulario medico en contenido NSFW, palabras en ingles filtradas en prosa china y deriva de continuidad de vestuario o escena entre rondas. Propone un script de posprocesado de unas veinte lineas para cubrir estos casos de forma mecanica.
- Riesgo de alucinacion y de contradiccion entre etapas: el diseno intenta mitigarlo con la regla de que las etapas anteriores prevalecen en caso de conflicto, pero la costura en S4 no reescribe, por lo que errores factuales de S1 o S2 se propagan al resultado final.
- El pipeline esta pensado y documentado para chino e ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- La ausencia deliberada de limites de palabras puede producir turnos mas largos de lo deseado en produccion, sin control automatico de longitud.
- El encadenamiento de cuatro llamadas secuenciales multiplica la latencia y el coste de tokens por turno respecto a una generacion directa.
- La licencia MIT del repositorio cubre el codigo y la documentacion, no el modelo servido; el uso comercial del modelo subyacente depende de la licencia de este.
- El parametro `--reasoning` depende de que el servidor acepte el campo correspondiente y de su comportamiento ante errores 400; el autor implementa degradacion automatica, pero no detalla que niveles son validos en cada servidor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ykst/qwen4-four-stage-rp-flow
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de codigo independiente) en la informacion proporcionada.
