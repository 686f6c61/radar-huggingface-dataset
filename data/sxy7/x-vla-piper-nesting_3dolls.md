# SXY7/X-VLA-Piper-nesting_3dolls

## Resumen

X-VLA Piper: nesting_3dolls es un ajuste fino completo (full-parameter fine-tuning) del modelo base 2toINF/X-VLA-Pt, un modelo de vision-lenguaje-accion (VLA) orientado a robótica. Lo publica el usuario SXY7 en Hugging Face y está especializado en una tarea concreta de manipulación robótica: el encajado o anidado de tres muñecas (nesting de 3 dolls) sobre un brazo Piper. No es un modelo de lenguaje general, sino una política de control que traduce observaciones visuales y propioceptivas en acciones de articulaciones y pinza.

El repositorio contiene 18 checkpoints completos de entrenamiento, desde el paso 30000 hasta el 200000, cada uno de aproximadamente 10,56 GB en pesos safetensors. El tamaño total del repositorio es de 190 GB. Cada checkpoint incluye configuración de modelo, procesador y tokenizador, un manifiesto de tarea (piper_manifest.json) con estadísticas de normalización y metadatos del dataset, y el estado de entrenamiento (training_state.pt) con el estado de AdamW, el paso, el RNG y los argumentos de entrenamiento.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación reproducido y verificado, no de un modelo de propósito general. Su interés radica en la trazabilidad de los checkpoints y en servir como referencia para quien quiera reproducir o continuar el entrenamiento de una política VLA sobre el hardware Piper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en el modelo X-VLA; detalles internos no disponibles |
| Parametros totales | no disponible (pesos de ~10,56 GB por checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors), mas training_state.pt y ficheros de configuracion |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos sobre 2toINF/X-VLA-Pt. La integración requiere el código X-VLA en el commit `6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2`, Transformers 4.51.3 y la configuración guardada con `action_mode=auto`, `real_action_dim=7` y `max_action_dim=20`. Se carga mediante las clases XVLA y XVLAProcessor de esa misma fuente. La arquitectura interna (tipo de transformer, mecanismo de atención, composición del dataset de entrenamiento) no se detalla en la información disponible.

El contrato de entrada y salida está bien definido: dos vistas RGB (cámara superior y muñeca derecha) a 224x224, con la tercera vista del modelo enmascarada; siete valores medidos de articulaciones y pinza como propiocepción; y treinta acciones absolutas predichas de siete dimensiones (articulaciones y pinza). El entrenamiento se realizó con AdamW y el estado se conserva por checkpoint. El entrenador de recuperación no preservó un cursor exacto del dataset iterable, lo que conviene tener en cuenta para reanudar el entrenamiento de forma determinista. La verificación incluye registros SHA256 por checkpoint y un fichero complete.json que solo se publica tras validar tamaño y hash de todos los ficheros.

## Capacidades

- Predicción de acciones robóticas de siete dimensiones (seis articulaciones más pinza) a partir de observaciones visuales y propioceptivas.
- Procesamiento de dos vistas RGB simultáneas a 224x224 (superior y muñeca derecha).
- Uso de propiocepción medida (siete valores de articulaciones y pinza) como entrada.
- Generación de secuencias de treinta acciones absolutas por inferencia.
- Ejecución de una tarea de manipulación específica: encajado de tres muñecas sobre brazo Piper.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento; se trata de una política VLA de tarea única.

## Casos de uso

- Reproducción de experimentos de manipulación: cargar cualquiera de los 18 checkpoints con XVLA y XVLAProcessor para replicar la tarea de nesting de tres muñecas y comparar el comportamiento entre pasos de entrenamiento.
- Análisis de curvas de entrenamiento: al conservar checkpoints cada 10000 pasos (salvo el salto inicial de 30000 a 40000), permite estudiar la evolución de la política y detectar sobreajuste o inestabilidad.
- Reanudación de entrenamiento: training_state.pt incluye el estado de AdamW, el paso y el RNG, lo que facilita continuar el ajuste fino desde un checkpoint concreto, teniendo en cuenta la advertencia sobre el cursor del dataset.
- Punto de partida para ajustes en tareas similares: sirve como inicialización para nuevas tareas de encajado o manipulación fina sobre el mismo brazo Piper y la misma configuración de cámaras.
- Validación de pipelines de robótica: útil para probar la integración de X-VLA con un controlador de brazo Piper en simulación o en banco de pruebas antes de desplegar otras políticas.
- Auditoría de artefactos de entrenamiento: los registros SHA256 y los ficheros de verificación permiten comprobar la integridad de los pesos antes de usarlos en experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; cada checkpoint pesa unos 10,56 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria más el overhead del procesador y de las activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, una GPU con 24 GB o más (por ejemplo, RTX 4090, A100, H100) es un punto de partida razonable, aunque no está confirmado por el autor.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 24 GB o más, pero no hay confirmación oficial.
- Opciones de despliegue: carga mediante XVLA y XVLAProcessor con el commit indicado y Transformers 4.51.3; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para una política VLA de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-VLA Piper: nesting_3dolls | VLA ajustado para tarea Piper | no disponible | no disponible | no disponible | Hugging Face (SXY7) |
| 2toINF/X-VLA-Pt | VLA base | no disponible | no disponible | no disponible | Hugging Face |
| Otras políticas VLA (p. ej. OpenVLA, RT-2) | VLA generalistas | no disponible en esta ficha | no disponible | varía | varía |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: entrenado específicamente para el encajado de tres muñecas con brazo Piper; no es un modelo de propósito general ni un chatbot.
- Dependencia estricta de la configuración: requiere el commit exacto de X-VLA, Transformers 4.51.3 y los parámetros `action_mode=auto`, `real_action_dim=7` y `max_action_dim=20`; usar otra versión puede romper la carga o alterar el comportamiento.
- Normalización crítica: deben preservarse las estadísticas de normalización y el `domain_id` de piper_manifest.json; ignorarlas invalida las predicciones.
- Entrenamiento no determinista al reanudar: el entrenador de recuperación no conservó el cursor exacto del dataset iterable.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser una política de control, el riesgo se traduce en acciones incorrectas más que en texto inventado.
- Idiomas y contexto: no documentados; no aplica el uso conversacional.
- Repositorio de gran tamaño (190 GB): la descarga completa es costosa; conviene descargar solo el checkpoint necesario.
- Ficheros en verificación: algunos archivos pueden aparecer mientras se suben; solo complete.json garantiza la validación completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SXY7/X-VLA-Piper-nesting_3dolls
- Modelo base: https://huggingface.co/2toINF/X-VLA-Pt
- Checkpoint 200000: https://huggingface.co/SXY7/X-VLA-Piper-nesting_3dolls/tree/main/checkpoint-200000
- Repositorio X-VLA (commit de referencia): `6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2` (no se proporciona URL en la información disponible)
