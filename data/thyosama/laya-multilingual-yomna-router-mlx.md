# thyOsama/Laya-Multilingual-Yomna-Router-MLX

## Resumen

Laya-Multilingual-Yomna-Router-MLX es un ajuste fino del modelo base convaiinnovations/laya-multilingual, desarrollado por el usuario thyOsama, orientado a una tarea muy concreta: el enrutamiento de peticiones dentro de Yomna, un lanzador de macOS con IA local que opera desde la barra de menús. Dado un texto introducido por el usuario y una lista corta de herramientas o comandos disponibles, el modelo decide cuál de ellos satisface la petición, si conviene que la IA responda directamente o si la petición debe escalarse por no encajar en ninguna opción.

Tecnicamente es un modelo de clasificacion de texto de 321.908.998 parametros (unos 322 M), empaquetado en formato MLX FP16 para Apple Silicon y compatible con el mismo formato laya-mlx que otros modelos de la familia. No es un modelo generativo de proposito general, sino un modelo de decision: recibe una pregunta de eleccion con criterios y devuelve una opcion. Su relevancia radica en que demuestra como un ajuste fino pequeno y bien dirigido puede transformar el comportamiento de un modelo base en una tarea de enrutamiento, con mejoras sustanciales de precision y calibracion.

El ajuste se entreno sobre decisiones sinteticas derivadas de las descripciones reales de herramientas y comandos de Yomna, mezcladas con un conjunto general de decisiones tipadas de Laya, sin datos de usuario. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de convaiinnovations/laya-multilingual; el autor remite a su model card) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (formato MLX) |
| Idiomas soportados | multilingue, ingles, arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (laya-mlx) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible; el autor remite a la model card de convaiinnovations/laya-multilingual para la descripcion arquitectonica. El modelo se distribuye en FP16 bajo el formato laya-mlx, pensado para ejecucion en Apple Silicon, y se carga mediante la libreria laya-mlx con la funcion `laya.load`. El pipeline declarado es text-classification y el modelo opera como un decisor de eleccion multiple sobre opciones etiquetadas.

El entrenamiento partio del modelo base en la revision 052592a, usando la herramienta laya en el commit 60a6ce9. Los datos son decisiones sinteticas construidas a partir de las descripciones de herramientas y comandos de Yomna: frases de ejemplo de cada herramienta, cada una reformulada de una segunda manera, mas peticiones que ninguna herramienta resuelve, compuestas exactamente como Yomna las plantea. Se descartaron las peticiones parecidas a las del conjunto de test reservado, quedando 3.073 filas, a las que se anadieron las 1.200 filas del conjunto general de decisiones tipadas de Laya para preservar el conocimiento previo. No se emplearon datos de usuario. La receta fue de 3 epocas con perdida RLCD, barajado del orden de opciones y semilla 20261125, sobre una unica GPU T4.

## Capacidades

- Clasificacion de decisiones de enrutamiento: elige una opcion entre una lista de criterios etiquetados.
- Seleccion de herramientas y comandos: identifica que herramienta o comando del lanzador responde a una peticion.
- Respuesta directa: determina cuando la IA debe contestar sin invocar ninguna herramienta.
- Escalado: detecta peticiones que ninguna opcion listada resuelve y las deriva.
- Soporte multilingue limitado a los idiomas declarados (multilingue, ingles y arabe).
- Integracion con el ecosistema laya-mlx mediante `agent.predict(texto, opciones)`.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling generativo ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento en lanzadores de escritorio: Yomna envia al modelo el texto del usuario y la lista de comandos disponibles; el modelo devuelve el comando adecuado, lo que permite un menu-bar launcher con IA local en macOS sin depender de la nube.
- Seleccion de herramientas en asistentes locales: dado un conjunto de funciones registradas con sus descripciones, el modelo decide cual invocar, util para asistentes de escritorio que deben elegir entre acciones acotadas.
- Clasificacion de intenciones en aplicaciones de voz o texto: mapear una frase a una de un conjunto fijo de intenciones definidas por el desarrollador.
- Derivacion a atencion humana: el modelo puede emitir la opcion de escalado cuando la peticion no encaja en ninguna herramienta, lo que sirve como filtro previo en sistemas de soporte.
- Enrutamiento bilingue ingles-arabe: aplicaciones que atienden peticiones en ambos idiomas y necesitan decidir la accion correspondiente.
- Evaluacion de calibracion en produccion: gracias a su bajo error de calibracion (ECE 0.065), es adecuado para decidir cuando confiar en la prediccion y cuando derivar.
- Prototipado rapido en Apple Silicon: al ejecutarse en formato MLX FP16 con ~322 M de parametros, permite iterar localmente en un Mac sin GPU dedicada.

## Benchmarks y rendimiento

Resultados en decisiones de enrutamiento de Yomna reservadas para test (266 casos), antes y despues del ajuste fino:

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Precision (accuracy) | 42,9 % | 85,0 % |
| Error de calibracion esperado (ECE) | 0,321 | 0,065 |
| Brier score | 0,829 | 0,229 |

Evaluaciones propias de Yomna frente al modelo sin entrenar:

| Tarea | Modelo base (aciertos/errores) | Este modelo (aciertos/errores) |
|---|---|---|
| Comandos del lanzador (72) | 46 / 5 | 56 / 5 |
| Peticiones enrutadas (250) | 143 / 57 | 144 / 46 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 321,9 M de parametros en FP16, los pesos ocupan aproximadamente 0,64 GB; el consumo total dependera del runtime y de la longitud de contexto.
- GPU recomendadas: el modelo esta empaquetado para Apple Silicon (MLX); se entreno en una unica GPU T4, pero la distribucion publicada es para chips Apple (series M).
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; en el ecosistema CUDA requeriria conversion de formato, no documentada.
- Opciones de despliegue: libreria laya-mlx (`pip install laya-mlx`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Laya-Multilingual-Yomna-Router-MLX | 321,9 M | no disponible | Enrutamiento / clasificacion | Apache-2.0 | MLX FP16 |
| convaiinnovations/laya-multilingual (base) | no disponible | no disponible | Proposito general / decisiones | Apache-2.0 | no disponible |
| aac6fef/laya-multilingual-mlx | no disponible | no disponible | Proposito general en MLX | no disponible | MLX |

No se dispone de datos de benchmarks comparables con modelos de la misma categoria mas alla de la comparacion con su modelo base incluida en la seccion anterior.

## Limitaciones y advertencias

- Las decisiones estan ajustadas a las etiquetas y la redaccion concretas que envia Yomna; con otra formulacion, el modelo base puede rendir mejor.
- Modelo de decision acotado: no es adecuado para generacion de texto libre, codigo, matematicas ni tareas generativas.
- Idiomas limitados a los declarados (multilingue, ingles y arabe); el rendimiento fuera de ellos no esta documentado.
- Riesgo de alucinacion de opcion: puede seleccionar una herramienta incorrecta cuando la peticion es ambigua; la tasa de error observada en las evaluaciones de Yomna fue de 46 errores sobre 250 peticiones enrutadas.
- Entrenado con datos sinteticos; puede no generalizar a dominios de herramientas muy distintos de los de Yomna.
- Dependencia del formato laya-mlx y de Apple Silicon; no hay soporte documentado para otros runtimes.
- Licencia Apache-2.0 heredada del modelo base; conviene revisar la model card de convaiinnovations/laya-multilingual para las condiciones de uso previstas y la cita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thyOsama/Laya-Multilingual-Yomna-Router-MLX
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Modelo MLX de referencia de la familia: https://huggingface.co/aac6fef/laya-multilingual-mlx
- Organizacion del modelo base (Embedding Space): https://embedding.in
