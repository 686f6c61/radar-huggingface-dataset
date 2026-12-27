# yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fsur-epoch2

## Resumen

PEAR-LIBERO-objrel-L48-swap-Fsur-epoch2 es un checkpoint de investigacion para robotica entrenado sobre el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only mediante un ajuste fino completo (full fine-tune) en precision bf16. Lo publica el usuario yyuanuw en Hugging Face con la etiqueta de pipeline `robotics` y esta orientado al entorno de manipulacion LIBERO, dentro del marco PEAR (aprendizaje de observaciones mediante relaciones entre objetos para generar negativos off-policy).

El modelo anade al backbone una cabeza de prediccion de relaciones entre objetos en la capa 48 y aplica una funcion de perdida de acciones estilo RS sobre todas las trayectorias exitosas, mientras que la cabeza de relaciones se entrena solo sobre un subconjunto filtrado de filas de eventos de fallo (12.578 filas, prueba de intercambio solo con fallos). En concreto, este checkpoint corresponde a la variante F_sur: filas que el modelo de relaciones entre objetos considero sorprendentes (rango de sorpresa condicional mayor o igual que 0,7) en la epoca 2. Su pareja experimental es PEAR-LIBERO-objrel-L48-swap-Fobv-epoch2.

Es relevante ahora porque documenta una linea de trabajo reciente que trata de mejorar el aprendizaje por imitacion en robotica aprovechando negativos off-policy derivados de la observacion de relaciones entre objetos, un enfoque distinto del filtrado clasico por recompensa o incertidumbre. Se trata, no obstante, de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados y con escasa documentacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3.8-27B); cabeza adicional de prediccion de relaciones entre objetos en la capa 48 |
| Parametros totales | 27B (segun la nomenclatura del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en bf16; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | bf16 (formato de fichero concreto no disponible; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de 27.000 millones de parametros segun su nomenclatura, y se somete a un ajuste fino completo en bf16. Sobre ese backbone se incorpora una cabeza de prediccion de relaciones entre objetos situada en la capa 48, que aprende a predecir relaciones objeto-objeto a partir de observaciones del entorno LIBERO. La perdida de accion sigue un esquema RS aplicado a todas las trayectorias exitosas, mientras que la cabeza relacional se entrena con un subconjunto seleccionado de filas de eventos de fallo (12.578 filas) en lo que el autor describe como una prueba de intercambio solo con fallos.

El entrenamiento es SFT offline con tasa de aprendizaje 1,67e-6, tamano de lote 32 y semilla 1234, sobre 12.719 rollouts propios de los cuales 2.815 son exitosos. El autor indica explicitamente que no se emplearon datos de LIBERO-Plus ni de PRO en el entrenamiento. La variante F_sur selecciona las filas que el modelo de relaciones entre objetos considero sorprendentes, es decir, aquellas con rango de sorpresa condicional mayor o igual que 0,7; este checkpoint corresponde a la epoca 2 y tiene como pareja experimental la variante F_obv (filas consideradas obvias). No se documentan detalles sobre datos de preentrenamiento del modelo base, tecnicas de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.8-27B, aunque no se documentan evaluaciones especificas de estas capacidades en este checkpoint.
- Prediccion de relaciones entre objetos en observaciones del entorno de robotica LIBERO mediante la cabeza dedicada de la capa 48.
- Aprendizaje por imitacion de politicas de manipulacion robotica: el modelo se entrena para predecir acciones a partir de observaciones, con perdida RS sobre trayectorias exitosas.
- Manejo de negativos off-policy: la cabeza relacional se entrena con filas de eventos de fallo seleccionadas por sorpresa condicional, lo que permite al modelo distinguir observaciones informativas de observaciones redundantes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales: modo de pensamiento, vision o audio no disponibles.

## Casos de uso

- Investigacion en aprendizaje por imitacion para robotica: el checkpoint sirve como punto de partida para reproducir y comparar la variante F_sur frente a F_obv en entornos LIBERO, evaluando el efecto de seleccionar negativos sorprendentes frente a negativos obvios en la politica aprendida.
- Generacion de negativos off-policy para entrenamiento de politicas: la cabeza de relaciones entre objetos puede emplearse para puntuar observaciones de fallo y priorizar aquellas con mayor sorpresa condicional en la construccion de datasets de SFT.
- Prediccion de relaciones objeto-objeto en escenas de manipulacion: util para enriquecer representaciones de escena en pipelines de planificacion de tareas donde se necesita conocer relaciones espaciales o funcionales entre objetos.
- Estudio de transferencia entre benchmarks de robotica: el autor indica que no se usaron datos de LIBERO-Plus ni PRO, por lo que el checkpoint es adecuado para medir transferencia zero-shot desde LIBERO hacia esas variantes.
- Linea base en experimentos de ablacion sobre capas y cabezas: al anadir una cabeza en la capa 48 concretamente, permite comparar con cabezas en otras capas o con el modelo base sin cabeza relacional.
- Analisis de sorpresa condicional en trayectorias de robot: el modelo puede utilizarse para calcular el rango de sorpresa condicional de eventos de fallo y validar el umbral 0,7 empleado por el autor.
- Reproduccion de experimentos academicos: con semilla 1234, lr 1,67e-6 y batch 32 documentados, el checkpoint facilita la replicacion de resultados en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia basada en el tamano del modelo base (27B en bf16), se necesitarian del orden de 54 GB solo para pesos en bf16, cifra estimada y no confirmada por el autor.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, el modelo en bf16 no cabe en GPU de consumo como RTX 4090 (24 GB) sin cuantizacion, y requeriria aceleradores de datacenter como A100 80 GB o H100, o bien cuantizacion agresiva.
- Cabe en consumer GPU: no en bf16 con los datos disponibles; con cuantizacion a 4 bits seria posible en GPUs de 16-24 GB, pero no se documentan formatos cuantizados para este checkpoint.
- Opciones de despliegue: no documentadas. Al ser un modelo de pipeline `robotics` con cabeza adicional, los servidores genericos (vLLM, TGI) podrian no soportar la cabeza relacional sin adaptaciones; llama.cpp y Ollama no tienen soporte confirmado para el checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-swap-Fsur-epoch2 (este) | 27B (nomenclatura base) | no disponible | SFT offline + cabeza relacional capa 48, negativos sorprendentes | no disponible | Hugging Face, 0 descargas |
| PEAR-LIBERO-objrel-L48-swap-Fobv-epoch2 | 27B (nomenclatura base) | no disponible | Variante pareja con negativos obvios | no disponible | Checkpoint pareja citado por el autor |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | 27B (nomenclatura base) | no disponible | Modelo base sin cabeza relacional | no disponible | Hugging Face |
| Qwen3.8-27B (modelo base original) | 27B (nomenclatura base) | no disponible | LLM generalista | no disponible | no disponible en esta busqueda |

## Limitaciones y advertencias

- Checkpoint de investigacion: el propio autor lo etiqueta como "Research checkpoint", sin garantias de robustez ni de uso en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al derivar de un LLM de 27B, es esperable en tareas generativas no roboticas, aunque no hay mediciones.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no se declaran longitud de contexto ni idiomas soportados.
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Validacion limitada: solo 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks publicados que respalden las mejoras frente al modelo base o frente a la variante F_obv.
- Dependencia de la cabeza relacional: el checkpoint incorpora una cabeza de prediccion en la capa 48 que puede no ser compatible con frameworks de inferencia estandar para LLMs.
- Datos de entrenamiento restringidos: entrenado sobre 12.719 rollouts propios (2.815 exitosos) y sin LIBERO-Plus ni PRO; el rendimiento fuera de LIBERO no esta documentado.
- El umbral de sorpresa condicional (0,7) y la seleccion de filas son hiperparametros del experimento que pueden no generalizar a otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fsur-epoch2
- Modelo base en Hugging Face: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Checkpoint pareja citado por el autor: PEAR-LIBERO-objrel-L48-swap-Fobv-epoch2 (no se proporciona URL en la informacion disponible)
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
