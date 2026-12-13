# Xianliti/overcooked2

## Resumen

Overcooked2 es un adaptador LoRA para el modelo vision-language-action Dexmal/DM05, orientado a controlar un robot bimanual DOS W1 en tareas de cocina. Lo desarrolla el usuario Xianliti y se publica como un checkpoint de politica (policy) entrenado para una secuencia concreta de cinco subtareas culinarias. No es un modelo de lenguaje generalista, sino un artefacto de robotica que transforma observaciones visuales y estado proprioceptivo en acciones motoras de 50 pasos.

El adaptador se apoya en el checkpoint `cook_v6-12k-transport-balance-4k-2000`, con 16.500 pasos acumulados de entrenamiento, de los cuales los ultimos 2.000 corresponden a la ronda de continuacion. Incorpora parametros LoRA de rango 32 y alpha 16, ademas de pesos completos para la proyeccion de acciones, el MLP temporal y las capas de modulacion temporal. El repositorio ocupa 0,6 GB y se distribuye en formato safetensors.

Su relevancia es acotada: se trata de un experimento de investigacion reproducible sobre manipulacion bimanual con instrucciones en lenguaje natural, no de un modelo listo para produccion. La ausencia de licencia explicita, de idiomas declarados y de benchmarks publicados limita su adopcion fuera del entorno para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre Dexmal/DM05 con adaptador LoRA |
| Parametros totales | no disponible (adaptador LoRA rank 32, alpha 16, mas pesos de proyeccion de accion, MLP temporal y modulacion temporal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (instrucciones de subtarea en ingles segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma vision-language-action: recibe tres flujos RGB (camara frontal, muneca izquierda y muneca derecha), un vector de 14 dimensiones con el estado de ambos brazos y una instruccion textual en ingles que describe la subtarea actual. A partir de estas entradas emite 50 objetivos de accion bimanual por inferencia. La base es Dexmal/DM05, sobre la que se aplica un adaptador LoRA de rango 32 y alpha 16; ademas, el repositorio incluye pesos completos de la proyeccion de acciones, el MLP temporal y las capas de modulacion temporal, lo que indica que esas componentes se reentrenaron o ajustaron por completo.

El entrenamiento se realizo sobre el dataset asociado `Xianliti/overcooked2`, cuyo `manifest.json` contiene las instrucciones originales de las cinco subtareas: introducir dos pimientos verdes en la olla, introducir la patata, introducir la berenjena, colocar la espumadera y saltear devolviendo la espumadera. El checkpoint acumula 16.500 pasos, con los ultimos 2.000 correspondientes a la ronda de continuacion. No se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; en robotica estos datos suelen expresarse en numero de episodios de demostracion, que tampoco se detallan.

La carga se realiza con OpenDM, que combina el modelo base Dexmal/DM05 con el adaptador de este repositorio y exige usar el `norm_stats.json` incluido para normalizar las observaciones en inferencia. La conmutacion entre subtareas la gestiona un sistema de nivel superior, y la comprobacion de finalizacion de cada fase se despliega como un modulo separado, no forma parte del modelo.

## Capacidades

- Generacion de acciones motoras bimanuales: emite 50 objetivos de accion por paso a partir de observaciones visuales y estado de los brazos.
- Percepcion visual multi-camara: procesa simultaneamente vista frontal y las dos vistas de muneca.
- Comprension de instrucciones de subtarea en ingles: la politica condiciona su comportamiento a la instruccion textual activa.
- Ejecucion de una secuencia fija de cinco subtareas de cocina: pimientos, patata, berenjena, colocacion de espumadera y salteado con retorno de la espumadera.
- Integracion con un planificador externo: el cambio de subtarea y la deteccion de fin de fase se delegan a componentes fuera del modelo.
- No dispone de tool calling, function calling ni razonamiento multi-paso autonomo.
- No se documentan capacidades multilingues, de vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en manipulacion bimanual: sirve como referencia reproducible para estudiar politicas VLA con adaptadores LoRA sobre un modelo base, comparando el efecto del ajuste fino en tareas de cocina.
- Reproduccion de experimentos de robotica: con OpenDM, el modelo base y el `norm_stats.json` del repositorio se puede reconstruir el pipeline exacto del autor y validar resultados en el mismo entorno DOS W1.
- Evaluacion de arquitecturas de adaptacion: al incluir pesos completos de proyeccion de accion y modulacion temporal junto al LoRA, permite analizar que componentes requieren reentrenamiento completo frente a ajuste de bajo rango.
- Docencia y formacion en VLA: como ejemplo de politica condicionada por lenguaje con entradas multimodales, resulta util en cursos de robotica de manipulacion.
- Pruebas de integracion con planificadores jerarquicos: el diseno separa la politica del conmutador de subtareas y del verificador de fase, lo que facilita experimentar con planificadores externos.
- Estudio de coordinacion de dos brazos: las tareas de transporte y equilibrio entre brazos (segun el nombre del checkpoint) permiten analizar estrategias de coordinacion bimanual.
- Base para transferencia a tareas culinarias similares: un equipo podria partir de este adaptador para ajustar una politica propia, siempre que resuelva la ambiguedad de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio del adaptador ocupa 0,6 GB, pero la inferencia requiere cargar tambien el modelo base Dexmal/DM05, cuyo tamano no se especifica en la informacion disponible.
- GPU recomendadas: no disponible. No se documentan requisitos de GPU en la model card.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamano del modelo base.
- Opciones de despliegue: OpenDM (herramienta indicada por el autor, repositorio github.com/dexmal/opendm). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no son adecuados para una politica robotica de este tipo.
- Latencia y throughput: no disponibles. La politica emite 50 acciones por inferencia, pero no se publican tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Overcooked2 (Xianliti) | Adaptador LoRA VLA sobre DM05 | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Dexmal/DM05 | VLA base | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas VLA de codigo abierto (p. ej. OpenVLA, RT-2 publico) | VLA generalistas | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria. La informacion proporcionada solo identifica el modelo base Dexmal/DM05 y el dataset asociado.

## Limitaciones y advertencias

- Licencia no especificada: no se puede determinar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Especificidad de hardware: la politica esta entrenada para el robot bimanual DOS W1; no se garantiza su transferencia a otras plataformas sin reentrenamiento.
- Dominio cerrado: solo cubre cinco subtareas de cocina con instrucciones en ingles y un flujo fijado por un planificador externo.
- Dependencia de componentes externos: el cambio de subtarea y la verificacion de finalizacion no forman parte del modelo, por lo que su comportamiento depende de la correcta integracion del sistema superior.
- Riesgo de alucinacion motora: como toda politica aprendida por imitacion, puede generar acciones fuera de distribucion ante observaciones no vistas durante el entrenamiento.
- Sesgos: no se documentan sesgos especificos, pero el dataset de demostraciones puede incorporar sesgos de posicion, iluminacion o configuracion de la mesa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exito en tareas que permita comparar su rendimiento con otras politicas.
- Metadatos incompletos: el repositorio no declara idiomas, licencia ni requisitos de hardware, lo que dificulta la evaluacion previa.
- Fecha de creacion futura en los metadatos (2026-12-08): conviene verificar la integridad y vigencia del repositorio antes de usarlo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xianliti/overcooked2
- Modelo base: https://huggingface.co/Dexmal/DM05
- Dataset asociado: https://huggingface.co/datasets/Xianliti/overcooked2
- Herramienta de carga OpenDM: https://github.com/dexmal/opendm
