# PPPFFFYYY/openpi-hqi-v4-mask

## Resumen

`openpi-hqi-v4-mask` es un repositorio de la familia OpenPI que empaqueta dos políticas de visión-lenguaje-acción (VLA) basadas en π0.5, entrenadas para control robótico de dos brazos en espacio articular de 14 dimensiones (14D). El autor, PPPFFFYYY, lo publica como un paquete de código completo más dos checkpoints de 19.999 pasos: uno para una tarea de verter zumo de naranja (`hqi_pour100`) y otro para colocar una manzana en un plato esquivando un termo negro (`hqi_apple_obstacle200`). La propuesta técnica es una condicionación por máscaras ("mask conditioning") que alimenta al modelo con segmentaciones del objeto objetivo, de modo que la política atiende a las regiones relevantes de la escena.

Las dos variantes son los pesos "Mask V4", mejoras sobre versiones anteriores (`*_mask`, `*_v3_mask`) con la misma interfaz de observación: los cambios se concentran en el entrenamiento (augmentación de oclusión y caída de cámaras, ruido de textura, codificación de orientación de máscaras y una corrección del bug de normalización de cuantiles que bloqueaba el aprendizaje en la tarea de la manzana). El repositorio incluye 12 archivos de parche incremental sobre un repositorio previo y un árbol de código autónomo (`repo/`) con el cliente de inferencia, el predictor de máscaras basado en Hugging Face (`airbot/hf_mask.py`) y un script de rollout para robots reales.

Su relevancia es acotada pero práctica: es un artefacto reproducible de código abierto con licencia Apache-2.0, orientado a un usuario concreto ("hqi") y a un par de tareas de manipulación de laboratorio, con guías de parámetros de inferencia, protocolos de evaluación offline y advertencias derivadas de fallos reales en 5 episodios de robot. No hay publicación de benchmarks estándar ni soporte lingüístico genérico: los prompts están fijados literalmente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (OpenPI) con condicionación por máscaras (MaskAdaRMSConditioner) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (prompts de tarea en inglés, literales) |
| Licencia | Apache-2.0 |
| Formato de pesos | Estructura de checkpoint OpenPI (`_CHECKPOINT_METADATA`, `assets/`, `params/`); formato de serialización no especificado |
| Flujos adicionales | `norm_stats.json` (normalización de cuantiles por tarea) |
| Tamaño del repositorio | 12,7 GB (dos checkpoints de ~6 GB cada uno) |
| Checkpoints incluidos | `pi05_hqi_pour100_v4_mask` y `pi05_hqi_apple200_v4_mask` (19.999 pasos) |
| Entrada de control | espacio articular de 14D (dos brazos) |
| Canal de condicionación | máscaras en resolución (2, 540, 960), dos ranuras |
| Pipeline | `robotics` |

## Arquitectura y entrenamiento

El repositorio se presenta como un artefacto de la familia OpenPI: dos políticas π0.5 ("`pi05_*`") derivadas de un modelo base visión-lenguaje-acción, con una modificación específica de condicionación por máscaras. La rama "Mask V4" mantiene intacta la interfaz de observación respecto a `*_mask` y `*_v3_mask`: el consumidor aporta imágenes, estado articular, un prompt textual literal y dos ranuras de máscara en formato `(2, 540, 960)`. El componente `MaskAdaRMSConditioner` procesa la forma de la máscara (invariante a resolución) y en V4 añade los descriptores de inclinación del eje principal: covarianza cruzada `corr_xy` y logaritmo del aspecto (`aspect`), distinguidos entre sí para diferenciar la inclinación del recipiente; además, relaja la longitud de onda máxima de la codificación posicional sinusoidal de `4e-3` (~3,8 px) a `2,5e-2` (~24 px).

El entrenamiento declarado son 19.999 pasos por tarea. V4 introduce cinco cambios de augmentación y codificación: (1) caída de cámara configurada como `cam_dropout=(0.0, 0.08, 0.0)` con 15 % independiente de caída de las cámaras de muñeca cuando la cenital sobrevive, lo que eleva la supervivencia conjunta de muñecas del 46,75 % al 86,2 %; (2) corrupción de textura de falso primer plano (`fg_corrupt=0.40`) en lugar de relleno gris uniforme, para evitar el desajuste de distribución en las 27 capas de SigLIP y conservar la visibilidad de obstáculos sin ranura; (3) codificación mejorada del conditionador de máscaras; (4) recorte de media máscara al 25 % y perturbaciones de exposición/balance de blancos verdoso al 25 %; y (5) corrección de la normalización de cuantiles en la tarea de manzana, donde dimensiones articulares estáticas de brazo izquierdo con `q01 == q99` dividían por `1e-6` y amplificaban el ruido del codificador (~0,04°) a ±1526 (MSE 158.824), con `loss` estancada en 430–585; la solución es un mínimo de amplitud de 0,02 rad.

No se documenta en la información disponible el número de tokens, la composición del dataset de preentrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de trayectorias de acción en espacio articular de 14D para robots manipuladores de dos brazos, a partir de observaciones multisensoriales (cámaras de muñeca y cenital, estado articular).
- Condicionación explícita por máscaras de segmentación: dos ranuras de máscara a 540×960 para señalar objetos objetivo (`pitcher`/`cup`; `apple`/`plate`).
- Seguimiento de instrucciones de tarea mediante prompt textual fijo (`"pour the orange juice from the pitcher into the glass cup"`, `"put apple on plate"`).
- Robustez a oclusión parcial de las ranuras de máscara: recuperación de la última máscara válida cuando una ranura cae a cero, y estrategia `size_slots` para asignar detecciones por área de caja (solo en la tarea de verter; en la de manzana `size_slots=None`).
- Percepción asistida mediante un `HFMaskPredictor` con listas de sinónimos y umbral de caja `box_threshold=0.2` que suministra las máscaras al modelo.
- Rechazo implícito de falsos positivos de detección: la métrica `false_box_ratio` se reduce a 0,13× (verter) y 0,43× (manzana).
- Sensibilidad al bucle de control con las cámaras de muñeca (`wrist_roll_ratio` 2,41× y 8,53×).
- No se declaran capacidades multilingües, de razonamiento textual, visión genérica ni de tool calling.

## Casos de uso

- Verter líquido de una jarra a un vaso en un conjunto de dos brazos: el modelo recibe el prompt literal `"pour the orange juice from the pitcher into the glass cup"`, dos máscaras (jarra y vaso) y emite consignas articulares 14D; es adecuado porque el checkpoint `pi05_hqi_pour100_v4_mask` se entrenó con 100 episodios reales y reduce el error de denoising de 0,3381 a 0,0307.
- Manipulación con obstáculo no segmentado (recoger una manzana y ponerla en un plato esquivando un termo negro): la tarea `apple200` se beneficia del `fg_corrupt` que conserva el RGB de objetos sin ranura y de `size_slots=None` porque la manzana y el plato no se separan por área de caja.
- Evaluación offline de políticas antes de robot real: el repositorio incluye `scripts/eval_realistic_offline.py` y sondas de estrés (`real_probe` y `mask_probe`) para cuantificar `denoise_mae`, sensibilidad a intercambio, desplazamiento y anulación de máscaras.
- Integración en un pipeline de inferencia con detección previa: `airbot/hf_mask.py` produce las máscaras con el `HFMaskPredictor` y un runner como `rollout_hqi_pour.py` controla los brazos con `get_task_defaults(config_name)` para cambiar prompt, pose inicial, prompts de máscara y `size_slots` según la configuración.
- Reproducción de experimentos de investigación en VLA condicionada por máscaras: el árbol `repo/` incluye `src/`, `packages/openpi-client/`, `pyproject.toml` y `uv.lock`, lo que permite ejecutar sin depender de un repositorio previo.
- Portabilidad de mejoras de entrenamiento: los 12 archivos de `code/` son incrementales sobre `openpi_hqi_pour` y se pueden superponer a un repositorio de control existente para aplicar las mejoras V4 sin cambiar la interfaz.
- Diagnóstico de bug de normalización: el `norm_stats.json` corregido de `apple200` (mínimo de amplitud 0,02 rad) es un caso reproducible para equipos que entrenan con dimensiones articulares estáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos valores medidos son sondas de evaluación propias del autor a 20.000 pasos de entrenamiento:

| Métrica | `pi05_hqi_pour100_v4_mask` | `pi05_hqi_apple200_v4_mask` |
|---|---|---|
| `clean_loss` | 0,0274 | 0,0031 (versión previa: 430–585) |
| `real_probe/denoise_mae` (L1 en 10 pasos de denoising) | 0,3381 → 0,0307 | 0,2498 → 0,0097 |
| `real_probe/wrist_roll_ratio` | 2,41× | 8,53× |
| `mask_probe` swap | 0,17–0,22× | 0,25–0,30× |
| `mask_probe` shift | 0,17–0,19× | 0,28–0,35× |
| `mask_probe` zero | 0,10× | 0,18× |
| `real_probe/occ_vs_shift` | 1,06 → 0,41 | 1,05 → 0,44 |
| `real_probe/dark_wb_ratio` | 0,04× | 0,11× |
| `real_probe/false_box_ratio` | 0,13× | 0,43× |

Estos valores describen invariantes internos de la política, no rendimiento de tarea medido contra referencias externas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,7 GB (unos 6 GB por checkpoint) en disco, pero no se documenta el consumo de memoria de GPU ni la precisión de los pesos.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; no se indica la familia de GPU utilizada en entrenamiento ni en inferencia.
- Opciones de despliegue: inferencia en proceso con el cliente y el runner proporcionados (`repo/rollout_hqi_pour.py`, `packages/openpi-client/`, `airbot/hf_mask.py`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan métricas de error de denoising en 10 pasos, sin tiempos.
- Requisitos de adquisición de datos: dos cámaras de muñeca y una cámara cenital, además de un `HFMaskPredictor` (detector de cajas y segmentación) ejecutándose como preprocesamiento; la carga de ese detector no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `PPPFFFYYY/openpi-hqi-v4-mask` | VLA condicionada por máscaras (π0.5) | no disponible | no disponible | sondas internas (ver arriba); sin benchmarks externos | Apache-2.0 | HF; 0 descargas, 0 likes; creado 2026-12-28 |
| `pi05_hqi_pour` / `pour50_v3_mask` (líneas previas del mismo autor) | VLA π0.5 | no disponible | no disponible | `pour50_v3_mask` con caída de muñecas del 46,75 % y problemas de control en 5 episodios reales | no disponible | no disponible |
| Modelo base π0.5 de OpenPI | VLA | no disponible | no disponible | no disponible | no disponible en esta ficha | modelo de referencia del ecosistema OpenPI; no verificado en esta búsqueda |
| Otros VLA condicionados por segmentación (p. ej. variantes de RT/π con máscaras) | VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar con alternativas de la misma categoría más allá de las líneas anteriores del propio autor; indico "no disponible" y no infiero calidad relativa.

## Limitaciones y advertencias

- Alcance muy restringido: dos tareas concretas de laboratorio, con prompt literal y en inglés; no es un modelo de propósito general ni ofrece interfaz de chat, tool calling ni multilingüismo.
- Los prompts de tarea y las configuraciones de máscara no son intercambiables entre tareas: usar `size_slots` con la tarea de manzana o mezclar prompts invalida el comportamiento observado en las sondas.
- Los pesos están acoplados a la pose inicial de los brazos y a la cámara: la tarea de verter exige `L_j1=-24,21°` (`-0,4225 rad`) y la de manzana `~0,8°` (`0,0135 rad`); desviaciones no están cubiertas por la evaluación publicada.
- El README advierte de seis correcciones obligatorias de control y posición de cámara derivadas de 5 episodios en robot real; debe leerse `HQI_ROLLOUT_GUIDE_V4.md` antes de ejecutar.
- Riesgo de alucinación no evaluable con las métricas estándar: el modelo genera acciones, no texto; el fallo se manifiesta como deriva de trayectoria, mitigada por recuperación de máscara y por la sensibilidad al bucle de cámara de muñeca (2,41×–8,53×), no medida con MRR ni tasas de éxito publicadas.
- Sesgos y distribución: entrenado con 100 y 200 episodios de un único montaje; no hay información sobre variabilidad de iluminación más allá de la augmentación verdosa, ni sobre objetos distintos de los del prompt y las máscaras.
- La normalización de cuantiles puede amplificar ruido en dimensiones estáticas; el mínimo de 0,02 rad es una mitigación, no una corrección generalizable sin recalcular `norm_stats.json` propio.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan derechos de los datos de entrenamiento ni de los chequeos `norm_stats`.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros ni de mantenimiento futuro.
- El estado del autor (PPFFYYY) queda expuesto en el README y sin publicar; la documentación no describe el dataset de preentrenamiento, el número de parámetros ni los requisitos de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/PPPFFFYYY/openpi-hqi-v4-mask
- Guía de rollout (referenciada en la model card, dentro del repositorio): `./HQI_ROLLOUT_GUIDE_V4.md`
- Documentación de tareas (referenciada en la model card, dentro del repositorio): `./pour100_v4_mask/README.md` y `./apple200_v4_mask/README.md`
- No se han encontrado en la búsqueda proporcionada enlaces a papers, blogs, repositorios de código externos ni demos.
