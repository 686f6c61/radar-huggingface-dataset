# yxgao/Kinema-coflow-V1

## Resumen

Kinema-coflow-V1 es una policy visuomotora ligera de aproximadamente 18,3 millones de parametros (70 MB en disco) desarrollada por el usuario yxgao y publicada en Hugging Face dentro del pipeline de `robotics`. El checkpoint esta entrenado para el benchmark LIBERO de manipulacion robotica, que cubre 40 tareas repartidas en los suites LIBERO-Spatial, LIBERO-Object, LIBERO-Goal y LIBERO-Long.

El modelo resuelve el problema de control visuomotor de extremo a extremo: recibe observaciones visuales (camaras Overhead y Wrist) a 20 Hz y produce acciones para ejecutar tareas de manipulacion. Su entrenamiento se realizo mediante DAgger iterativo sobre trayectorias recogidas en el dataset complementario `yxgao/kinema-libero-DAgger`, lo que permite refinar la policy a partir de sus propios errores.

Es relevante porque demuestra que una policy de ~18M de parametros puede alcanzar un 83,8 % de exito medio en las 2.000 episodios oficiales de evaluacion del benchmark LIBERO, lo que la hace viable para inferencia en hardware modesto y para experimentacion academica o prototipado rapido. La model card no detalla la arquitectura interna, los datos de entrenamiento exactos ni la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy visuomotora (arquitectura interna no detallada en la model card) |
| Parametros totales | ~18,3 millones (pesos en `imf_ema.safetensors`, ~70 MB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de control visuomotor por pasos, sin ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`imf_ema.safetensors`) + configuracion JSON (`imf_config.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de denominarla policy visuomotora. Por el nombre del checkpoint (`imf_ema.safetensors`) y por el contexto de "coflow", se infiere que usa pesos con media exponencial (EMA) del modelo, pero no se aportan detalles sobre backbone, tipo de cabeza de accion ni si emplea difusion, flow matching o regresion directa. Tampoco se especifica el esquema de observacion formal (resolucion de imagen, numero de frames, etc.), solo que hay vistas Overhead y Wrist a 20 Hz.

El entrenamiento se realizo mediante DAgger iterativo sobre el dataset `yxgao/kinema-libero-DAgger`, que contiene trayectorias recolectadas iterativamente para LIBERO. No se publican el numero de episodios de entrenamiento, el numero de iteraciones de DAgger, la composicion completa del dataset ni si hubo tecnicas adicionales como RLHF (no aplica al ser una policy robótica) o aumentos de datos. La configuracion incluye vocabulario de tareas y estadisticas de normalizacion en `imf_config.json`, lo que sugiere un condicionamiento por tarea.

## Capacidades

- Control visuomotor para tareas de manipulacion robotica en el entorno LIBERO.
- Tareas de pick-and-place, apertura y cierre de cajones, colocacion de objetos (LIBERO-Long incluye la tarea "Put the black bowl in the bottom drawer of the cabinet and close it").
- Generacion de acciones a 20 Hz a partir de dos vistas de camara (Overhead y Wrist).
- Condicionamiento por tarea mediante el vocabulario de tareas incluido en `imf_config.json`.
- Normalizacion de observaciones integrada en la configuracion.
- No se reporta soporte de tool calling, agentes, capacidades multilingues, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion academica en LIBERO: usar el checkpoint como baseline reproducible para comparar algoritmos de imitacion o DAgger en las 40 tareas, gracias a sus resultados publicados sobre 2.000 episodios oficiales.
- Prototipado de policies visuomotoras en simulacion: al ocupar ~70 MB permite iterar y desplegar rapidamente en entornos de investigacion sin grandes requisitos de GPU.
- Generacion de datos adicionales mediante DAgger: desplegar la policy en el simulador para recolectar trayectorias nuevas y refinar el modelo, replicando el pipeline usado en `kinema-libero-DAgger`.
- Estudio de scaling en robótica: comparar el rendimiento de una policy de ~18M de parametros (83,8 % medio) frente a modelos mas grandes en el mismo benchmark para analizar el trade-off tamano-rendimiento.
- Inferencia en hardware modesto: la policy puede ejecutarse en una unica GPU consumer o incluso en entornos embebidos de simulacion, ya que 70 MB caben en memoria sin cuantizacion.
- Docencia y demostraciones en simulacion: servir como ejemplo practico de entrenamiento con DAgger y evaluacion sobre LIBERO en cursos de robotica o aprendizaje por imitacion.
- Analisis de tareas dificiles: la brecha entre LIBERO-Spatial/Object/Goal (~87-93 %) y LIBERO-Long (64,8 %) permite estudiar donde fallan las policies visuomotoras en horizontes largos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto oficial de LIBERO (40 tareas x 50 episodios = 2.000 episodios) y sobre un set de desarrollo (40 x 5 = 200 episodios):

| Suite | Evaluacion oficial (500 eps / suite) | Evaluacion dev (50 eps / suite) |
|---|---|---|
| LIBERO-Spatial | 87,4 % (437/500) | 90,0 % (45/50) |
| LIBERO-Object | 92,8 % (464/500) | 100,0 % (50/50) |
| LIBERO-Goal | 90,2 % (451/500) | 98,0 % (49/50) |
| LIBERO-Long (10) | 64,8 % (324/500) | 72,0 % (36/50) |
| Total (40 tareas) | 83,8 % (1.676/2.000) | 90,0 % (180/200) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, otros entornos como RLBench o Meta-World) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan ~70 MB en fp32/fp16 tipico, mas el coste de las observaciones visuales de dos camaras y del bucle de inferencia a 20 Hz. En la practica es despreciable frente a los modelos de lenguaje.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se publican recomendaciones especificas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (incluso integradas en algunos casos), dado el tamano del checkpoint.
- Opciones de despliegue: no se publican instrucciones de despliegue; el formato safetensors y el config JSON sugieren carga directa desde Python (PyTorch u otro framework). No se reporta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplica a una policy robótica).
- Latencia y throughput estimados: la model card indica frecuencia de operacion a 20 Hz en los rollouts de vista previa; no se publican numeros de latencia por paso ni throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados en la informacion proporcionada para modelos similares (otras policies visuomotoras para LIBERO como Diffusion Policy, Octo, OpenVLA o pi0). La siguiente tabla resume solo los datos del propio modelo y deja las alternativas como "no disponible" para evitar inventar cifras.

| Modelo | Parametros | Contexto / horizonte | Resultado LIBERO (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinema-coflow-V1 | ~18,3 M | No disponible (control a 20 Hz) | 83,8 % (eval oficial) | No disponible | Hugging Face (`yxgao/Kinema-coflow-V1`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; al entrenarse solo en LIBERO, la policy esta especializada en esas 40 tareas y no se garantiza generalizacion fuera de ese dominio.
- Riesgo de alucinacion: no aplica en el sentido clasico de un LLM, pero si el riesgo de fallos de control (acciones erroneas) en tareas fuera de distribucion o con objetos/posiciones no vistas.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no hay soporte de texto ni multilingue. La condicionacion por tarea depende del vocabulario incluido en `imf_config.json`.
- Restricciones de licencia para uso comercial: la licencia no esta declarada; sin una licencia explicita no se puede asegurar el uso comercial, por lo que conviene contactar con el autor antes de utilizarlo en produccion.
- Caveat de evaluacion: los resultados se reportan solo sobre LIBERO y sin comparacion con otros metodos en la informacion disponible; la brecha entre suites (94 % aprox. en LIBERO-Object frente a 64,8 % en LIBERO-Long) sugiere fragilidad en tareas de horizonte largo.
- La model card no especifica la arquitectura, los datos de entrenamiento detallados ni la reproducibilidad del pipeline de DAgger, lo que limita la verificacion independiente.
- El autor no incluye demos interactivas ni scripts de evaluacion; habria que construir el harness de evaluacion LIBERO por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yxgao/Kinema-coflow-V1
- Dataset relacionado: https://huggingface.co/datasets/yxgao/kinema-libero-DAgger
- Video de rollouts (LIBERO-Long): https://huggingface.co/yxgao/Kinema-coflow-V1/resolve/main/replay.mp4
- Fichero de pesos: https://huggingface.co/yxgao/Kinema-coflow-V1/resolve/main/imf_ema.safetensors
- Fichero de configuracion: https://huggingface.co/yxgao/Kinema-coflow-V1/resolve/main/imf_config.json
