# RoboWonsuhk/bilinear-flow-policy

## Resumen

Bilinear Flow Policy (BFP) es un conjunto de politicas de imitacion visuomotora condicionadas por objetivo, desarrollado por Wonsuhk Jung y colaboradores (Sundhar Vinodh Sangeetha, Chen Xu, Abhishek Gupta, Masha Itkina, Shreyas Kousik y Haruki Nishimura) y presentado en ICLR 2027. El metodo aprende a partir de demostraciones como varian las acciones en funcion del objetivo, y extrapola a objetivos situados fuera de la distribucion de entrenamiento, un problema central en manipulacion robotica cuando el robot debe alcanzar metas no vistas durante la recogida de datos.

El repositorio no contiene un unico modelo, sino los checkpoints entrenados de los experimentos simulados del articulo: la politica BFP, sus ablaciones y los baselines Flow, BT, DARP, CTA y EquiDP, con tres semillas de entrenamiento para la comparativa principal. Cada fichero incluye los pesos y la configuracion completa de la politica. El repositorio ocupa 31,5 GB, lo que refleja el conjunto agregado de politicas y semillas, no un unico modelo de ese tamano.

Su relevancia actual reside en que propone una formulacion de flow matching bilineal para extrapolacion distribucional en imitacion condicionada por objetivo, un area donde los metodos estandar de flow matching y diffusion policy generalizan mal fuera del soporte de los datos de demostracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de imitacion visuomotora basada en flow matching bilineal, condicionada por objetivo (goal-conditioned) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; es una politica de control por pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible en la model card; cada fichero del repositorio contiene pesos y configuracion completa de la politica |

## Arquitectura y entrenamiento

BFP se enmarca en el aprendizaje por imitacion condicionado por objetivo (goal-conditioned visuomotor imitation) y emplea flow matching como paradigma generativo para modelar la distribucion de acciones. La innovacion declarada en el titulo del articulo es la "extrapolacion distribucional": el modelo aprende la dependencia funcional entre el objetivo y la accion de forma que pueda interpolar y extrapolar a metas fuera de las demostraciones, en lugar de memorizar pares observacion-accion dentro del soporte de entrenamiento.

El repositorio agrupa las politicas entrenadas en simulacion para BFP, sus ablaciones y cinco baselines (Flow, BT, DARP, CTA y EquiDP), con tres semillas en la comparativa principal. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o episodios de entrenamiento, la composicion del dataset de demostraciones, el uso de RLHF o DPO (no aplica a una politica de robotica) ni sobre innovaciones concretas de implementacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales y de un objetivo especificado (politica visuomotora).
- Aprendizaje por imitacion a partir de demostraciones, sin refuerzo en linea.
- Extrapolacion a objetivos fuera de la distribucion de las demostraciones, segun el planteamiento del articulo.
- Condicionamiento por objetivo (goal-conditioned), lo que permite reutilizar una misma politica para distintas metas.
- Ejecucion en entornos simulados de manipulacion para los experimentos publicados.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible (no aplica a este tipo de modelo).

## Casos de uso

- Manipulacion de objetos con metas variables en simulacion: la politica recibe la observacion visuomotora y la posicion o estado del objetivo, y genera acciones para alcanzarlo; es adecuada como referencia para entrenar y evaluar politicas en entornos como los empleados en los experimentos del articulo (push_cube es el ejemplo de identificador presente en la model card).
- Investigacion en generalizacion fuera de distribucion: permite reproducir la comparativa principal (BFP, ablaciones y baselines con tres semillas) usando el comando de reproduccion del repositorio, lo que resulta util para validar extrapolacion a metas no vistas.
- Punto de partida (baseline) para nuevos metodos de imitacion: al incluir Flow, BT, DARP, CTA y EquiDP con configuracion completa, sirve como conjunto de referencia en experimentos comparativos.
- Evaluacion de flow matching frente a otros paradigmas en robotica: los checkpoints entrenados permiten medir la tasa de exito por objetivo y por semilla sin reentrenar.
- Filtrado y seleccion de politicas por identificador de escenario: el prefijo `push_cube_d1/state` permite localizar y descargar solo las politicas de un escenario concreto, util para pruebas de regresion rapidas.
- Prototipado en laboratorio de control visuomotor condicionado: antes de entrenar con datos propios, el investigador puede inspeccionar la configuracion completa incluida en cada checkpoint y adaptarla.
- Docencia e investigacion en aprendizaje por imitacion: el conjunto de ablaciones y semillas ofrece material reproducible sobre el efecto de la formulacion bilineal de flow matching.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible: la model card describe los experimentos simulados y la comparativa entre BFP, ablaciones y baselines, pero no incluye tablas de resultados.

## Requisitos de hardware

- No disponible la VRAM exacta de inferencia: la model card no indica el numero de parametros de cada politica. El repositorio completo ocupa 31,5 GB, cifra que corresponde al agregado de todas las politicas, ablaciones y semillas.
- Como orientacion general para politicas visuomotoras de manipulacion basadas en redes neuronales, el repositorio se distribuye con pesos y configuracion completa por fichero, descargables de forma selectiva por prefijo de escenario, lo que evita cargar el conjunto completo.
- GPU: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye utilidades de linea de comandos `bfp-download` (descarga selectiva de checkpoints) y `bfp-reproduce` (evaluacion de los mismos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no resultan aplicables por tratarse de una politica de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Extrapolacion a objetivos fuera de distribucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilinear Flow Policy (BFP) | Flow matching bilineal, goal-conditioned | Objetivo declarado del articulo | MIT | Repositorio HF + codigo + datos |
| Flow (baseline) | Flow matching estandar | No es el foco, sirve de referencia | no disponible | Incluido en este repositorio |
| BT (baseline) | no disponible en la informacion | no disponible | no disponible | Incluido en este repositorio |
| DARP | no disponible en la informacion | no disponible | no disponible | Incluido en este repositorio |
| CTA | no disponible en la informacion | no disponible | no disponible | Incluido en este repositorio |
| EquiDP | no disponible en la informacion | no disponible | no disponible | Incluido en este repositorio |

No se dispone de parametros, longitud de contexto ni resultados comparativos numericos de estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints corresponden a experimentos simulados; no hay evidencia en la informacion disponible de transferencia a robot real.
- El modelo requiere observaciones y un objetivo; no procesa lenguaje natural ni instrucciones textuales.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la politica puede producir acciones fuera de la distribucion de entrenamiento; el articulo se centra precisamente en evaluar este comportamiento, por lo que conviene consultar sus resultados.
- Sesgos conocidos en datos de demostracion: no disponible.
- No se indican limitaciones de idioma (el modelo no tiene interfaz de lenguaje).
- Licencia MIT: permisiva, permite uso comercial y modificaciones siempre que se conserve el aviso de copyright y la licencia.
- Para produccion conviene fijar la semilla y la version del checkpoint, ya que el repositorio contiene multiples semillas y ablaciones bajo nombres que comparten prefijo.

## Enlaces

- Hugging Face: https://huggingface.co/RoboWonsuhk/bilinear-flow-policy
- Dataset: https://huggingface.co/datasets/RoboWonsuhk/bilinear-flow-policy
- Paper (arXiv): https://arxiv.org/abs/2610.05765
- Website del proyecto: https://bilinearflow.netlify.app
- Codigo: https://github.com/goldenhazard/bilinear-flow-policy
