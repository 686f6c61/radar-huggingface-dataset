# ssaanndd/dexjoco-gr00t-n17-sand-actexp-50k

## Resumen

dexjoco-gr00t-n17-sand-actexp-50k es un checkpoint de robotica derivado de NVIDIA GR00T-N1.7-3B, ajustado por el usuario ssaanndd sobre el benchmark DexJoCo de manipulacion diestra. El modelo pertenece a la familia GR00T (Generalist Robot 00 Technology) de NVIDIA, pensada para control de robots mediante vision-lenguaje-accion, y en esta variante se especializa en tareas de manipulacion con una mano Allegro de cinco dedos y una accion de 22 dimensiones en configuracion de un solo brazo.

El ajuste se realizo en dos fases: 20.000 pasos desde el modelo base con backbone congelado y posteriormente 30.000 pasos adicionales entrenando solo el action expert con la tecnica SaND (inverse PCA con beta 0,02 y deformacion sine_soft), sin programacion temporal. El checkpoint publicado corresponde al paso 30.000 de esa segunda fase, es decir, 50.000 pasos acumulados desde GR00T-N1.7-3B, con un tamaño de batch global de 128 y un repositorio de 12,6 GB en formato safetensors.

Su relevancia es acotada pero especifica: sirve como referencia reproducible para comparar el efecto de SaND frente al ajuste convencional de GR00T-N1.7 en tareas de manipulacion diestra, siempre que se disponga del codigo del action head de SaND que el autor indica que se publicara junto con el articulo. No es un modelo de proposito general ni de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (vision-lenguaje-accion) con backbone y action expert; tecnicas de ajuste SaND en el action expert |
| Parametros totales | no disponible (el identificador indica 3B en el modelo base; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (other) |
| Formato de pesos | safetensors (modelo completo: backbone + action head), con directorios `experiment_cfg/` y `processor/` |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un sistema de vision-lenguaje-accion orientado a robots manipuladores que combina un backbone de percepcion y comprension con un action expert que genera comandos motores. En este checkpoint el backbone permanece congelado y el entrenamiento se concentra en el action expert: 20.000 pasos iniciales de ajuste estandar y 30.000 pasos adicionales con SaND, una variante que aplica una transformacion inverse PCA (beta 0,02) y una deformacion sine_soft sobre el espacio de acciones, sin programacion temporal de ninguna componente.

Los datos de entrenamiento provienen de DexJoCo, con seis tareas de un solo brazo y manipulacion mediante mano Allegro, con vectores de accion de 22 dimensiones. El batch global es de 128 y el autor no documenta el numero total de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO; al tratarse de un modelo de robotica, el bucle de aprendizaje es de imitacion supervisada sobre trayectorias, no de alineamiento por preferencias. El checkpoint publicado es el paso 30.000 de la segunda fase (50.000 pasos acumulados desde el modelo base).

## Capacidades

- Generacion de acciones motoras para manipulacion diestra con mano Allegro en seis tareas de DexJoCo, con acciones de 22 dimensiones.
- Control de un solo brazo en entornos simulados del benchmark DexJoCo.
- Percepcion visual y comprension de instrucciones heredadas del backbone GR00T-N1.7-3B, aunque congelado durante el ajuste.
- Ejecucion de politicas condicionadas por observacion; no se documenta tool calling ni function calling.
- No se documentan capacidades de agentes multi-paso, razonamiento simbolico ni modo de pensamiento (etiquetas think).
- Capacidades multilingues: no documentadas; el modelo no se presenta como modelo de lenguaje.

## Casos de uso

- Evaluacion comparativa de metodos de ajuste: usar este checkpoint junto con los baselines `base` de la misma coleccion para medir el efecto de SaND frente a un ajuste plano de GR00T-N1.7 en las mismas seis tareas de DexJoCo.
- Investigacion en manipulacion diestra en simulacion: ejecutar las politicas sobre el simulador DexJoCo para estudiar exito por tarea con la mano Allegro y acciones de 22 dimensiones.
- Reproduccion de experimentos: el repositorio incluye `experiment_cfg/` y `processor/` con las estadisticas de normalizacion y configuraciones, lo que permite reconstruir el pipeline de inferencia con rutas relativas.
- Generacion de datos sinteticos de trayectorias: rodar el modelo en bucle cerrado en simulacion para producir episodios que alimenten un futuro ajuste o un entrenamiento por refuerzo.
- Estudio de espacios de accion: la transformacion inverse PCA con beta 0,02 es util para analizar como cambia la distribucion de acciones generadas frente al modelo base.
- Transferencia a robot fisico: como punto de partida para experimentos de sim-to-real en manipulacion de un brazo con mano antropomorfa, siempre tras validar en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a los baselines emparejados de la misma coleccion para realizar comparaciones, pero no incluye cifras de exito ni de recompensa en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 12,6 GB en safetensors, pero el autor advierte que el recuento de parametros no esta verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible. Por el origen (GR00T-N1.7-3B) es previsible que requiera GPU de datacenter, pero no hay datos confirmados en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; la carga de las variantes SaND requiere el codigo del action head de SaND, que el autor indica que se publicara con el articulo. No hay referencias a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-actexp-50k | no verificado (base de 3B) | no disponible | sin datos publicados | NVIDIA Open Model License | Hugging Face, safetensors |
| dexjoco-gr00t-n17-base (baseline de la misma coleccion) | no verificado | no disponible | sin datos publicados | NVIDIA Open Model License | referenciado por el autor, sin URL |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B segun identificador | no disponible | no disponible en esta ficha | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta especializado exclusivamente en seis tareas de DexJoCo con mano Allegro y un brazo; no se documenta generalizacion a otras morfologias, objetos o tareas.
- La carga de las variantes SaND exige el codigo del action head de SaND, que aun no esta publicado; sin el, el checkpoint no es directamente utilizable.
- No hay resultados de exito ni curvas de aprendizaje publicadas, por lo que no puede verificarse la mejora frente al ajuste base.
- Sesgos conocidos: no disponibles; al ser un modelo de robotica entrenado en simulacion, cabe esperar una brecha sim-to-real no cuantificada.
- Riesgo de alucinacion: no aplica en el sentido de texto libre, pero si en la generacion de acciones fuera de distribucion sin garantia de seguridad fisica.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, que incluye condiciones adicionales mas alla de las licencias abiertas habituales; debe revisarse antes de un uso comercial.
- El modelo se publica bajo un espacio de usuario personal, con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- Alcance del recuento de parametros sin verificar: no debe inferirse el tamaño real de pesos ni los requisitos de memoria a partir del identificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
