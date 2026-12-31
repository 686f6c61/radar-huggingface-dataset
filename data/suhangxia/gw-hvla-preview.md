# SuhangXia/GW-HVLA-Preview

## Resumen

GW-HVLA-Preview (v11) es un sistema de control robótico para manipulacion de doble brazo desarrollado por GewuAI, formado por 50 diccionarios de movimiento especificos por tarea que adaptan trayectorias demostradas a la escena observada mediante tres vistas RGB-D calibradas. No es un modelo neuronal en sentido estricto: el repositorio de Hugging Face contiene 50 archivos NumPy (2.707.743 bytes en total) con trayectorias cuantizadas, y el componente neuronal es el backbone Hi3R-VLA de `cshizhe`, que se mantiene congelado y actua como respaldo cuando el plan geometrico falla o termina su secuencia.

El sistema esta orientado al benchmark RoboTwin 2.0 con la encarnacion Aloha-AgileX, y el autor reporta una tasa de exito del 93,86% (9.386 de 10.000 ensayos) sumando condiciones limpias (95,22%) y aleatorizadas (92,50%). Su relevancia reside en que combina aprendizaje por imitacion con reglas geometricas calibradas y un modelo neuronal congelado, reduciendo el coste de entrenamiento (el ajuste de diccionarios y la calibracion de contactos se hace en CPU) sin reentrenar el backbone.

Se trata de una version de previsualizacion, con evaluacion exclusivamente en simulacion, sin datos publicados de parametros del backbone, contexto o cuantizacion, y con la licencia del repositorio de Hugging Face marcada como no disponible, aunque la documentacion del proyecto detalla condiciones CC BY 4.0 para las contribuciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control hibrido: diccionarios de movimiento por tarea (trayectorias cuantizadas adaptadas por reglas geometricas) con backbone neuronal Hi3R-VLA congelado como respaldo |
| Parametros totales | No disponible en el repositorio (el backbone Hi3R-VLA no publica el dato en la informacion proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Trayectorias cuantizadas almacenadas en archivos NumPy; no se especifican esquemas de cuantizacion de pesos neuronales |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Contribuciones propias bajo CC BY 4.0 segun el autor; software del proyecto Apache-2.0; licencia del repo HF no disponible; datasets y backbone con sus propios terminos |
| Formato de pesos | 50 archivos NumPy (`.npz`) de 2.707.743 bytes en total, mas `weights_manifest.csv`, `gw_config.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El controlador recibe el nombre de la tarea, la instruccion, tres vistas RGB-D calibradas, los estados de brazo y pinza y las poses del efector final, y devuelve 16 pasos de accion articular con 14 objetivos por paso. Las reglas geometricas dependen de forma explicita de la encarnacion Aloha-AgileX y de la calibracion de camaras. Cuando la planificacion geometrica falla o la secuencia planificada termina, el modelo Hi3R-VLA congelado (`cshizhe/hi3r_vla`, revision de RoboTwin 2) genera las acciones. Tres de los 50 diccionarios incluyen plantillas de contacto locales.

El entrenamiento parte de 50 demostraciones limpias por tarea del export RGB-D de Hi3R-VLA (`cshizhe/hi3r_robot_rgbd_data`), con extraccion geometrica que retiene 2.488 de 2.500 ejemplos. El codigo de post-entrenamiento ajusta los diccionarios y calibra las correcciones de contacto en CPU mientras el backbone neuronal permanece congelado; no se reporta RLHF, DPO ni numero de tokens de entrenamiento. La evaluacion se realizo con el driver serie de RoboTwin antes de integrar el adaptador actual de XPolicyLab, con 100 ensayos elegibles por tarea y condicion; nueve grupos se repitieron tras cancelaciones y el calculo con el primer resultado completo por grupo da 93,81%.

## Capacidades

- Generacion de acciones de manipulacion de doble brazo: 16 pasos por inferencia con 14 objetivos articulares por paso.
- Adaptacion de trayectorias demostradas a la escena actual a partir de tres vistas RGB-D calibradas.
- Ejecucion de 50 tareas especificas del benchmark RoboTwin 2.0 con la encarnacion Aloha-AgileX.
- Correcciones de contacto mediante plantillas locales en tres de los diccionarios.
- Respaldo neuronal: delegacion en Hi3R-VLA cuando falla la planificacion o se agota la secuencia planificada.
- Integracion con el simulador mediante el driver serie de RoboTwin y el adaptador de XPolicyLab.
- Soporte de instrucciones en lenguaje natural en ingles (nombre de tarea, instruccion y estados observados).
- Tool calling y function calling: no disponibles.
- Capacidades multilingues: no disponibles; la etiqueta de idioma es solo `en`.
- Modo de razonamiento, vision generativa o audio: no disponibles.

## Casos de uso

- Evaluacion reproducible en RoboTwin 2.0: descargar la revision fijada `97e48ca537170a1cdfe48506c350413c0f3049d8` y ejecutar el protocolo serie con 100 ensayos por tarea para contrastar tasas de exito contra 95,22% en limpio y 92,50% en aleatorizado.
- Investigacion en manipulacion de doble brazo: usar las 50 tareas como banco de pruebas para estudiar la combinacion de politicas geometricas y modelos VLA congelados sin reentrenar el backbone.
- Prototipado de controladores en simulacion antes de trasladar politicas a hardware: el contrato de accion (16 pasos x 14 objetivos) permite integrar el controlador en bucles de control discreto.
- Desarrollo de adaptadores de simulador: el adaptador XPolicyLab y la guia de reproduccion sirven de plantilla para conectar el controlador a nuevos entornos RoboTwin.
- Analisis de robustez ante condiciones aleatorizadas: la diferencia de 2,72 puntos entre limpio y aleatorizado permite aislar tareas y modos de fallo con los resultados por tarea de `RESULTS.csv`.
- Auditoria de reproducibilidad: los hashes SHA-256 de los 50 diccionarios, configuracion y manifiesto permiten verificar que los pesos no han cambiado entre experimentos.
- Estudio de calibracion de contactos: las plantillas de contacto de tres tareas pueden aislarse para investigar el efecto de las correcciones en el exito de la tarea.

## Benchmarks y rendimiento

| Entrenamiento -> evaluacion | Ensayos exitosos | Tasa de exito |
|---|---:|---:|
| Clean -> Clean | 4.761 / 5.000 | 95,22% |
| Clean -> Randomized | 4.625 / 5.000 | 92,50% |
| Total | 9.386 / 10.000 | 93,86% |

Datos adicionales reportados por el autor: 100 ensayos elegibles por tarea y condicion; nueve grupos repetidos tras cancelaciones; usando el primer resultado completo por grupo la tasa global es 93,81%. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible.

## Requisitos de hardware

- VRAM para el controlador geometrico: el post-entrenamiento y la calibracion se ejecutan en CPU; el repositorio de Hugging Face ocupa 0,0 GB (2.707.743 bytes en 50 archivos NumPy).
- VRAM para el backbone Hi3R-VLA: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles; la evaluacion publicada se realizo en el simulador RoboTwin con el driver serie, sin datos de acelerador.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado emplea la CLI de Hugging Face para descarga con revision fijada, el simulador RoboTwin y el adaptador de XPolicyLab; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| GW-HVLA-Preview (este) | Diccionarios de movimiento + backbone VLA congelado | No disponible (backbone no cuantificado en la informacion) | No disponible | 93,86% en RoboTwin 2.0 (10.000 ensayos) | CC BY 4.0 en contribuciones propias; repo HF no disponible |
| Hi3R-VLA (`cshizhe/hi3r_vla`) | VLA neuronal | No disponible | No disponible | No disponible | Terminos propios del autor |
| Politicas RoboTwin 2.0 de referencia | Politicas de manipulacion evaluadas en el benchmark | No disponible | No disponible | No disponible | Terminos propios |

No se dispone de mas datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion solo en simulacion: el autor no reporta resultados en robot real.
- Acoplamiento a la encarnacion Aloha-AgileX y a una calibracion de camaras concreta; las reglas geometricas no son transferibles sin recalibrar.
- Cobertura limitada a 50 tareas de RoboTwin 2.0 y 50 demostraciones limpias por tarea; fuera de ese conjunto no hay garantia de funcionamiento.
- Dependencia de un backbone externo (Hi3R-VLA) fijado a una revision, con sus propios terminos de licencia; su descarga se realiza mediante el script del autor.
- El proyecto se presenta como previsualizacion (v11 congelada) y nueve de los grupos de evaluacion se repitieron tras cancelaciones, lo que el propio autor documenta.
- Riesgo de alucinacion en el sentido de generacion de planes invalidos: el diseno delega en Hi3R-VLA cuando el plan falla o termina, por lo que los fallos de planificacion se trasladan al backbone.
- Idiomas: solo ingles; no hay soporte multilingue declarado.
- Licencia del repositorio de Hugging Face no disponible; para uso comercial es necesario revisar tambien las condiciones de RoboTwin 2.0, del dataset re-renderizado y de Hi3R-VLA.
- Reproduccion sensible a las revisiones: la documentacion exige fijar el commit `97e48ca537170a1cdfe48506c350413c0f3049d8` y verificar SHA-256 para evitar discrepancias.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SuhangXia/GW-HVLA-Preview
- Revision fijada del modelo: https://huggingface.co/SuhangXia/GW-HVLA-Preview/tree/97e48ca537170a1cdfe48506c350413c0f3049d8
- Pesos: https://huggingface.co/SuhangXia/GW-HVLA-Preview/tree/97e48ca537170a1cdfe48506c350413c0f3049d8/weights
- Manifiesto de pesos: https://huggingface.co/SuhangXia/GW-HVLA-Preview/blob/97e48ca537170a1cdfe48506c350413c0f3049d8/weights_manifest.csv
- Codigo fuente: https://github.com/SuhangXia/GW-HVLA-Preview/tree/d305b5cfd83af123eaaa9d35e81a451afdd78751
- Informe tecnico: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/docs/TECHNICAL_REPORT.md
- Seccion de resultados y repeticiones: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/docs/TECHNICAL_REPORT.md#results-and-reruns
- Guia de reproduccion: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/docs/REPRODUCE.md
- Ejecutar una tarea: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/docs/REPRODUCE.md#run-one-task
- Adaptador XPolicyLab: https://github.com/SuhangXia/XPolicyLab/tree/cf389ee145aa9db99393754aaa5f71f50b1ecee5/policy/GW_HVLA_Preview
- Resultados por tarea: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/results/RESULTS.csv
- Registro de repeticiones: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/results/RERUNS.csv
- Configuracion del controlador: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/src/gw_hvla_preview/gw_config.json
- Licencia del software: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/LICENSE
- Avisos de terceros: https://github.com/SuhangXia/GW-HVLA-Preview/blob/d305b5cfd83af123eaaa9d35e81a451afdd78751/THIRD_PARTY
- Perfil de los autores: https://github.com/SuhangXia y https://github.com/zehong-li
- Backbone Hi3R-VLA: https://huggingface.co/cshizhe/hi3r_vla y https://huggingface.co/cshizhe/hi3r_vla/tree/9b841a0d88a44d9ce64c5b94399590432d0bcedc/robotwin2
- Dataset RGB-D re-renderizado: https://huggingface.co/datasets/cshizhe/hi3r_robot_rgbd_data y https://huggingface.co/datasets/cshizhe/hi3r_robot_rgbd_data/tree/8db2b3db3c44b748a728f202b73cc305c74c657a/robotwin2
- Demostraciones originales de RoboTwin 2.0: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
