# simaai/GR00T-N1.6-SO101-PickPlace

## Resumen

GR00T-N1.6-SO101-PickPlace es una política robótica de tipo vision-language-action (VLA) publicada por simaai, obtenida mediante fine-tuning del modelo base NVIDIA GR00T-N1.6-3B sobre un conjunto de demostraciones de una tarea concreta de pick-and-place con el brazo SO-101. El resultado no es un modelo generalista, sino un artefacto de despliegue: un bundle compilado para el SiMa.ai Modalix DevKit, junto con el checkpoint fuente de PyTorch que permite reproducir la inferencia, reentrenar o recompilar.

El modelo hereda la arquitectura del GR00T N1.6 de NVIDIA (aproximadamente 3.000 millones de parámetros en su checkpoint base) y añade una cabeza de acciones que emite 32 pasos de acción sobre 6 articulaciones. La tarea aprendida consiste en colocar una goma de borrar gris en una cesta blanca; el entrenamiento usó 769 demostraciones de un dataset de 961 episodios y 272.853 fotogramas.

Su relevancia práctica es doble: por un lado, demuestra un flujo completo de fine-tuning de un VLA sobre un robot de bajo coste como el SO-101; por otro, muestra el pipeline de compilación y despliegue en hardware de borde (Modalix) con cuantización mixta BF16/W8A16 y 39 grafos compilados, con latencias medidas en torno a 255 ms por plan de acción. La licencia es la de NVIDIA, no Apache-2.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de NVIDIA GR00T N1.6; no se detalla la topologia interna en la informacion disponible |
| Parametros totales | aproximadamente 3.000 millones (heredados del modelo base nvidia/GR00T-N1.6-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta BF16 y W8A16 en el bundle compilado; el checkpoint fuente esta en precision de entrenamiento |
| Idiomas soportados | no disponible (modelo orientado a control robotico, no a texto general) |
| Licencia | nvidia-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors para el checkpoint fuente; bundle compilado propietario para Modalix |
| Salida | 32 acciones x 6 articulaciones |
| Checkpoint de entrenamiento | paso 50.000 |
| Grafos compilados | 39 |
| Toolchain | Model Compiler 3.0.0.2, Palette SDK 3.0.0.2, LLiMa 0.6.2 |
| Tamano del repositorio | 15,5 GB |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.6, un modelo fundacional para robótica que combina percepcion visual, comprension de instrucciones en lenguaje natural y generacion de acciones motoras. La ficha de Hugging Face no detalla la topologia interna del transformer ni el mecanismo de fusion vision-lenguaje-accion, por lo que esos aspectos quedan como no disponibles. Lo que si se especifica es la interfaz de salida: 32 pasos de accion sobre 6 articulaciones, es decir, un horizonte de accion fijo que el controlador ejecuta de forma secuencial.

El fine-tuning se realizo sobre 769 demostraciones del dataset SO-101 Grey Eraser Pick-and-Place, que en su version completa contiene 961 episodios y 272.853 fotogramas. El checkpoint publicado corresponde al paso 50.000. No se documentan en la informacion disponible detalles sobre el esquema de optimizacion, el uso de RLHF o DPO, ni la composicion exacta de los datos auxiliares del modelo base. La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de despliegue: compilacion a 39 grafos para el acelerador Modalix con cuantizacion mixta BF16/W8A16, y validacion de fidelidad numerica contra la salida de referencia en PyTorch.

## Capacidades

- Generacion de acciones motoras para el brazo SO-101: 32 pasos x 6 articulaciones por inferencia.
- Percepcion visual a partir de dos camaras USB con vistas coincidentes con las de entrenamiento.
- Ejecucion de una tarea especifica de pick-and-place: coger una goma de borrar gris y depositarla en una cesta blanca.
- Aceptacion de instrucciones en lenguaje natural para seleccionar comportamientos aprendidos durante el fine-tuning (no para aprender tareas nuevas en tiempo de ejecucion).
- Inferencia en dispositivo de borde sobre SiMa.ai Modalix DevKit con Palette SDK 3.0.0.2 y LLiMa 0.6.2.
- Ejecucion de inferencia en PyTorch mediante Isaac-GR00T N1.6 en la revision 9b37aa1ce69c73c6d165233fa88128283bba4508.
- Validacion mediante fixture empaquetado con comando `polima run --fixture`, sin movimiento fisico del robot.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Pick-and-place industrial de objetos ligeros: el modelo ejecuta la secuencia de coger una goma de borrar y colocarla en una cesta, adecuado para tareas de clasificacion o manipulacion repetitiva en lineas de montaje con objetos de geometria similar.
- Prototipado de robots de bajo coste: el SO-101 es un brazo de bajo coste y el bundle permite validar un pipeline VLA completo en hardware asequible antes de escalar a plataformas mayores.
- Despliegue en el borde sin GPU dedicada: la compilacion para Modalix con cuantizacion W8A16 permite ejecutar la politica en un dispositivo de bajo consumo, util en celdas robotizadas donde no se quiere depender de un servidor externo.
- Base para fine-tuning de nuevas tareas: el checkpoint fuente en `checkpoint/` se puede reentrenar con Isaac-GR00T N1.6 sobre nuevos datasets de demostraciones, sirviendo como punto de partida para otras tareas de manipulacion.
- Validacion de pipelines de compilacion: los 39 grafos compilados y el fixture de fidelidad permiten verificar la cadena Model Compiler / Palette SDK / LLiMa antes de desplegar en produccion.
- Docencia e investigacion en VLA: el par checkpoint fuente mas bundle compilado permite comparar la inferencia en PyTorch con la inferencia en hardware de borde, util para estudiar el impacto de la cuantizacion en politicas roboticas.
- Integracion con PoLiMa: el SDK PoLiMa (Apache-2.0) gestiona el despliegue y la ejecucion, lo que facilita incorporar el modelo a flujos de orquestacion de robots existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (tasas de exito, MMLU, HumanEval u otros) en la informacion disponible. El unico dato de rendimiento medido es la validacion de fidelidad numerica del bundle compilado contra la salida de referencia:

| Metrica | Valor |
|---|---|
| Latencia p50 | 254,8 ms |
| Latencia p95 | 254,9 ms |
| Latencia p99 | 255,0 ms |
| Similitud coseno | 0,999742 |
| Error absoluto medio normalizado | 0,0083 |
| Error absoluto maximo normalizado | 0,0351 |
| Planes medidos | 30 (tras 5 calentamientos) |

Estas cifras corresponden a la validacion del fixture en el DevKit de referencia con SDK 3.0.0.2 y no miden el exito fisico de la tarea.

## Requisitos de hardware

- Despliegue de referencia: SiMa.ai Modalix DevKit con Palette SDK 3.0.0.2 y LLiMa 0.6.2.
- Robot: SO-101 follower con dos camaras USB cuyas vistas coincidan con las de entrenamiento.
- Inferencia en PyTorch: Isaac-GR00T N1.6 en la revision indicada; no se especifica la VRAM necesaria, aunque el checkpoint de aproximadamente 3.000 millones de parametros en BF16 requiere del orden de 6 GB solo para pesos, mas activaciones y buffers.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Viabilidad en GPU de consumo: no confirmada; el modelo base de 3B es manejable en GPUs de consumo con cuantizacion, pero el flujo oficial esta orientado al DevKit Modalix.
- Opciones de despliegue: `polima deploy` para el bundle compilado, `polima run --fixture` para validacion, e Isaac-GR00T N1.6 para inferencia en PyTorch.
- Latencia medida en el DevKit de referencia: 254,8 ms p50 por plan de accion.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.6-SO101-PickPlace (este) | ~3.000 M (base) | no disponible | 32 x 6 articulaciones | nvidia-license | Hugging Face, checkpoint + bundle |
| nvidia/GR00T-N1.6-3B | ~3.000 M | no disponible | acciones roboticas | nvidia-license | Hugging Face |
| Otros VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base del que deriva. No se dispone de datos de rendimiento de tareas para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Especificidad extrema: la politica esta entrenada para un robot, objeto, cesta y vistas de camara concretos. Cambios en geometria, encuadre, iluminacion o calibracion alteran el comportamiento.
- No aprende tareas nuevas en tiempo de ejecucion: una instruccion nueva solo puede seleccionar comportamientos ya aprendidos durante el fine-tuning.
- Sin datos de exito fisico: la validacion publicada mide fidelidad numerica del fixture, no la tasa de exito de la tarea en el mundo real.
- Licencia restrictiva: los pesos se rigen por la nvidia-license, no por la Apache-2.0 de PoLiMa; es necesario revisar los terminos antes de cualquier uso comercial.
- Dependencia de hardware: el bundle compilado solo funciona en Modalix DevKit con SDK 3.0.0.2 y LLiMa 0.6.2; otras versiones o plataformas requieren recompilacion.
- Sin informacion sobre sesgos, alucinacion o cobertura multilingue: el modelo no es un LLM de proposito general y no se documentan estos aspectos.
- Repositorio con cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia externa sobre su robustez.
- El despliegue inicia el servidor de inferencia pero no el movimiento del robot; la puesta en marcha fisica requiere pasos adicionales del operador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simaai/GR00T-N1.6-SO101-PickPlace
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Priyakarna/SO101-GreyEraser-PickPlace/tree/bfd7c1831092adfb0f02273e390d86bad193d419
- Guia de instalacion de PoLiMa: https://github.com/sima-neat/polima/blob/v0.4.0/docs/install.md
- Guia de configuracion del SO-101: https://github.com/sima-neat/polima/blob/v0.4.0/examples/so101/README.md
