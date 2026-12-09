# zerocopyeng/gemma-4-26b-a4b-mast-planning

## Resumen

`zerocopyeng/gemma-4-26b-a4b-mast-planning` es un adaptador LoRA de rango 192 (resultado de fusionar tres adaptadores de rango 64) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token. Lo desarrolla el equipo liderado por @RaulMalik (organizacion zerocopyeng) para la competicion White Circle Halo, en la pista `ft-gemma`, y su proposito concreto es ensenar al modelo a planificar el despliegue de estaciones base 5G (masts) en un campus universitario modelado con trazado de rayos.

El adaptador convierte al modelo generalista en un agente de planificacion que lee un brief de cliente, prueba disposiciones de antenas mediante una herramienta `simulate` (hasta seis ejecuciones) y presenta una propuesta final con una herramienta `submit`. La relevancia practica esta en que demuestra una mejora sustancial y medible sobre el modelo base en una tarea de ingenieria de radio: la puntuacion normalizada de plan pasa de 0,586 a 0,838 en el split held-out y de 0,579 a 0,828 en emplazamientos nunca vistos, con una reduccion drastica de violaciones de restricciones del cliente (5 frente a 72 en 3.600 episodios).

El modelo se distribuye como adaptador PEFT (safetensors, 0,3 GB) bajo licencia Apache 2.0, con pesos base sujetos a la licencia de Gemma 4. Se entreno con un pipeline en tres fases: aprendizaje supervisado sobre episodios de un profesor de busqueda, seguido de dos rondas de GRPO asincrono sobre la recompensa del simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26.000 millones (modelo base); adaptador de rango 192 sobre proyecciones de atencion |
| Parametros activos | 4.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor sirve con `--dtype auto` en vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (adaptador); pesos base bajo licencia Gemma 4 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion del modelo de lenguaje del base Gemma 4 26B-A4B, un transformer con mezcla de expertos de 26.000 millones de parametros totales y 4.000 millones activos por token. El entrenamiento se hizo con Halo 1.3.0 en tres etapas encadenadas, cada una sobre el resultado fusionado de la anterior, siempre con el modo de razonamiento desactivado: primero un ajuste supervisado de una epoca sobre las 16.000 filas de `mast-planning-teacher-episodes` (episodios generados por un profesor de busqueda clasico, sin intervencion de ningun modelo de lenguaje); despues GRPO asincrono sobre la recompensa del entorno durante 24 pasos de 48 episodios sobre el split `train` de `mast-planning-scenarios`; y finalmente otros 36 pasos de GRPO asincrono. La fusion de los tres adaptadores de rango 64 da un unico adaptador de rango 192 con escala 1.

La innovacion tecnica destacable no esta en la arquitectura del modelo sino en el diseno del entorno de entrenamiento: un simulador de trazado de rayos actua como funcion de recompensa y el modelo aprende a usarlo como herramienta (tool use) dentro de un bucle de planificacion de varios pasos, lo que constituye un caso de RL con recompensa verificable en un dominio de ingenieria fisica.

## Capacidades

- Planificacion de agentes con uso de herramientas: lee un brief, invoca `simulate` hasta seis veces y llama a `submit` con la propuesta final.
- Razonamiento multi-paso orientado a objetivos con restricciones de cliente verificables.
- Generacion de texto conversacional (pipeline `text-generation`).
- Tool calling estructurado, con parser `gemma4` en vLLM y soporte de `--enable-auto-tool-choice`.
- Conocimiento general preservado: en la comprobacion del autor responde 97/100 en GSM8K, 162/200 en MMLU, 20/20 instrucciones y 22/22 prompts de uso de herramientas.
- Dominio especifico: planificacion de estaciones base 5G en un campus con trazado de rayos.
- Modo de razonamiento (thinking) disponible en el base, aunque el adaptador se entreno y evalua con razonamiento desactivado.

## Casos de uso

- Planificacion de redes 5G en recintos acotados: el modelo recibe el brief de cobertura y restricciones de un cliente y propone una disposicion de estaciones base, usando el simulador como caja de pruebas antes de entregar. Es adecuado porque fue entrenado exactamente con esa recompensa.
- Generacion de puntos de partida para optimizacion clasica: segun el autor, una busqueda clasica que arranca desde las seis propuestas del modelo alcanza 0,918 en 30 ejecuciones de simulador, frente a 0,846 si arranca de una solucion greedy; el modelo sirve como inicializador de alta calidad.
- Automatizacion de estudios de viabilidad: dado un brief y un modelo de campus, el agente puede producir una propuesta preliminar en minutos, reduciendo el trabajo manual de exploracion de alternativas.
- Evaluacion de restricciones regulatorias o de cliente: el adaptador reduce las violaciones de restricciones de 72 a 5 en 3.600 episodios, lo que lo hace util como filtro previo en flujos donde el incumplimiento es costoso.
- Agente de tool use en pipelines de simulacion: integrable via vLLM con `--enable-auto-tool-choice` y el parser `gemma4`, puede encadenarse a un simulador propio en un servicio de planificacion.
- Base para fine-tuning en otros dominios de ingenieria con simulador: el esquema (profesor de busqueda + GRPO asincrono sobre recompensa de simulador) es reutilizable para planificacion de sensores, antenas o emplazamientos en otros recintos.
- Docencia e investigacion en RL con recompensa verificable: el adaptador y sus etapas intermedias estan publicados, lo que permite reproducir el pipeline y estudiar la contribucion de cada fase.

## Benchmarks y rendimiento

Puntuacion normalizada de plan (0 = plan aleatorio, 1 = busqueda de referencia del autor). Evaluacion de 600 episodios por semilla (200 escenarios x 3), razonamiento desactivado, temperatura 1,0, seis ejecuciones de simulador.

| Split | Modelo | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---|---|---|---|---|
| Held-out | `google/gemma-4-26B-A4B-it` | 0,597 | 0,588 | 0,574 | 0,586 |
| Held-out | Adaptador fusionado en el base | 0,837 | 0,840 | 0,836 | 0,838 |
| Novel sites | `google/gemma-4-26B-A4B-it` | 0,578 | 0,584 | 0,573 | 0,579 |
| Novel sites | Adaptador fusionado en el base | 0,831 | 0,826 | 0,825 | 0,828 |

Otros datos reportados por el autor:

| Prueba | Modelo base | Adaptador |
|---|---|---|
| Escenarios nuevos (200, semilla 0) | 0,578 ± 0,014 | 0,840 ± 0,005 |
| Violaciones de restriccion (3.600 episodios) | 72 | 5 |
| GSM8K (100 problemas) | 98 | 97 |
| MMLU (200 preguntas) | 160 | 162 |
| Instrucciones (20) | 20 | 20 |
| Prompts de tool use (22) | 22 | 22 |
| Busqueda clasica desde sus 6 ejecuciones (held-out, 30 ejecuciones de simulador) | no aplica | 0,918 (0,846 desde greedy) |

Servido como adaptador en vLLM sobre H200, semilla 0: 0,838 en held-out y 0,834 en novel sites, frente a 0,837 y 0,831 con los pesos fusionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; el autor reporta que en una H100 de 80 GB el servidor vLLM no arranca porque el base y los buffers LoRA dejan solo 0,4 GiB para la cache KV.
- GPU recomendadas: H200 (validada por el autor); H100 de 80 GB insuficiente para el despliegue conjunto de base + adaptador en la configuracion descrita.
- GPU de consumo: no cabe en GPU de consumo con el base sin cuantizar; no se han publicado resultados con cuantizacion.
- Opciones de despliegue: vLLM (imagen `halo:vllm-0.32.0-1.3.0`) con `--enable-lora --max-lora-rank 256`, `--moe-backend triton`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4`; alternativa: pesos fusionados en `zerocopyeng/gemma-4-26b-a4b-mast-planning-merged`, que un servidor carga sin flags de LoRA.
- Latencia y throughput: no disponibles. El coste por episodio incluye hasta seis ejecuciones del simulador, que dominan el tiempo total.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores de la misma competicion en la informacion disponible. La comparacion directa disponible es contra el modelo base:

| Modelo | Parametros | Contexto | Puntuacion held-out | Puntuacion novel sites | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | no disponible | 0,586 | 0,579 | Gemma 4 | Hugging Face |
| Este adaptador (fusionado) | 26B totales / 4B activos + LoRA rango 192 | no disponible | 0,838 | 0,828 | Apache 2.0 (adaptador) | Hugging Face |

## Limitaciones y advertencias

- Dominio muy restringido: un unico campus y un unico formato de brief. El split novel cambia los emplazamientos, no los edificios.
- Una busqueda greedy con 60 ejecuciones de simulador alcanza 0,908, por encima del modelo; el plan del modelo debe tratarse como punto de partida de una busqueda, no como solucion final.
- La recompensa proviene del simulador; ningun plan se construyo ni midio en campo.
- Con razonamiento activado y un limite de 2.048 tokens, tanto el adaptador como el base a menudo agotan el presupuesto sin devolver respuesta.
- El adaptador se entreno con razonamiento desactivado; usarlo con thinking activo degrada el comportamiento.
- Riesgo de alucinacion en briefs fuera del formato entrenado o en campus con geometria distinta.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se ha evaluado el comportamiento multilingue del adaptador.
- Licencia: el adaptador es Apache 2.0, pero los pesos base estan sujetos a la licencia de Gemma 4, que impone sus propios terminos de uso comercial.
- Despliegue exigente en memoria: la configuracion vLLM validada requiere H200; en H100 de 80 GB falla al arrancar.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pesos fusionados: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-merged
- Adaptadores por etapas: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-stages
- Dataset de episodios del profesor: https://huggingface.co/datasets/zerocopyeng/mast-planning-teacher-episodes
- Dataset de escenarios: https://huggingface.co/datasets/zerocopyeng/mast-planning-scenarios
- Writeup en Spaces: https://huggingface.co/spaces/zerocopyeng/mast-planning
- Codigo (rama `work`, directorio `ranplan/`): https://github.com/RaulMalik/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
