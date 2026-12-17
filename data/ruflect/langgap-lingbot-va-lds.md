# RuFlect/LangGap-LingBot-VA-LDS

## Resumen

LangGap-LingBot-VA-LDS es un modelo de política orientado a robótica (pipeline `robotics`) publicado por RuFlect, obtenido mediante ajuste fino del modelo base `robbyant/lingbot-va-base` con la técnica Linear Decodability Supervision (LDS). Se trata del checkpoint de política "all-train" en el paso 2325, empleado en la evaluación principal de benchmarks del proyecto LangGap, y es distinto de las políticas RoboTwin-IF y de generalización con escenas retenidas.

El modelo se distribuye en formato `diffusers`/`safetensors` con aproximadamente 5.090 millones de parámetros (5.088.872.670 según los metadatos del Hub) y un repositorio de 10,2 GB. Su propósito es actuar como cabecera de acción en tareas de manipulación robótica evaluadas en LIBERO, usando el códec nativo de acciones de 7 dimensiones y dos cámaras del marco LingBot-VA. Las cabeceras auxiliares de LDS se descartan en inferencia, por lo que el artefacto desplegable es únicamente el transformador de política más los ficheros de normalización.

La relevancia actual del modelo radica en que acompaña a un artículo de investigación (`arXiv:2611.27401`) sobre cómo mejorar el seguimiento de instrucciones en modelos de acción-mundo (*world action models*) más allá de la mera decodificabilidad lineal de las representaciones. La licencia Apache 2.0 facilita su reutilización, aunque el despliegue exige la configuración upstream de LingBot-VA y no es autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de política sobre LingBot-VA (modelo de acción-mundo); detalles internos exactos no disponibles |
| Parametros totales | 5.088.872.670 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones publicadas no indicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato `diffusers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LingBot-VA, un marco de modelo de acción-mundo con un transformador de política que consume observaciones visuales de dos cámaras y produce acciones de 7 dimensiones según el códec nativo de LIBERO. El repositorio sustituye el transformador del base por el `transformer/` incluido y aplica la normalización de acciones de `norm_stat.json` usando los percentiles `q01`/`q99`. El tokenizador, el codificador de texto y el VAE provienen del modelo base upstream y no se redistribuyen aquí.

El entrenamiento parte de la base LIBERO continuada hasta el paso 30.000 y aplica después una continuación específica de benchmark con LDS, alcanzando el paso 2325 en esta release. LDS (Linear Decodability Supervision) es la innovación central: una supervisión auxiliar que fuerza a las representaciones internas a ser linealmente decodificables hacia la instrucción, con el objetivo de mejorar el seguimiento de instrucciones en modelos de acción-mundo. Durante el entrenamiento se usan todas las escenas con supervisión de localización disponibles; esta release no representa un split con escenas retenidas. Las cabeceras auxiliares de LDS se eliminan en inferencia. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones para manipulación en el entorno LIBERO.
- Política visuomotora con entrada de dos cámaras y condicionamiento por instrucción textual (mediante el codificador de texto upstream).
- Seguimiento de instrucciones mejorado mediante supervisión LDS, orientado a reducir la brecha entre representación y comportamiento.
- Integración con el pipeline `robotics` de la librería `diffusers`.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión general, tool calling, agentes multi-paso, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de referencia en LIBERO: el checkpoint está pensado como política "all-train" para reproducir la evaluación principal del artículo, cargando la configuración `va_libero_train_cfg` y el códec de acciones nativo.
- Investigación en supervisión de representaciones: sirve como punto de partida para estudiar cómo la decodificabilidad lineal afecta al seguimiento de instrucciones en modelos de acción-mundo, comparando con el base sin LDS.
- Ajuste fino posterior en tareas de manipulación: al ser un checkpoint intermedio (paso 2325) con licencia Apache 2.0, puede reentrenarse con datos propios de un laboratorio o planta.
- Integración en pipelines de simulación: puede conectarse a entornos LIBERO para generar trayectorias de demostración o evaluar políticas antes de transferir a hardware real.
- Análisis de ablaciones: permite aislar el efecto de LDS frente a la política RoboTwin-IF y la política de generalización con escenas retenidas publicadas por el mismo autor.
- Reproducibilidad de resultados: los ficheros `SHA256SUMS` y `model-release.json` permiten verificar la identidad del checkpoint y su procedencia en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que este checkpoint se usa en la evaluación principal del artículo, pero no incluye cifras de éxito ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.090 millones de parámetros en safetensors, una estimación razonable es de 10-11 GB en fp16/bf16 y de 3-6 GB con cuantización de 8 o 4 bits, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encajan GPU de 16 GB o más (RTX 4090, A100, H100) para fp16 sin cuantizar.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 16 GB o superiores en fp16; en 8-12 GB requeriría cuantización no publicada.
- Opciones de despliegue: la vía documentada es la implementación upstream de LingBot-VA (`github.com/Robbyant/lingbot-va`) con `diffusers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LangGap-LingBot-VA-LDS | 5.088.872.670 | No disponible | No publicado | Apache 2.0 | Hugging Face (RuFlect) |
| robbyant/lingbot-va-base | No disponible | No disponible | No disponible | No disponible | Hugging Face (base upstream) |
| Política RoboTwin-IF de LangGap | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |
| Política de generalización con escenas retenidas | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (políticas visuomotoras para LIBERO).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere la configuración upstream `va_libero_train_cfg`, el tokenizador, el codificador de texto y el VAE del modelo base, que no se incluyen en este repositorio.
- El checkpoint está especializado en LIBERO con códec de acciones de 7 dimensiones y dos cámaras; no debe usarse con la normalización de RoboTwin.
- Se entrenó con todas las escenas con supervisión de localización disponibles, por lo que no constituye un split con escenas retenidas y su generalización a escenas nuevas no está garantizada por esta release.
- Es un checkpoint intermedio (paso 2325) de una continuación específica de benchmark; no representa el estado final de entrenamiento del proyecto.
- No se publican datos de sesgos, tasas de alucinación ni comportamiento fuera de distribución; en robótica, los fallos de política pueden traducirse en acciones inseguras.
- No se documentan idiomas soportados ni evaluación multilingüe del condicionamiento textual.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las licencias del modelo base y de los componentes upstream antes de producción.
- El repositorio pesa 10,2 GB y no incluye estado del optimizador ni cachés de entrenamiento, lo que limita la reanudación exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RuFlect/LangGap-LingBot-VA-LDS
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
- Implementación upstream LingBot-VA: https://github.com/Robbyant/lingbot-va
- Código LDS: https://github.com/RuFlect-Intelligence/Linear-Decodability-Supervision
- Artículo: https://arxiv.org/abs/2611.27401
