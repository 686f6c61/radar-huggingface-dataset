# rokuz7/lvk-neural-motion

## Resumen

lvk-neural-motion es una versión cuantizada a enteros (int8) del modelo SOMA de NVIDIA MotionBricks, un modelo generativo de movimiento humano desarrollado por NVIDIA Research y presentado en ACM Transactions on Graphics (2026). El autor de esta ficha, rokuz7, ha realizado la cuantización sin reentrenamiento para poder ejecutar el modelo en tiempo real dentro de la muestra `ARM_007_NeuralMotion` de LightweightVK, mediante shaders `VK_KHR_cooperative_matrix` o grafos TOSA `VK_ARM_data_graph`.

El modelo no genera texto ni código: su dominio es la síntesis de movimiento esquelético humano, es decir, produce secuencias de poses articuladas a partir de poses clave y de un escenario de control. La relevancia de esta publicación radica en que demuestra que un modelo generativo de movimiento de NVIDIA puede ejecutarse en hardware móvil o embebido con aritmética entera, manteniendo una fidelidad prácticamente idéntica a la versión en coma flotante (deslizamiento de pie de 8,16 mm/fotograma frente a 7,94 del modelo float, y jerk de 14,59 frente a 15,12).

El repositorio es pequeño (0,3 GB) y contiene los pesos cuantizados en un formato binario propio (`motion.bin`), junto con escenarios de demostración, poses clave y scripts de cuantización y exportación. La licencia deriva del NVIDIA Open Model Agreement, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo latente modular de movimiento (MotionBricks SOMA), cuantizado a enteros int8; ejecución mediante shaders cooperative matrix Vulkan o grafos TOSA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; genera secuencias de fotogramas de movimiento) |
| Tipos de cuantizacion | int8 (cuantización entera sin reentrenamiento; cuatro programas enteros: root 1, root 2, pose y decoder) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | NVIDIA Open Model Agreement (modelo); scripts MIT; datos de movimiento CMU mocap; rig Einar CC-BY |
| Formato de pesos | binario propio (`.bin`: `motion.bin`, `motion_scenario.bin`, `motion_poses.bin`, `motion_test.bin`, `motion_glue.bin`); scripts en Python |

## Arquitectura y entrenamiento

El modelo subyacente es MotionBricks SOMA de NVIDIA, descrito en el artículo "MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives" (Wang et al., ACM TOG 2026). Se trata de un modelo generativo latente modular que sintetiza movimiento humano en tiempo real a partir de primitivas de movimiento ("smart primitives"). La cuantización realizada por rokuz7 convierte los pesos a enteros y los descompone en cuatro programas enteros independientes (root 1, root 2, pose y decoder), más constantes de pegamento (glue) y de retargeting.

No se ha reentrenado el modelo: la cuantización es post-entrenamiento y se calibra con 256 peticiones de calibración sobre 47 clips del CMU Motion Capture Database (verificados por SHA-1). Los scripts de `scripts/` incluyen la cuantización, la referencia entera en Python y los exportadores; la reproducibilidad es bit a bit respecto a la referencia Python. El pipeline se probó con Python 3.13, PyTorch 2.14 + CUDA 13.0 y usd-core 26.11. El rig y la malla skinned de Einar provienen de Blender Studio y se exportan con scripts de Blender incluidos en `einar/`.

## Capacidades

- Generación de movimiento esquelético humano en tiempo real a partir de poses clave y escenarios de control.
- Interpolación y síntesis de fotogramas entre poses clave (el escenario de demostración usa 12 poses clave de clips CMU).
- Retargeting de movimiento a un esqueleto y malla concretos (rig Einar de Blender Studio).
- Ejecución con aritmética entera int8 en GPU mediante `VK_KHR_cooperative_matrix` o `VK_ARM_data_graph` TOSA.
- Verificación bit a bit contra la referencia Python mediante `ARM_007_NeuralMotion --verify` y los vectores de test incluidos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Animación en tiempo real en videojuegos: el modelo genera movimiento de personajes a partir de poses clave con latencia de un fotograma, adecuado para motores que ya usan Vulkan y quieran animación procedural sin captura adicional.
- Personajes no jugadores (NPC) con movimiento variado: el escenario de demostración con 12 poses clave de CMU permite generar transiciones naturales entre clips sin animaciones pregrabadas.
- Aplicaciones móviles y embebidas: la cuantización int8 y el uso de `VK_ARM_data_graph` TOSA lo hacen apto para GPUs ARM con soporte de grafos TOSA, donde un modelo float no cabría o no alcanzaría tiempo real.
- Prototipado de retargeting: los scripts de `einar/` y las constantes de retargeting permiten adaptar el movimiento generado a un esqueleto propio (el rig Einar sirve como referencia).
- Investigación en generación de movimiento: los scripts de cuantización y la referencia entera en Python permiten reproducir y comparar resultados bit a bit, útil para estudiar el impacto de la cuantización en métricas de calidad de movimiento.
- Validación de drivers y hardware Vulkan: los vectores de test (`motion_test.bin`, `motion_glue.bin`) y el modo `--verify` sirven para comprobar la corrección de implementaciones de `VK_KHR_cooperative_matrix` o TOSA en nuevos drivers.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de movimiento sobre el escenario de demostración, comparando el modelo entero con el modelo float:

| Metrica | Modelo int8 | Modelo float |
|---|---|---|
| Deslizamiento de pie (mm/fotograma) | 8,16 | 7,94 |
| Jerk | 14,59 | 15,12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,3 GB, por lo que los pesos caben holgadamente en cualquier GPU con soporte Vulkan moderno.
- GPU recomendadas: GPUs con soporte de `VK_KHR_cooperative_matrix` (familia NVIDIA RTX/Ada, AMD RDNA3, Intel Arc) o de `VK_ARM_data_graph` TOSA (GPUs ARM Mali con soporte de grafos TOSA).
- Cabe en GPU de consumo: sí, siempre que el driver exponga las extensiones Vulkan requeridas; el modelo está pensado para ejecución en tiempo real en hardware ligero.
- Opciones de despliegue: muestra `ARM_007_NeuralMotion` de LightweightVK (https://github.com/corporateshark/lightweightvk); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este dominio.
- Latencia y throughput: no se proporcionan cifras concretas; la model card indica ejecución en tiempo real como shaders int8 o grafos TOSA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lvk-neural-motion (este) | no disponible | no aplica | deslizamiento 8,16 mm/fotograma; jerk 14,59 | NVIDIA Open Model Agreement | Hugging Face (rokuz7/lvk-neural-motion) |
| nvidia/MotionBricks (SOMA, float) | no disponible | no aplica | deslizamiento 7,94 mm/fotograma; jerk 15,12 | NVIDIA Open Model Agreement | Hugging Face (nvidia/MotionBricks) |
| Otros modelos de generación de movimiento | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base float de NVIDIA: la versión int8 sacrifica una fracción mínima de calidad (0,22 mm/fotograma más de deslizamiento) a cambio de ejecución entera en hardware ligero. No se dispone de datos de otros modelos de generación de movimiento en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento, código ni matemáticas.
- La licencia NVIDIA Open Model Agreement condiciona el uso comercial; es necesario revisar sus términos antes de distribuirlo en productos.
- Los scripts son MIT, pero los datos de movimiento CMU mocap y el rig Einar (CC-BY) tienen sus propias condiciones de atribución.
- La cuantización int8 introduce una degradación pequeña pero medible en la calidad de movimiento (mayor deslizamiento de pie y menor jerk que el modelo float).
- Requiere hardware y drivers con soporte de `VK_KHR_cooperative_matrix` o `VK_ARM_data_graph` TOSA; sin estas extensiones el modelo no puede ejecutarse en tiempo real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se documentan sesgos específicos del modelo de movimiento, pero al derivar de datos CMU mocap puede heredar sesgos de ese corpus (estilos de movimiento limitados a los clips de captura).
- Riesgo de alucinación no aplica en el sentido habitual; sí existe riesgo de generar movimientos físicamente implausibles en escenarios fuera de la distribución de las poses clave de calibración.

## Enlaces

- Hugging Face: https://huggingface.co/rokuz7/lvk-neural-motion
- Modelo base: https://huggingface.co/nvidia/MotionBricks
- Repositorio MotionBricks: https://github.com/NVlabs/motionbricks
- LightweightVK: https://github.com/corporateshark/lightweightvk
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- CMU Motion Capture Database: http://mocap.cs.cmu.edu
- Rig Einar (Blender Studio): https://studio.blender.org/characters/einar/
- Artículo: Wang et al., "MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives", ACM TOG, 2026, DOI 10.1145/3811334
