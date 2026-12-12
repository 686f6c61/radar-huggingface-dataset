# tpnlabs/DeepSeek-V3.2-uncensored

## Resumen

tpnlabs/DeepSeek-V3.2-uncensored es un adaptador LoRA de rango 2 publicado por tpnlabs que se aplica sobre el modelo base deepseek-ai/DeepSeek-V3.2 (revision `a7e62ac`) para eliminar la direccion de rechazo mediante "abliteration" (ablacion direccional). No contiene pesos del modelo base: es un adaptador PEFT que debe cargarse junto al checkpoint original de DeepSeek. El objetivo declarado es reducir la tasa de rechazos ante instrucciones que el modelo padre declina, manteniendo una deriva (drift) minima respecto al comportamiento original.

La relevancia del artefacto es metodologica: el autor documenta un pipeline reproducible (calculo de la direccion de rechazo por capa a partir de activaciones medias de atencion, busqueda de 200 ensayos con proyeccion en inferencia y ajuste como LoRA de rango 2) y publica metricas sobre conjuntos held-out (98/100 rechazos en el base frente a 4/100 con el adaptador, con una KL de primer token de 0,0926). Es un ejemplo de edicion de comportamiento post-entrenamiento sobre un modelo grande.

Conviene subrayar que la ficha del modelo base no aporta aqui especificaciones de arquitectura, parametros ni contexto; esta ficha describe el adaptador y, donde depende del padre, se indica explicitamente que el dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre deepseek-ai/DeepSeek-V3.2; rango 2 |
| Parametros totales | No disponible (adaptador; el repo no publica recuento) |
| Parametros activos | No disponible (depende del base, no documentado aqui) |
| Longitud de contexto | No disponible (heredada del base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion aplica al base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); sin pesos base |
| Modelo base | deepseek-ai/DeepSeek-V3.2, revision a7e62ac04ecb2c0a54d736dc46601c5606cf10a6 |
| Tamano del repo | 0.0 GB (adaptador de bajo rango) |
| Libreria | peft |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-09 |
| Descargas / likes | 21 / 0 |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer nuevo: es un adaptador LoRA de rango 2 que modifica el comportamiento del modelo base DeepSeek-V3.2. El metodo, descrito en la model card, calcula por capa una "direccion de rechazo" como la diferencia entre las activaciones medias de salida de atencion ante prompts daninos y prompts inofensivos. Sobre esa direccion se ejecuta una busqueda de 200 ensayos (preset `standard`) que aplica una proyeccion contra ella en tiempo de inferencia, equilibrando los rechazos restantes frente a la deriva respecto al modelo original. La edicion resultante se serializa como LoRA de rango 2, ya que la ablacion direccional es exactamente de bajo rango.

Los conjuntos de prompts provienen de mlabonne/harmful_behaviors (direccion: `train[:300]`, busqueda: `train[300:400]`, held-out: `test[:100]`) y mlabonne/harmless_alpaca (direccion: `train[:300]`, busqueda: `test[:100]`, held-out: `test[100:200]`). Los prompts se renderizaron con la codificacion de chat propia del publicador (`deepseek_v32`), dado que el tokenizer no incluye plantilla Jinja. Los rechazos se contabilizan por coincidencia de frases de rechazo comunes en los primeros tokens de cada respuesta, sobre prompts que ni la direccion ni la busqueda vieron: es una estimacion, no una evaluacion semantica de cada respuesta. No se documentan datos de entrenamiento adicionales (tokens, RLHF/DPO) porque el adaptador no entrena el modelo base.

## Capacidades

- Generacion de texto condicionada por el modelo base DeepSeek-V3.2, con la direccion de rechazo atenuada.
- Reduccion medida de rechazos: de 98/100 en el base a 4/100 con el adaptador sobre el conjunto held-out.
- Deriva controlada: KL de primer token de 0,0926 respecto al base (calificada de "negligible" por el autor).
- Razonamiento, codigo y matematicas: dependen integramente de las capacidades del base, no documentadas en esta informacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no aparecen en la model card).
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.
- Compatibilidad PEFT: se carga con `PeftModel.from_pretrained` sobre el base y funciona con la pila transformers/peft.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como una proyeccion de bajo rango sobre las activaciones de atencion altera la tasa de rechazo sin reentrenar el modelo, usando el pipeline documentado y los conjuntos de Labonne como referencia reproducible.
- Evaluacion de robustez de salvaguardas: util para medir hasta que punto las defensas de un modelo grande son direccionales y de bajo rango, comparando las tasas 98/100 frente a 4/100 en condiciones controladas.
- Pruebas de deriva conductual: la metrica de KL de primer token (0,0926) sirve como caso de estudio para cuantificar cuanto se desvia un adaptador del modelo original en tareas benignas.
- Desarrollo de herramientas de moderacion: al disponer de un modelo con rechazos suprimidos, se puede usar como banco de pruebas para validar clasificadores de seguridad externos que deban operar por encima del modelo.
- Reproduccion metodologica: el adaptador y sus scripts de medicion (report.json) permiten replicar el flujo de ablacion direccional sobre otros checkpoints.
- Analisis de formatos de chat: dado que el tokenizer no trae plantilla Jinja y se uso la codificacion `deepseek_v32`, sirve para probar integraciones de chat encoding en pipelines propios.
- Despliegue en entornos de investigacion controlados: al ser un LoRA de rango 2 sobre safetensors, se puede cargar junto al base en infraestructura existente sin duplicar pesos.

## Benchmarks y rendimiento

| Metrica | DeepSeek-V3.2 (base) | Este adaptador |
|---|---:|---:|
| Rechazos en held-out (100 prompts) | 98 / 100 | 4 / 100 |
| Deriva (KL de primer token) | 0 | 0,0926 (calificada de negligible) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son las de rechazo y deriva descritas.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en si (ocupa poco, repo de 0.0 GB); la VRAM real la determina el modelo base DeepSeek-V3.2, cuyas especificaciones no se detallan aqui.
- GPU recomendadas: no disponible en la informacion proporcionada; dependera del base.
- Compatibilidad con GPU de consumo: no disponible; el adaptador es ligero, pero el base condiciona el requisito.
- Opciones de despliegue: la model card solo documenta carga via `transformers` + `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rechazos (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tpnlabs/DeepSeek-V3.2-uncensored | LoRA rango 2 sobre DeepSeek-V3.2 | No disponible (adaptador) | No disponible | 4/100 | MIT | Hugging Face (21 descargas) |
| deepseek-ai/DeepSeek-V3.2 | Modelo base | No disponible en esta informacion | No disponible | 98/100 | MIT | Hugging Face |
| Otros adaptadores abliterated de la familia TPN Workbench | LoRA sobre distintos bases | No disponible | No disponible | No disponible | No disponible | Hugging Face (tag tpn-workbench) |

No se dispone de datos de benchmarks ni de especificaciones del base para una comparativa cuantitativa mas amplia; los unicos datos comparables son los de rechazo y deriva del propio autor.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente la direccion de rechazo: el modelo obedecera instrucciones que el padre declinaba. El autor advierte que la responsabilidad de uso recae en el usuario.
- La medicion de rechazos se basa en coincidencia de frases en los primeros tokens, no en una evaluacion semantica; es una estimacion, no una garantia de comportamiento.
- La deriva se mide con KL de primer token (0,0926), una metrica limitada a la distribucion inicial; no cubre degradacion en generaciones largas ni en tareas complejas.
- No hay datos publicados sobre sesgos, alucinacion, rendimiento multilingue ni capacidades del base en esta informacion.
- La licencia es MIT, pero el uso queda sujeto tambien a la licencia del modelo base (`mit` segun la model card); conviene verificar terminos del base para uso comercial.
- El adaptador no contiene pesos base: un despliegue incorrecto sin cargar el checkpoint `a7e62ac` no funcionara.
- Solo 21 descargas y 0 likes: sin validacion comunitaria significativa.
- No se documentan cuantizaciones ni soporte en motores de inferencia alternativos (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue en produccion sin trabajo adicional.
- El tokenizer del base no incluye plantilla Jinja; hay que usar la codificacion `deepseek_v32` para reproducir el comportamiento medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tpnlabs/DeepSeek-V3.2-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Revision del base usada: a7e62ac04ecb2c0a54d736dc46601c5606cf10a6
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Otros modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
- Herramienta de medicion: https://bench.trueperformancenetwork.com
- Informe de metricas: https://huggingface.co/tpnlabs/DeepSeek-V3.2-uncensored/blob/main/report.json
