# xf15/agentflow-planner-7b-learned-weights-lora

## Resumen

`xf15/agentflow-planner-7b-learned-weights-lora` es un repositorio de adaptadores LoRA sobre el modelo base `AgentFlow/agentflow-planner-7b`, un planificador de 7.000 millones de parametros disenado para agentes de busqueda. Lo publica el usuario `xf15` y contiene 94 adaptadores LoRA, uno por epoca, distribuidos en 18 ejecuciones de entrenamiento distintas. Cada ejecucion ajusta el planificador sobre trayectorias grabadas de un agente de busqueda que responde preguntas de 2WikiMultihopQA y HotpotQA, etiquetadas como correctas o incorrectas segun la respuesta final.

El interes del repositorio no reside en el modelo en si, sino en la metodologia experimental: compara pesos fijos (cada paso de entrenamiento con peso 1) frente a pesos aprendidos (cada paso con su propio peso, actualizado una vez por epoca mediante el gradiente de una perdida de validacion calculada como la perdida por token en trayectorias correctas menos la perdida en trayectorias incorrectas). Es un artefacto de investigacion sobre ponderacion de datos y aprendizaje a nivel de paso, no un modelo listo para produccion.

El repositorio ocupa 13,1 GB y se distribuye en formato PEFT/safetensors con licencia MIT. No registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `AgentFlow/agentflow-planner-7b`) con adaptadores LoRA acoplados |
| Parametros totales | 7.000 millones en el modelo base; los adaptadores LoRA anaden parametros entrenables (rango 16 sobre 7 matrices por capa) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se entrenan en 32 bits con computo en bfloat16; no se documentan cuantizaciones del modelo fusionado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json` por checkpoint), libreria `peft` |

Configuracion del adaptador LoRA (comun a todas las ejecuciones):

| Parametro | Valor |
|---|---|
| Rango (r) | 16 |
| Alpha | 32 |
| Dropout | 0,0 |
| Matrices objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Optimizador | AdamW, lr 0,0001, betas 0,9 y 0,999, epsilon 1e-5, epsilon bajo la raiz 1e-10, weight decay 0,01 |
| Precision | Parametros del adaptador en 32 bits, computo en bfloat16 |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 7.000 millones de parametros al que se le acoplan adaptadores LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion y de la MLP. El entrenamiento se realiza sobre trayectorias grabadas de un agente de busqueda que responde preguntas multihop de 2WikiMultihopQA y HotpotQA. Cada ejemplo de entrenamiento corresponde a un unico paso de una trayectoria, y la trayectoria completa se etiqueta como correcta o incorrecta segun la respuesta final.

El repositorio compara dos regimenes. En el regimen de pesos fijos, todos los pasos tienen peso 1 y se entrena con 384 trayectorias correctas y 384 incorrectas (64 por paso, 12 pasos por epoca, 10 epocas), o solo con las correctas (32 por paso), o solo con las incorrectas (32 por paso). En el regimen de pesos aprendidos se usan 320 trayectorias correctas y 320 incorrectas (64 por paso, 10 pasos por epoca, 3 epocas) y cada paso recibe un peso propio que arranca en 1 y se actualiza una vez por epoca con el gradiente de una perdida de validacion (64 trayectorias correctas y 64 incorrectas), definida como la perdida por token en las correctas menos la perdida en las incorrectas. El conjunto de test tiene 160 trayectorias correctas y 160 incorrectas.

Las variantes exploran dos modos de aplicar la actualizacion de pesos: usarla en la epoca siguiente o repetir la epoca con los pesos actualizados. Tambien se prueban ajustes de weight decay del modelo (0 y 0,0001), limites de la RMS de la actualizacion de pesos (0,6 y 0,3), pesos positivos via softplus, warmup lineal con decaimiento coseno del learning rate, actualizacion tipo Adam con tamano de paso 0,6, computo en 32 bits y valores de epsilon de AdamW (1e-7 y 1e-8). Algunas variantes aparecen marcadas como degradadas o colapsadas en la propia model card.

## Capacidades

- Planificacion de pasos para un agente de busqueda: el modelo genera el siguiente paso de una trayectoria de resolucion de preguntas multihop.
- Razonamiento multihop sobre preguntas de 2WikiMultihopQA y HotpotQA.
- Clasificacion implicita de trayectorias: la senal de entrenamiento distingue trayectorias correctas de incorrectas segun la respuesta final.
- Aprendizaje con ponderacion por paso: los adaptadores de la rama "learned weights" incorporan pesos por ejemplo de entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes genericos, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre ponderacion de datos: el repositorio permite reproducir y comparar experimentalmente el efecto de asignar pesos por paso frente a pesos uniformes en el ajuste fino de un planificador, con 94 checkpoints ya entrenados y configuraciones documentadas.
- Estudio de estabilidad del entrenamiento: las variantes con epsilon de AdamW (1e-7, 1e-8), limites de RMS y decaimiento coseno del tamano de paso permiten analizar que hiperparametros provocan degradacion o colapso en este regimen de pesos aprendidos.
- Evaluacion de agentes de busqueda multihop: los adaptadores pueden cargarse sobre `AgentFlow/agentflow-planner-7b` para medir el impacto de cada estrategia de entrenamiento sobre 2WikiMultihopQA y HotpotQA.
- Analisis de sesgo entre trayectorias correctas e incorrectas: las ejecuciones "correct-trajectories-only" y "wrong-trajectories-only" permiten aislar el efecto de entrenar solo con un tipo de trayectoria.
- Linea base para tecnicas de curriculum o reweighting: los resultados de las 18 ejecuciones sirven como referencia para comparar metodos alternativos de ponderacion de ejemplos en tareas de planificacion.
- Reproduccion de experimentos: la model card documenta configuracion, tamanos de conjunto, semilla (42) y pasos por epoca, lo que facilita la replicacion en un entorno de investigacion con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el estado de cada ejecucion ("ok", "degraded", "collapsed", "one epoch only"), sin cifras de exactitud ni de perdida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un modelo base de 7.000 millones de parametros en bfloat16 requiere del orden de 14 GB solo para los pesos, mas memoria para activaciones y cache de contexto; los adaptadores LoRA anaden una cantidad pequena de memoria adicional.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabria esperar GPU de datacenter como A100 o H100 para entrenamiento e inferencia comoda, y GPU de consumo de gama alta (RTX 4090, 24 GB) para inferencia en bfloat16 o cuantizado.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; probablemente si en RTX 4090 con cuantizacion o en bfloat16 con margen ajustado.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForCausalLM`) y `peft` (`PeftModel.from_pretrained`) con la revision `b8b07b0eff8d3b4285c200838d54a19b9949e527` del modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `xf15/agentflow-planner-7b-learned-weights-lora` | 7B (base) + LoRA r=16 | no disponible | MIT | 94 adaptadores, 18 ejecuciones, artefacto de investigacion |
| `AgentFlow/agentflow-planner-7b` | 7B | no disponible | no disponible | Modelo base sobre el que se aplican los adaptadores |
| Otros planificadores de 7B para agentes de busqueda | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Es un repositorio de adaptadores LoRA, no un modelo autonomo: requiere cargar el modelo base `AgentFlow/agentflow-planner-7b` en la revision exacta `b8b07b0eff8d3b4285c200838d54a19b9949e527`.
- El entrenamiento se limita a trayectorias de 2WikiMultihopQA y HotpotQA; no hay evidencia de generalizacion a otras tareas de agente.
- Varias ejecuciones figuran como "degraded" o "collapsed" en la propia model card, por lo que no todos los checkpoints son utilizables.
- No se documentan idiomas soportados, longitud de contexto, cuantizaciones ni resultados de benchmarks.
- El repositorio tiene 0 descargas y 0 "likes", sin senales de validacion por parte de la comunidad.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de un planificador de agente de busqueda, los errores de planificacion pueden propagarse a la respuesta final.
- La licencia MIT permite uso comercial, pero el modelo base tiene una licencia no especificada en la informacion disponible, lo que debe verificarse antes de cualquier uso en produccion.
- El repositorio ocupa 13,1 GB, lo que implica un coste de almacenamiento y descarga considerable para tratarse de adaptadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xf15/agentflow-planner-7b-learned-weights-lora
- Modelo base: https://huggingface.co/AgentFlow/agentflow-planner-7b
