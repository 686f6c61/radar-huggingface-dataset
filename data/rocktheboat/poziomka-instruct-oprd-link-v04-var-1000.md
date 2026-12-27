# RockTheBoat/poziomka-instruct-OPRD-Link-v04-var-1000

## Resumen

Poziomka Instruct · OPRD-Link v0.4 · Var · step 1000 es un punto de control experimental derivado de `cpral/poziomka_instruct_eksperyment_bieg15_5214`, publicado por el usuario RockTheBoat. Se trata de un modelo de arquitectura MoE (`bailing_moe`) de aproximadamente 4.119.797.632 parametros totales, orientado al idioma polaco (`pl`), y entrenado mediante destilacion de conocimiento con el metodo OPRD-Link.

El modelo corresponde a los pesos "Standalone D25" de la ejecucion Run15 tras 1000 actualizaciones: cada actualizacion combino 64 respuestas on-policy y 8 conversaciones de replay supervisadas. Su relevancia es limitada y de caracter experimental: las evaluaciones disponibles (tres evaluaciones Łodyga) arrojan una media de 2,24, apenas por encima del valor 2,25 de Run15, lo que sugiere una mejora marginal y no concluyente.

La ficha documenta un artefacto de investigacion en fase temprana, con licencia no especificada, cero descargas y sin benchmarks publicos. Es relevante para quienes siguen experimentos de destilacion OPRD-Link o necesitan reproducir el linaje de modelos Poziomka, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`bailing_moe`, segun tags del Hub) |
| Parametros totales | 4.119.797.632 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con codigo personalizado, `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing_moe`, un transformer con mezcla de expertos. Los metadatos del Hub indican un total de 4.119.797.632 parametros, aunque no se especifica el numero de parametros activos ni el de expertos o capas. El repositorio ocupa 8,2 GB y contiene pesos en formato safetensors junto con codigo de modelo personalizado que requiere `trust_remote_code`.

El entrenamiento se realizo en el marco del metodo OPRD-Link (codigo en GitHub: adamo1139/OPRD-Link). Segun la model card, durante 1000 actualizaciones se combinaron 64 respuestas on-policy con 8 conversaciones de replay supervisadas por paso. Los objetivos de norma de gradiente por bloque se repartieron al 50% entre emparejamiento de desviacion estandar "White Conditional" y replay supervisado. PowerOPD se desactivo y los routers permanecieron congelados. La tasa de aprendizaje alcanzo 1e-5 tras cinco pasos de calentamiento. El NLL con prefijo fijo en el paso 1000 fue de 0,70354.

## Capacidades

- Generacion de texto en polaco, con fit a instrucciones segun el nombre y el linaje del punto de control.
- Entrenado para comportamiento de conversacion en polaco mediante pruebas Łodyga (conversacion multi-turno).
- Capacidad de destilacion de conocimiento y comportamiento on-policy derivado del metodo OPRD-Link.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay evidencia de capacidades de agente.
- Capacidades multilingues: unicamente polaco declarado; no consta soporte para otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en destilacion de conocimiento: el modelo sirve como punto de control para analizar el efecto de 1000 pasos de OPRD-Link con routers congelados y PowerOPD desactivado, comparando el NLL de prefijo fijo (0,70354) frente a otros pasos y configuraciones.
- Reproducibilidad de experimentos: al publicar los pesos Standalone D25 del Run15, permite replicar las evaluaciones Łodyga y verificar la solidez de la puntuacion media de 2,24.
- Desarrollo de asistentes conversacionales en polaco en entorno experimental: un equipo editorial o de investigacion puede probar el modelo como linea base de una conversacion en polaco sin exponerlo a usuarios finales.
- Generacion de texto en polaco para tareas internas de baja criticidad: dado que no hay benchmarks publicos ni licencia declarada, su uso encaja en prototipos o entornos cerrados.
- Estudio comparativo de modelos MoE de 4B parametros: su arquitectura `bailing_moe` con 4.119.797.632 parametros permite comparar curvas de aprendizaje o de evaluacion frente a alternativas.
- Pruebas de integracion de codigo personalizado (`custom_code`): el modelo es un caso de prueba para validar flujos de carga con `trust_remote_code` en entornos aislados, revisando antes el codigo incluido.

## Benchmarks y rendimiento

Los unicos datos disponibles son las evaluaciones Łodyga descritas en la model card:

| Evaluacion | Resultado |
|---|---|
| Media Łodyga (tres evaluaciones) | 2,24 (rango 2,09-2,40) |
| Puntuacion por turno | 2,48 y 2,01 |
| Run15 | 2,25 |
| D24 Var-50 (tl no comparable, 5e-6) | 2,36 |
| NLL con prefijo fijo, paso 1000 | 0,70354 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparacion con D24 Var-50 no es aislada, segun el propio autor, porque emplea una tasa de aprendizaje distinta (5e-6 frente a 1e-5).

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.119.797.632 parametros totales, una carga en fp16 requeriria en torno a 8-9 GB de pesos, mas el espacio de activaciones y KV-cache; el tamaño del repo (8,2 GB) es consistente con esa cifra. Los valores exactos de cuantizacion no estan disponibles.
- GPU recomendadas: no disponibles en la informacion proporcionada; por volumen de pesos, cabe en GPU consumer de gama alta (categorias con 12 GB o mas de VRAM, como RTX 3060 12 GB, RTX 4070 Ti Super o RTX 4090) si se cuantiza o se dispone de memoria suficiente, pero no se proporcionan medidas de latencia.
- Cabe en consumer GPU: si, segun los parametros totales, aunque sin cifras oficiales ni garantias de rendimiento.
- Opciones de despliegue: no disponibles. El repositorio requiere `trust_remote_code` por el codigo personalizado, por lo que la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Instruct OPRD-Link v0.4 Var-1000 | 4.119.797.632 | no disponible | Łodyga 2,24 | no disponible | Peso experimental, 0 descargas |
| Poziomka Instruct bieg15 (base) | no disponible | no disponible | Run15 Łodyga 2,25 | no disponible | Punto de partida del linaje |
| D24 Var-50 | no disponible | no disponible | Łodyga 2,36 | no disponible | Mismo linaje, tasa de aprendizaje distinta |

Los modelos comparados pertenecen al mismo linaje experimental. No se dispone de referencias a modelos de 4B parametros de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no consta permiso explicito para uso comercial ni para redistribucion; debe consultarse con el autor antes de integrar en producto.
- Rendimiento marginal: la media Łodyga de 2,24 esta por debajo del Run15 (2,25) y del D24 Var-50 (2,36), y la comparacion con este ultimo no aísla la duracion del entrenamiento segun el autor.
- Riesgo de alucinacion: no documentado por el autor; sin benchmarks ni evaluaciones de seguridad publicas.
- Codigo personalizado: la carga requiere `trust_remote_code`; la propia model card recomienda revisar el codigo incluido antes de habilitarlo.
- Idioma: solo se declara polaco; no hay evidencia de un rendimiento util en castellano ni en ingles.
- Uso en produccion: se trata de un punto de control experimental (etiqueta `experimental`), con 0 descargas y 0 me gusta, sin datos de contexto, cuantizacion ni licencia.
- Sesgos: no disponibles; no hay evaluacion de sesgos ni de contenido perjudicial.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v04-var-1000
- Codigo de entrenamiento OPRD-Link: https://github.com/adamo1139/OPRD-Link
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
