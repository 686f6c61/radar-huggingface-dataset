# xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual es un ajuste fino (fine-tune) de un modelo de vision-lenguaje-accion (VLA) para robotica, derivado de la familia NVIDIA Isaac GR00T N1.7 de 3.000 millones de parametros. Lo publica el usuario xpuenabler en Hugging Face como continuacion del checkpoint `xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery` (revision `f94f02b`, checkpoint-20000), entrenado sobre el dataset `geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery-v2` (etiqueta `v3.0`, `4ef9f72`), con 290 episodios y 52.424 fotogramas.

El modelo resuelve una tarea robotica muy concreta: la pulsacion de un boton de asiento (seat button press) con un manipulador GCR5, incluyendo episodios de recuperacion tras fallos en el giro frontal de la llave y en el interruptor de deslizamiento del asiento. La innovacion respecto al checkpoint anterior es doble: se amplia el dataset de 200 a 290 episodios (45 episodios de recuperacion adicionales por cada modo de fallo) y se activa el entrenamiento del codificador visual (`tune_visual: false` → `true`), porque el modelo de recuperacion mantenia un residuo de unos 6 mm, y 5 mm equivalen aproximadamente a 4 pixeles en la imagen de muneca de 256×256.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino de un VLA de 3B con congelacion selectiva de capas (LLM congelado, vision encoder y cabeza de difusion entrenadas) sobre una sola GPU de 96 GB, y porque ilustra el problema practico de la precision milimetrica en tareas de contacto robotico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en backbone `nvidia/Cosmos-Reason2-2B` con cabeza de accion de difusion; configuracion de modalidad `NEW_EMBODIMENT` (`brils_gcr5_config.py`, `modality.json`) |
| Parametros totales | 3B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `nvidia-open-model-license` (etiqueta `license: other`) |
| Formato de pesos | no disponible (checkpoints por paso en `checkpoint-2500/` ... `checkpoint-20000/`, con pesos, configs, estadisticas y estado del trainer; sin estados del optimizador) |

## Arquitectura y entrenamiento

El modelo sigue el patron de un VLA de NVIDIA Isaac GR00T: un backbone de vision-lenguaje (`nvidia/Cosmos-Reason2-2B`, con acceso restringido) que procesa las imagenes de camara y el estado del robot, acoplado a una cabeza de accion de difusion que genera acciones continuas. La accion se representa como un chunk de 16 pasos relativo al estado actual, y el estado/accion son 6 posiciones articulares en radianes. Las camaras utilizadas son `top` y `wrist` (fotograma actual).

El ajuste fino parte de los pesos del checkpoint `xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery` (rev `f94f02b`, checkpoint-20000), sin estado del optimizador (run nuevo). Se entrenan el codificador visual, el proyector, la capa de normalizacion del VL y la cabeza de accion de difusion; el LLM permanece congelado (`tune_top_llm_layers` 0). Hiperparametros: 20.000 pasos con batch global 64, checkpoint cada 2.500 pasos, learning rate 1e-4 con warmup del 5% y decaimiento coseno, weight decay 1e-5. Aumentacion de datos: color jitter (brillo 0,3; contraste 0,4; saturacion 0,5; tono 0,08) y state dropout de 0,2. Las estadisticas se recalcularon sobre recovery-v2 (`statistics.json`). El entrenamiento se ejecuto en 1× RTX PRO 6000 de 96 GB con el codigo NVIDIA/Isaac-GR00T `main` (`83485ee`, `gr00t/experiment/launch_finetune.py`).

## Capacidades

- Generacion de acciones roboticas continuas en chunks de 16 pasos a partir de observaciones visuales (`top` y `wrist`) y del estado articular.
- Control de un manipulador GCR5 con 6 posiciones articulares en radianes.
- Ejecucion de una tarea de contacto especifica: pulsacion de un boton de asiento, con episodios de recuperacion para el giro frontal de la llave y el interruptor de deslizamiento del asiento.
- Percepcion visual integrada mediante el codificador visual ajustado (resolucion de imagen de muneca 256×256).
- Integracion con el ecosistema LeRobot y con la libreria de inferencia `gr00t.policy.gr00t_policy.Gr00tPolicy`.
- Soporte de la etiqueta de encarnacion `NEW_EMBODIMENT` para configuraciones de modalidad personalizadas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingue ni modo de pensamiento; el modelo esta especializado en una unica tarea de control.

## Casos de uso

- Pulsacion automatizada de botones de asiento en linea de montaje: el modelo recibe las imagenes de las camaras `top` y `wrist` y emite chunks de 16 acciones articulares para llevar el efector al boton y mantener la pulsacion hasta el final del recorrido.
- Recuperacion ante fallos de agarre o de contacto: gracias a los 45 episodios adicionales de recuperacion por cada modo de fallo (giro frontal de la llave y deslizamiento del asiento), el modelo puede corregir trayectorias cuando la pulsacion no se completa.
- Investigacion en ajuste fino de VLA: sirve como referencia reproducible de un fine-tune con `tune_visual: true` sobre un backbone de 2B congelado en el LLM, con hiperparametros y aumentaciones documentados.
- Evaluacion de precision milimetrica en robotica de contacto: el caso motiva el ajuste del codificador visual (residuo de 6 mm frente a un umbral de 5 mm, equivalente a 4 pixeles en 256×256), lo que lo hace util para estudiar el impacto de la resolucion visual en el error de posicionamiento.
- Despliegue en celdas de trabajo con un manipulador GCR5: el modelo se carga con `Gr00tPolicy` en `cuda` y se integra en el bucle de control del robot mediante LeRobot.
- Generacion de datos sinteticos o aumento de datasets: los checkpoints intermedios cada 2.500 pasos permiten comparar el efecto de distintas etapas de entrenamiento sobre el exito de la tarea.
- Banco de pruebas para configuraciones de modalidad: la configuracion `brils_gcr5_config.py` y `modality.json` sirven de plantilla para adaptar el modelo a otras encarnaciones con `NEW_EMBODIMENT`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona cualitativamente que el modelo de recuperacion previo mantenia un residuo de aproximadamente 6 mm, y que 5 mm equivalen a unos 4 pixeles en la imagen de muneca de 256×256, sin cifras de tasa de exito ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3B parametros en precision completa (fp16/bf16) se situa en torno a 6-8 GB de pesos, mas el coste de las imagenes y del estado de la cabeza de difusion. No se documentan cuantizaciones.
- GPU recomendadas: el entrenamiento se realizo en 1× RTX PRO 6000 de 96 GB. Para inferencia no se especifica GPU minima.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano (3B) seria viable en tarjetas de 12-16 GB en fp16, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: `Gr00tPolicy` de NVIDIA Isaac GR00T (`gr00t.policy.gr00t_policy`), con `device="cuda"`; integracion con LeRobot. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de dependencia: el backbone `nvidia/Cosmos-Reason2-2B` es de acceso restringido; sin acceso, hay que apuntar `model_name` en `config.json` y `processor_config.json` a una copia local de la configuracion y tokenizador publicos de `Qwen/Qwen3-VL-2B-Instruct`, ya que todos los pesos del backbone estan en el checkpoint y la ruta local debe contener `Qwen/Qwen3-VL`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual (este) | 3B | no disponible | no disponible (residuo previo de ~6 mm en el modelo de recuperacion) | nvidia-open-model-license | publico en Hugging Face, backbone gated |
| xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery | 3B | no disponible | no disponible | nvidia-open-model-license | publico en Hugging Face |
| NVIDIA Isaac GR00T N1.7 (base) | 3B (segun nomenclatura de la familia) | no disponible | no disponible | nvidia-open-model-license | publico en Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta ajustado para una unica tarea (pulsacion de boton de asiento con un manipulador GCR5) y no es un VLA de proposito general.
- Dependencia de un backbone con acceso restringido: `nvidia/Cosmos-Reason2-2B` es gated; sin acceso hay que sustituir la configuracion y el tokenizador por `Qwen/Qwen3-VL-2B-Instruct`, lo que introduce riesgo de incompatibilidad si la ruta no contiene `Qwen/Qwen3-VL`.
- Riesgo de fallo en tareas de contacto: el checkpoint previo presentaba un residuo de unos 6 mm, por encima del umbral de 5 mm; no hay datos publicados de la tasa de exito tras el ajuste del codificador visual.
- Licencia `nvidia-open-model-license`: es una licencia propia de NVIDIA con condiciones especificas; hay que revisar sus terminos antes de uso comercial o redistribucion.
- Sin cuantizaciones documentadas ni benchmarks publicados: no se puede estimar con fiabilidad el rendimiento en produccion ni el coste de inferencia.
- No se documentan sesgos, cobertura idiomatica ni comportamiento fuera de la distribucion de los 290 episodios de entrenamiento.
- Los checkpoints no incluyen estados del optimizador, por lo que no se puede reanudar el entrenamiento de forma exacta desde ellos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual
- Modelo base (checkpoint de recuperacion): https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery
- Dataset de entrenamiento v2: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery-v2
- Dataset de la guia de reentrenamiento: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Backbone (acceso restringido): https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Configuracion y tokenizador alternativos: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Codigo NVIDIA Isaac GR00T: https://github.com/NVIDIA/Isaac-GR00T
