# ssaanndd/dexjoco-x-gr00t-n17-base-7hand-faas-30k-seed1

## Resumen

`dexjoco-x-gr00t-n17-base-7hand-faas-30k-seed1` es un ajuste fino (fine-tuning) del modelo fundacional de robótica **NVIDIA GR00T-N1.7-3B**, publicado por el usuario `ssaanndd`. El modelo está especializado en manipulación diestra (*dexterous manipulation*) sobre el benchmark **DexJoCo-X**, con 7 manos diestras y 3 tareas que producen acciones de 32 dimensiones.

Se trata de un checkpoint de investigación de la variante "base" (ajuste fino estándar de GR00T-N1.7, sin la modificación SaND), entrenado durante 30 000 pasos acumulados desde el modelo base con un tamaño de lote global de 128. Se distribuye como el modelo completo (backbone más cabeza de acción) en formato safetensors, junto con las configuraciones de GR00T y las estadísticas de normalización usadas en entrenamiento.

Su relevancia es acotada: es un artefacto de experimentación reproducible (semilla 1) destinado a comparar recetas de ajuste fino sobre el mismo benchmark, no un modelo listo para producción. El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, y el propio autor indica que carece de resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de robotica fundacional GR00T-N1.7 (familia NVIDIA GR00T N1.7) con cabeza de accion (*action head*); arquitectura interna detallada no disponible |
| Parametros totales | 3.144.016.000 (~3,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; las cuantizaciones dependen del runtime GR00T (no documentadas aquí) |
| Idiomas soportados | no disponible (modelo de robotica; no idiomas naturales) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | safetensors (repositorio de 12,6 GB) |

Datos adicionales del Hub: pipeline `robotics`, modelo base `nvidia/GR00T-N1.7-3B`, creado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo parte de **NVIDIA GR00T-N1.7-3B**, un modelo fundacional para robótica con ~3,14 mil millones de parámetros de pesos. La ficha del autor no detalla la arquitectura interna (tipo de trasformer, mecanismos de atención, esquema de fusión visión-lenguaje-acción), por lo que se indica como no disponible. El checkpoint contiene el modelo completo: *backbone* más *action head*, con salida de acciones de 32 dimensiones.

El ajuste fino se realizó sobre **DexJoCo-X**, configurado con 7 manos diestras y 3 tareas. La receta es la misma que la del modelo `base-7hand-faas-30k` pero con semilla 1, con un total de 30 000 pasos acumulados desde GR00T-N1.7-3B y un tamaño de lote global de 128. El checkpoint publicado corresponde al paso final de su ejecución (`checkpoint-30000`). No se menciona en la ficha el número de tokens/transiciones de entrenamiento, la composición del dataset, ni el uso de RLHF, DPO u otros métodos de alineación. La convención de nombres `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}` distingue variantes `base` (ajuste fino estándar) de `sand` (con SaND, cuya cabeza de acción requiere código aún no publicado).

## Capacidades

- Control robótico de manipulación diestra multi-mano (7 manos) mediante predicción de acciones de 32 dimensiones.
- Ejecución de 3 tareas específicas del benchmark DexJoCo-X (tareas concretas no detalladas en la información disponible).
- Funcionamiento como *policy* de acción a partir de observaciones del entorno, según el esquema de GR00T N1.7.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles / no aplicables.
- Características especiales: no se reportan (sin *thinking mode*, audio ni visión general más allá de lo que herede de GR00T-N1.7-3B).

## Casos de uso

- Reproducción de experimentos: como checkpoint semilla 1 de la receta `base-7hand-faas-30k`, permite verificar la variabilidad entre semillas en el ajuste fino de GR00T-N1.7 sobre DexJoCo-X y comparar con la semilla correspondiente de `sand`.
- Línea base de referencia en investigación: sirve como punto de comparación "sin SaND" para cuantificar la mejora atribuida a la modificación SaND en el mismo benchmark y las mismas tareas.
- Evaluación de manipulación diestra multi-mano: puede cargarse en el entorno DexJoCo-X con 7 manos para medir tasas de éxito en las 3 tareas configuradas.
- Estudio de escalado del ajuste fino: al estar etiquetado con 30 000 pasos acumulados, permite analizar curvas de aprendizaje y saturación frente a checkpoints intermedios.
- Reutilización de las estadísticas de normalización: los directorios `processor/` y `experiment_cfg/` (redesplegados a rutas relativas) sirven para pipeline de datos y normalización de observaciones/acciones en nuevos entrenamientos con GR00T.
- Punto de partida para ajustes específicos de tarea: equipos con un robot de 7 manos diestras pueden partir de este checkpoint y ajustar a tareas propias, siempre que el espacio de acciones de 32-D encaje con su plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Como referencia basada en el tamaño de pesos (~3,14 mM parámetros, repositorio de 12,6 GB en safetensors), una carga en precisión completa (p. ej. fp32) rondaría los ~12,5 GB de pesos; en fp16/bf16, ~6,3 GB. Son estimaciones propias, no datos del autor.
- GPU recomendadas: no especificadas por el autor. Para inferencia en fp16 con el backbone de 3B se suele emplear al menos una GPU con ≥8–10 GB de VRAM, pero el cálculo exacto de la cabeza de acción y del procesador multimodal de GR00T no está documentado aquí.
- ¿Cabe en GPU de consumo? No confirmado; en fp16 sería viable en tarjetas de 12–16 GB o superiores si el pipeline de GR00T lo permite, pero la ficha no aporta datos verificados.
- Opciones de despliegue: las propias del ecosistema GR00T N1.7 (runtime de NVIDIA Isaac/GR00T); no se documentan vLLM, llama.cpp ni Ollama para este caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-x-gr00t-n17-base-7hand-faas-30k-seed1` | 3,14 mM | Acciones 32-D, 7 manos, 3 tareas DexJoCo-X | no disponible | NVIDIA Open Model License | Hugging Face (0 descargas) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3,14 mM | Manipulación robótica general (GR00T N1.7) | no disponible aquí | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| Variante `sand` de la misma receta | 3,14 mM (misma base) | Acciones 32-D, 7 manos | no disponible | NVIDIA Open Model License | Requiere código SaND (pendiente) |

La información disponible no incluye resultados numéricos ni otros modelos de manipulación diestra comparables, por lo que la tabla se limita a los familiares directos.

## Limitaciones y advertencias

- Es un experimento de investigación semilla 1, sin métricas publicadas; no hay evidencia de rendimiento ni de robustez general.
- Especialización estrecha: el modelo está ajustado a 3 tareas y 7 manos específicas de DexJoCo-X; su transferencia a robots o tareas distintas no está demostrada.
- La variable "base" indica ausencia de la modificación SaND, que el autor posiciona como distribución experimental paralela; conviene no confundir ambos checkpoints.
- Las variantes SaND requieren código de cabeza de acción pendiente de publicación, lo que puede impedir la reproducción de las comparaciones.
- Riesgo de alucinación / fuera de distribución: en modelos de política robótica se traduce en acciones erróneas o inseguras; no hay evaluaciones de seguridad reportadas.
- Sesgos: no disponibles en la información; cualquier sesgo del modelo base GR00T-N1.7-3B se hereda.
- Licencia: NVIDIA Open Model License impone condiciones adicionales a una licencia open source estándar (términos de uso comerciales, atribución y posibles restricciones adicionales); es necesario leerla antes de un uso comercial.
- Idiomas: no aplica; no hay soporte de texto multilingüe documentado.
- Configuraciones `experiment_cfg/` y `processor/` han sido reescritas con rutas relativas; el autor advierte que deben reproducirse en el entorno correcto.
- La ficha original no aporta información sobre contexto, cuantizaciones ni hardware; todo despliegue exige planificación de VRAM por parte del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-7hand-faas-30k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
