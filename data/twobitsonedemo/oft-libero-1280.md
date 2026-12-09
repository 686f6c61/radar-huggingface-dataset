# TwoBitsOneDemo/oft-libero-1280

## Resumen

oft-libero-1280 es un checkpoint cuantizado del modelo OpenVLA-OFT, un modelo vision-language-action (VLA) de 7 mil millones de parametros orientado al control robotico. Lo publica el equipo TwoBitsOneDemo y parte del modelo base moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10, afinado sobre el benchmark LIBERO. La particularidad de esta version es la cuantizacion agresiva: pesos en 2 bits (w2) y activaciones de entrada en 4 bits (a4) aplicada a las 224 proyecciones del bloque de lenguaje, empaquetada junto con los 32 bloques del transformer, las cabezas de accion y los ficheros de procesador y tokenizador.

El modelo resuelve el problema de ejecutar politicas VLA de gran tamano en entornos con memoria limitada, manteniendo un rendimiento competitivo en tareas de manipulacion robotica. Segun la model card, el checkpoint archivado obtiene un 86,33% de episodios exitosos en la evaluacion completa de LIBERO (518 de 600), con resultados por suite que van del 71,3% en Goal al 95,3% en Object.

Es relevante ahora porque la cuantizacion extrema de pesos (2 bits) en modelos VLA es poco comun y este checkpoint demuestra que es viable sin colapsar el rendimiento en tareas de control. El repositorio ocupa 4,5 GB, lo que facilita su distribucion y despliegue en hardware modesto comparado con el modelo original en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (OpenVLA-OFT), transformer con bloques de lenguaje y cabeza de accion |
| Parametros totales | 7 mil millones (heredados del modelo base OpenVLA-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en 2 bits (w2), activaciones de entrada en 4 bits (a4) en 224 proyecciones del bloque de lenguaje |
| Idiomas soportados | en (ingles) |
| Licencia | llama-2-community (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (checkpoint empaquetado con procesador y tokenizador) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OpenVLA-OFT: un transformer que combina un codificador visual con un bloque de lenguaje y una cabeza de accion que produce comandos motores continuos. El checkpoint incluye los 32 bloques del lenguaje, los tensores compartidos del modelo y la cabeza de accion. La innovacion principal de esta version es la cuantizacion post-entrenamiento a 2 bits en pesos y 4 bits en activaciones de entrada, aplicada especificamente a las 224 proyecciones del bloque de lenguaje, lo que reduce drasticamente la huella de memoria sin reentrenar el modelo desde cero.

El entrenamiento se realizo sobre el benchmark LIBERO, con una receta que segun la model card usa 1280 observaciones por etapa en su version completa (1280/1280/1280). El checkpoint archivado en este repositorio corresponde a una ejecucion anterior y es el que produce el resultado del 86,33%. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control robotico de manipulacion: genera acciones motoras a partir de observaciones visuales y objetivos expresados en lenguaje.
- Razonamiento visuo-motor: integra percepcion visual con planificacion de acciones en tareas de alcanzar, agarrar y colocar objetos.
- Ejecucion de tareas guiadas por objetivo: soporta las suites Spatial, Object, Goal y Long del benchmark LIBERO.
- Procesamiento multimodal: combina entrada de imagen y texto para producir salidas de accion.
- Inferencia con cuantizacion w2a4: permite ejecutar el modelo con pesos de 2 bits y activaciones de 4 bits en las proyecciones del lenguaje.
- No se ha documentado soporte de tool calling ni function calling en la informacion disponible.
- No se ha documentado soporte de agentes multi-paso ni modo de razonamiento explicito (thinking mode) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.

## Casos de uso

- Manipulacion robotica en laboratorio: el modelo puede ejecutar tareas de alcance y agarre de objetos en entornos simulados tipo LIBERO, sirviendo como politica de referencia para experimentos de investigacion en robotica.
- Despliegue en hardware con memoria limitada: gracias a la cuantizacion w2a4, el checkpoint de 4,5 GB puede cargarse en GPUs de consumo donde el modelo original en precision completa no cabria, facilitando prototipado en estaciones de trabajo.
- Evaluacion comparativa de cuantizacion: util como punto de referencia para medir el impacto de la cuantizacion extrema (2 bits) en tareas de control visuo-motor frente al modelo base sin cuantizar.
- Investigacion en vision-language-action: sirve como base para estudiar la transferencia de modelos VLA a regimenes de baja precision y su efecto en la tasa de exito por suite.
- Automatizacion de tareas de pick-and-place en simulacion: el modelo puede integrarse en pipelines de evaluacion automatica que generan observaciones y verifican acciones, como muestra el flujo de inferencia con observation.json y salida de acciones.
- Reproducibilidad de resultados: el repositorio incluye SHA256SUMS y un manifiesto de artefactos que permiten verificar la integridad de la descarga y reproducir la evaluacion del 86,33%.
- Docencia y formacion: adecuado para cursos de robotica o IA que necesiten un modelo VLA de tamano manejable con resultados documentados por suite.

## Benchmarks y rendimiento

Resultados de evaluacion en LIBERO reportados en la model card (episodios exitosos sobre 150 por suite):

| Suite | Episodios exitosos | Tasa de exito |
|---|---|---|
| Spatial | 134/150 | 89,3% |
| Object | 143/150 | 95,3% |
| Goal | 107/150 | 71,3% |
| Long | 134/150 | 89,3% |
| **Total** | **518/600** | **86,33%** |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la misma tabla, ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,5 GB, por lo que la carga del checkpoint cuantizado requiere del orden de 5-6 GB de VRAM incluyendo overhead de runtime; no se dispone de cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint, es plausible en GPUs de consumo con 8 GB o mas, aunque no se confirma oficialmente.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 4,5 GB del checkpoint, pero no confirmado por el autor.
- Opciones de despliegue: el autor proporciona un runtime propio (TwoBitsOneDemo) con scripts prepare_model.py e infer.py; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oft-libero-1280 (este) | 7B (cuantizado w2a4) | no disponible | 86,33% (518/600) | llama-2-community | Hugging Face |
| moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 | 7B | no disponible | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| OpenVLA-7B (original) | 7B | no disponible | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa queda limitada al modelo base y su version cuantizada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para el benchmark LIBERO; su generalizacion a entornos roboticos reales no esta documentada.
- Solo soporta ingles segun la metadata del modelo.
- La cuantizacion a 2 bits en pesos puede degradar la precision en tareas no representadas en el conjunto de evaluacion; no se han publicado estudios de robustez fuera de LIBERO.
- Riesgo de alucinacion y de acciones incorrectas inherente a los modelos VLA; no se han documentado mecanismos de salvaguarda.
- La licencia llama-2-community impone restricciones de uso comercial y requiere el cumplimiento de los terminos de Llama 2; debe revisarse el aviso de atribucion y los avisos de terceros incluidos en el repositorio.
- El checkpoint archivado corresponde a una ejecucion anterior; la receta completa con 1280 observaciones por etapa se documento por separado y no es la que produce el 86,33% reportado.
- No se detalla la longitud de contexto ni el formato exacto de observacion mas alla de la guia de evaluacion del repositorio.
- No hay informacion sobre sesgos conocidos del modelo base ni sobre su comportamiento fuera de las suites evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TwoBitsOneDemo/oft-libero-1280
- Paper: https://arxiv.org/abs/2611.41603
- Repositorio GitHub del proyecto: https://github.com/Qiuxu00/TwoBitsOneDemo
- Guia de inferencia y benchmark: https://github.com/Qiuxu00/TwoBitsOneDemo/blob/main/docs/evaluation.md
- Detalles del checkpoint (MODEL_CARD.md): https://huggingface.co/TwoBitsOneDemo/oft-libero-1280/blob/main/MODEL_CARD.md
- Receta de entrenamiento: https://github.com/Qiuxu00/TwoBitsOneDemo/blob/main/training/README.md
- Modelo base: https://huggingface.co/moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10
- Licencia Llama 2 Community: https://huggingface.co/TwoBitsOneDemo/oft-libero-1280/blob/main/licenses/LLAMA2_COMMUNITY_LICENSE.txt
