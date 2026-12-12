# Thox-ai/ThoxMeshGroup-30B-A3B

## Resumen

ThoxMeshGroup-30B-A3B es un paquete de configuracion publicado por Thox-ai sobre los pesos del modelo Qwen3-30B-A3B de Alibaba Cloud. No se trata de un modelo entrenado: el repositorio de Hugging Face contiene unicamente el Modelfile de Ollama, un manifiesto de release y un fichero JSONL con el denominado THOX Knowledge Pack v0.1 (8 entradas publicas verificadas). Los pesos son byte a byte identicos a los del release upstream de Qwen3-30B-A3B, un transformer de tipo mixture-of-experts con 30B parametros totales y aproximadamente 3B activos por token.

La propuesta de valor del autor es el perfil de sistema empresarial para grupos de trabajo, el prompt pack asociado y una capa de grounding documental limitada. El modelo base subyacente es un MoE de Qwen con licencia Apache-2.0, orientado a generacion de texto y con capacidades multilingues heredadas del entrenamiento original de Qwen, aunque la model card declara unicamente ingles como idioma soportado.

Es relevante ahora como ejemplo de una tendencia creciente: publicaciones que empaquetan modelos abiertos con perfiles de configuracion y evaluaciones propias sin aportar pesos nuevos. Para un desarrollador esto implica que cualquier evaluacion del modelo debe hacerse sobre Qwen3-30B-A3B, y que el valor anadido del paquete reside en el Modelfile y en el Knowledge Pack, no en el comportamiento del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, heredada de Qwen3-30B-A3B |
| Parametros totales | 30B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 8.192 tokens verificados en la evaluacion del autor; el contexto nativo de Qwen3-30B-A3B no se detalla en la informacion disponible |
| Tipos de cuantizacion | No disponible en el repositorio; el build runnable se distribuye via Ollama con un digest de 18,56 GB |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 (heredada de Qwen3); elementos propios de THOX: perfil de sistema, prompt pack y knowledge pack |
| Formato de pesos | Ollama Modelfile como artefacto de despliegue; el repositorio de Hugging Face no contiene pesos (0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-30B-A3B: un transformer con capas de mezcla de expertos que activa aproximadamente 3B parametros de los 30B totales en cada paso de inferencia. Esta configuracion busca un equilibrio entre capacidad y coste computacional, ya que el coste por token se aproxima al de un modelo denso de 3B mientras que la capacidad de representacion se acerca a la de un modelo de 30B. Los detalles finos de la arquitectura (numero de capas, dimension del modelo, numero de expertos, atencion) no se recogen en la informacion proporcionada y deben consultarse en la model card de Qwen3-30B-A3B.

No hay entrenamiento ni ajuste fino por parte de Thox-ai. El autor declara explicitamente que no ha entrenado, ajustado ni modificado los pesos, que son byte a byte identicos al release upstream. El trabajo de THOX consiste en un perfil de sistema (que incluye un bloque de grounding con el principio de marca enunciado de forma literal y una seccion de estado en vivo), un prompt pack para grupos de trabajo y el Knowledge Pack v0.1 con 8 entradas verificadas en formato JSONL. No se documenta ningun proceso de RLHF, DPO ni decodificacion especulativa adicional.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-30B-A3B.
- Razonamiento y respuesta a preguntas con grounding limitado a las 8 entradas del THOX Knowledge Pack v0.1.
- Soporte de conversaciones multi-turno dentro de la ventana de contexto verificada de 8.192 tokens.
- Aislamiento por grupos: el perfil de sistema define los grupos como dominios de seguridad aislados, de modo que el trabajo entre grupos o entre sedes requiere una concesion explicita de politica. Esta restriccion la aplica la aplicacion anfitriona, no el modelo.
- Capacidades multilingues potenciales heredadas de Qwen3, aunque la model card solo declara ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente interno de grupo de trabajo: el modelo responde consultas de un equipo concreto dentro de su dominio de seguridad, y el aislamiento entre grupos lo impone la aplicacion anfitriona mediante concesiones de politica explicitas.
- Preguntas y respuestas empresariales con grounding: las respuestas sobre la plataforma THOX se apoyan en las 8 entradas verificadas del Knowledge Pack v0.1, lo que limita el alcance factual a ese conjunto y reduce el riesgo de invencion en ese dominio concreto.
- Borradores de colaboracion multi-sede: el modelo genera textos de trabajo que el sistema anfitrion filtra segun permisos de acceso antes de compartirlos entre sedes.
- Despliegue en estaciones de trabajo con GPU de 16 GB: el autor reporta una huella cargada de 14,99 GB con contexto de 8.192 tokens, lo que permite ejecutarlo en hardware de gama alta de consumo mediante Ollama.
- Generacion de texto de formato largo: con 53,68 tokens por segundo medidos en un host compartido, resulta viable para redaccion de documentos internos de extension media.
- Prototipado rapido de asistentes corporativos: al ejecutarse con un unico comando de Ollama, sirve para validar flujos de trabajo antes de invertir en infraestructura de inferencia dedicada.
- Evaluacion comparativa de configuraciones: util para equipos que quieran medir el efecto de un perfil de sistema y un prompt pack sobre un modelo base fijo, ya que los pesos no cambian.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Throughput en generacion larga | 53,68 tok/s | 3.085 tokens evaluados, host compartido x86_64, GPU de clase 16 GB, 2026-11-01 |
| Huella de memoria cargada | 14,99 GB | VRAM y RAM del sistema segun planificacion del runner, contexto de 8.192 |
| Carga con contexto de 8.192 | Exito | Digest base qwen3:30b-a3b, 18,56 GB |
| Factory smoke | 3/3 respondidas | Incluye una trampa de topologia fabricada |
| Grounding del Knowledge Pack | 8/8 temas | Respuestas a partir de los pasajes verificados suministrados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el throughput debe interpretarse como un suelo en condiciones de host compartido y no como un perfil de estacion de trabajo dedicada.

## Requisitos de hardware

- VRAM estimada: 14,99 GB de huella cargada segun la medicion del autor, combinando VRAM y RAM del sistema segun la planificacion del runner.
- GPU recomendadas: el autor cita una GPU de clase 16 GB sin especificar modelo; por capacidad encajan tarjetas con 16 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM, como las de gama alta de las familias RTX 4080 y 4090, siempre que el runner pueda delegar parte de las capas a RAM del sistema.
- Opciones de despliegue: Ollama es la via documentada y soportada (`ollama run Thox-ai/thoxmeshgroup-30b-a3b`). No se documentan integraciones con vLLM, llama.cpp, TGI ni otros servidores de inferencia.
- Latencia y throughput: 53,68 tokens por segundo en generacion de formato largo, medidos el 2026-11-01 en un host compartido. La latencia por token no se reporta de forma separada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThoxMeshGroup-30B-A3B | 30B | ~3B | 8.192 verificado | Apache-2.0 | Modelfile de Ollama | Paquete de configuracion; pesos identicos al base |
| Qwen3-30B-A3B | 30B | ~3B | No disponible en esta informacion | Apache-2.0 | Pesos originales de Qwen | Modelo base upstream; misma arquitectura y pesos |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de otros modelos comparables |

La comparacion mas directa es con el propio Qwen3-30B-A3B, del que este paquete no se diferencia en pesos. Cualquier diferencia de comportamiento proviene exclusivamente del perfil de sistema y del prompt pack. No se dispone de datos de benchmarks que permitan comparar el rendimiento con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son identicos a Qwen3-30B-A3B, por lo que no cabe esperar mejoras de capacidad respecto al base.
- El repositorio de Hugging Face no contiene pesos (0,0 GB); solo el Modelfile, el manifiesto y el Knowledge Pack. El build ejecutable depende de Ollama y de la descarga del modelo base fijado por digest.
- El grounding factual esta limitado a 8 entradas del Knowledge Pack v0.1; fuera de ese conjunto el modelo puede alucinar como cualquier modelo generativo.
- El aislamiento entre grupos y las concesiones de politica los aplica la aplicacion anfitriona, no el modelo; confiar en el modelo para hacer cumplir el control de acceso es un error de diseno.
- Idioma declarado: solo ingles. El uso en castellano no esta validado por el autor, aunque el modelo base pueda tener capacidades multilingues.
- Ventana de contexto verificada de 8.192 tokens; no se documenta soporte para contextos mayores en este paquete.
- Licencia Apache-2.0 heredada de Qwen3, que permite uso comercial; debe conservarse el aviso de Apache y tenerse en cuenta que los elementos propios de THOX (perfil de sistema, prompt pack, knowledge pack) tienen su propia titularidad.
- El throughput medido en un host compartido no representa el rendimiento en produccion dedicada.
- El perfil de sistema incluye un bloque de grounding con el principio de marca enunciado de forma literal y una seccion de estado en vivo, lo que puede condicionar las respuestas en dominios ajenos al Knowledge Pack.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxMeshGroup-30B-A3B
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Ejecucion en Ollama: `ollama run Thox-ai/thoxmeshgroup-30b-a3b`
- Descarga del paquete: `hf download Thox-ai/ThoxMeshGroup-30B-A3B --local-dir ./ThoxMeshGroup-30B-A3B`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
