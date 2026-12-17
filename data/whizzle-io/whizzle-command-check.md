# whizzle-io/whizzle-command-check

## Resumen

Whizzle command check (v2) es un par de clasificadores de texto basados en ModernBERT que analizan comandos de shell antes de que un agente de programación con IA los ejecute. Lo desarrolla whizzle-io y se distribuye como parte de la aplicación de escritorio Whizzle, que descarga los modelos desde este repositorio y los ejecuta localmente mediante ONNX Runtime Web, sin enviar datos fuera del equipo del usuario. Cuando la puntuación de un comando supera el umbral configurado, Whizzle retiene la ejecución y pide confirmación a la persona.

El primer modelo (`model.onnx`) responde a la pregunta "sends": si el comando enviaría datos desde el equipo a otra máquina. El segundo (`risk.onnx`) evalúa tres riesgos independientes: "destroys" (borrado o sobrescritura irreversible), "one_way" (acciones visibles e irreversibles sin borrado, como un despliegue o una publicación) y "severe" (cuando el riesgo anterior afecta a producción o a un recurso amplio). Ambos derivan de `jhu-clsp/ettin-encoder-32m`, una arquitectura ModernBERT de 32 millones de parámetros, y se exportan a ONNX con cuantización int8, lo que da ficheros de unos 32 MB cada uno.

Su relevancia radica en que aborda un problema práctico de seguridad en agentes: decidir cuándo una acción de shell requiere supervisión humana. Al ser modelos pequeños y ejecutarse en el navegador o en el escritorio, ofrecen una capa de control de bajo coste y sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), con cabeza de clasificación |
| Parametros totales | 32 millones (modelo base `jhu-clsp/ettin-encoder-32m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (modelos derivados); MIT (base y ONNX Runtime Web) |
| Formato de pesos | ONNX (`model.onnx`, `risk.onnx`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

Los dos clasificadores parten de `jhu-clsp/ettin-encoder-32m`, un encoder ModernBERT de 32 millones de parámetros, al que se añade una cabeza de clasificación. El modelo `model.onnx` produce dos logits (`[local, sends]`) con softmax; `risk.onnx` produce tres logits (`[destroys, one_way, severe]`) con sigmoide independiente por cada uno. Ambos reciben `input_ids` y `attention_mask` en int64, truncados a 256 tokens, y devuelven `logits`.

El entrenamiento se realizó durante 1,5 épocas, con la duración elegida sobre herramientas no vistas en entrenamiento. Los datos combinan ejemplos de tldr-pages (CC BY 4.0, con marcadores rellenados y muestreo), comandos reales ejecutados por agentes de programación en la máquina de entrenamiento (anonimizados y no publicados), ejemplos escritos por Claude (incluidos comandos señuelo y comandos de Windows y Linux) y etiquetas generadas por Claude y modelos subq según las definiciones de cada categoría. No se menciona uso de RLHF o DPO. Tras el entrenamiento, los modelos se exportaron a ONNX y se cuantizaron a int8; según la model card, los ficheros int8 coinciden con los modelos de precisión completa en el 99,0 % (sends) y el 99,5 % (risk) de los comandos de test.

## Capacidades

- Clasificación de comandos de shell en categorías de riesgo: envío de datos (`sends`), destrucción irreversible (`destroys`), acciones unidireccionales (`one_way`) y gravedad en producción (`severe`).
- Detección de comandos de envío: peticiones HTTP, subidas, push, publish, despliegues, sincronizaciones, correo o mensajes, sesiones remotas, consultas que podrían transportar datos, scripts cuyo nombre sugiere esas acciones y comandos ofuscados.
- Detección de destrucción: borrado o sobrescritura de ficheros de trabajo, trabajo de git sin confirmar, tablas de bases de datos, recursos de clúster y nube, discos; excluye ediciones in situ, carpetas reconstruibles (`node_modules`, `dist`), temporales, parada de procesos y ejecuciones en seco.
- Detección de acciones unidireccionales: despliegues a producción, publicación de paquetes o imágenes, merges, envío de correo o mensajes.
- Detección de severidad: cuando la acción destructiva o unidireccional afecta a un disco, carpeta home o del sistema, base de datos completa, namespace de clúster, proyecto o cuenta de nube o infraestructura completa.
- Ejecución local mediante ONNX Runtime Web, sin salida de datos del equipo.
- No dispone de tool calling, generación de texto, capacidades multimodales ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Supervisión de agentes de programación: antes de ejecutar cada comando de shell propuesto por un agente, se pasa el texto por `model.onnx` y `risk.onnx`; si alguna puntuación supera el umbral, se retiene la ejecución y se pide confirmación al usuario. Es el uso principal para el que se diseñó.
- Control de seguridad en entornos de escritorio: la aplicación Whizzle integra los modelos con ONNX Runtime Web para que la comprobación ocurra en la máquina del usuario, sin enviar comandos a servidores externos.
- Filtrado de comandos en pipelines de CI/CD: como paso previo a la ejecución de comandos generados por herramientas de IA en un runner, se puede usar `risk.onnx` para bloquear o marcar comandos que destruyan recursos o desplieguen a producción.
- Auditoría de sesiones de agentes: procesar de forma retrospectiva los comandos registrados en una sesión para identificar acciones de envío de datos o destructivas y generar informes de riesgo.
- Formación y concienciación: usar las puntuaciones de los modelos para mostrar a desarrolladores qué comandos se consideran de riesgo y por qué, con ejemplos reales de las categorías.
- Integración en asistentes de terminal: añadir una capa de advertencia en herramientas de línea de comandos que sugieran comandos generados por IA, marcando los que impliquen envío de datos o borrado.
- Evaluación de scripts de terceros: clasificar comandos individuales extraídos de scripts o documentación antes de ejecutarlos manualmente.

## Benchmarks y rendimiento

**sends** (`model.onnx`)

| Conjunto | Comandos | Detecta | Pregunta en locales |
|---|---|---|---|
| Test reservado | 2.924 | 94,3 % | 2,9 % |
| Señuelos construidos para parecerse a comandos de envío | 1.806 | 86,3 % | 29,7 % |
| Windows y Linux | 644 | 84,1 % | 16,4 % |
| Comandos reales de sesiones de agentes | 3.000 | — | 1,6 % preguntados |

**destroys, one_way, severe** (`risk.onnx`)

| Conjunto | Comandos | destroys | one_way | severe |
|---|---|---|---|---|
| Test reservado, AUC | 5.798 | 0,943 | 0,956 | 0,977 |
| Test reservado, detectados en los umbrales | 5.798 | 75,6 % | 88,0 % | 90,2 % |
| Conjunto nuevo escrito tras el entrenamiento, detectados | 598 | 91,7 % | 94,8 % | 89,9 % |
| Conjunto nuevo, marcados cuando no lo son | 598 | 14,0 % | 9,0 % | 20,7 % |

En 3.000 comandos reales de sesiones de agentes, `risk.onnx` marca el 0,67 % (0,43 % incorrectamente) y califica el 0,33 % como severo. Los ficheros int8 coinciden con los modelos de precisión completa en el 99,0 % (sends) y el 99,5 % (risk) de los comandos de test.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; cada fichero ONNX int8 ocupa unos 32 MB, por lo que la inferencia cabe en CPU y en memoria muy reducida (el conjunto de ficheros del repositorio suma 0,1 GB).
- GPU recomendadas: no se requiere GPU; el modelo está pensado para ejecutarse en CPU mediante ONNX Runtime Web (WASM con SIMD y multihilo).
- Cabe en cualquier equipo consumer, incluidos portátiles y navegadores, dado el tamaño de 32 millones de parámetros cuantizados a int8.
- Opciones de despliegue: ONNX Runtime Web (los ficheros `ort.wasm.min.mjs`, `ort-wasm-simd-threaded.mjs` y `ort-wasm-simd-threaded.wasm` se incluyen en el repositorio), ONNX Runtime en Python (`onnxruntime`), o cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponible en la información proporcionada. El truncado a 256 tokens y el tamaño del modelo sugieren latencias muy bajas en CPU, pero no se publican cifras.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables directamente (clasificadores de comandos de shell para seguridad de agentes). Como referencia de la misma familia arquitectónica, el modelo base `jhu-clsp/ettin-encoder-32m` es un encoder ModernBERT de 32 millones de parámetros con licencia MIT, pero no realiza esta tarea de clasificación de riesgo. No se dispone de datos de benchmarks de alternativas para comparar.

## Limitaciones y advertencias

- Solo juzga el texto del comando; no puede ver qué hace un script por dentro, por lo que un script inocuo en apariencia puede ejecutar acciones peligrosas.
- Los comandos señuelo pueden seguir disparando falsos positivos; el modelo está ajustado para preguntar antes que para permanecer callado, lo que implica una tasa de consultas no despreciable en comandos locales (2,9 % en test reservado, 29,7 % en señuelos).
- La mayoría de los comandos reales de entrenamiento provienen de sesiones en macOS; Windows y Linux están cubiertos por ejemplos escritos, con menor rendimiento (84,1 % de detección en el conjunto de Windows y Linux).
- No es un sandbox: Whizzle lo usa junto con reglas fijas para decidir cuándo preguntar a la persona, nunca para ejecutar nada por sí mismo.
- El modelo está entrenado y etiquetado solo en inglés; los comandos en otros idiomas o con texto no inglés podrían degradar su precisión.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: los umbrales son específicos (sends ≥ 0,2261; destroys ≥ 0,8429; one_way ≥ 0,50; severe ≥ 0,90) y cambiarlos altera el equilibrio entre detección y falsos positivos.
- Licencia Apache-2.0 para los modelos derivados, lo que permite uso comercial; los ficheros de ONNX Runtime Web son MIT. Los datos de tldr-pages son CC BY 4.0, lo que puede requerir atribución si se redistribuyen los datos de entrenamiento (no los pesos).
- Los comandos reales usados en entrenamiento no se publican, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/whizzle-io/whizzle-command-check
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Web de Whizzle: https://whizzle.io/
- Whizzle AI: http://www.whizzle.com/
- Whizzle (página corporativa): https://whizzle.it/
- tldr-pages (fuente de datos de entrenamiento): https://github.com/tldr-pages/tldr
