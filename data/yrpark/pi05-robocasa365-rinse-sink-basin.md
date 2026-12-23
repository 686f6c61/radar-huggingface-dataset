# yrpark/pi05-robocasa365-rinse-sink-basin

## Resumen

`yrpark/pi05-robocasa365-rinse-sink-basin` es un checkpoint de politica robotica basado en pi0.5 (familia openpi) especializado en una unica tarea del benchmark RoboCasa365: enjuagar el lavabo (`RinseSinkBasin`). Lo publica el usuario `yrpark` como adaptacion de `pi05_base` mediante LoRA sobre el backbone de lenguaje Gemma 2B y un action expert de 300M de parametros, entrenado con 509 episodios de demostraciones en formato LeRobot v2.1 recogidas con un robot PandaOmron.

El modelo no es un LLM de proposito general, sino una politica visuomotora que consume tres vistas de camara (agentview-left, eye-in-hand y agentview-right), un vector de estado de 16 dimensiones y un prompt textual con la descripcion de la tarea, y produce acciones continuas de 12 dimensiones (rellenadas a 32) con un horizonte de 50 pasos. Su relevancia es acotada: sirve como ejemplo reproducible de fine-tuning de pi0.5 para una tarea concreta de manipulacion domestica dentro de RoboCasa365.

El repositorio ocupa 6,3 GB y contiene los pesos del paso 19999 junto con las estadisticas de normalizacion (`19999/assets`). No hay informacion sobre licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi): VLM Gemma 2B con LoRA + action expert de 300M de parametros |
| Parametros totales | no disponible (backbone Gemma 2B + action expert 300M, mas adaptadores LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | parametros openpi en `19999/params` (formato nativo de openpi, no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

pi0.5 es una politica visuomotora que combina un modelo de lenguaje-visual (aqui Gemma 2B) con un modulo especifico de accion ("action expert") de 300M de parametros. En este checkpoint el entrenamiento se aplica como LoRA sobre Gemma 2B, manteniendo el resto de la arquitectura de `pi05_base`. La entrada consta de tres imagenes (agentview-left como vista base, eye-in-hand de muneca y agentview-right), un vector de estado de 16 dimensiones y un prompt de texto con la descripcion de la tarea; la salida es una accion de 12 dimensiones del espacio de accion de RoboCasa, rellenada a 32, con horizonte de prediccion de 50 pasos.

El entrenamiento se realizo sobre las demostraciones de la tarea objetivo/compuesta `RinseSinkBasin` de RoboCasa365, con 509 episodios en formato LeRobot v2.1 recogidos con el robot PandaOmron. Se ejecutaron 20.000 pasos con batch de 64, optimizador AdamW con clipping de gradiente 1.0 y un schedule coseno de learning rate de 5e-5 a 5e-6 con 1.000 pasos de warm-up. La configuracion asociada es `pi05_robocasa_RinseSinkBasin` en `src/openpi/training/config.py` del repositorio `tactile_base`. No se documenta si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Generacion de acciones continuas de 12 dimensiones (espacio de accion de RoboCasa) a partir de observaciones visuales y de estado.
- Condicionamiento por prompt textual con la descripcion de la tarea.
- Fusion de tres vistas de camara simultaneas (agentview-left, eye-in-hand, agentview-right) mas estado proprioceptivo de 16 dimensiones.
- Prediccion con horizonte de 50 pasos, adecuada para control de brazos roboticos en tareas de manipulacion.
- Especializacion en una unica tarea (`RinseSinkBasin`); no se documentan capacidades de proposito general como razonamiento, codigo, matematicas, tool calling, agentes multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en manipulacion robotica: el checkpoint sirve como referencia reproducible de fine-tuning de pi0.5 sobre una tarea concreta de RoboCasa365, permitiendo comparar configuraciones de LoRA, learning rate y numero de pasos.
- Evaluacion de politicas en simulacion RoboCasa: se puede cargar en el entorno RoboCasa para medir la tasa de exito en la tarea `RinseSinkBasin` frente a `pi05_base` sin ajustar.
- Generacion de datos sinteticos de demostracion: las trayectorias producidas por la politica pueden usarse para aumentar el conjunto de 509 episodios originales en tareas de enjuague de lavabo.
- Control de un robot PandaOmron en laboratorio: con las tres camaras y el estado de 16 dimensiones, la politica puede ejecutar la tarea de enjuague en un montaje fisico equivalente al de RoboCasa.
- Punto de partida para transferencia a tareas cercanas: al estar inicializado en `pi05_base` con LoRA, es un candidato razonable para reajustar a tareas de fregado o limpieza de encimeras con pocos episodios adicionales.
- Validacion de pipelines de despliegue openpi: permite probar la carga de pesos en `19999/params`, las estadisticas de normalizacion en `19999/assets` y la configuracion `pi05_robocasa_RinseSinkBasin` en `tactile_base`.
- Estudio de robustez multimodal: al depender de tres vistas y de un prompt, se puede analizar el impacto de ocultar una camara o variar la descripcion de la tarea en el exito de la politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 6,3 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint sigue el formato nativo de openpi (`19999/params` y `19999/assets`), por lo que el despliegue previsto es mediante la libreria openpi; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-rinse-sink-basin` | Gemma 2B + action expert 300M + LoRA | no disponible | `RinseSinkBasin` (RoboCasa365) | no disponible | Hugging Face, 0 descargas, 0 likes |
| `pi05_base` (openpi) | Gemma 2B + action expert 300M | no disponible | Politica generalista base para fine-tuning | no disponible | Referenciado en la model card como inicializacion |
| Otros checkpoints pi0.5 por tarea en RoboCasa365 | no disponible | no disponible | Tareas especificas de RoboCasa365 | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros checkpoints comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para `RinseSinkBasin`; no se espera que generalice a otras tareas sin reajuste.
- Dependencia del montaje: requiere exactamente las tres vistas (agentview-left, eye-in-hand, agentview-right), el estado de 16 dimensiones y el prompt de tarea del entorno RoboCasa; cambios en camaras o en el espacio de accion invalidan la politica.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion; conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Riesgo de alucinacion en el sentido de acciones plausibles pero incorrectas: como toda politica imitadora entrenada con 509 episodios, puede producir trayectorias fuera de distribucion ante perturbaciones visuales o cambios de iluminacion.
- Sin datos de benchmarks ni de evaluacion en el mundo real: no hay evidencia publicada de tasa de exito en simulacion ni en hardware fisico.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: se trata de un artefacto muy reciente y sin validacion comunitaria.
- No se documentan sesgos, cobertura idiomatica ni limitaciones de contexto porque el modelo no es un LLM de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-rinse-sink-basin
- Repositorio openpi (referenciado en la model card): no disponible como URL en la informacion proporcionada
- Repositorio `tactile_base` (referenciado en la model card): no disponible como URL en la informacion proporcionada
- Benchmark RoboCasa365: no disponible como URL en la informacion proporcionada
