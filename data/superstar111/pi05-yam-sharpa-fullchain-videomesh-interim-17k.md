# Superstar111/pi05-yam-sharpa-fullchain-videomesh-interim-17k

## Resumen

π0.5 es un modelo vision-language-action (VLA) desarrollado originalmente por Physical Intelligence que combina un modelo de lenguaje y vision con un cabezal de acciones para controlar robots. Este repositorio concreto, `Superstar111/pi05-yam-sharpa-fullchain-videomesh-interim-17k`, es un fine-tune completo del modelo base `pi05_base` mediante el framework openpi, orientado a un brazo YAM con mano Sharpa Wave de 28 articulaciones (6 de brazo y 22 de mano) en una tarea simulada de coger una cuchara, servir garbanzos, verterlos en una olla y remover.

El modelo se entrenó exclusivamente en simulación con 300 trayectorias de 900 pasos generadas por una sesión de agente de codificación autónoma, que reconstruyó mallas de interacción mano-herramienta a partir de 20 clips de vídeo humanos. El checkpoint publicado corresponde al paso 17.299 de un total de 17.300, es decir, el guardado final del run, entrenado el 26 de noviembre de 2026 sobre una única NVIDIA H200.

Se trata de un checkpoint de investigación interino y ya superado (superseded) por `Superstar111/stir_videomesh_1cmd`, entrenado con los mismos ajustes sobre la entrega final de la sesión. No se ha ejecutado en un robot real y sus resultados de evaluación en bucle cerrado son muy limitados: la tasa de éxito completa es de 0 a 1 episodios sobre 50 según la métrica de remover empleada, con éxito parcial razonable en las fases de recogida, servicio y vertido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5) sobre modelo base `pi05_base` de openpi; transformer multimodal con cabezal de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados sin cuantizar, formato openpi) |
| Idiomas soportados | no disponible (el prompt de entrenamiento está en inglés) |
| Licencia | no disponible (sujeta a los términos de openpi y del modelo base `pi05_base`) |
| Formato de pesos | parámetros openpi (EMA) en `checkpoint/params/`, con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de Physical Intelligence y se ha ajustado con openpi en el commit `eca022d` (una versión modificada que añade las configuraciones del autor, no incluida en el repositorio). La configuración `pi05_…_2skill_hcw_nojit` usa π0.5 con entrada de estado discreta, horizonte de acción de 10 pasos a 10 Hz y 28 articulaciones: 6 articulaciones de brazo como offsets respecto al comando anterior y 22 articulaciones de mano en valores absolutos. El ajuste es completo (full fine-tune), no LoRA.

El entrenamiento consistió en 17.300 pasos con batch 32, semilla 43 y las estadísticas de normalización de este dataset, ejecutado en una NVIDIA H200. Los datos son 300 trayectorias simuladas de 900 pasos (134.450 filas de entrenamiento tras el filtro de inactividad del empaquetador), generadas por una sesión de agente autónomo que recibió la tarea, el simulador y 20 clips de vídeo humanos para reconstruir mallas de interacción. Cada fila contiene un chunk de 10 filas de objetivos articulares a 10 Hz e imágenes de 3 cámaras simuladas (cabeza, muñeca y cam1) a 284 x 160 píxeles.

## Capacidades

- Control de robot de 28 articulaciones (brazo YAM de 6 ejes más mano Sharpa Wave de 22 articulaciones) a partir de observaciones multimodales.
- Generación de acciones en chunks de 10 pasos a 10 Hz condicionadas a un prompt en lenguaje natural.
- Ejecución de una tarea compuesta de varias fases con un único comando: "pick up the spoon, scoop the beans, pour them into the pot and stir".
- Fusión de tres vistas de cámara (cabeza, muñeca, cam1) con entrada de estado discreta de 28 ángulos medidos y 28 objetivos previos.
- No se documentan capacidades de tool calling, agentes multi-paso fuera del bucle de control, multilingüismo, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en manipulación robótica simulada: sirve como punto de partida reproducible para estudiar políticas VLA de tarea larga con un solo comando, dado que el checkpoint y las estadísticas de normalización están publicados.
- Reproducción de experimentos de fine-tuning con openpi: permite validar la configuración `pi05_…_2skill_hcw_nojit` y comparar con el checkpoint sucesor `stir_videomesh_1cmd`.
- Generación de datos sintéticos de manipulación: las trayectorias y el modelo pueden usarse para estudiar la reconstrucción de mallas mano-herramienta a partir de vídeo.
- Estudio de robustez a variaciones de inicio: la evaluación sobre 25 inicios retenidos permite analizar la sensibilidad de la política a condiciones iniciales.
- Benchmarking de control multiarticular: útil para comparar estrategias de ejecución parcial de chunks (2, 5 o 7 de 10 filas por consulta) y su efecto en la tasa de éxito.
- Docencia y divulgación: ejemplo didáctico de pipeline completo VLA (observación multimodal, prompt, acciones) en simulación, sin riesgo de daño físico.

## Benchmarks y rendimiento

Evaluación en bucle cerrado en simulación sobre 25 inicios retenidos x 2 muestras (50 episodios de 900 pasos a 10 Hz), ejecutando 2, 5 o 7 de las 10 filas predichas por consulta y con un único comando. La comprobación de remover tiene tres lecturas: (a) el garbanzo mediano recorre al menos 10 cm por el fondo de la olla; (b) la fila de remover del juez; (c) el borde del cuenco de la cuchara recorre al menos 5 cm dentro de la olla tras el vertido. Cada lectura exige además que al menos el 90 % de los garbanzos que entraron en la olla permanezcan en ella.

| Filas por consulta | Éxito (a) | Éxito (b) | Éxito (c) | Recogidos | Servidos | Vertidos |
|---|---|---|---|---|---|---|
| 2 | 0 de 50 | 0 de 50 | 3 de 50 | 46 | 31 | 29 |
| 5 | 0 de 50 | 0 de 50 | 4 de 50 | 50 | 36 | 34 |
| 7 | 1 de 50 | 1 de 50 | 12 de 50 | 48 | 38 | 37 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 12,4 GB, lo que da una cota inferior del tamaño de los pesos en el formato publicado; la VRAM de inferencia exacta no está disponible.
- Entrenamiento realizado en una NVIDIA H200; no se documentan requisitos de inferencia.
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, etc.) ni sobre cuantizaciones disponibles.
- Despliegue previsto mediante openpi (carga de `checkpoint/params` y `norm_stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables directamente a este formato de política VLA.
- Latencia y throughput no disponibles; el control opera a 10 Hz según el diseño del horizonte de acción.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Superstar111/pi05-yam-sharpa-fullchain-videomesh-interim-17k` | VLA π0.5 fine-tune | no disponible | no disponible | no disponible | Hugging Face (12,4 GB) |
| `Superstar111/stir_videomesh_1cmd` | VLA π0.5 fine-tune (sucesor) | no disponible | no disponible | no disponible | Hugging Face |
| `pi05_base` (Physical Intelligence) | VLA π0.5 base | no disponible | no disponible | términos de openpi | openpi / Physical Intelligence |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint interino y ya superado: el autor recomienda el sucesor `stir_videomesh_1cmd`, entrenado con la entrega final de la sesión.
- Entrenado exclusivamente en simulación y nunca ejecutado en un robot real; el transfer a hardware físico no está validado.
- Tasa de éxito completa muy baja (0 a 1 de 50 en las lecturas a y b; hasta 12 de 50 en la lectura c), insuficiente para uso en producción.
- Dataset pequeño (300 trayectorias) y de una única tarea; no hay evidencia de generalización a otras tareas, objetos o morfologías.
- Licencia no disponible y sujeta a los términos de openpi y del modelo base `pi05_base`; conviene revisarlos antes de cualquier uso comercial.
- No se documentan sesgos, riesgos de alucinación en texto ni limitaciones idiomáticas porque el modelo no se distribuye como modelo de lenguaje general.
- El registro del job de entrenamiento no se incluye (nombra máquinas del clúster), lo que dificulta la auditoría completa del run.
- Posible riesgo de sobreajuste a los 25 inicios de evaluación y a las condiciones del simulador empleado.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-fullchain-videomesh-interim-17k
- Checkpoint sucesor: https://huggingface.co/Superstar111/stir_videomesh_1cmd
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
