# tensorwire/granite-4.2-8b-int8b64

## Resumen

`tensorwire/granite-4.2-8b-int8b64` es una cuantización a 8 bits del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por Tensorwire el 28 de diciembre de 2026. No es un modelo nuevo: es una reformateado de los pesos originales a un formato propietario denominado int8b64, pensado exclusivamente para el motor de inferencia Tensorwire. El modelo base tiene 8.000 millones de parámetros y una arquitectura transformer de 40 capas, con una dimensión de embedding de 4096 y un vocabulario de 100.352 tokens, según los metadatos del repositorio.

La relevancia de esta ficha es acotada y debe entenderse como advertencia: se trata de una cuantización de terceros, no revisada por IBM, con 0 descargas y 0 likes en el momento de la consulta, y cuyos tensores cuantizados no pueden cargarse con `transformers`, vLLM ni llama.cpp. El único motor compatible es Tensorwire. Para cualquier uso en producción con herramientas estándar, la recomendación técnica es acudir al repositorio original de IBM.

El interés práctico reside en mostrar un ejemplo de formato de cuantización por bloques (bloques de 64 pesos con una escala FP16 por bloque) y en documentar sus restricciones de portabilidad, que son la principal limitación de esta publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 40 capas (según la estructura de ficheros por capa del repositorio) |
| Parametros totales | 8.000 millones (denominación del modelo base); recuento de parámetros sin verificar según la plataforma |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64: pesos int8 con bloques de 64 y una escala FP16 por bloque; embedding y normas en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario de Tensorwire (40 ficheros `L00000.safetensors` a `L00039.safetensors` más `skeleton.safetensors`), no compatible con GGUF ni con safetensors estándar para tensores cuantizados |

Otros datos del repositorio: tamaño total de 9,8 GB, pipeline `text-generation`, librería `tensorwire`, revisión del modelo base `f8de16cdcdbc6c779ca517604e050d82cc119e44`. El embedding original tiene forma 100352 × 4096 y se almacena como lista plana en `chain-freeze.json`.

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-4.2-8b`, una arquitectura transformer de 40 capas con dimensión de embedding de 4096 y vocabulario de 100.352 tokens. La ficha disponible no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas, por lo que esos datos deben consultarse en la model card de IBM.

El trabajo de Tensorwire consiste únicamente en un cambio de formato numérico y de disposición de ficheros. Los valores BF16 originales se convierten a FP16 (perdiendo precisión en valores muy pequeños) y las matrices de las capas lineales y la cabeza de salida se cuantizan a int8 en bloques de 64 pesos por fila, con una escala FP16 por bloque calculada a partir del peso máximo del bloque. Cada fila almacena primero los enteros y después las escalas. El embedding, las normas y la cabeza de salida no cuantizada se mantienen en FP16. Los ficheros de configuración y tokenizador de IBM se conservan sin cambios.

## Capacidades

- Generación de texto y conversación en un solo turno, según el pipeline declarado (`text-generation`).
- No se documentan capacidades adicionales en la información disponible: no hay evidencia de soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio no está cumplimentado).
- Capacidades de razonamiento matemático: limitadas. El propio autor advierte que en una prueba de 100 sumas el modelo acertó 62, el mismo resultado que el GGUF Q8_0 de IBM en llama.cpp, y recomienda explícitamente no usar el modelo como calculadora.

## Casos de uso

- Evaluación del motor Tensorwire: este repositorio sirve como banco de pruebas para validar la carga de tensores int8b64, la integridad de los ficheros mediante `md5sum -c MANIFEST.md5` y la fidelidad respecto al modelo original.
- Prototipado de generación de texto conversacional en entornos donde ya se disponga de Tensorwire como único runtime: permite desplegar un modelo de 8.000 millones de parámetros en 8 bits sin depender de vLLM ni de llama.cpp.
- Estudio de formatos de cuantización: investigadores que comparen esquemas de cuantización por bloques (int8 con escala FP16 por bloque de 64) pueden analizar este repositorio junto a GGUF Q8_0 u otras alternativas.
- Documentación de pérdidas de calidad por cuantización: el informe de 62 aciertos de 100 en sumas frente al original permite medir el impacto de la conversión BF16 a FP16 y de la cuantización a int8.
- Base para tareas de texto general en entornos controlados: generación de resúmenes, redacción o clasificación de texto sin requisitos de herramientas externas, siempre que el rendimiento se valide contra el modelo original.
- Integración en pipelines internos de verificación de artefactos: el manifiesto MD5 y los ficheros por capa facilitan comprobaciones de integridad y trazabilidad de la revisión del modelo base utilizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las puntuaciones de la model card original corresponden a los pesos originales y no a esta cuantización. El único dato empírico publicado es el test de 100 sumas: 62 aciertos, frente a 62 del GGUF Q8_0 de IBM en llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medición publicada. El repositorio ocupa 9,8 GB; dado que los pesos int8 con escala FP16 por bloque de 64 añaden aproximadamente un 3 % de sobrecarga sobre el peso nominal de 8 bits, el conjunto de pesos ronda los 8,8-9 GB, cifra derivada del tamaño del repositorio y de la descripción del formato, no verificada en ejecución.
- GPU recomendadas: no disponible en la documentación del autor.
- Compatibilidad con GPU de consumo: no verificable directamente; el requisito principal no es de memoria sino de motor, ya que el formato exige Tensorwire y no puede cargarse con `transformers`, vLLM ni llama.cpp.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No hay soporte de vLLM, TGI, llama.cpp ni Ollama. Para esos runtime debe usarse `ibm-granite/granite-4.2-8b` o su GGUF oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime compatible |
|---|---|---|---|---|---|
| tensorwire/granite-4.2-8b-int8b64 | 8.000 M (base) | No disponible | int8b64 (bloques de 64, escala FP16) | Apache-2.0 | Solo Tensorwire |
| ibm-granite/granite-4.2-8b | 8.000 M | No disponible | BF16 original | Apache-2.0 | transformers, vLLM, TGI |
| GGUF Q8_0 oficial de IBM | 8.000 M | No disponible | int8 Q8_0 | Apache-2.0 | llama.cpp, Ollama |

El modelo cuantizado reproduce la misma arquitectura y licencia que su base. Su diferencia frente al original y frente al GGUF Q8_0 es de portabilidad: ambas alternativas de IBM funcionan en los runtime estándar, mientras que esta versión queda restringida al motor de Tensorwire. En precisión, el autor no reporta diferencias de acierto frente al Q8_0 en el único test publicado (62/100 en ambos), aunque no hay una comparación oficial de benchmarks.

## Limitaciones y advertencias

- Incompatibilidad de runtime: los tensores cuantizados usan el layout propietario int8b64, que `transformers` y vLLM no pueden cargar; el autor remite al repositorio original para esos programas.
- Pérdida de precisión: la conversión de BF16 a FP16 degrada los valores muy pequeños, y la cuantización a int8 no reproduce exactamente los pesos originales; las respuestas pueden diferir de las del modelo base.
- Riesgo de alucinación y fiabilidad aritmética: el test de 100 sumas con 62 aciertos desaconseja el uso del modelo como calculadora o para cálculo numérico crítico.
- Benchmarks no aplicables: las puntuaciones de la model card de IBM no corresponden a esta cuantización.
- Sesgos y limitaciones de idioma: no documentados en la información disponible; el campo de idiomas del repositorio está vacío y las advertencias del modelo base se heredan sin transcribir.
- Revisión de terceros: la cuantización la realizó Tensorwire y no ha sido revisada por IBM, aunque la licencia Apache-2.0 se mantiene.
- Licencia: Apache-2.0 permite uso comercial, pero no exime de las obligaciones de atribución y de inclusión del texto de licencia.
- Adopción nula: 0 descargas y 0 likes en la fecha de consulta, sin comunidad de usuarios que haya validado el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorwire/granite-4.2-8b-int8b64
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Model card del modelo base en la revisión f8de16cd: https://huggingface.co/ibm-granite/granite-4.2-8b/blob/f8de16cdcdbc6c779ca517604e050d82cc119e44/README.md
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
