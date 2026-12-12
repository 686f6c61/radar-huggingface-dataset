# Yuyang-z/rwm-robodojo-policy

## Resumen

SANA-RWM es una política de mundo-acción (world-action policy) para el benchmark de manipulación robótica RoboDojo, desarrollada por el autor de Hugging Face Yuyang-z. El paquete se distribuye como un policy de XPolicyLab (`policy/SANA_RWM`) e incluye únicamente código de inferencia y checkpoints: no contiene código de entrenamiento ni pipeline de datos. Resuelve el problema de control robótico de brazo dual a partir de observaciones visuales y una instrucción en lenguaje natural, generando secuencias de acciones en el espacio de efector final.

La versión actual sustituye los tres checkpoints por robot de la release anterior por un único checkpoint conjunto (`checkpoints/joint_all_s10k_ema`) entrenado con las tres plataformas reales (ARX-X5 de brazo dual, Piper y Piper-X), con 1.799 demostraciones utilizables en total. Además incluye un checkpoint separado para el simulador RoboDojo (ARX-X5 de brazo dual en simulación, 35 tareas). El modelo combina un codificador de texto Gemma-2-2B-it, un VAE de vídeo LTX-2.3 y un componente de política que emplea kernels Triton, empaquetado con la librería diffusers.

El repositorio ocupa 149,8 GB y los checkpoints pesan aproximadamente 36 GB, a los que se suman unos 6,7 GB de los modelos de terceros incluidos. Es relevante porque unifica el control de tres robots reales en un solo conjunto de pesos y expone un servidor de políticas con comprobaciones de seguridad (guarda de color, `hold_position`) pensadas para el despliegue en robot físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política world-action SANA-RWM (difusión sobre latentes de vídeo LTX-2.3 + codificador de texto Gemma-2-2B-it); detalles internos de la red no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (memoria por episodio basada en observaciones durante la ejecución) |
| Tipos de cuantización | no disponible; el modelo se ejecuta en bf16 |
| Idiomas soportados | instrucciones en lenguaje natural codificadas en línea con Gemma-2-2B-it; idiomas concretos no disponibles |
| Licencia | Apache-2.0 para código y checkpoints; modelos de terceros (Gemma-2-2B-it, LTX-2.3) bajo sus propios términos (`apache-2.0-and-third-party-model-terms`) |
| Formato de pesos | safetensors (repositorio con librería diffusers) |

## Arquitectura y entrenamiento

La política se apoya en un codificador de texto Gemma-2-2B-it que procesa la instrucción en línea (cualquier texto puede codificarse, aunque el modelo solo se entrenó con las instrucciones de la tabla de tareas) y en un VAE de vídeo LTX-2.3 que modela las observaciones visuales. Sobre esa base, el componente de política genera secuencias de acciones; el paquete usa kernels Triton que se compilan en la primera decisión, lo que exige gcc o clang y cabeceras de Python en la máquina servidor. La inferencia corre en bf16 sobre GPU con compute capability ≥ 8.0 (Ampere o posterior).

El checkpoint conjunto de robots reales se entrenó con las 1.799 demostraciones disponibles de las tres plataformas (ARX-X5, Piper, Piper-X), y el servidor selecciona la descripción corporal, las estadísticas de normalización, la frecuencia de control y la convención de coordenadas del efector final según `env_cfg`. El checkpoint de simulación se entrenó sobre las 35 tareas del simulador RoboDojo. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Cada decisión muestrea 32 acciones y ejecuta por defecto las 16 primeras (configurable a 24, 12 u 8, o 32 con `exec_rows=32`). El modelo mantiene estado incremental y una memoria construida a partir de las imágenes durante la ejecución, por lo que requiere una observación por cada acción ejecutada y un `reset` al inicio de cada episodio.

## Capacidades

- Control robótico de brazo dual a partir de imágenes y una instrucción en lenguaje natural, con salida de acciones en el espacio de efector final (`action_type=ee`).
- Un único checkpoint sirve tres robots reales distintos (ARX-X5, Piper, Piper-X) seleccionando la configuración mediante `env_cfg`.
- Inferencia en simulación para las 35 tareas de RoboDojo con un checkpoint dedicado.
- Codificación de instrucciones en línea con Gemma-2-2B-it: acepta cualquier texto, aunque solo se entrenó con las instrucciones de la tabla de tareas.
- Memoria por episodio basada en las observaciones recibidas durante la ejecución de acciones.
- Comprobación automática de canales de color en el primer fotograma de cada episodio (`color_guard`), con rechazo de la decisión si detecta rojo y azul intercambiados.
- Modo de verificación `hold_position` que mantiene el robot inmóvil y vuelca a disco las imágenes, el estado y la instrucción recibidos.
- Autodiagnóstico sin robot ni XPolicyLab (`selftest.py`) que reporta desviación frente a la salida de referencia, tiempo por decisión y memoria de GPU.

## Casos de uso

- Manipulación con brazo dual en laboratorio: el checkpoint conjunto permite controlar una ARX-X5, una Piper o una Piper-X con el mismo policy, cambiando solo `env_cfg`, lo que simplifica el mantenimiento de una única instalación de inferencia para varias plataformas.
- Validación previa al despliegue en robot físico: ejecutar `selftest.py` para cada robot y comprobar que la salida queda dentro de tolerancia, además de medir tiempo por decisión y memoria, antes de conectar hardware real.
- Puesta en marcha segura de un robot nuevo: arrancar el servidor con `hold_position=true` y `debug_dump_dir` para verificar el orden de canales de imagen, la correspondencia de cámaras y las unidades del estado sin que el brazo se mueva.
- Evaluación en simulación: usar el checkpoint `robodojo_sim_arx_x5_s20k_ema` con `robodojo_simulator=true` para recorrer las 35 tareas de RoboDojo sin riesgo físico ni consumo de hardware.
- Investigación en políticas world-action: servir el modelo como policy de XPolicyLab y comparar el comportamiento entre ejecuciones de 8, 12, 16, 24 o 32 acciones por decisión para estudiar el efecto de la longitud de ejecución.
- Integración en pipelines de evaluación automatizada: el servidor expone un puerto de política y un cliente de entorno separado, lo que permite orquestar episodios con `reset` entre ellos y registrar las decisiones para análisis posterior.
- Prototipado de instrucciones en lenguaje natural: al codificar el texto en línea, se pueden probar consignas nuevas, sabiendo que el modelo solo se entrenó con las instrucciones originales de la tabla de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos son de recursos: en un nodo NVIDIA GB300 (aarch64) el checkpoint conjunto alcanza un pico de 10,0 GiB en la autocomprobación y 14,1 GiB en la decisión que encuentra una instrucción nueva no codificada previamente; la versión anterior, con checkpoint por robot sobre un nodo x86 con NVIDIA H200, midió aproximadamente 10–13 GiB y 14,2 GiB respectivamente. El proceso servidor alcanza un pico de memoria de host de 47,9–48,5 GiB en GB300 (unos 52 GB) tras cargar el codificador de texto; la versión anterior midió unos 43 GiB en H200 x86. Esta versión no se ha probado en máquinas x86.

## Requisitos de hardware

- VRAM estimada: 10,0 GiB de pico en autocomprobación y 14,1 GiB en la decisión con instrucción nueva, medidas en GB300; el autor no ha probado tarjetas de 24 GB.
- GPU: requiere compute capability ≥ 8.0 (Ampere o posterior). Medido en NVIDIA GB300 (aarch64); la versión anterior se midió en NVIDIA H200 y RTX 5090. No hay datos de esta versión en x86.
- Memoria de host: recomendada ≥ 56 GB; pico medido del proceso servidor de 47,9–48,5 GiB en GB300.
- Cabe en GPU de consumo: no confirmado; el autor indica explícitamente que no ha probado tarjetas de 24 GB.
- Software: Python 3.10, torch con la rueda correspondiente a la versión de CUDA local, diffusers instalado desde git, gcc o clang y cabeceras de Python en la máquina servidor (los kernels Triton se compilan en la primera decisión). flash-attn es recomendable pero opcional y requiere compilar desde código fuente con el toolkit de CUDA.
- Despliegue: servidor de políticas de XPolicyLab (`setup_eval_policy_server.sh`) con cliente de entorno separado (`setup_eval_env_client.sh`); el cliente solo necesita cuatro archivos pequeños del directorio del policy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; `selftest.py` reporta el tiempo por decisión en la máquina concreta.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política robótica comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Solo se distribuye código de inferencia: no hay código de entrenamiento ni pipeline de datos, por lo que no es posible reentrenar ni ajustar el modelo con este paquete.
- El modelo solo se entrenó con las instrucciones de la tabla de tareas; el autor pide usar las frases originales. Aunque cualquier texto se codifica en línea, el comportamiento fuera de ese conjunto no está garantizado.
- El checkpoint de simulación (`robodojo_sim_arx_x5_s20k_ema`) devuelve poses en el sistema de coordenadas del mundo simulado y nunca debe conectarse a un robot real; el servidor rechaza el arranque si no se activa `robodojo_simulator=true`, si se usa `hold_position`, `debug_dump_dir`, un `real_robot` distinto de `auto` o si existe `EVAL_ENV_TYPE=real`. El interruptor debe indicarse en cada arranque y no puede escribirse en `deploy.yml`.
- La detección de canales de color intercambiados puede fallar; si se produce un falso positivo, hay que revisar los PNG volcados antes de recurrir a `color_guard=warn`.
- Las cifras de recursos de esta versión proceden solo de un nodo GB300 aarch64; el comportamiento en x86 no está verificado, y la salida de referencia de la autocomprobación solo será idéntica en esa plataforma (en otras debe quedar "within tolerance").
- Es necesario enviar una observación por cada acción ejecutada y hacer `reset` al inicio de cada episodio; el policy depende de las imágenes durante la ejecución para construir su memoria.
- La licencia Apache-2.0 cubre el código y los checkpoints, pero Gemma-2-2B-it y LTX-2.3 incluidos en `models/` tienen sus propios términos, que hay que revisar para uso comercial.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de robustez; el repositorio no registra descargas ni valoraciones, por lo que no hay evidencia de uso externo.
- El repositorio ocupa 149,8 GB; conviene descargar solo el checkpoint necesario con `--include` y verificar las sumas SHA256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuyang-z/rwm-robodojo-policy
- Términos de licencia: https://huggingface.co/Yuyang-z/rwm-robodojo-policy/blob/main/LICENSES.md
- Revisión de la segunda release: https://huggingface.co/Yuyang-z/rwm-robodojo-policy/tree/74ea07c732b0d5deda717ba91b533228bc733edd
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
