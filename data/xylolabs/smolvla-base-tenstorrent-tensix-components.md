# Xylolabs/smolvla-base-Tenstorrent-Tensix-Components

## Resumen

SmolVLA for Tenstorrent Tensix es un paquete de componentes de inferencia extraidos de SmolVLA, el modelo de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot. Lo publica Xylolabs y su proposito no es ofrecer un modelo completo listo para usar, sino un subconjunto de pesos preparados para ejecutarse sobre aceleradores Tenstorrent Tensix. En concreto, el repositorio contiene la torre de vision y el conector, el prefijo de texto de 16 capas, el experto de accion de 16 capas con sus proyecciones de accion y tiempo, y los tensores de estado y ensamblaje. La cabeza del modelo de lenguaje, no utilizada en inferencia, se omite deliberadamente.

El modelo base, SmolVLA, es un VLA compacto pensado para control robotico de bajo coste computacional: combina un backbone SmolVLM2 con un experto de accion y se entrena sobre datos de manipulacion del ecosistema LeRobot. Esta variante mantiene esa arquitectura pero redistribuye los pesos en formato safetensors (FP32 y BF16) para su despliegue en hardware Tensix.

Es relevante ahora porque ejemplifica una tendencia practica: desacoplar los componentes de un modelo multimodal para portarlos a aceleradores especializados distintos de las GPU convencionales. El repositorio pesa 0,8 GB y esta publicado bajo licencia Apache 2.0, lo que facilita su reutilizacion, aunque requiere la implementacion original de LeRobot, el tokenizador, el preprocesado y un adaptador de nombres para reconstruir la politica completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA: torre de vision y conector, prefijo de texto de 16 capas, experto de accion de 16 capas con proyecciones de accion y tiempo |
| Parametros totales | no disponible (el repositorio contiene solo un subconjunto de componentes; la cabeza del modelo de lenguaje se omite) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en FP32 y BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32 / BF16), carpeta `components-bf16/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es SmolVLA, un modelo de vision-lenguaje-accion que combina un backbone SmolVLM2 con un experto de accion dedicado. En esta publicacion, los componentes se reorganizan en cuatro bloques: la torre de vision mas el conector, un prefijo de texto de 16 capas, un experto de accion de 16 capas con proyecciones de accion y tiempo, y tensores de estado y ensamblaje. La cabeza del modelo de lenguaje queda excluida porque no interviene en el bucle de inferencia robotica.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones de decodificacion en la informacion proporcionada. El modelo deriva de `lerobot/smolvla_base`, cuyo entrenamiento se documenta en la publicacion original de SmolVLA (arXiv:2506.01844) y en el repositorio de LeRobot. Esta variante no reentrena el modelo: solo reempaqueta y adapta los pesos para Tensix.

## Capacidades

- Control robotico mediante vision-lenguaje-accion: genera acciones a partir de observaciones visuales e instrucciones en lenguaje natural.
- Procesamiento de imagenes mediante la torre de vision y el conector incluidos.
- Codificacion de instrucciones en lenguaje natural a traves del prefijo de texto de 16 capas.
- Generacion de acciones con el experto de accion de 16 capas y las proyecciones de accion y tiempo.
- Integracion con el ecosistema LeRobot para construir la politica completa.
- Capacidades multilingues: solo ingles declarado.
- No incluye cabeza de modelo de lenguaje, por lo que no realiza generacion de texto libre.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible.

## Casos de uso

- Manipulacion robotica en hardware Tenstorrent: desplegar el experto de accion y la torre de vision sobre aceleradores Tensix para controlar brazos o pinzas en tareas de pick-and-place, aprovechando que los pesos ya estan adaptados al backend.
- Investigacion en portabilidad de VLA: usar estos componentes como referencia para estudiar como se redistribuyen las capas de un VLA entre aceleradores no GPU, comparando FP32 y BF16.
- Prototipado en laboratorio con LeRobot: reconstruir la politica completa con la implementacion original de LeRobot y validar el comportamiento del modelo base antes de portar cargas a produccion.
- Evaluacion de eficiencia energetica: medir el consumo y la latencia de la torre de vision y del experto de accion en Tensix frente a GPU convencionales en tareas de inferencia robotica.
- Docencia y formacion: emplear el desglose por componentes (vision, prefijo de texto, experto de accion) para explicar la anatomia interna de un modelo VLA sin necesidad de cargar el modelo completo.
- Benchmarking de adaptadores de nombres: probar el adaptador de componentes que traduce los nombres de este repositorio a los esperados por LeRobot, util para pipelines de conversion automatizada.
- Integracion en cadenas de simulacion: conectar los componentes a entornos simulados de robotica para generar trayectorias de accion antes de transferirlas a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el repositorio ocupa 0,8 GB en disco, pero la politica completa requiere ademas la cabeza del modelo de lenguaje y el resto de piezas de LeRobot.
- GPU recomendadas: no aplica como requisito principal, ya que el destino declarado es hardware Tenstorrent Tensix; para reconstruir y validar la politica en PyTorch se puede usar cualquier GPU con soporte de BF16.
- Cabe en GPU de consumo: los componentes en BF16 (0,81 GB) caben holgadamente en cualquier GPU de consumo moderna; el modelo completo depende del backbone SmolVLM2.
- Opciones de despliegue: carga mediante PyTorch y safetensors con el script `load_components.py` incluido; la politica completa requiere la implementacion de LeRobot, el tokenizador, el preprocesado y un adaptador de nombres. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/smolvla-base-Tenstorrent-Tensix-Components | no disponible (subconjunto de componentes) | no disponible | VLA para robotica en Tensix | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA para robotica | Apache 2.0 | Hugging Face |
| SmolVLM2 (backbone) | no disponible | no disponible | Vision-lenguaje | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La diferencia principal frente al modelo base es el reempaquetado de pesos para Tensix y la omision de la cabeza del modelo de lenguaje, no una mejora de capacidades.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere la implementacion de LeRobot, el tokenizador, el preprocesado y un adaptador de nombres para construir la politica.
- La cabeza del modelo de lenguaje esta excluida, por lo que no puede usarse para generacion de texto ni para tareas de lenguaje general.
- Solo declara soporte de ingles; el rendimiento en otras lenguas no esta documentado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo de accion, los fallos se manifiestan como acciones incorrectas mas que como texto erroneo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE`, que identifica fuentes, alcance, cabeza excluida y constantes estaticas.
- El repositorio registra cero descargas y un solo like, lo que sugiere escasa validacion externa; conviene verificar la integridad y el comportamiento antes de usarlo en produccion.
- El modelo fue renombrado el 2026-11-27 y los archivos se movieron a `components-bf16/`; los scripts o rutas antiguas pueden fallar.
- No se documentan requisitos de latencia ni limites de contexto, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tenstorrent-Tensix-Components
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
