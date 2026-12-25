# takmal/GLM-5.4-abliterated-experts-EXL3-2bit

## Resumen

GLM-5.4-abliterated-experts-EXL3-2bit es una conversión de los expertos enrutados (routed experts) del modelo orcarouter/GLM-5.4-abliterated-NVFP4 al formato EXL3 de 2 bits en su variante MCG (multi-codebook), realizada por el usuario takmal. No es un modelo entrenado, sino un reempaquetado de pesos: se toman únicamente las matrices de los expertos y se cuantizan a 2 bits, mientras que el resto de tensores (atención, indexadores dispersos, expertos compartidos, routers, embeddings, cabeza de salida, torre de visión y capa de predicción multi-token) permanecen en el formato original de la release NVFP4 de 4 bits. El resultado ocupa 240,6 GB en disco.

El modelo subyacente es GLM-5.4 de Z.AI, una arquitectura MoE con 75 capas y 256 expertos por capa (57.600 matrices de expertos en total), que además ha sido sometido a un proceso de "abliteration" por OrcaRouter para eliminar el comportamiento de rechazo. La relevancia de esta conversión es experimental: permite almacenar los expertos a 2 bits con un error L2 relativo del 26,18% de media frente a la release NVFP4, pero no se ha validado con benchmarks y no existe un cargador estándar.

Conviene ser explícito: se trata de un artefacto para desarrolladores que escriben su propio runtime EXL3, no de un modelo listo para producción. vLLM, SGLang, Transformers y ExLlamaV3 estándar no cargan esta carpeta tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con 75 capas y 256 expertos por capa; incluye indexadores dispersos, expertos compartidos, torre de visión y capa de predicción multi-token (MTP) |
| Parametros totales | no disponible (no se indica el recuento); el repositorio ocupa 240,6 GB en formato mixto 2-bit/4-bit |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han verificado recuperaciones con entradas de 131.068 y 1.048.439 tokens) |
| Tipos de cuantizacion | Expertos enrutados en EXL3 2-bit variante MCG (bloques de 16x16, 2 bits por peso, escalas fp16 con signo); resto de tensores en el formato NVFP4 de 4 bits del modelo fuente |
| Idiomas soportados | en, zh |
| Licencia | other (licencia GLM-5.4 de Z.AI, con condición para grandes proveedores de Model-as-a-Service) |
| Formato de pesos | safetensors con formato EXL3 personalizado; cuatro tensores por matriz convertida (trellis, suh, svh, mcg) |

## Arquitectura y entrenamiento

No se trata de un entrenamiento nuevo: el repositorio documenta únicamente un procedimiento de conversión. El modelo base, orcarouter/GLM-5.4-abliterated-NVFP4 (revisión `1564a1b65da290a2b283f78bbc0eb2a5ef6a7908`), fue a su vez una versión modificada de GLM-5.4 de Z.AI en la que OrcaRouter eliminó el comportamiento de rechazo. Sobre esa release NVFP4 se extraen las matrices de los 57.600 expertos enrutados y se convierten a EXL3 2-bit MCG.

Las matrices convertidas presentan cuatro tensores por módulo original: `trellis` (int16, `[in/16, out/16, 32]`), que almacena 2 bits por peso en tiles de 16x16; `suh` y `svh` (float16, `[in]` y `[out]`), escalas de entrada y salida con signo; y `mcg` (int32 escalar), que marca el codebook MCG. La consecución de cuantizaciones implica un error acumulado: el input ya era una release de 4 bits NVFP4, y a ese error se suma el de la segunda cuantización. No se empleó ningún dato de calibración. Además, 119 matrices contenían 4.775 filas de entrada completamente a cero, que se han conservado como cero exacto.

En cuanto a las verificaciones: todas las matrices están presentes y cada fichero coincide con su checksum; el error L2 relativo de los pesos decodificados frente a los NVFP4 decodificados es del 26,18% de media y del 26,20% como máximo; en 1.856 matrices muestreadas, un kernel GPU independiente y ExLlamaV3 produjeron productos coincidentes dentro de un 0,081%. Las pruebas funcionales fueron muy limitadas: en un motor privado con peticiones de una en una, el modelo localizó una cadena plantada en entradas de 131.068 y 1.048.439 tokens (una ejecución cada una) y respondió correctamente a tres preguntas cortas. No se ejecutó ningún benchmark y la pérdida de calidad respecto al modelo fuente es desconocida.

## Capacidades

- Generación de texto en inglés y chino, heredada del modelo GLM-5.4 subyacente.
- Razonamiento y respuesta a preguntas: verificado de forma anecdótica con tres preguntas cortas.
- Recuperación de información en contextos muy largos: se comprobó la localización de una cadena plantada en entradas de 131.068 y 1.048.439 tokens, con una sola ejecución cada una.
- Arquitectura MoE con 256 expertos por capa: el enrutamiento es funcional durante la inferencia con los tensores `mcg` y las escalas suministradas.
- Capacidad multimodal potencial: el repositorio incluye la torre de visión del modelo fuente, aunque no fue evaluada ni utilizada en las pruebas documentadas.
- Predicción multi-token: la capa MTP con sus propios expertos está presente en `dense/`, pero sin pruebas.
- Comportamiento sin rechazo: los mecanismos de seguridad del modelo original fueron eliminados por el publicador de la release NVFP4; esta conversión no restaura ningún mecanismo.
- Tool calling, agentes y razonamiento multi-paso: no disponible (no se documenta ni se ha verificado).
- Modo "thinking" o etiquetas think: no disponible (no se menciona en la model card).

## Casos de uso

- Prototipado de runtimes EXL3 propios: el repositorio está diseñado explícitamente para desarrolladores que implementan su loader EXL3. Se usa como banco de pruebas para la descompresión MCG, la gestión de `trellis`/`suh`/`svh`/`mcg` y la compatibilidad con los tensores NVFP4 restantes.
- Investigación en cuantización de MoE a ultra baja precisión: la conversión documenta el error L2 relativo (26,18% de media) frente al modelo NVFP4 de 4 bits y sirve para estudiar el impacto de cuantizar expertos enrutados a 2 bits con codebooks MCG.
- Experimentos de reducción de huella de memoria: 57.600 matrices de expertos pasan de 4 bits a 2 bits, lo que permite evaluar arquitecturas de almacenamiento y carga por capas en modelos de muy gran tamaño (182,2 GB solo en expertos).
- Pruebas de atención de largo contexto en pipelines propios: el usuario puede reproducir la comprobación de localización de cadenas en entradas de hasta más de un millón de tokens, como validación mínima de la capacidad de context length antes de invertir en infraestructura.
- Análisis de efecto de abliteration: modelos derivados como este permiten estudiar cómo los cambios de rechazo introducidos por el publicador de un modelo base sobreviven a cuantizaciones sucesivas.
- Integración en verificación de checksums y pipelines de conversión: el repositorio incluye `complete/` e `index-full.json` (un registro por shard y un índice tensor-a-fichero), útiles para construir herramientas de trazabilidad de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se ejecutó ningún benchmark y que la pérdida de calidad respecto al modelo fuente es desconocida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño total del repo es de 240,6 GB y solo los expertos ocupan 182,2 GB, lo que sitúa el mínimo práctico por encima de esos 240 GB en disco y no es cargable completo en GPU consumer.
- GPU recomendadas: no disponible de forma específica. Por el volumen de pesos, el rango esperado es de nodos con múltiples aceleradores de memoria agregada superior a 240 GB (no confirmado por el autor).
- Cabe en GPU consumer: no, con la información disponible el tamaño (240,6 GB) excede cualquier GPU consumer actual.
- Opciones de despliegue: no disponible. La model card advierte que vLLM, SGLang, Transformers y ExLlamaV3 estándar no están pensados para cargar esta carpeta tal cual, y no se incluye loader. Requiere un runtime EXL3 personalizado.
- Latencia y throughput: no disponibles. La única referencia de ejecución es una prueba en un motor privado con una petición a la vez, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Formato | Tamano repo | Contexto | Licencia | Cargable con herramientas estándar |
|---|---|---|---|---|---|
| takmal/GLM-5.4-abliterated-experts-EXL3-2bit | EXL3 2-bit MCG en expertos + NVFP4 en el resto | 240,6 GB | no disponible | GLM-5.4 (other) | No |
| orcarouter/GLM-5.4-abliterated-NVFP4 | NVFP4 4-bit | no disponible | no disponible | GLM-5.4 (other) | No disponible |
| GLM-5.4 original (Z.AI) | no disponible | no disponible | no disponible | GLM-5.4 | No disponible |

No se dispone de datos para comparar rendimiento numérico entre estas variantes, ya que el autor no ha publicado benchmarks.

## Limitaciones y advertencias

- No es un modelo listo para cargar: vLLM, SGLang, Transformers y ExLlamaV3 estándar no lo cargan tal cual y no se proporciona loader; solo es útil para quien escriba un runtime EXL3 propio.
- Calidad desconocida: no hay benchmarks. El error L2 relativo de los pesos es del 26,18% de media (26,20% máximo) frente a la release NVFP4, y el autor aclara que el error de pesos no se traduce directamente en pérdida de precisión en tareas, pero tampoco la ha medido.
- Doble pérdida acumulada: la entrada era ya una cuantización NVFP4 de 4 bits y no los pesos originales, por lo que los errores de ambas conversiones se suman.
- Sin calibración: la conversión no usó datos de calibración.
- Salvaguardas eliminadas: el comportamiento de rechazo fue eliminado en el modelo fuente y nada en este repositorio lo restaura. El usuario es responsable del uso.
- Riesgo de alucinación elevado en la práctica: al ser un MoE con expertos enrutados a 2 bits sin validación funcional más allá de tres preguntas, no hay garantías de fiabilidad.
- Multimodalidad no verificada: la torre de visión está presente pero nunca se ha utilizado en las pruebas documentadas, y la capa de predicción multi-token tampoco.
- Idiomas limitados a inglés y chino; no hay constancia de soporte en castellano.
- Restricción de licencia: GLM-5.4 de Z.AI incluye una condición específica para grandes proveedores de Model-as-a-Service que debe revisarse antes de un despliegue comercial.
- Contexto: no se documenta la longitud máxima; solo se han probado recuperaciones de cadenas con entradas de hasta 1.048.439 tokens, sin medir la calidad en esos rangos.
- Estado del repositorio: cero descargas y un "like" en la fecha de ficha; es un artefacto experimental sin comunidad con la que contrastar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/takmal/GLM-5.4-abliterated-experts-EXL3-2bit
- Modelo base (release NVFP4 de OrcaRouter): https://huggingface.co/orcarouter/GLM-5.4-abliterated-NVFP4
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
- Licencia GLM-5.4 de Z.AI: referenciada en el repositorio como `LICENSE`
