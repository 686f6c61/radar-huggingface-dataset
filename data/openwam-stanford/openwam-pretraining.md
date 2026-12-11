# OpenWAM-Stanford/OpenWAM-Pretraining

## Resumen

OpenWAM Pretraining es un modelo de generacion de video desarrollado por OpenWAM-Stanford, orientado a construir una base visual para world models de robots. Aprende a predecir como evolucionan escenas roboticas a partir de video observado y condicionamiento textual, entrenandose sobre video de robots en vista unica y multivista. Su funcion principal es proporcionar un backbone visual compartido para prediccion futura y para el modelado posterior de world-action.

El modelo aprende dinamica visual sin supervision de acciones: sus pesos sirven tanto para prediccion de video directa como para inicializar el ajuste de OpenWAM hacia politicas video-accion y modelos de dinamica. La version actual genera el futuro fragmento a fragmento (chunks de cuatro frames latentes) de forma autorregresiva, condicionando cada chunk en la observacion inicial y el video precedente.

Es relevante ahora porque separa la fase de preentrenamiento visual de la supervision de acciones, lo que permite reutilizar un unico backbone en distintos robots y tareas. El repositorio ocupa 122,6 GB, esta implementado en PyTorch y se publica con pipeline de robotics; la model card no detalla parametros, contexto ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de video con latentes y estructura causal por chunks) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion autorregresiva por chunks de 4 frames latentes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo PyTorch de 122,6 GB con pesos, configuracion de referencia y checksums) |

## Arquitectura y entrenamiento

La model card describe un modelo de generacion de video causal que parte de un frame latente observado y predice chunks de cuatro frames latentes, condicionando cada chunk en la observacion inicial y en el video previo. El entrenamiento emplea chunk-causal teacher forcing: cada chunk objetivo ruidoso recibe como contexto video limpio anterior. Esta estructura evita atender a chunks posteriores, de modo que la generacion avanza sin acceso al futuro.

Las revisiones anteriores del repositorio usaban un objetivo bidireccional prefijo/sufijo; este checkpoint continua el preentrenamiento con el objetivo causal y debe usarse con generacion chunk a chunk, no con una prediccion bidireccional unica de todo el futuro. El modelo se entrena sobre video de robots en vista unica y multivista con condicionamiento textual, sin supervision de acciones. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video futuro condicionada por observacion inicial y texto.
- Prediccion autorregresiva por chunks de cuatro frames latentes.
- Procesamiento de video multivista de escenas roboticas.
- Aprendizaje de dinamica visual sin supervision de acciones.
- Inicializacion de modelos video-accion y modelos de dinamica en el ecosistema OpenWAM.
- Condicionamiento textual en ingles.
- No se documentan tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Prediccion de video en robótica de manipulacion: el modelo recibe un frame observado y genera los siguientes chunks latentes, util para anticipar la evolucion de la escena antes de ejecutar una accion.
- Inicializacion de politicas video-accion: los pesos sirven como punto de partida para adaptar OpenWAM a tareas concretas con supervision de acciones, reduciendo el coste de entrenamiento desde cero.
- Modelado de dinamica para planificacion: al predecir futuros visuales, puede integrarse en bucles de planificacion que evaluen trayectorias candidatas antes de actuar.
- Entrenamiento con video multivista: su soporte de multiples vistas permite construir representaciones consistentes en configuraciones con varias camaras, habituales en laboratorios roboticos.
- Investigacion en world models: sirve como backbone visual compartido para experimentos de prediccion y control, separando la fase visual de la fase de accion.
- Generacion de datos sinteticos de video: los futuros predichos pueden usarse para aumentar datasets de entrenamiento en escenarios donde la recogida real es costosa.
- Reproduccion de experimentos: el repositorio incluye configuracion de referencia y checksums, lo que facilita replicar el preentrenamiento y la inferencia de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 122,6 GB, lo que sugiere requisitos de memoria elevados y posible necesidad de multiples GPU.
- GPU recomendadas: no disponibles de forma explicita; por el tamano del checkpoint se orienta a GPU de datacenter como A100 o H100.
- Ajuste en GPU de consumo: no confirmado; el tamano del repo hace improbable su ejecucion en RTX 4090 sin cuantizacion o particionado no documentados.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es PyTorch con la guia de preentrenamiento del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWAM-Pretraining | no disponible | no disponible | Generacion de video robotico multivista | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- El modelo solo declara soporte de ingles en el condicionamiento textual.
- La generacion es causal y por chunks; no debe esperarse una prediccion bidireccional unica de todo el futuro con este checkpoint.
- Al predecir video, existe riesgo de deriva acumulada a lo largo de chunks sucesivos.
- No se documentan sesgos conocidos, pero el entrenamiento sobre video robotico puede heredar sesgos de los datasets de origen.
- No hay datos publicados de benchmarks, lo que impide evaluar su rendimiento frente a alternativas.
- El tamano del repositorio (122,6 GB) exige infraestructura de almacenamiento y computo considerable.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/OpenWAM-Stanford/OpenWAM-Pretraining
- Proyecto: https://openwam.stanford.edu/
- Codigo: https://github.com/OpenWAM/OpenWAM
- Guia de preentrenamiento: https://github.com/OpenWAM/OpenWAM/blob/main/docs/pretraining/index.md
