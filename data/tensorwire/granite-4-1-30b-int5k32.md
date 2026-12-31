# tensorwire/granite-4.1-30b-int5k32

## Resumen

granite-4.1-30b-int5k32 es una cuantización a 5 bits del modelo ibm-granite/granite-4.1-30b, realizada por el proyecto Tensorwire. Se trata de un checkpoint de generación de texto derivado del modelo Granite 4.1 de 30.000 millones de parámetros de IBM, redistribuido en un formato propietario (int5k32) que solo puede cargar el motor de inferencia Tensorwire. El repositorio ocupa 21,22 GB y contiene 64 ficheros de capa más un skeleton con embeddings y cabeza de salida.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un formato estándar. Es una redistribución cuantizada pensada para reducir el peso en disco del Granite 4.1-30B manteniendo un esquema de bloques inspirado en Q5_K de llama.cpp, pero incompatible con transformers, vLLM y llama.cpp. Quien necesite ejecutar Granite 4.1-30B en infraestructura convencional debe usar el repositorio original de IBM.

No hay descargas ni likes registrados en el momento de la consulta, y la model card no aporta datos de entrenamiento, idiomas ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ibm-granite/granite-4.1-30b; el repositorio cuantizado no describe la arquitectura) |
| Parametros totales | no disponible (el ID indica 30b; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso, bloques de 32 con escala y minimo de 6 bits, factores FP16 por grupo de 256); embeddings y normas en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout Tensorwire (un fichero por capa, L00000 a L00063, mas skeleton.safetensors) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base ni su proceso de entrenamiento. Lo único que consta es que deriva de ibm-granite/granite-4.1-30b en la revisión `4fae6278f7132abf5e971f9de49ebbad09c54cce`, y que la cuantización se aplica a las capas lineales y a la cabeza de salida, dejando embeddings y normas en FP16.

El cambio técnico más relevante es el formato int5k32: cada fila de una matriz de pesos se divide en grupos de 256 pesos y cada grupo en 8 bloques de 32. Cada peso se almacena como entero de 5 bits, cada bloque lleva una escala y un mínimo de 6 bits, y cada grupo dos factores FP16. El resultado son 5,5 bits por peso. La estructura de bloques es la de Q5_K de llama.cpp, pero el orden de bytes es propio de Tensorwire. Además, el cuantizador absorbió tres constantes de `config.json` multiplicándolas en los pesos antes de cuantizar: `embedding_multiplier` (12) en el embedding, `residual_multiplier` (0,175) en cada `o_proj` y `down_proj`, y 1/`logits_scaling` (1/16) en la cabeza de salida. También separó en dos tensores la matriz compartida de embedding y cabeza de salida, y truncó de BF16 a FP16 los tensores que no se cuantizaron.

## Capacidades

- Generación de texto y conversación, según el pipeline declarado (`text-generation`) y el tag `conversational`.
- Plantilla de chat incluida sin modificar respecto al original (`chat_template.jinja`), lo que permite conversaciones multi-turno si el motor la aplica.
- Capacidades concretas de razonamiento, código, matemáticas, tool calling, agentes o visión: no disponibles en la información proporcionada; dependen del modelo base, no del repositorio cuantizado.
- Multilingüismo: no disponible.
- Carga restringida al motor Tensorwire; no es ejecutable con transformers ni vLLM con este layout.

## Casos de uso

- Despliegue en el motor Tensorwire: el único caso de uso directo y documentado. Requiere Tensorwire 1.0.3 o superior (las versiones 1.0.3 y anteriores no cargan este conjunto, según la model card) y se usaría para servir un Granite 4.1-30B cuantizado a 5 bits en ese runtime.
- Pruebas de cuantización y evaluación de pérdida de calidad: comparar las respuestas de este checkpoint frente al original de IBM permite medir el impacto de int5k32 en tareas concretas.
- Investigación sobre formatos de pesos: el layout de un fichero por capa más `chain-freeze.json` con tipo, origen y forma de cada tensor sirve para estudiar esquemas de particionado y carga por capas.
- Integración en pipelines con requisitos de huella en disco: 21,22 GB frente al tamaño del original en BF16, útil cuando el almacenamiento o la transferencia son la restricción principal y el runtime es Tensorwire.
- Verificación de integridad en distribución: el repositorio incluye `MANIFEST.md5`, empleable con `md5sum -c` para validar copias en espejos internos.
- Reempaquetado a otros formatos: al conservarse `config.json`, tokenizer y plantilla de chat sin cambios, el conjunto sirve como material de partida para reempaquetados propios, siempre que los pesos se reconviertan antes.
- Atención al cliente, generación de código en producción o agentes multi-paso: no se recomienda declarar estos casos con este repositorio sin validar primero el modelo base y sin soporte de transformers o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente de que las puntuaciones del modelo original pertenecen a los pesos originales ejecutados en el software de IBM, no a esta cuantización.

## Requisitos de hardware

- VRAM estimada: no disponible como dato publicado. Como referencia de magnitud, 21,22 GB de pesos en disco (19,84 GB en tensores int5k32 y 0,82 GB en FP16) implican un mínimo de memoria similar en carga completa, más caché KV y activaciones no cuantificadas.
- GPU recomendadas: no disponible. Cualquier GPU con memoria suficiente para alojar los pesos y la caché KV en el motor Tensorwire; el repositorio no indica modelos concretos.
- Cabe en GPU de consumo: no disponible; depende de la VRAM de la tarjeta y de la longitud de contexto, datos ambos ausentes.
- Opciones de despliegue: exclusivamente el motor Tensorwire. El autor indica que estos ficheros no son GGUF para llama.cpp y que transformers y vLLM no pueden cargar este layout como modelo. Para esas herramientas debe usarse el repositorio original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/granite-4.1-30b-int5k32 | no disponible (ID: 30b; sin verificar) | no disponible | sin benchmarks publicados | Apache-2.0 | Solo motor Tensorwire |
| ibm-granite/granite-4.1-30b | no disponible en esta ficha | no disponible | no disponible | Apache-2.0 | Safetensors estandar; transformers y vLLM |
| Otras cuantizaciones del mismo base (GGUF Q5_K, por ejemplo) | no disponible | no disponible | no disponible | Apache-2.0 | llama.cpp y derivados |

La comparación útil se reduce a lo que la model card afirma: frente al original de IBM, esta versión reduce los pesos a 5,5 bits por peso y cambia el layout, a costa de perder compatibilidad con herramientas estándar y de introducir error de cuantización. No hay datos de contexto ni de rendimiento para el modelo base en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el cargador debe ser Tensorwire; transformers, vLLM y llama.cpp no sirven para este layout.
- Constantes absorbidas: `config.json` sigue declarando `embedding_multiplier`, `residual_multiplier` y `logits_scaling`. El programa de inferencia no debe reaplicarlas, pero sí debe seguir aplicando `attention_multiplier`. Aplicarlas dos veces produciría salidas incorrectas.
- Diferencia frente al original: los pesos de 5 bits son aproximados; las respuestas pueden diferir de las del modelo de IBM.
- Truncado BF16 a FP16: los valores muy pequeños pierden bits en este paso.
- Benchmarks inaplicables: las cifras de la card original no validan este checkpoint.
- Idiomas, sesgos y riesgo de alucinación: no disponibles en esta ficha; la model card remite a los límites y riesgos del modelo original.
- Licencia: Apache-2.0, igual que el original. IBM no incluye fichero `LICENSE` en su repositorio, por lo que el aquí presente es el texto estándar de la licencia. Los cambios son obra de Tensorwire y no han sido revisados por IBM.
- Ausencia de tracción: 0 descargas y 0 likes en el momento de la consulta; conviene verificar contra el repositorio original antes de usar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/granite-4.1-30b-int5k32
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revision del modelo base citada: `4fae6278f7132abf5e971f9de49ebbad09c54cce` (en el repositorio de IBM)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
