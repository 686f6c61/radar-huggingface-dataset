# OzzyGT/motionbricks_soma_custom_blocks

## Resumen

MotionBricks SOMA Modular Diffusers es un conjunto de bloques modulares para la librería Diffusers que adapta el modelo NVIDIA MotionBricks al esqueleto SOMA. Su función es generar transiciones de movimiento (motion in-betweening) entre dos secuencias de animación: recibe un movimiento de contexto y un movimiento objetivo, y produce en una sola pasada hacia delante los fotogramas intermedios que los unen, eligiendo además la duración de la transición. No acepta entrada de texto: trabaja exclusivamente con poses y trayectorias.

El modelo base es nvidia/MotionBricks, desarrollado por NVIDIA, y esta adaptación corre a cargo del usuario OzzyGT. La relevancia de esta ficha es acotada: se trata de un repositorio de bloques de código (sin pesos propios) publicado en noviembre de 2026, con 21 descargas y ningún "like", orientado a integrar generación de movimiento en aplicaciones que ya usan Diffusers. La inferencia es muy ligera: unos 7,5 ms por llamada en float32 sobre una RTX 5090 con un pico de 0,8 GB de VRAM.

La arquitectura concreta del modelo subyacente no está detallada en la información disponible; la model card solo describe la interfaz de bloques, los parámetros de entrada y las notas de precisión. Los pesos no se alojan en este repositorio, sino en OzzyGT/motionbricks_soma_diffusers, y se rigen por el NVIDIA Open Model Agreement, no por la licencia Apache-2.0 de los bloques.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de movimiento; bloques modulares de Diffusers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica en tokens de texto; lee las ultimas 4 poses de contexto y de 1 a 4 poses objetivo |
| Tipos de cuantizacion | float32 (referencia); float16 (mitad de memoria, deriva leve); bfloat16 desaconsejado por deriva elevada |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | Apache-2.0 para los bloques; los pesos usan NVIDIA Open Model Agreement |
| Formato de pesos | no incluido en este repositorio; pesos en OzzyGT/motionbricks_soma_diffusers; salida en NPZ (SOMA30) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base nvidia/MotionBricks ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la capa de integración: bloques `ModularPipelineBlocks` de Diffusers (requiere `diffusers>=0.41.0`), con código y pesos separados en dos repositorios, y ejecución mediante `trust_remote_code=True` y `trust_components_code=True`.

La innovación destacable es el modo de generación: una única pasada hacia delante, sin bucle de muestreo, que rellena el hueco entre dos movimientos y decide por sí misma la longitud de la transición. La longitud se expresa en `num_tokens`, en pasos de 4 fotogramas de 6 a 16, de modo que `n` tokens producen `4 * n - 6` fotogramas (por defecto, entre 26 y 50 fotogramas). El modelo lee siempre las últimas 4 poses del contexto y las primeras `num_target_poses` del objetivo para captar cómo se mueve el cuerpo en cada extremo, y admite recolocar el objetivo mediante `target_offset` (metros, avance y lateral) y `target_turn` (grados). La salida es un movimiento SOMA30 a 30 FPS, y las transiciones más largas se encadenan realimentando el resultado como nuevo contexto.

## Capacidades

- Generación de transiciones de movimiento entre dos secuencias (motion in-betweening) en una sola pasada, sin bucle de muestreo.
- Selección automática de la duración de la transición dentro del rango configurado.
- Entrada de movimientos SOMA30 o SOMA77 a 30 FPS (por ejemplo, salida de Kimodo cargada desde NPZ); la salida es siempre SOMA30.
- Coincidencia exacta de extremos con las poses dadas mediante `correct_endpoints` (activo por defecto).
- Colocación y orientación del movimiento objetivo respecto al final del contexto (`target_offset`, `target_turn`).
- Opción de devolver también el objetivo recolocado (`output=["motion", "placed_target"]`) para unir las tres secuencias.
- Encadenamiento de transiciones largas realimentando la salida como contexto.
- No dispone de entrada de texto, tool calling, capacidades de agente, visión, audio ni multilingüismo.

## Casos de uso

- Animación de personajes en videojuegos: unir dos clips de locomoción capturados por separado (por ejemplo, el inicio de una carrera y una pose de pie) generando la transición en tiempo de ejecución, con la ventaja de que una llamada tarda unos 7,5 ms.
- Previsualización en herramientas de animación: rellenar huecos entre tomas de un pipeline de captura como Kimodo sin trabajo manual de interpolación, ajustando la distancia y orientación del clip destino.
- Sistemas de animación en tiempo real: al ejecutarse sobre Diffusers con 0,8 GB de VRAM de pico, puede integrarse en aplicaciones interactivas que ya usan esa librería.
- Generación procedural de secuencias largas: encadenar transiciones realimentando cada resultado como contexto para construir movimientos continuos a partir de clips cortos.
- Sincronización de clips de distintas fuentes: colocar el movimiento objetivo a una distancia y giro concretos respecto al contexto para que encajen en un espacio de escena definido.
- Prototipado e investigación en generación de movimiento: servir de base modular para experimentar con precisión (float32 frente a float16) y con la selección automática de longitud de transición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de rendimiento de inferencia: aproximadamente 7,5 ms por llamada en float32 sobre una RTX 5090 y un pico de 0,8 GB de VRAM.

## Requisitos de hardware

- VRAM estimada: 0,8 GB de pico en float32; aproximadamente la mitad con `dtype=torch.float16`.
- GPU: probado en RTX 5090; al ser una carga tan pequeña, cualquier GPU compatible con CUDA y suficiente memoria debería servir, aunque no se documentan otras pruebas.
- Cabe holgadamente en GPU de consumo, dado el pico de 0,8 GB.
- Despliegue: Diffusers (>=0.41.0) con `ModularPipelineBlocks`; requiere PyTorch y numpy. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: unos 7,5 ms por llamada en float32; float16 es algo más rápido. No se documenta el throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio modelo base nvidia/MotionBricks y la herramienta Kimodo SOMA Modular aparecen citados como piezas relacionadas, pero sin datos de parámetros, contexto ni rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo bloques de código; los pesos están en otro repositorio y bajo el NVIDIA Open Model Agreement, no bajo Apache-2.0.
- Requiere ejecutar código remoto del Hub (`trust_remote_code=True` y `trust_components_code=True`), lo que implica un riesgo de seguridad si no se revisan los repositorios.
- No acepta texto: no sirve para generación de movimiento guiada por lenguaje.
- Solo procesa movimientos SOMA30/SOMA77 a 30 FPS; la salida es siempre SOMA30.
- `torch.bfloat16` provoca una deriva mucho mayor y debe evitarse; float16 introduce una deriva leve (unos 4 cm en la mediana de las articulaciones en una prueba de 8 transiciones) que crece al realimentar la salida como contexto.
- Activar TF32 puede alterar algunos códigos de pose.
- El modelo elige la longitud de la transición dentro del rango configurado; para longitudes concretas hay que fijar `num_tokens`.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe, dado que el modelo no opera sobre texto.
- Proyecto con muy poca adopción (21 descargas, 0 likes) y sin pipeline declarado; conviene evaluar su madurez antes de usarlo en producción.

## Enlaces

- Repositorio de bloques: https://huggingface.co/OzzyGT/motionbricks_soma_custom_blocks
- Repositorio de código y pesos: https://huggingface.co/OzzyGT/motionbricks_soma_diffusers
- Modelo base: https://huggingface.co/nvidia/MotionBricks
- Kimodo SOMA Modular: https://huggingface.co/OzzyGT/Kimodo_SOMA_Modular
- Runtime original de MotionBricks: https://github.com/NVlabs/motionbricks
- Licencia de los bloques: https://huggingface.co/OzzyGT/motionbricks_soma_custom_blocks/blob/main/LICENSE
- NOTICE: https://huggingface.co/OzzyGT/motionbricks_soma_custom_blocks/blob/main/NOTICE
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Ejemplos y vídeo: https://huggingface.co/datasets/OzzyGT/diffusers-examples
