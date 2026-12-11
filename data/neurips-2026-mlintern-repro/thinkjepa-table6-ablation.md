# Neurips-2026-MLIntern-Repro/thinkjepa-table6-ablation

## Resumen

ThinkJEPA Table 6 layer-ablation es un paquete de reproducción publicado en Hugging Face por el usuario Neurips-2026-MLIntern-Repro, no un modelo entrenado listo para usar. Su objetivo es replicar el experimento de ablación de capas de la Tabla 6 del artículo "ThinkJEPA: Empowering Latent World Models with Large Vision-Language Reasoning Model" (arXiv:2603.22281, NeurIPS 2026), que estudia cómo seleccionar las capas de un VLM para alimentar un modelo del mundo latente.

El paquete contiene parches en tiempo de ejecución y un runbook para lanzar el código original de los autores (commit `1f12d8c9e397a93ec6570ddc760d8a7e5eedddf9`) sobre su caché de características `iso` posterior a la corrección de fuga de datos. La afirmación bajo prueba es que la pirámide de capas del VLM (variante `all`, 8 capas) alcanza un ADE de ~0,061, mientras que las variantes de última capa (`last`, capa 27) y capa intermedia (`mid12`, capa 12) se quedan en ~0,128, sin mejora frente a un predictor sin VLM.

El interés es metodológico: el paquete declara explícitamente sus desviaciones respecto al artículo (25 épocas en lugar de 200, selección de checkpoint sobre un split de validación derivado del train en lugar del test, caché post-fix y definición de "capa intermedia" como capa 12). No se trata de un modelo de lenguaje ni de visión desplegable, sino de un artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de reproducción de un experimento de ablación sobre ThinkJEPA, un modelo del mundo latente con VLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene scripts Python: `thinker_train_arm.py`, `make_val_split.py`, `apply_patch.py` y `COMMANDS.md`) |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura propia: orquesta el entrenamiento del código de los autores de ThinkJEPA, que combina un modelo del mundo latente con un VLM de razonamiento visual-lingüístico de gran tamaño. El paquete aplica un parche en tiempo de ejecución que corta las capas cacheadas del VLM (`vlm_old`, `vlm_new`, máscaras y `layers`) según la variante seleccionada mediante la variable de entorno `THINKJEPA_ARM`. Las cuatro variantes son `none` (control sin VLM), `last` (capa 27), `mid12` (capa 12) y `all` (8 capas).

El entrenamiento se realiza sobre la caché de características `iso` publicada por los autores tras su corrección de fuga de datos del 19 de julio de 2026. El paquete incluye un script para generar un split train/validación 90/10 disjunto por grupo con semilla 20261210, que sustituye la selección de checkpoint sobre el test set del release original. Se declaran cinco desviaciones respecto al artículo: épocas reducidas (25 frente a 200), selección de checkpoint sobre validación derivada del train, caché post-fix, definición de capa intermedia como capa 12 y uso de una única semilla (42). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reproducción del experimento de ablación de capas de la Tabla 6 de ThinkJEPA con cuatro variantes controladas.
- Ejecución del código original de los autores sin modificarlo, mediante parche en tiempo de ejecución.
- Generación de un split train/validación disjunto por grupo para evitar selección de checkpoint sobre el test set.
- Parche idempotente para permitir sobrescribir `TRAIN_PY` desde el entorno.
- Runbook completo que cubre configuración, split, perfilado, entrenamiento de las cuatro variantes y puntuación en test.
- Soporte para evaluar el ordenamiento de resultados (ADE relativo entre variantes) en lugar de los valores decimales absolutos.
- No incluye capacidades de generación de texto, visión, tool calling ni agentes: es un artefacto de investigación.

## Casos de uso

- Verificación de resultados publicados: un equipo que quiera comprobar si el ordenamiento de la Tabla 6 de ThinkJEPA se mantiene tras la corrección de fuga de datos puede lanzar las cuatro variantes con este paquete y comparar el ADE relativo entre `none`, `last`, `mid12` y `all`.
- Auditoría de reproducibilidad: el runbook y las desviaciones declaradas permiten a revisores evaluar qué parte del resultado original depende de decisiones metodológicas (selección de checkpoint, número de épocas, definición de capa intermedia).
- Estudio de selección de capas en VLMs: investigadores que trabajen en cómo extraer características de un VLM para modelos del mundo latente pueden usar el paquete como base para comparar capas 12, 27 y la pirámide de 8 capas.
- Docencia y formación: el paquete sirve como ejemplo práctico de reproducción con presupuesto limitado, mostrando cómo escalar épocas y cómo sustituir la selección sobre test por validación.
- Desarrollo de infraestructura de evaluación: el script `make_val_split.py` y el parche de `TRAIN_PY` pueden reutilizarse en otros experimentos que necesiten splits disjuntos por grupo y overrides de entorno.
- Depuración de ejecuciones fallidas: el repositorio incluye un enlace de depuración en Hugging Face Chat orientado a diagnosticar logs de ejecuciones del propio paquete.

## Benchmarks y rendimiento

El paquete no publica resultados de benchmarks propios. La model card cita como referencia los valores del artículo que se pretende reproducir:

| Variante | ADE reportado en el artículo (referencia) |
|---|---|
| `all` (8 capas) | ~0,061 |
| `last` (capa 27) | ~0,128 |
| `mid12` (capa 12) | ~0,128 |
| `none` (sin VLM) | ~0,128 |

Estos valores son los del artículo original, no resultados del paquete de reproducción. No se han publicado resultados de benchmarks del paquete en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no es un modelo desplegable).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; el paquete se ejecuta como scripts de entrenamiento sobre la caché de características.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros paquetes de reproducción comparables de la Tabla 6 de ThinkJEPA ni alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo entrenado ni desplegable: es un paquete de scripts y parches para reproducir un experimento.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y a los autores del código original.
- Épocas reducidas (25 frente a 200): los resultados pueden no converger a los valores del artículo.
- Selección de checkpoint sobre validación derivada del train, no sobre test: los números no son directamente comparables con los del artículo.
- Caché post-fix: el paquete prueba el ordenamiento, no los decimales absolutos.
- Definición de "capa intermedia" como capa 12, que el artículo no especifica.
- Una sola semilla (42): no hay estimación de varianza entre ejecuciones.
- Dependencia del código y la caché de terceros (`haichaozhang/cache`), lo que introduce riesgo de cambios externos.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.
- Riesgo de alucinación y sesgos: no aplicable al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/thinkjepa-table6-ablation
- Artículo ThinkJEPA: https://arxiv.org/abs/2603.22281
- Caché de características `iso`: https://huggingface.co/datasets/haichaozhang/cache
- Hugging Face Chat (modo ML Intern): https://hf.co/chat?mode=ml-intern
