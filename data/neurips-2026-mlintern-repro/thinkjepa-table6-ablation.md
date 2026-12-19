# Neurips-2026-MLIntern-Repro/thinkjepa-table6-ablation

## Resumen

`thinkjepa-table6-ablation` no es un modelo de lenguaje en sentido estricto, sino un paquete de reproducibilidad publicado en Hugging Face por la organizacion Neurips-2026-MLIntern-Repro. Contiene un parche de ejecucion y un runbook para reproducir la ablacion de seleccion de capas de la Tabla 6 del articulo "ThinkJEPA: Empowering Latent World Models with Large Vision-Language Reasoning Model" (arXiv:2603.22281, NeurIPS 2026), utilizando el codigo original de los autores en el commit `1f12d8c9e397a93ec6570ddc760d8a7e5eedddf9` y su cache de caracteristicas `iso` posterior a la correccion de fuga de datos.

El objeto de la reproduccion es verificar el ordenamiento de cuatro brazos de entrenamiento (`none`, `last`, `mid12`, `all`) en los que se varia que capas del VLM se inyectan en el predictor de un modelo del mundo latente. La afirmacion bajo test es que el piramide de todas las capas del VLM alcanza un ADE de aproximadamente 0,061, mientras que las variantes de ultima capa y capa intermedia se quedan en torno a 0,128, sin mejora frente a un predictor sin VLM. El paquete no incluye pesos entrenados ni un pipeline de inferencia estandar.

Su relevancia es metodologica: expone de forma explicita las desviaciones respecto al articulo (epocas reducidas, seleccion de checkpoint sobre validacion derivada de train, cache posterior al arreglo de fuga, definicion de capa intermedia como capa 12 y una sola semilla) y acota el alcance del test al ordenamiento de resultados, no a los valores decimales absolutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: paquete de reproducibilidad para un modelo del mundo latente con VLM (ThinkJEPA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | No aplica; el paquete contiene scripts Python y datos NPZ/HDF5 descargados aparte |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia, sino que instrumenta el codigo de los autores de ThinkJEPA. El mecanismo central es un parche en tiempo de ejecucion (`ablation/thinker_train_arm.py`) que recorta las capas del VLM almacenadas en cache (`vlm_old`, `vlm_new`, mascaras y el vector `layers`) segun el brazo seleccionado mediante la variable de entorno `THINKJEPA_ARM`. Los cuatro brazos son `none` (control sin VLM), `last` (capa 27), `mid12` (capa 12) y `all` (8 capas), entrenados con todo lo demas identico.

El flujo de datos se gestiona con `ablation/subset_download.py`, que descarga un subconjunto estratificado de episodios (por defecto 400 de entrenamiento, 100 de validacion y los 139 de test completos, unos 32 GB frente a los aproximadamente 109 GB del bundle completo) con semilla 20261210, verificando los ficheros NPZ y HDF5 antes del entrenamiento. Como alternativa a escala completa, `ablation/make_val_split.py` genera una particion 90/10 disjunta por grupo del manifiesto de entrenamiento. `ablation/apply_patch.py` aplica un parche idempotente de una linea para permitir sobrescribir `TRAIN_PY` desde el entorno.

Las desviaciones declaradas respecto al articulo son cinco: 25 epocas por defecto frente a 200; seleccion de checkpoint sobre una validacion derivada de train en lugar del conjunto de test; uso de la cache posterior a la correccion de fuga del 19 de julio de 2026; definicion de "capa intermedia" como capa 12, que el articulo no especifica; y una unica semilla (42), ya que el articulo no reporta repeticiones.

## Capacidades

- Ejecucion de la ablacion de seleccion de capas de la Tabla 6 de ThinkJEPA en cuatro brazos configurables por variable de entorno.
- Descarga y verificacion de subconjuntos reducidos del dataset de entrenamiento (NPZ y HDF5) con estratificacion y semilla fija.
- Generacion alternativa de particiones train/validacion disjuntas por grupo a escala completa.
- Parcheo idempotente del entrypoint de entrenamiento para permitir rutas configurables.
- Runbook completo (`ablation/COMMANDS.md`) con la secuencia setup, split, profile, cuatro brazos y scoring de test.
- No incluye pesos, tokenizador, pipeline de inferencia ni capacidades de generacion de texto, vision, tool calling o agentes.

## Casos de uso

- Verificacion independiente de resultados publicados: un equipo de revision reproduce el ordenamiento de ADE entre los cuatro brazos para comprobar si el piramide de todas las capas supera a las variantes de capa unica y al control sin VLM.
- Auditoria de fugas de datos en articulos de modelos del mundo: el paquete emplea explicitamente la cache `iso` posterior al arreglo del 19 de julio de 2026 y separa la seleccion de checkpoint de test, lo que sirve como plantilla de buenas practicas.
- Experimentos academicos con presupuesto limitado: el subconjunto de 400/100/139 episodios (unos 32 GB) permite completar las cuatro ramas en una sola GPU sin descargar el bundle de 109 GB.
- Desarrollo de metodologia de ablacion: el parche de recorte de capas en cache es reutilizable para estudiar que capas de un VLM aportan senal a un predictor latente en otras tareas.
- Formacion y docencia: el runbook y los scripts documentan de forma reproducible un flujo completo de descarga, particion, entrenamiento y evaluacion con desviaciones declaradas.
- Integracion en pipelines de CI de investigacion: los scripts son idempotentes y parametrizables por entorno (`THINKJEPA_ARM`, `TRAIN_PY`), lo que facilita lanzar las cuatro ramas de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente cita la afirmacion del articulo bajo test: el brazo `all` alcanza ADE de aproximadamente 0,061, mientras que `last`, `mid12` y el control sin VLM se situan en torno a 0,128. No se proporcionan resultados obtenidos por el paquete de reproduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el paquete no distribuye pesos ni pipeline de inferencia).
- VRAM estimada para entrenamiento: no disponible de forma explicita; la model card solo indica que el subconjunto reducido ocupa unos 32 GB en disco frente a unos 109 GB del bundle completo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; el flujo es un entrenamiento con scripts Python sobre el codigo de los autores en el commit `1f12d8c9e397a93ec6570ddc760d8a7e5eedddf9`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El paquete es un artefacto de reproducibilidad de un articulo concreto y no existen en la informacion proporcionada alternativas comparables de la misma categoria.

## Limitaciones y advertencias

- No es un modelo utilizable: no contiene pesos, tokenizador ni pipeline de inferencia; solo scripts y datos descargables.
- Licencia no disponible: no se especifica la licencia del paquete ni la del codigo y la cache de los autores, por lo que el uso comercial queda sin determinar.
- Epocas reducidas (25 frente a 200 en el articulo): los resultados no son directamente comparables en valores absolutos.
- Seleccion de checkpoint sobre validacion derivada de train, no sobre test, lo que puede alterar la comparacion con las cifras publicadas.
- Cache posterior a la correccion de fuga: el articulo v2 es anterior al arreglo del 19 de julio de 2026, por lo que solo se testea el ordenamiento de los brazos.
- "Capa intermedia" definida como capa 12 sin respaldo en el articulo, que no la especifica.
- Una unica semilla (42): no hay estimacion de varianza entre ejecuciones.
- Los enlaces de la model card apuntan a un asistente conversacional externo (ml-intern) con prompts predefinidos; no forman parte del artefacto reproducible.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no aplica, al no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/thinkjepa-table6-ablation
- Articulo: https://arxiv.org/abs/2603.22281
- Cache de caracteristicas: https://huggingface.co/datasets/haichaozhang/cache
- Asistente ml-intern (mencionado en la model card): https://hf.co/chat?mode=ml-intern
