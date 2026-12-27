# Profundal/Opaque

## Resumen

Opaque es una red neuronal recursiva ("looped") de 2.171.331 pesos publicada por Profundal en Hugging Face. No es un modelo de lenguaje: resuelve un problema acotado de razonamiento simbolico sobre tablas de hechos de la forma (sujeto, relacion, objeto), respondiendo cada paso de una cadena con una entidad, con `unknown` (ningun hecho lo indica) o con `conflict` (dos hechos se contradicen). Recibe como entrada un estado inicial y hasta 8 relaciones y produce la respuesta de cada paso.

El modelo se presenta explicitamente como un estudio de arquitectura (red recurrente que reutiliza bloques con un mecanismo de lookup por clave), no como un razonador util en produccion, y el propio autor advierte de que un programa corto resuelve la tarea de forma exacta. Su relevancia es academica y de experimentacion: demuestra que una red de apenas 2 millones de pesos puede aprender a encadenar hechos y a detectar ausencia o conflicto dentro de los limites de su generador sintetico, con pesos en safetensors y dependencias minimas (PyTorch y safetensors).

El contexto, los idiomas, la licencia y la pipeline no estan declarados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente ("looped") con 3 bloques reutilizados, atencion entre posiciones, lookup de hechos por clave (sujeto + relacion) y capa feed-forward con compuerta |
| Parametros totales | 2.171.331 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en sentido de LLM; la pregunta se representa en 9 posiciones (estado inicial + hasta 8 relaciones) y hay dos estados ocultos sobre ellas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa texto: los nombres se convierten a numeros por coincidencia exacta, ignorando mayusculas) |
| Licencia | no disponible |
| Formato de pesos | safetensors, libreria pytorch |

Limites declarados por el autor: hasta 512 entidades, 16 relaciones, 256 hechos y 8 pasos; el estado inicial y las relaciones de la pregunta cuentan para los dos primeros limites.

## Arquitectura y entrenamiento

La pregunta (estado inicial seguido de relaciones) se coloca en 9 posiciones y se mantienen dos estados ocultos sobre ellas. Tres bloques realizan el calculo: cada uno permite que las posiciones se atiendan entre si, consulta los hechos mediante una clave compuesta por sujeto y relacion, y aplica una capa feed-forward con compuerta. Una ronda consta de 3 ciclos de 4 actualizaciones internas del primer estado y una del segundo, reutilizando los mismos tres bloques en cada ciclo. Una cabeza pequena decide cuando detener la ejecucion, con un maximo de 16 rondas (la mayoria de preguntas se resuelven en una). Las respuestas se derivan de los mismos vectores que representan las entidades, mas dos salidas adicionales para `unknown` y `conflict`.

El entrenamiento se hizo exclusivamente con tablas sinteticas en dos fases sobre una unica GPU de consumo de 16 GB, en algo mas de dos horas: 30.000 pasos con tablas de 32 a 128 hechos y despues 20.000 pasos con tablas de 4 a 256 hechos mezclando rondas mas cortas. Solo se retropropaga el ultimo ciclo de cada ronda, los estados se arrastran entre pasos y los pesos publicados son la media movil (running average). El diseno de bucle sigue trabajo previo sobre redes recurrentes que reutilizan capas (Universal Transformers, Hierarchical Reasoning Model, Tiny Recursive Model) y el lookup de hechos sobre varias etapas conecta con Memory Networks, End-to-End Memory Networks y Differentiable Neural Computer.

## Capacidades

- Seguimiento de cadenas de hechos en tablas (sujeto, relacion, objeto) de hasta 8 pasos.
- Deteccion de ausencia de informacion: devuelve `unknown` cuando ningun hecho soporta un paso.
- Deteccion de contradiccion: devuelve `conflict` cuando dos hechos discrepan.
- Razonamiento iterativo con reutilizacion de pesos y numero variable de rondas (hasta 16), decidido por una cabeza de parada.
- No es un modelo de lenguaje: no lee palabras, no genera texto libre, no hace tool calling, no soporta agentes ni capacidades multilingues en el sentido habitual.
- No tiene vision, audio ni modo de razonamiento textual (no hay etiquetas think).

## Casos de uso

- Validacion de grafos de conocimiento pequenos: comprobar si una cadena de relaciones entre entidades es derivable de los hechos almacenados y marcar los pasos sin soporte como `unknown`; util como test unitario de un pipeline de extraccion de relaciones.
- Deteccion de conflictos en bases de hechos: dada una clave (sujeto, relacion), senalar cuando existen valores contradictorios, aprovechando la salida `conflict`.
- Material docente sobre redes recurrentes con pesos compartidos: ejemplo minimo y reproducible (2,17 M de pesos, entrenamiento en una GPU de 16 GB en ~2 horas) para estudiar "looped transformers" y el control de rondas con una cabeza de parada.
- Linea base en investigacion sobre razonamiento simbolico: comparar arquitecturas recurrentes frente a codigo determinista o frente a modelos de lenguaje en tareas de multi-hop sobre tablas sinteticas.
- Entorno de pruebas para evaluar robustez a cambios de distribucion: el propio autor documenta fallos sobre formas de tabla no vistas, lo que sirve como banco de pruebas de generalizacion.
- Integracion en un prototipo de verificacion de reglas: como modulo auxiliar que responde cadenas cortas sobre un diccionario en memoria, siempre acompanado de una implementacion exacta que sirva de referencia.

## Benchmarks y rendimiento

Resultados publicados por el autor en `python evaluate.py 500` (500 preguntas por celda, tablas sinteticas nuevas generadas con el mismo generador del entrenamiento; se llama a la red directamente, no a traves de `answer()`):

| Hechos | Pasos | Respondible | Falta un hecho | Dos hechos discrepan |
|---:|---:|---:|---:|---:|
| 4 | 1 | 100,0 % | 99,4 % | 100,0 % |
| 8 | 3 | 100,0 % | 99,6 % | 100,0 % |
| 32 | 1 | 100,0 % | 100,0 % | 100,0 % |
| 32 | 4 | 100,0 % | 100,0 % | 100,0 % |
| 32 | 8 | 100,0 % | 99,8 % | 100,0 % |
| 128 | 6 | 100,0 % | 100,0 % | 100,0 % |
| 256 | 8 | 100,0 % | 99,8 % | 100,0 % |

Codigo determinista obtiene 100 % en todas ellas. Fuera de esa distribucion, el autor reporta la tasa de fallos siguiente (`python evaluate.py`, sin codigo determinista con errores):

| Tabla | Errores |
|---|---:|
| Una relacion compartida por 200 hechos | 8 de 100 |
| 100 hechos apuntando a una misma entidad, un paso mas | 8 de 100 |
| Una entidad con 15 relaciones | 10 de 600 |
| 32 valores distintos para una misma clave (deberia responder `conflict`) | 8 de 40 |

No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K u otros estandares.

## Requisitos de hardware

- Inferencia muy ligera: 2.171.331 parametros en formato safetensors; el repo ocupa 0,0 GB. Con pesos en float32 el modelo ocupa aproximadamente 8,7 MB, lo que permite ejecutarlo en CPU.
- GPU recomendadas: cualquiera; no se requiere una GPU dedicada. El entrenamiento descrito se hizo en una GPU de consumo de 16 GB.
- Cabe en cualquier GPU de consumo y en entornos sin GPU (CPU).
- Despliegue: no hay integracion con vLLM, TGI, llama.cpp ni Ollama; se usa directamente con PyTorch y safetensors mediante la interfaz `opaque` (`load`, `answer`).
- Latencia y throughput: no disponibles; el autor no publica mediciones. El bucle puede ejecutar hasta 16 rondas de 3 ciclos, aunque la mayoria de preguntas se resuelven en una ronda.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / limites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Opaque (Profundal) | Red recurrente con lookup de hechos | 2.171.331 | 9 posiciones, hasta 8 pasos, 256 hechos | no disponible | Hugging Face (safetensors + PyTorch) |
| Tiny Recursive Model (Jolicoeur-Martineau, 2025) | Red recursiva | no disponible | no disponible | no disponible | citado como trabajo previo; datos no disponibles |
| Hierarchical Reasoning Model (Wang et al., 2025) | Arquitectura recurrente jerarquica | no disponible | no disponible | no disponible | citado como trabajo previo; datos no disponibles |
| Universal Transformer (Dehghani et al., 2018) | Transformer con pesos compartidos por capa | no disponible | no disponible | no disponible | citado como trabajo previo; datos no disponibles |

No se dispone de datos de parametros, contexto, rendimiento ni licencia de los trabajos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un programa corto resuelve la misma tarea de forma exacta; Opaque se acerca al codigo determinista en tablas como las de entrenamiento, pero nunca lo supera y no es un razonador util por si solo.
- Se degrada en formas de tabla no vistas: puede responder `unknown` para un hecho presente o pasar por alto una contradiccion; la semilla (`seed`) puede cambiar la respuesta.
- No es un modelo de lenguaje: `answer()` convierte nombres a numeros por coincidencia exacta ignorando mayusculas, de modo que "lives in" y "resides in" son relaciones distintas para la red.
- Alucinacion en sentido amplio no aplica (no genera texto libre), pero si puede producir respuestas erroneas asertivas sobre hechos existentes cuando la consulta sale de la distribucion de entrenamiento.
- Limites duros: 512 entidades, 16 relaciones, 256 hechos y 8 pasos, contando el estado inicial y las relaciones de la pregunta en los dos primeros limites.
- Entrenado solo con datos sinteticos; nada en las metricas mide razonamiento sobre texto real.
- Licencia no declarada en el repositorio: no hay autorizacion explicita de uso comercial; conviene contactar con el autor antes de integrarlo en un producto.
- Sin garantia de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Profundal/Opaque
- Trabajos previos citados por el autor (referencias bibliograficas de la model card, sin URLs en la informacion proporcionada): Universal Transformers (Dehghani et al., 2018), Hierarchical Reasoning Model (Wang et al., 2025), Tiny Recursive Model (Jolicoeur-Martineau, 2025), Memory Networks (Weston et al., 2014), End-to-End Memory Networks (Sukhbaatar et al., 2015), Differentiable Neural Computer (Graves et al., 2016)
