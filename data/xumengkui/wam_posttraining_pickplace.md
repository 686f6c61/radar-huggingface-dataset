# xumengkui/wam_posttraining_pickplace

## Resumen

`xumengkui/wam_posttraining_pickplace` es un repositorio de pesos post-entrenados para robótica de manipulación, publicado por el usuario xumengkui, que agrupa tres variantes de modelos world-action (WAM) ajustadas sobre el mismo conjunto de datos de pick-and-place: OpenWAM-alpha, FastWAM y π0.5. El objetivo es predecir 32 objetivos absolutos de efector final en el espacio EE8 (posición, cuaternión y apertura de pinza) a partir de dos cámaras RGB y el estado actual del robot.

El paquete es relevante porque ofrece, en un único repositorio de 46,9 GB, los pesos, configuraciones, estadísticas de normalización, VAE congelado, tokenizadores y código de despliegue congelado necesarios para reproducir la inferencia de los tres modelos, además de manifiestos de verificación SHA256 y resultados de evaluación offline. Todos los modelos completaron 2.000 actualizaciones de parámetros sobre el dataset `Jiacheng0603/HighTorque-Cube-to-Plate-EE8` (100/20/19 trayectorias de entrenamiento/validación/test).

No se trata de un modelo de lenguaje general, sino de políticas robóticas derivadas de modelos fundacionales de acción; la model card no publica arquitectura detallada ni número de parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (world-action models derivados de OpenWAM-alpha, FastWAM y π0.5) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16/safetensors y PyTorch; π0.5 exportado en BF16 completo) |
| Idiomas soportados | Inglés y chino (según metadatos de la model card) |
| Licencia | Apache 2.0 (los pesos heredan los términos de los modelos preentrenados de origen) |
| Formato de pesos | safetensors (`checkpoint_step_32000.safetensors`, `model.safetensors`) y PyTorch (`step_002000.pt`, `Wan2.2_VAE.pth`) |
| Tamano del repositorio | 46,9 GB |
| Entrada | `main_rgb` y `wrist_rgb` (uint8, H×W×3), `state_ee8` ([x,y,z,qx,qy,qz,qw,gripper], 8 valores) |
| Salida | `actions_ee8` de forma [32,8] |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El repositorio contiene tres políticas post-entrenadas sobre el mismo split de datos: OpenWAM-alpha (24,81 GB, checkpoint `step_32000.safetensors`), FastWAM (12,04 GB, `step_002000.pt`) y π0.5 (7,23 GB, `model.safetensors`). Los tres modelos realizaron exactamente 2.000 actualizaciones de parámetros; en OpenWAM el nombre `step_32000` corresponde a micro-pasos con 16 acumulaciones de gradiente. No se incluyen en esta subida los checkpoints intermedios ni las versiones con continuación RTC.

Cada modelo mantiene su propia representación interna: OpenWAM usa las dos primeras columnas de la matriz de rotación y solo 10 dimensiones efectivas rellenadas hasta 80; FastWAM usa las dos primeras filas con 10 dimensiones; π0.5 usa las dos primeras columnas con su propia normalización q01/q99. Las estadísticas de normalización no son intercambiables entre modelos. OpenWAM incluye el codificador de texto y el VAE en los pesos completos; FastWAM depende de un VAE congelado separado (`wan_assets/Wan2.2_VAE.pth`) y de características de texto cacheadas en `fast_prompt.pt`, por lo que no requiere descargar pesos T5. El dataset se filtró eliminando ventanas con objetivos o comandos de pinza inválidos, conservando la correspondencia observación-objetivo sin re-muestreo temporal.

## Capacidades

- Predicción de acciones robóticas de pick-and-place: genera 32 objetivos absolutos de efector final en el espacio EE8 a partir de dos vistas RGB y el estado actual.
- Políticas world-action: modelan conjuntamente observación visual y acción, con configuraciones de pasos de inferencia V1A1 (OpenWAM), A5 (FastWAM y π0.5) y A10 (π0.5).
- Entrada multimodal: dos cámaras RGB (`main_rgb`, `wrist_rgb`) más vector de estado de 8 dimensiones (posición, cuaternión xyzw, apertura de pinza).
- Interfaz de despliegue en Python: clase `Policy` con método `predict(main_rgb, wrist_rgb, state_ee8, seed)` y scripts CLI (`deploy_wam.py`, `deploy_policy.py`).
- Normalización de rotaciones y umbralización de pinza a 0/1 en el código de envoltura.
- Soporte de prompts de tarea en inglés y chino (tokenizador/task prompts incluidos).
- No dispone de tool calling, agentes multi-paso ni capacidades de visión general fuera del pipeline robótico.

## Casos de uso

- Manipulación pick-and-place en laboratorio: el modelo predice los 32 objetivos de efector final a partir de las cámaras principal y de muñeca, adecuado para tareas de recogida y colocación de cubos en plato con un brazo equipado con pinza.
- Investigación en políticas robóticas: permite comparar tres familias (OpenWAM-alpha, FastWAM, π0.5) bajo el mismo split de datos y las mismas condiciones de evaluación offline, útil para estudios comparativos de world-action models.
- Evaluación offline reproducible: los scripts `verify_download.py`, `verify_portable.py` y la carpeta `evaluation/` permiten reproducir la carga y la inferencia con resultados verificables antes de llevar el modelo a un robot real.
- Prototipado de pipelines de control: la interfaz `Policy.predict` devuelve acciones en forma [32,8] que pueden integrarse en un bucle de control propio que traduzca los objetivos al cliente del brazo (el repositorio no incluye driver de robot).
- Benchmarking de hardware de inferencia: la model card propone medir en A6000 tiempos de modelo tras calentamiento y latencias P50/P95 end-to-end, lo que permite usar el repositorio como banco de pruebas de despliegue.
- Base para post-entrenamiento adicional: al incluir configuraciones de entrenamiento, splits y código congelado en `provenance/` y `source/`, sirve como punto de partida para ajustar las políticas a nuevos datasets de pick-and-place.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que existen resultados offline en `evaluation/`, pero advierte que los números de WAM (19 trayectorias de test) y de π0.5 (20 trayectorias de validación) provienen de condiciones distintas y no deben compararse directamente en una misma tabla. También señala que ninguno de los tres modelos ha completado pruebas en bucle cerrado sobre robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tamaños de pesos son 24,81 GB (OpenWAM-alpha), 12,04 GB (FastWAM) y 7,23 GB (π0.5), más el VAE congelado de FastWAM y los buffers de inferencia.
- GPU recomendadas: la model card cita A100 para las verificaciones de carga e inferencia offline y menciona A6000 como objetivo de medición de latencia; no se especifican otras GPU.
- Cabe en GPU consumer: no disponible; con pesos de 7,23 GB a 24,81 GB en BF16, π0.5 podría caber en GPUs de 24 GB o superiores, pero el repositorio no confirma compatibilidad.
- Opciones de despliegue: scripts propios `deploy_wam.py` y `pi05/deploy_policy.py` con entornos Python 3.11 separados (`requirements-wam.txt` y `pi05/requirements.txt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que los tiempos medidos en A100 no son representativos de A6000 y recomienda medir P50/P95 tras calentamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWAM-alpha (este repo) | no disponible | no disponible | offline en 19 trayectorias de test; sin prueba real | Apache 2.0 (hereda términos upstream) | Hugging Face, 24,81 GB |
| FastWAM (este repo) | no disponible | no disponible | offline en 19 trayectorias de test; sin prueba real | Apache 2.0 (hereda términos upstream) | Hugging Face, 12,04 GB |
| π0.5 (este repo) | no disponible | no disponible | offline en 20 trayectorias de validación; sin prueba real | Apache 2.0 (hereda términos upstream) | Hugging Face, 7,23 GB |

No se dispone de datos de modelos externos comparables en la información proporcionada; la comparativa se limita a las tres variantes incluidas en el propio repositorio.

## Limitaciones y advertencias

- Ninguno de los tres modelos ha sido validado en bucle cerrado sobre robot real; el error de acción offline y la reproducción de observaciones grabadas no sustituyen la tasa de éxito real.
- Los resultados offline de WAM y π0.5 proceden de conjuntos y condiciones distintas (19 trayectorias de test frente a 20 de validación) y no son directamente comparables.
- Las estadísticas de normalización, la representación de rotación y el relleno dimensional difieren entre modelos y no son intercambiables; mezclarlas produce resultados incorrectos.
- El repositorio solo devuelve objetivos de acción; no incluye controlador ni driver para el brazo. Antes de ejecutar hay que alinear unidades, sistema de referencia, TCP y temporización del cliente de control con la interfaz de captura.
- El agrupamiento de trayectorias en bloques de cinco no garantiza independencia física de escenas ni de sesiones de captura.
- Las configuraciones de entrenamiento en `provenance/` contienen rutas de servidor originales y no deben usarse como rutas de arranque en máquinas nuevas.
- Los pesos heredan los términos de licencia de los modelos preentrenados de origen; Apache 2.0 en el repositorio no modifica dichos términos.
- No hay datos publicados de sesgos, tasas de alucinación ni comportamiento fuera de la distribución del dataset de pick-and-place.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xumengkui/wam_posttraining_pickplace
- Dataset de entrenamiento: https://huggingface.co/datasets/Jiacheng0603/HighTorque-Cube-to-Plate-EE8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
