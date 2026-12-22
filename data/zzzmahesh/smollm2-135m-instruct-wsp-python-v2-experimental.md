# zzzmahesh/SmolLM2-135M-Instruct-WSP-Python-v2-experimental

## Resumen

SmolLM2-135M-Instruct-WSP-Python-v2-experimental es un checkpoint experimental derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario zzzmahesh. No es un modelo entrenado desde cero, sino una edicion de pesos (weight-space programming) que modifica una unica matriz feed-forward interna del modelo base mediante una correccion matricial regularizada con proteccion de estados. El objetivo declarado es mejorar la finalizacion de expresiones Python en tareas de tipo plantilla: se le entrega una firma de funcion, una descripcion en lenguaje natural y la palabra clave `return`, y el modelo debe completar la expresion correcta.

El modelo tiene 134.515.008 parametros (aproximadamente 135 M), se distribuye en safetensors con licencia Apache 2.0 y un tamano de repositorio de 0,3 GB. Su relevancia es metodologica mas que practica: documenta un experimento de edicion de pesos con resultados mixtos (mejora en 96 tareas con fraseo familiar, de 1 a 7 resueltas; empeoramiento en 32 tareas de funciones de lista ordinarias, de 13 a 11) y el propio autor advierte de que la comparacion principal con fraseo desplazado fallo el criterio del estudio (2 de 96). Es, por tanto, un artefacto de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el autor indica cargar en la precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct: un transformer decoder-only de ~135 M de parametros con atencion causal estandar. El checkpoint no se ha entrenado desde cero; parte de una revision concreta del modelo base (commit 12fd25f77366fa6b3b4b768ec3050bf629380bac) y aplica una edicion de pesos que ajusta todas las posiciones de prediccion del siguiente token sobre 128 soluciones de soporte mediante una correccion matricial regularizada con estados protegidos.

Segun la model card, se modifico una unica matriz feed-forward interna y el resto de tensores provienen del archivo safetensors original. La seleccion de la edicion se hizo por perdida de desarrollo y deriva de control. No hay informacion sobre el numero de tokens de entrenamiento original de SmolLM2-135M-Instruct en los datos proporcionados, ni sobre si el proceso de edicion incluyo RLHF o DPO (la edicion es supervisada, no un ajuste por preferencias). Los cambios y checksums de tensores se documentan en `wsp.json`, y el modelo se carga con Transformers en precision original y modo evaluacion, sin hooks de inferencia ni codigo remoto.

## Capacidades

- Generacion de texto autoregresiva en modo completado crudo (raw completion) sobre un prefijo Python exacto, sin plantilla de chat.
- Finalizacion de expresiones Python a partir de una firma de funcion, una descripcion en lenguaje natural y la palabra clave `return`.
- Decodificacion greedy con un limite de 28 tokens nuevos, terminando en salto de linea o EOS.
- Capacidad de seguir dos estilos de prompt de soporte (familiar y desplazado), aunque el rendimiento en el estilo desplazado es muy limitado.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara capacidad multilingue ni vision ni audio.
- No se declara modo de pensamiento (thinking mode).

## Casos de uso

- Evaluacion de tecnicas de edicion de pesos: el checkpoint sirve como caso reproducible para estudiar weight-space programming y edicion de modelos, ya que documenta cambios de tensores, checksums y metricas de deriva (KL media de 0,01200 nats) junto al modelo base.
- Investigacion de completado de expresiones Python en tareas de plantilla: se puede usar para medir cuantas expresiones correctas genera el modelo editado frente al base en conjuntos de 96 y 32 tareas, siempre que se respete el formato de prefijo crudo y la decodificacion greedy.
- Analisis de deriva de comportamiento tras editar una sola matriz: el modelo permite comparar la distribucion de siguiente token del base y del editado (2 de 96 ganadores de siguiente token no relacionados cambiaron) para estudiar efectos colaterales de la edicion.
- Pruebas de robustez a variaciones de fraseo: los dos paneles de estudio (familiar y desplazado) permiten evaluar si la mejora en expresiones Python se generaliza a descripciones reformuladas, aunque los resultados actuales son negativos en el panel desplazado.
- Prototipado de pipelines de generacion de codigo a muy bajo coste: al tratarse de un modelo de 135 M y 0,3 GB, puede ejecutarse en CPU o en GPU de consumo para experimentos rapidos de generacion de expresiones, sin pretension de calidad de produccion.
- Validacion de graders restringidos: el autor indica que cada expresion aceptada debe pasar las 24 listas de entrada del grader restringido, por lo que el modelo puede integrarse en un bucle de evaluacion automatizada que filtre salidas validas antes de aceptarlas.

## Benchmarks y rendimiento

Los unicos datos disponibles son las comparaciones locales publicadas en la model card, medidas bajo reglas de puntuacion propias del autor:

| Comparacion | Base resuelve | Editado resuelve |
|---|---:|---:|
| Fraseo familiar, 96 tareas | 1 | 7 |
| Fraseo desplazado, 96 tareas | 0 | 2 |
| Funciones de lista ordinarias, 32 tareas | 13 | 11 |

Datos adicionales: la comparacion principal con fraseo desplazado fallo el criterio del estudio; 2 de 96 ganadores de siguiente token no relacionados cambiaron; la KL media fue de 0,01200 nats. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~135 M de parametros en safetensors, el peso en precision original ocupa aproximadamente 0,3 GB; con cuantizacion a 8 bits o 4 bits el requisito seria menor, aunque el autor no documenta cuantizaciones soportadas y recomienda cargar en precision original.
- GPU recomendadas: no se especifican; por tamano, cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos ~1 GB de VRAM libre, y en CPU con memoria RAM suficiente.
- Opciones de despliegue: Transformers (metodo indicado por el autor), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles (etiqueta `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| SmolLM2-135M-Instruct-WSP-Python-v2-experimental | 134.515.008 | no disponible | Apache 2.0 | Hugging Face (52 descargas, 0 likes) | Edicion de pesos experimental de SmolLM2-135M-Instruct |
| HuggingFaceTB/SmolLM2-135M-Instruct | ~135 M | no disponible en la informacion | Apache 2.0 | Hugging Face (modelo base oficial) | Modelo base sin editar; el autor recomienda conservarlo para rollback |
| Otros modelos de ~135 M de la familia SmolLM2 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base porque no se han proporcionado datos de alternativas de la misma categoria. El propio autor advierte de que los resultados no establecen habilidad general de programacion ni preservacion en otras cargas de trabajo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de SmolLM2-135M-Instruct hereda los del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: alto en el sentido de que las expresiones generadas pueden ser plausibles pero incorrectas; el autor exige que cada expresion aceptada pase las 24 listas de entrada del grader restringido, lo que implica que muchas salidas no seran validas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el modelo esta pensado para completado crudo de prefijos Python, no para conversacion con plantilla de chat.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica que esta modificacion independiente no implica el respaldo de los autores originales.
- Caveats para produccion: el checkpoint es experimental; la comparacion principal con fraseo desplazado fallo el criterio del estudio; las tareas de plantilla reutilizan operaciones atomicas en combinaciones nuevas y pruebas mas amplias pueden exponer falsos positivos; los resultados de los dos paneles usan operaciones diferentes; no se reclama mejora en reparacion de repositorios, razonamiento ni uso de herramientas; se recomienda probar con entradas propias antes de desplegar y conservar el checkpoint original para rollback.
- El autor indica que la inspeccion del codigo generado debe hacerse de forma aislada y con el prefijo crudo exacto, sin salto de linea final ni envoltorio de chat.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/SmolLM2-135M-Instruct-WSP-Python-v2-experimental
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Documentacion de cambios y checksums: wsp.json (referenciado en la model card, sin URL publica en la informacion disponible)
- Licencia: LICENSE (referenciado en la model card, sin URL publica en la informacion disponible)
