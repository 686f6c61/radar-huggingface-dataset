# wk666/ContinuLoc

## Resumen

ContinuLoc es un sistema de geo-localizacion visual para UAV (drones) desarrollado por wk666 (Zhou Weikun) que estima la pose continua de cuatro grados de libertad de una imagen aerea mediante un codificador visual preentrenado combinado con un campo neuronal especifico de escena. El repositorio publica pesos entrenados y configuraciones de reproduccion para cuatro escenas del conjunto ContinuScenes: VisLoc 03 y 04, y Zurich y Zuchwil.

El modelo no es un modelo de lenguaje, sino un sistema de vision por computador orientado a la localizacion precisa de imagenes de dron sobre mapas o representaciones neuronales de escena. Su relevancia radica en que aborda la geo-localizacion continua (no discreta por puntos de referencia) sobre campos neuronales, un enfoque util para navegacion autonoma de UAV en entornos donde el GPS no es fiable.

El repositorio ocupa 19,5 GB e incluye dos grupos experimentales con particiones de entrenamiento/prueba distintas (80/20 para VisLoc y 90/10 para Wingtra), ambos con filtrado de escala MAD. No se proporcionan datos sobre arquitectura exacta, numero de parametros ni requisitos de hardware en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual preentrenado combinado con campo neuronal especifico de escena (detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 19,5 GB con directorios de pesos y bundle de reproduccion) |

## Arquitectura y entrenamiento

ContinuLoc combina un codificador visual preentrenado con un campo neuronal especifico para cada escena. El objetivo es estimar una pose continua de cuatro grados de libertad a partir de una imagen de UAV, en lugar de una localizacion discreta por puntos de referencia. El repositorio incluye configuraciones de reproduccion para cuatro escenas del conjunto ContinuScenes, con dos grupos experimentales: `visloc_interval_train80_mad` (VisLoc 03 y 04, particion 80/20) y `wingtra_interval_train90_mad` (Zurich y Zuchwil, particion 90/10).

Ambos grupos experimentales utilizan por defecto la particion por intervalos y el filtrado de escala MAD. El proceso de inferencia se divide en etapas (la documentacion menciona una "Stage 3 search" con ajustes de busqueda y umbrales de recall definidos en el repositorio de codigo). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Estimacion de pose continua de cuatro grados de libertad a partir de imagenes de UAV.
- Geo-localizacion visual sobre campos neuronales especificos de escena.
- Inferencia sobre cuatro escenas preentrenadas: VisLoc 03, VisLoc 04, Zurich y Zuchwil.
- Soporte de reproduccion de resultados del paper mediante bundles de codigo y datos.
- Compatibilidad con particiones de entrenamiento/prueba configurables (80/20 y 90/10).
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling ni agentes.
- No dispone de capacidades multilingues (es un modelo de vision).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Navegacion autonoma de UAV en entornos sin GPS: el modelo estima la pose continua de la imagen captada por el dron sobre un campo neuronal de la escena, permitiendo localizacion precisa cuando las senales satelitales no estan disponibles.
- Geo-localizacion de imagenes aereas en misiones de reconocimiento: dado un conjunto de imagenes de un dron, el sistema devuelve la posicion y orientacion estimadas sobre la escena preentrenada, util para mapeo y vigilancia.
- Reproduccion de experimentos academicos: el bundle de reproduccion y los pesos publicados permiten validar los resultados del paper en las escenas VisLoc 03, VisLoc 04, Zurich y Zuchwil.
- Integracion en pipelines de vision por computador: el codificador visual preentrenado y el campo neuronal pueden integrarse en sistemas de percepcion para robots aereos que requieran localizacion continua.
- Evaluacion comparativa de metodos de geo-localizacion: el repositorio proporciona particiones y configuraciones estandarizadas (interval split, MAD filtering) que facilitan la comparacion con otros metodos sobre ContinuScenes.
- Desarrollo de sistemas de aterrizaje o aproximacion precisa: la estimacion de pose continua de cuatro grados de libertad es adecuada para maniobras que requieren precision submetrica sobre una escena conocida.
- Investigacion en campos neuronales aplicados a vision: el enfoque de combinar un codificador visual con un campo neuronal especifico de escena sirve como base para experimentos en representaciones neuronales de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "Table 3" del paper con resultados para Wingtra, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 19,5 GB, lo que sugiere que los pesos completos requieren un espacio en disco considerable, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan frameworks de despliegue estandar (vLLM, llama.cpp, Ollama, TGI). La inferencia se realiza mediante el repositorio de codigo en GitHub (ContinuLoc, commit 7c319ba o compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en geo-localizacion de UAV sobre escenas concretas (VisLoc 03, VisLoc 04, Zurich, Zuchwil); no generaliza a escenas no entrenadas sin reentrenamiento del campo neuronal.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo ni tareas de NLP.
- La documentacion advierte de que para los resultados de Wingtra en la Table 3 debe usarse una particion historica (`splits_wingtra_oldVersion`), lo que implica posibles discrepancias entre versiones de datos.
- El codigo antiguo que carga ajustes de busqueda desde archivos individuales de escena requiere un bundle de modelo anterior; mezclar versiones puede producir resultados incorrectos.
- No se especifican sesgos conocidos ni tasas de alucinacion (no aplica a un modelo de vision, pero si existe riesgo de estimaciones de pose erroneas en condiciones de imagen adversas).
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de ContinuScenes.
- No se proporcionan requisitos de hardware ni latencias, lo que dificulta evaluar su viabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wk666/ContinuLoc
- Pesos VisLoc (visloc_interval_train80_mad): https://huggingface.co/wk666/ContinuLoc/tree/main/visloc_interval_train80_mad
- Pesos Wingtra (wingtra_interval_train90_mad): https://huggingface.co/wk666/ContinuLoc/tree/main/wingtra_interval_train90_mad
- Bundle de reproduccion: https://huggingface.co/wk666/ContinuLoc/tree/main/paper_reproduction_bundle
- Dataset ContinuScenes: https://huggingface.co/datasets/wk666/ContinuScenes
- Particion historica Wingtra: https://huggingface.co/datasets/wk666/ContinuScenes/tree/main/splits_wingtra_oldVersion
- Repositorio de codigo (commit 7c319ba): https://github.com/ZhouWeikun/ContinuLoc/tree/7c319ba42636c28d65b7c83fbe18be1eee7e8524
- Instrucciones Table 3 Zurich y Zuchwil: https://github.com/ZhouWeikun/ContinuLoc/blob/7c319ba42636c28d65b7c83fbe18be1eee7e8524/README.md#reproduce-table-3-on-zurich-and-zuchwil
- Bundle de modelo anterior: https://huggingface.co/wk666/ContinuLoc/tree/32bd0c0289d8902db3e57d1b857cfb380bf2d685
