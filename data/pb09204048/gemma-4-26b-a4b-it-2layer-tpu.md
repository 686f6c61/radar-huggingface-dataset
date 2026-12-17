# pb09204048/gemma-4-26B-A4B-it-2layer-TPU

## Resumen

`pb09204048/gemma-4-26B-A4B-it-2layer-TPU` es un checkpoint derivado, no oficial, del modelo `google/gemma-4-26B-A4B-it`. Lo publica el usuario `pb09204048` con una única finalidad declarada: servir como fixture para pruebas de integración de software (pipeline de CI) sobre aceleradores TPU. No es un modelo entrenado ni ajustado: es una copia del modelo base a la que se le han eliminado capas del decodificador.

La transformación reduce la profundidad del decodificador de 26 capas a 2, mapeando los IDs de decodificador originales `[0, 5]` a `[0, 1]`. Se han actualizado la profundidad, los esquemas de capas y los nombres de tensores, y se han omitido las capas auxiliares de predicción del siguiente token. Los tensores retenidos conservan sus valores, anchuras, expertos y formatos de almacenamiento originales.

Su relevancia es exclusivamente de ingeniería: permite validar cargadores, sharding, rutas de cuantización y flujos de despliegue con un repositorio de 5,9 GB en lugar del modelo completo, que sería mucho mayor. El propio autor advierte de que el modelo produce salidas pobres y no debe usarse para evaluar calidad de inferencia ni como modelo desplegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana deslizante y atención global, con expertos enrutados (MoE); decodificador reducido a 2 capas |
| Parametros totales | 2.953.603.122 (metadatos del Hub para el checkpoint reducido) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors en su formato original) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (términos upstream en el fichero LICENSE del repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer con mezcla de expertos (MoE) que combina atención de ventana deslizante y atención global, con expertos enrutados por capa. El checkpoint aquí publicado no añade entrenamiento: es una poda estructural del decodificador. Concretamente, se seleccionan las capas con IDs de decodificador `[0, 5]` del modelo original y se renumeran como `[0, 1]` en base cero, actualizando la profundidad declarada, los esquemas de capas y los nombres de tensores. Las capas auxiliares de predicción del siguiente token se eliminan.

Los tensores que se conservan mantienen exactamente sus valores, anchuras, número de expertos y formato de almacenamiento del modelo base. El repositorio incluye un fichero `selection.json` con la revisión fijada del modelo base, el mapeo de capas y los hashes SHA-256 de los tensores seleccionados, lo que permite reproducibilidad en CI. Al eliminar capas intermedias se rompe el cómputo entrenado, de modo que la salida del modelo carece de coherencia lingüística útil; su función es verificar que un runtime carga, ejecuta y sirve correctamente una arquitectura Gemma 4 MoE truncada.

## Capacidades

- Carga y ejecución de un checkpoint Gemma 4 MoE de profundidad reducida en runtimes compatibles, como prueba de integración.
- Validación de pipelines de sharding, conversión de formato y cuantización sobre pesos de ancho completo.
- Verificación de rutas de despliegue (servidores de inferencia, exportación a otros formatos) sin necesidad de descargar el modelo completo.
- Comprobación de reproducibilidad mediante revisión fijada y hashes SHA-256 en `selection.json`.
- No dispone de capacidades generativas fiables: el autor indica explícitamente que la salida es pobre.
- Soporte de tool calling, agentes, razonamiento multi-paso o multilingüismo: no disponible en este checkpoint.

## Casos de uso

- Pruebas de integración en CI: fijar la revisión del snapshot y ejecutar un forward pass para comprobar que el runtime carga correctamente la arquitectura Gemma 4 MoE con 2 capas antes de desplegar el modelo completo.
- Validación de cargadores y parsers de safetensors: comprobar que la herramienta lee correctamente los nombres de tensores renumerados y los esquemas de capas actualizados.
- Pruebas de sharding y distribución: verificar que el pipeline reparte los tensores entre dispositivos sin errores de forma o de dtype, con un repo de 5,9 GB en lugar del tamaño completo.
- Validación de rutas de cuantización: pasar los pesos por un pipeline de conversión (por ejemplo, a formatos de menor precisión) y comprobar que el proceso completa sin fallos.
- Pruebas de memoria y planificación de aceleradores: medir el consumo de VRAM/HBM y el tiempo de carga de un checkpoint de este tamaño en la GPU o TPU objetivo.
- Verificación de compatibilidad de despliegue: arrancar un servidor de inferencia con el checkpoint truncado para validar configuración, endpoints y health checks antes de sustituirlo por el modelo real.
- Reproducción de fallos: disponer de un fixture pequeño y determinista para depurar errores de carga o de ejecución reportados en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte además de que el checkpoint no debe usarse para comparaciones de calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2.953.603.122 parámetros en safetensors (repo de 5,9 GB), la carga en precisión original requiere del orden de 6 GB de memoria para los pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits o 4 bits el requisito bajaría aproximadamente a la mitad o a un cuarto, aunque no se publican cifras verificadas.
- GPU recomendadas: no disponible. El autor indica que se compruebe la memoria del acelerador y el soporte del modelo original y de la precisión antes de ejecutar.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-12 GB o más en precisión original, y en tarjetas de 6-8 GB con cuantización, si bien es una estimación y no un dato publicado.
- Opciones de despliegue: cualquier runtime compatible con Gemma 4 y safetensors; el autor señala que la subida por sí sola no establece compatibilidad de entrenamiento ni de servicio en TPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `pb09204048/gemma-4-26B-A4B-it-2layer-TPU` | 2.953.603.122 (checkpoint reducido) | no disponible | apache-2.0 | Copia no oficial de 2 capas para pruebas; salida degradada |
| `google/gemma-4-26B-A4B-it` | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base oficial; el checkpoint deriva de él |
| Otros checkpoints Gemma 4 truncados | no disponible | no disponible | no disponible | No se identifican alternativas comparables en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- Checkpoint no oficial: no lo publica Google y no cuenta con soporte del equipo original.
- Calidad de salida degradada: al eliminar capas se destruye el cómputo entrenado; el autor pide explícitamente no usarlo para comparar calidad de inferencia ni como modelo desplegado.
- Uso previsto restringido a pruebas de integración de software; no es apto para producción ni para tareas generativas reales.
- No se ha verificado compatibilidad de entrenamiento ni de servicio en TPU; la etiqueta `tpu` del repo no implica soporte efectivo.
- Licencia apache-2.0 declarada en el repo, pero los términos aplicables son los del modelo upstream, disponibles en el fichero LICENSE; conviene revisarlos antes de cualquier uso.
- El autor recomienda revisar los ficheros Python upstream antes de permitir ejecución de código remoto.
- Sesgos, riesgo de alucinación, cobertura idiomática y límites de contexto: no disponibles para este checkpoint, y en cualquier caso irrelevantes dado que la salida no es fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pb09204048/gemma-4-26B-A4B-it-2layer-TPU
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Revisión fijada del modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Fichero de selección y hashes: https://huggingface.co/pb09204048/gemma-4-26B-A4B-it-2layer-TPU/blob/main/selection.json
