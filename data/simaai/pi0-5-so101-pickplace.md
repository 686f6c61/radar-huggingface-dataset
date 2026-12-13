# simaai/Pi0.5-SO101-PickPlace

## Resumen

Pi0.5-SO101-PickPlace es una política robótica de tipo vision-language-action (VLA) publicada por simaai, derivada mediante fine-tuning del modelo base lerobot/pi05_base. El modelo está especializado en una única tarea de manipulación: recoger una goma de borrar gris y depositarla en una cesta blanca con un brazo robótico SO-101. El resultado se distribuye en dos formatos: un bundle compilado para el SiMa.ai Modalix DevKit y el checkpoint fuente en PyTorch listo para cargarse con LeRobot.

La relevancia de esta ficha no está en el modelo en sí, sino en el flujo de despliegue que documenta: compilación de una política Pi0.5 a grafos W8A16 con atención en BF16 para un acelerador de borde, con validación de fidelidad numérica frente a la salida de referencia. Es un ejemplo práctico de cómo llevar un VLA de 17,6 GB de repositorio a un dispositivo embebido con latencias de inferencia en torno a 334 ms.

El checkpoint se entrenó hasta el paso 20.000 sobre 769 demostraciones del dataset SO-101 Grey Eraser Pick-and-Place. La arquitectura subyacente es la de Pi0.5 (transformer VLA con difusión de acciones), aunque la model card no detalla el número de parámetros ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (vision-language-action con difusión de acciones), base lerobot/pi05_base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 con atención en BF16 (bundle compilado); checkpoint fuente en BF16 |
| Idiomas soportados | no disponible (modelo orientado a instrucciones de tarea, no a diálogo) |
| Licencia | gemma (heredada de lerobot/pi05_base); el código PoLiMa es Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fuente); bundle compilado con 64 grafos para Modalix |
| Salida | 50 acciones x 6 articulaciones por inferencia |
| Pasos de denoising | 10 |
| Checkpoint de entrenamiento | paso 20.000 |
| Toolchain de compilación | Model Compiler 3.0.0.2, Palette SDK 3.0.0.2, LLiMa 0.6.2 |
| ID del bundle | pi05-so101-grey-eraser-pickplace-20k-w8a16-fb509ec9 |
| Tamano del repositorio | 17,6 GB |

## Arquitectura y entrenamiento

El modelo parte de lerobot/pi05_base, una política VLA que combina un backbone de visión-lenguaje con un cabezal de difusión que genera secuencias de acciones. En este fine-tuning, el cabezal produce 50 acciones de 6 articulaciones por inferencia, aplicando 10 pasos de denoising. La model card no especifica el número de parámetros del backbone ni la composición exacta del dataset de preentrenamiento de Pi0.5; esos datos deben consultarse en la model card del modelo base.

El entrenamiento se realizó sobre 769 demostraciones del dataset Priyakarna/SO101-GreyEraser-PickPlace, que contiene en total 961 episodios y 272.853 fotogramas. Se alcanzó el paso 20.000, y el checkpoint publicado excluye intencionadamente el estado del optimizador y los metadatos específicos de la máquina de entrenamiento. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineación posteriores al fine-tuning supervisado.

La innovación técnica destacable es el pipeline de compilación: la política se convierte en 64 grafos ejecutables en el Modalix DevKit con cuantización W8A16 y atención en BF16, usando Model Compiler 3.0.0.2, Palette SDK 3.0.0.2 y LLiMa 0.6.2. El bundle incluye tokenizador, tabla de embeddings y assets de runtime del SO-101.

## Capacidades

- Control robótico de pick-and-place: genera trayectorias de 50 acciones x 6 articulaciones para un brazo SO-101.
- Ejecución de una tarea concreta: recoger una goma de borrar gris y colocarla en una cesta blanca.
- Condicionamiento por instrucción: una nueva instrucción puede seleccionar comportamientos aprendidos durante el fine-tuning, pero no enseña tareas nuevas en tiempo de ejecución.
- Inferencia en dispositivo de borde: el bundle compilado se ejecuta en el SiMa.ai Modalix DevKit sin GPU dedicada.
- Carga en PyTorch: el checkpoint fuente se puede cargar con `PI05Policy.from_pretrained` de LeRobot para inferencia, reentrenamiento o recompilación.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo genera directamente las 50 acciones articulares necesarias para trasladar una pieza de una posición a una cesta, integrándose en una celda SO-101 con dos cámaras USB.
- Despliegue en robótica de borde: el bundle compilado permite ejecutar la política en el Modalix DevKit con latencia p50 de 334,1 ms, adecuado para ciclos de control que no requieren respuesta en tiempo real estricto.
- Prototipado de flujos VLA en hardware embebido: sirve como referencia de compilación de Pi0.5 a W8A16 con validación de fidelidad numérica antes de mover el robot.
- Reentrenamiento sobre un nuevo objeto o geometría: partiendo del checkpoint fuente, se puede hacer fine-tuning con un dataset propio y recompilar con el toolchain de SiMa.ai.
- Validación de pipelines de despliegue: el fixture de ocho casos y el comando `polima run --fixture --repeat 20` permiten verificar la inferencia compilada sin riesgo de movimiento físico.
- Investigación en políticas VLA de imitación: el par checkpoint más bundle facilita comparar la salida PyTorch con la salida compilada y medir el impacto de la cuantización W8A16.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ya que se trata de una política robótica y no de un modelo de lenguaje. Los únicos datos numéricos disponibles son las métricas de fidelidad de la inferencia compilada frente a la referencia, medidas en el DevKit de referencia con SDK 3.0.0.2 tras cinco calentamientos y 30 planes medidos:

| Metrica | Valor |
|---|---|
| Latencia p50 | 334,1 ms |
| Latencia p95 | 334,3 ms |
| Latencia p99 | 334,4 ms |
| Similitud coseno frente a referencia | 0,999920 |
| Error absoluto medio normalizado | 0,0263 |
| Error absoluto maximo normalizado | 0,1176 |

El fixture empaquetado de ocho casos superó la validación de fidelidad en dispositivo compilado. La model card advierte explícitamente de que esta prueba no mueve el robot ni mide la tasa de éxito física de la tarea.

## Requisitos de hardware

- Despliegue de referencia: SiMa.ai Modalix DevKit con Palette SDK 3.0.0.2 y LLiMa 0.6.2; PoLiMa con soporte de SDK 3.0 y Pi0.5.
- Robot: SO-101 follower con dos cámaras USB que coincidan con las vistas de entrenamiento.
- Inferencia en PyTorch: no se especifica VRAM requerida; el repositorio completo ocupa 17,6 GB, por lo que se necesita una GPU con memoria suficiente para el checkpoint en BF16 (no cuantificado en el dato disponible).
- GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `polima deploy` para el bundle en Modalix; LeRobot `PI05Policy.from_pretrained` para PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia medida: p50/p95/p99 de 334,1/334,3/334,4 ms en el DevKit de referencia con el fixture de ocho casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi0.5-SO101-PickPlace (este) | no disponible | no disponible | Pick-and-place SO-101 | gemma | Hugging Face, bundle Modalix |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista base | gemma | Hugging Face |
| Otros fine-tunings de Pi0.5 para SO-101 | no disponible | no disponible | Manipulación SO-101 | variable | no disponible en la información |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política es específica del robot de referencia, el objeto (goma gris), la cesta, las vistas de cámara y la calibración concretas. Cambios de geometría, encuadre, iluminación o calibración pueden alterar el comportamiento.
- Sin generalización de tarea: una instrucción nueva solo selecciona comportamientos ya aprendidos durante el fine-tuning; no permite enseñar una tarea nueva en tiempo de ejecución.
- Validación incompleta: el fixture de fidelidad no mueve el robot ni mide la tasa de éxito física, por lo que no hay evidencia publicada de rendimiento real en la tarea.
- Licencia Gemma: heredada de lerobot/pi05_base; deben revisarse sus términos antes de uso comercial o redistribución. El código PoLiMa tiene licencia Apache-2.0 separada.
- Dependencia de toolchain propietario: el bundle requiere Modalix DevKit, Palette SDK 3.0.0.2 y LLiMa 0.6.2; no es portable a otro hardware sin recompilación.
- Idiomas y sesgos: no se documentan capacidades multilingües ni análisis de sesgos; el modelo no está pensado para interacción lingüística abierta.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de trayectorias incorrectas ante entradas fuera de distribución.
- Cero tracción pública: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simaai/Pi0.5-SO101-PickPlace
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Priyakarna/SO101-GreyEraser-PickPlace/tree/bfd7c1831092adfb0f02273e390d86bad193d419
- Guía de instalación de PoLiMa: https://github.com/sima-neat/polima/blob/v0.4.0/docs/install.md
- Guía de configuración del SO-101: https://github.com/sima-neat/polima/blob/v0.4.0/examples/so101/README.md
