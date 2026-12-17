# pb09204048/gemma-4-31B-it-2layer-TPU

## Resumen

`pb09204048/gemma-4-31B-it-2layer-TPU` es un checkpoint no oficial derivado de `google/gemma-4-31B-it`, publicado por el usuario `pb09204048` con fines de pruebas de integración de software. Se trata de una copia con la profundidad reducida a 2 capas: los decodificadores originales con identificadores [0, 5] se remapean en orden a [0, 1] (numeración base cero), actualizando la profundidad del decodificador, los esquemas de capas y los nombres de los tensores. Las capas auxiliares de predicción del siguiente token se han omitido.

El modelo conserva los tensores originales con sus valores, anchuras, expertos y formatos de almacenamiento intactos, pero al eliminar capas se destruye la computación entrenada, por lo que el autor advierte explícitamente de que la salida será pobre y de que no debe usarse para comparativas de calidad de inferencia ni como modelo desplegado. Su interés es exclusivamente técnico: permite validar runtimes, pipelines de CI y flujos de carga de pesos con la arquitectura Gemma 4 a un coste de memoria muy inferior.

El repositorio ocupa 6,0 GB y declara 2.998.004.018 parámetros en los metadatos del Hub, lo que corresponde a los pesos retenidos de las dos capas seleccionadas más los componentes de embedding y salida de un modelo base de 31B. La licencia declarada es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención de ventana deslizante y atención global, capas feed-forward densas (según model card); profundidad reducida a 2 capas |
| Parametros totales | 2.998.004.018 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión original, sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-31B-it (revisión 842da3794eaa0b77d5f08bae87a17459d91ff475) |
| Tamano del repositorio | 6,0 GB |
| Mapeo de capas | Decoder IDs [0, 5] → [0, 1] (base cero) |
| Capas auxiliares | Omitidas (next-token prediction auxiliares) |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/gemma-4-31B-it`, un modelo decoder-only de la familia Gemma 4 con atención híbrida (ventana deslizante y global) y capas feed-forward densas. La modificación aplicada consiste en seleccionar únicamente dos capas del decodificador original (IDs 0 y 5) y remapearlas a las posiciones 0 y 1, ajustando la profundidad declarada, los esquemas de capas y los nombres de tensores. Los tensores retenidos mantienen sus valores, anchuras, configuración de expertos y formatos de almacenamiento originales; las capas auxiliares de predicción del siguiente token se han eliminado.

No se ha realizado ningún entrenamiento adicional ni ajuste fino: el modelo es una poda estructural de un checkpoint ya entrenado. El autor indica que el fichero `selection.json` del repositorio contiene la revisión fijada, el mapeo de capas y los hashes SHA-256 de los tensores seleccionados. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Carga de pesos y validación de arquitectura: el checkpoint permite comprobar que un runtime interpreta correctamente la configuración de Gemma 4 con profundidad reducida, nombres de tensores remapeados y formatos safetensors.
- Pruebas de integración en CI: sirve para verificar pipelines de descarga, carga y ejecución de un snapshot fijado por revisión.
- Verificación de soporte de precisión y memoria: al ser pesos de anchura completa, permite medir el consumo de memoria del runtime con la configuración original del modelo base.
- No se debe esperar calidad generativa: el autor advierte de que omitir capas destruye la computación entrenada y que la salida será pobre.
- No hay información disponible sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales (thinking, visión, audio) en este checkpoint.
- El nombre del repositorio incluye "TPU", pero el autor aclara que la subida por sí sola no establece compatibilidad de entrenamiento ni de servicio en TPU.

## Casos de uso

- Pruebas de integración de runtimes: cargar el snapshot en un runtime compatible (por ejemplo, transformers con la configuración de Gemma 4) para validar que el parser de configuración acepta una profundidad de 2 capas y el remapeo de nombres de tensores.
- Validación de pipelines de CI: fijar la revisión del snapshot y ejecutar un test de humo que descargue los 6,0 GB, instancie el modelo y genere un token, verificando que el flujo de descarga y carga no se rompe.
- Verificación de memoria de acelerador: al conservar pesos de anchura completa, permite medir el pico de VRAM o HBM necesario para cargar el modelo base antes de pasar al checkpoint completo de 31B.
- Comprobación de compatibilidad de formatos: validar que el runtime lee correctamente safetensors con los tensores retenidos y detecta la ausencia de las capas auxiliares omitidas.
- Desarrollo de herramientas de poda y remapeo: usar `selection.json` como referencia para reproducir el mapeo [0, 5] → [0, 1] y comparar hashes SHA-256 en herramientas propias de manipulación de checkpoints.
- Pruebas de regresión de cuantización: aplicar cuantización sobre los pesos retenidos para comprobar que las herramientas de cuantización manejan correctamente un modelo con profundidad reducida y nombres de tensor no estándar.
- Banco de pruebas de latencia de carga: medir tiempos de carga en disco y en memoria de un snapshot de 6,0 GB como referencia para planificar el despliegue del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no debe usarse para comparativas de calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 2.998.004.018 parámetros en precisión original, la carga completa en bf16 requeriría aproximadamente 6 GB solo para pesos, más el estado de activaciones y el contexto; el autor recomienda comprobar la memoria del acelerador y el soporte de la precisión original antes de ejecutar.
- GPU recomendadas: no disponible. El autor no especifica GPU concretas; el nombre del repositorio menciona TPU, pero se aclara que la subida no establece compatibilidad de servicio en TPU.
- Cabe en GPU de consumo: no disponible. El tamaño de 6,0 GB en disco sugiere que podría cargarse en GPUs de consumo con 8 GB o más en bf16, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: no disponible. El autor indica descargar el snapshot completo con la CLI de Hugging Face y apuntar un runtime compatible al directorio; no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pb09204048/gemma-4-31B-it-2layer-TPU | 2.998.004.018 (metadatos) | no disponible | Apache 2.0 | Checkpoint de prueba con 2 capas; salida pobre por diseño |
| google/gemma-4-31B-it | no disponible en la información | no disponible | no disponible en la información | Modelo base oficial del que deriva el checkpoint |
| Otros checkpoints reducidos de Gemma 4 | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- Calidad generativa destruida: al omitir capas se elimina la computación entrenada; el autor advierte de que la salida será pobre y de que no debe usarse para comparativas de calidad ni como modelo desplegado.
- Checkpoint no oficial: no está publicado por Google ni validado por el equipo de Gemma; el crédito del modelo base corresponde a Google.
- Riesgo de alucinación: no evaluado; dado que la calidad es pobre por diseño, la probabilidad de salidas incoherentes es alta.
- Restricciones de licencia: la licencia declarada es Apache 2.0, con los términos del upstream en el fichero LICENSE del repositorio; conviene revisar los términos del modelo base antes de cualquier uso comercial.
- Código remoto: el autor recomienda revisar cualquier fichero Python del upstream antes de permitir la ejecución de código remoto.
- Compatibilidad TPU no establecida: el nombre del repositorio menciona TPU, pero el autor aclara que la subida no demuestra compatibilidad de entrenamiento ni de servicio en TPU.
- Idiomas y contexto: no disponibles; no se puede asumir el soporte multilingüe ni la ventana de contexto del modelo base en este checkpoint.
- Uso en producción: desaconsejado explícitamente por el autor; su finalidad es exclusivamente testing de integración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pb09204048/gemma-4-31B-it-2layer-TPU
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Revisión fijada del modelo base: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Fichero de selección de capas y hashes: https://huggingface.co/pb09204048/gemma-4-31B-it-2layer-TPU/blob/main/selection.json
