# RainyBot/SeGo-WAM

## Resumen

SeGo-WAM (Semantics and Geometry World Action Model) es un modelo de accion para robots desarrollado por el grupo RainyBot, presentado en el articulo arXiv 2611.35609 con el titulo "Does Action Need Appearance? Semantics and Geometry Suffice". El modelo aborda la prediccion conjunta de futuros semanticos y de profundidad junto con las acciones del robot, planteando que para la accion robota la apariencia visual no es imprescindible si se dispone de semantica y geometria.

Es un modelo de tipo world action model (WAM) que combina un encoder de caracteristicas DINOv3, un componente generativo Wan2.2 y un VAE de profundidad descargado por separado desde el repositorio PrismWAM de THUSI-Lab. Se distribuye en tres paquetes de checkpoints entrenados respectivamente en RoboTwin (50 tareas, demos limpias), RoboTwin-Full (demos limpias y aleatorizadas) y LIBERO (cuatro suites con demos RGB-D).

El repositorio ocupa 86,0 GB y se publico en Hugging Face el 25 de noviembre de 2026, con ultima actualizacion el 15 de diciembre de 2026. Su relevancia actual radica en que propone una politica robota que prescinde de la reconstruccion aparente de la escena, trabajando sobre representaciones semanticas y geometricas, y que cubre los dos benchmarks de manipulacion mas utilizados en la literatura reciente (RoboTwin y LIBERO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model (WAM) con encoder DINOv3, componente generativo Wan2.2 y VAE de profundidad (PrismWAM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: instruccion textual + observaciones RGB-D multi-camara + estado del robot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; idiomas concretos no especificados) |
| Licencia | other, con licencia por componentes (codigo MIT; DINOv3 License y Apache-2.0 para Wan2.2) |
| Formato de pesos | safetensors (junto a `statistics.json` y `tokenizer/` en cada paquete) |

## Arquitectura y entrenamiento

SeGo-WAM es un world action model que predice de forma conjunta acciones del robot y futuros visuales representados como semantica y profundidad. La arquitectura integra un encoder DINOv3 para las caracteristicas semanticas, Wan2.2 como componente generativo (modelo de difusion/video con licencia Apache-2.0) y un VAE de profundidad obtenido por separado desde el modelo PrismWAM de THUSI-Lab. No se haya publicado en la informacion disponible el numero de parametros totales ni la composicion exacta del dataset de preentrenamiento o de los procesos de alineacion (RLHF/DPO).

El modelo se distribuye en tres paquetes diferenciados por datos de entrenamiento. El paquete `RoboTwin/` cubre las 50 tareas de RoboTwin con demos limpias (esquema Clean2Random). El paquete `RoboTwin-Full/` cubre las mismas 50 tareas con demos limpias y aleatorizadas. El paquete `LIBERO/` cubre las cuatro suites de LIBERO con demostraciones RGB-D.

En cuanto a las interfaces, RoboTwin acepta tres camaras RGB-D, un estado articular de 14 dimensiones y una instruccion, devolviendo 32 x 14 acciones articulares. LIBERO acepta dos camaras RGB-D de 224 x 224 (mosaico horizontal), un estado de efector final de 8 dimensiones y una instruccion, devolviendo 32 x 7 acciones. El modelo se sirve mediante un servidor de politicas (`scripts/serve_policy.py`) del repositorio oficial.

## Capacidades

- Prediccion conjunta de acciones del robot y futuros de semantica y profundidad.
- Control de manipulacion robota a partir de instrucciones en lenguaje natural.
- Procesamiento de observaciones multi-camara RGB-D.
- Generacion de secuencias de accion de horizonte fijo: 32 x 14 para RoboTwin y 32 x 7 para LIBERO.
- Entrada de estado del robot: 14-D articular (RoboTwin) y 8-D de efector final (LIBERO).
- Evaluacion estandarizada en RoboTwin (50 tareas) y LIBERO (cuatro suites).
- Servidor listo para despliegue local con `serve_policy.py`.

No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes de proposito general, razonamiento multi-paso textual ni soporte de audio.

## Casos de uso

- Control de manipulacion robota en investigacion academica: el modelo recibe instruccion, observaciones RGB-D de tres camaras y el estado articular y devuelve una secuencia de 32 x 14 acciones, adecuado para reproducir los experimentos de RoboTwin sobre las 50 tareas del benchmark.
- Evaluacion comparativa de politicas robotas: al estar entrenado con los paquetes `RoboTwin/` y `RoboTwin-Full/`, permite medir el efecto de demos limpias frente a aleatorizadas sobre las mismas 50 tareas.
- Transferencia a entornos LIBERO: el paquete `LIBERO/` procesa dos camaras RGB-D de 224 x 224 y estado de efector final 8-D, lo que permite ejecutar tareas de las cuatro suites con un protocolo de inferencia comun.
- Investigacion sobre representaciones sin apariencia: el enfoque de semantica (DINOv3) y geometria (profundidad) permite estudiar politicas alternativas a las basadas en RGB de alta fidelidad, comparando su rendimiento frente a modelos con reconstruccion aparente.
- Diseno de modelos predictivos para planeamiento robota: la prediccion de futuros de profundidad y semantica puede alimentar modulos de prediccion de colision o de estado de la escena en pipelines de manipulacion.
- Servicio local de inferencia para laboratorios: el despliegue con `serve_policy.py` sobre `127.0.0.1:8000` permite integrar el modelo en bancos de pruebas con GPUs de servidor sin depender de APIs externas.
- Generacion de acciones en entornos simulados para aumentacion de datos: secuencias de 32 x 14 acciones sobre RoboTwin pueden servir para construir datasets sinteticos de politicas entrenadas con demos limpias y aleatorizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo asociado (arXiv 2611.35609) y el repositorio oficial pueden contener las metricas de exito en RoboTwin y LIBERO, pero no aparecen en la model card analizada.

## Requisitos de hardware

- El repositorio pesa 86,0 GB, lo que implica que el conjunto completo de los tres paquetes y componentes auxiliares requiere espacio de almacenamiento considerable.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Dependera del paquete seleccionado y de la cuantizacion aplicada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repositorio se espera que la inferencia se realice en GPUs de servidor (por ejemplo A100 o H100), aunque no hay confirmacion en la model card.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no confirmada.
- Opciones de despliegue: el repositorio proporciona `scripts/serve_policy.py` con `uv` como gestor de entorno (`uv sync --locked --extra server`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeGo-WAM (este modelo) | World action model (semantica + profundidad + acciones) | no disponible | No es de contexto textual; 3 camaras RGB-D, estado 14-D, instruccion (RoboTwin) | other (codigo MIT; componentes DINOv3 License y Apache-2.0) | Hugging Face: RainyBot/SeGo-WAM |
| PrismWAM (THUSI-Lab) | World action model; se usa su VAE de profundidad | no disponible | no disponible | no disponible | Hugging Face: THUSI-Lab/PrismWAM |
| Modelos base de RoboTwin y LIBERO | Politicas de manipulacion para los mismos benchmarks | no disponible | Dependientes del benchmark | no disponible | no disponible en la informacion |

La informacion disponible solo permite identificar a PrismWAM como modelo relacionado por compartir el VAE de profundidad. Los datos comparativos de parametros, contexto y rendimiento con otras politicas robotas no estan disponibles en la model card.

## Limitaciones y advertencias

- Las capacidades del modelo estan restringidas a los benchmarks RoboTwin y LIBERO; no hay evidencia de generalizacion fuera de los mismos.
- La licencia es "other" con licencias por componente (DINOv3 License, Apache-2.0 para Wan2.2, MIT para el codigo); el uso comercial requiere revisar el archivo NOTICE del repositorio.
- El VAE de profundidad debe descargarse por separado desde `THUSI-Lab/PrismWAM`, lo que anade una dependencia externa con licencia propia.
- Los idiomas soportados no estan declarados explicitamente; la cobertura linguistica real de las instrucciones es desconocida.
- No se publican resultados de benchmarks en la model card, por lo que no es posible verificar rendimiento frente a politicas comparables.
- El modelo predice acciones en ventanas de 32 pasos; no se documentan politicas de re-planeamiento de largo horizonte.
- El tamano del repositorio (86 GB) puede dificultar la descarga y despliegue en entornos con ancho de banda o almacenamiento limitados.
- No se indica si existe riesgo especifico de alucinacion de acciones o de deriva en escenarios fuera de distribucion, pero al ser un modelo de world modeling generativo es esperable la acumulacion de error en predicciones de futuro largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RainyBot/SeGo-WAM
- Repositorio de codigo: https://github.com/RainyRobo/SeGo-WAM
- Guia de evaluacion: https://github.com/RainyRobo/SeGo-WAM/blob/main/docs/evaluation.md
- Aviso de licencias y componentes: https://github.com/RainyRobo/SeGo-WAM/blob/main/NOTICE
- Articulo: arXiv:2611.35609 (SeGo-WAM: Does Action Need Appearance? Semantics and Geometry Suffice)
- VAE de profundidad (PrismWAM): https://huggingface.co/THUSI-Lab/PrismWAM
