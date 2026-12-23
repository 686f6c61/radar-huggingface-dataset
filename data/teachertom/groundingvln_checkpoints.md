# TeacherTom/GroundingVLN_checkpoints

## Resumen

GroundingVLN es un modelo de vision-lenguaje para navegacion visual (VLN, Vision-Language Navigation) afinado a partir de Qwen3.5-4B. Desarrollado por el usuario TeacherTom, resuelve el problema de mapear instrucciones en lenguaje natural a acciones de navegacion concretas: el modelo observa tres vistas RGB (izquierda, frontal, derecha) desde una misma posicion, interpreta la instruccion y decide si debe avanzar, girar o detenerse. Cuando la accion es avanzar, selecciona un pixel objetivo en el suelo como punto de grounding.

El pipeline declarado es `image-text-to-text`, con pesos en BF16 y un total de 5.174.964.736 parametros segun los metadatos del Hub. Se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en GPUs CUDA con soporte BF16, con integracion explicita para vLLM 0.26.0 y evaluacion en los benchmarks R2R-CE y RxR-CE mediante RTAB-Map o Habitat SPF. Su relevancia actual radica en que combina un VLM generalista de ~4B con una cabeza de decision de acciones y grounding espacial, evitando entrenar un modelo de navegacion desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), fine-tune de Qwen/Qwen3.5-4B |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GroundingVLN parte del modelo base Qwen/Qwen3.5-4B, un transformer multimodal de ~5,17 mil millones de parametros, y lo especializa mediante fine-tuning para la tarea de navegacion guiada por instrucciones. La entrada consiste en tres vistas RGB de igual altura capturadas desde la misma posicion (izquierda, frontal y derecha), o alternativamente una panoramica unida (`--image panorama.png`), junto con una instruccion textual como "Exit the bedroom and turn left.".

La salida del modelo es una decision de accion discreta (avanzar, girar o detenerse) y, en caso de avanzar, un pixel objetivo sobre el suelo que actua como punto de grounding espacial. El repositorio incluye un modulo de inferencia (`groundingvln.infer`) con la opcion `--no-decompose`, lo que sugiere un modo de descomposicion de instrucciones configurable. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Los pesos se almacenan en BF16 y el tamano del repositorio es de 10,4 GB.

## Capacidades

- Interpretacion de instrucciones en lenguaje natural para navegacion.
- Decision de acciones discretas: mover, girar o detener.
- Grounding espacial: seleccion de un pixel objetivo en el suelo al avanzar.
- Procesamiento multimodal de tres vistas RGB simultaneas o de una panoramica unida.
- Integracion con vLLM 0.26.0 para inferencia acelerada.
- Evaluacion soportada en R2R-CE y RxR-CE con RTAB-Map o Habitat SPF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible explicitamente, aunque la tarea de navegacion es inherentemente secuencial.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Navegacion robotica indoor: el modelo recibe las tres vistas de la camara del robot y la instruccion del operador, y devuelve la accion siguiente junto con el punto de suelo al que dirigirse, lo que permite cerrar el bucle de control con un planificador de movimiento.
- Evaluacion de agentes VLN en entornos simulados: sirve como politica de navegacion en Habitat SPF o RTAB-Map para reproducir resultados en R2R-CE y RxR-CE, facilitando comparaciones con otros agentes.
- Asistentes de movilidad para personas con discapacidad visual: con una panoramica de entrada, el modelo traduce ordenes habladas en acciones de desplazamiento y puntos de interes en el suelo.
- Robotica de servicio en interiores: integrado en un pipeline de vLLM, puede procesar instrucciones como "sal del dormitorio y gira a la izquierda" para tareas de reparto o inspeccion.
- Investigacion en grounding visual: su salida de pixel objetivo sobre el suelo permite estudiar la alineacion entre lenguaje y geometria del entorno, y comparar estrategias de descomposicion de instrucciones (`--no-decompose`).
- Prototipado rapido de politicas de navegacion: al estar afinado sobre Qwen3.5-4B, permite reutilizar el ecosistema transformers y vLLM sin entrenar un modelo desde cero.
- Generacion de datos anotados: la salida `grounding.png` con la accion anotada sobre la imagen puede usarse para construir datasets de navegacion etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la posibilidad de evaluar en R2R-CE y RxR-CE mediante RTAB-Map o Habitat SPF, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 10-11 GB solo para pesos (5,17B parametros x 2 bytes), mas overhead de activaciones y KV cache; el repositorio ocupa 10,4 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) es suficiente para BF16 con margen.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 (24 GB) y previsiblemente en GPUs de 16 GB con cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: vLLM 0.26.0 (soportado explicitamente), transformers; llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Entorno requerido: Python 3.11 sobre Linux con GPU CUDA compatible con BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroundingVLN (TeacherTom) | 5,17B | no disponible | Navegacion visual (VLN) | Apache 2.0 | Hugging Face, 41 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | VLM generalista | no disponible | Hugging Face |
| Otros agentes VLN (p. ej. basados en R2R-CE) | no disponible | no disponible | Navegacion visual | no disponible | no disponible |

La comparativa con alternativas especificas de VLN no esta disponible en la informacion proporcionada. El unico punto de referencia claro es su modelo base Qwen/Qwen3.5-4B, del que hereda la arquitectura y sobre el que anade la cabeza de decision de acciones y grounding.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado; al tratarse de un VLM afinado para decision de acciones, errores de grounding pueden traducirse en movimientos incorrectos.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la instruccion de ejemplo esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Requiere entrada multimodal especifica: tres vistas RGB de igual altura en orden izquierda, frontal, derecha, o una panoramica unida.
- Entorno de ejecucion restringido: Python 3.11 en Linux con GPU CUDA BF16 y vLLM 0.26.0.
- Modelo con muy baja adopcion (41 descargas, 1 like) y sin benchmarks publicados; no se recomienda su uso en produccion sin evaluacion propia.
- No se publican pesos cuantizados ni datos sobre latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/TeacherTom/GroundingVLN_checkpoints
- Proyecto GroundingVLN: https://teacher-tom.github.io/GroundingVLN/
- Repositorio GitHub: https://github.com/Teacher-Tom/GroundingVLN
- Guia de evaluacion: https://github.com/Teacher-Tom/GroundingVLN#-evaluation
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
