# t41372/Qwen4-35B-A3B-Abliterated-MLX-6bit-MTP

## Resumen

Qwen4-35B-A3B-Abliterated-MLX-6bit-MTP es una distribucion no oficial de un modelo de la familia Qwen4, publicada por el usuario t41372 en Hugging Face. Por la nomenclatura del identificador se trata de una variante de 35.000 millones de parametros totales con 3.000 millones de parametros activos (esquema MoE, "A3B"), sometida a un proceso de "abliteration" (eliminacion o atenuacion de los mecanismos de rechazo aprendidos por alineamiento) y convertida a formato MLX con cuantizacion de 6 bits y soporte de decodificacion especulativa multi-token (MTP).

La model card publicada es practicamente vacia: solo contiene la declaracion de licencia Apache 2.0, sin descripcion, sin datos de entrenamiento, sin benchmarks ni instrucciones de uso. Toda la informacion tecnica que se puede inferir procede del propio nombre del repositorio y de las convenciones habituales de la familia Qwen, por lo que debe tratarse como no verificada.

Es relevante ahora unicamente como artefacto para usuarios de Apple Silicon interesados en ejecutar modelos MoE grandes en local con MLX y en variantes sin alineamiento de seguridad. No hay evidencia de validacion por parte del autor original del modelo base ni de la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (inferido del sufijo "A3B"; no confirmado en la model card) |
| Parametros totales | 35B (inferido del identificador) |
| Parametros activos | 3B (inferido del sufijo "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors cuantizados para el runtime MLX de Apple) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens procesados ni las tecnicas de alineamiento empleadas. El identificador sugiere una arquitectura Mixture of Experts con 35B parametros totales y 3B activos por token, siguiendo el patron de las variantes "A3B" de la familia Qwen. El sufijo "MTP" apunta a soporte de multi-token prediction, un esquema de decodificacion especulativa que permite proponer varios tokens por paso y acelerar la generacion en hardware con ancho de banda de memoria limitado, como los chips Apple.

El termino "Abliterated" indica que el modelo ha sido modificado para reducir o eliminar las respuestas de rechazo introducidas por el alineamiento del modelo original, tipicamente mediante la ablacion de direcciones en el espacio de activaciones. Este proceso no se documenta en el repositorio: no se especifican las capas afectadas, la metodologia ni el impacto sobre las capacidades generales. La cuantizacion a 6 bits en MLX se habria aplicado sobre los pesos ya modificados.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4 (no verificadas en este repositorio).
- Probable soporte de codigo y matematicas, coherente con la familia Qwen; sin confirmacion documental.
- Decodificacion especulativa multi-token (MTP) para acelerar la inferencia en MLX.
- Ejecucion en Apple Silicon mediante el runtime MLX.
- Comportamiento sin alineamiento de seguridad: el proceso de abliteration elimina o reduce los rechazos, lo que cambia el perfil de respuestas frente al modelo original.
- Soporte de tool calling, agentes y capacidades multimodales: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion a 6 bits permiten cargar un MoE de 35B en equipos con memoria unificada de 32-64 GB, aprovechando que solo se activan 3B parametros por token.
- Experimentacion en investigacion sobre alineamiento y seguridad: la variante abliterated sirve para estudiar como la ablacion de direcciones afecta a la distribucion de respuestas y a las capacidades del modelo.
- Prototipado de asistentes conversacionales en local sin dependencia de APIs: util para desarrolladores que necesitan privacidad y no quieren enviar datos a servicios externos.
- Evaluacion de decodificacion especulativa: el sufijo MTP permite medir la ganancia de throughput frente a decodificacion autoregresiva estandar en MLX.
- Pruebas de integracion con herramientas de desarrollo para macOS: pipelines que requieran un modelo de gran tamano ejecutandose en el propio portatil.
- Generacion de texto creativo sin filtros: escenarios donde el usuario busca respuestas sin restricciones de rechazo, asumiendo la responsabilidad de revisar el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: con 35B parametros a 6 bits, los pesos ocupan aproximadamente 26-27 GB, mas overhead de KV cache y del runtime MLX; se recomienda un minimo de 32 GB de memoria unificada y 48-64 GB para contextos largos.
- Hardware recomendado: chips Apple M2 Pro/Max/Ultra, M3 Pro/Max/Ultra y M4 Pro/Max con 36 GB o mas de memoria unificada.
- GPU NVIDIA: el formato MLX no es compatible de forma nativa con CUDA; para A100, H100 o RTX 4090 seria necesario reconvertir los pesos a otro formato, lo que no se documenta en el repositorio.
- Despliegue: exclusivamente mediante MLX (mlx-lm y herramientas compatibles). No hay versiones GGUF, vLLM, TGI ni Ollama publicadas en este repositorio.
- Latencia y throughput: no disponibles; la ventaja de MTP y de los 3B parametros activos deberia traducirse en velocidades superiores a las de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-MLX-6bit-MTP | 35B | 3B | no disponible | MLX 6 bits | Apache 2.0 | Repositorio sin descargas ni validacion |
| Modelo base Qwen4-35B-A3B (original) | 35B | 3B | no disponible | safetensors | segun publicacion original | no disponible |
| Variantes GGUF de la familia Qwen MoE | 35B | 3B | no disponible | GGUF | Apache 2.0 (habitual) | ampliamente distribuido en la comunidad |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay documentacion sobre entrenamiento, evaluacion ni uso previsto.
- Sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta, lo que impide confirmar la integridad o calidad de los pesos.
- El proceso de abliteration elimina los rechazos de seguridad; el modelo puede generar contenido danino, ilegal o sesgado sin filtros, y no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado; no hay benchmarks que permitan estimar la degradacion respecto al modelo original tras la ablacion y la cuantizacion.
- La cuantizacion a 6 bits puede introducir perdida de calidad adicional, especialmente en tareas de razonamiento y codigo.
- Compatibilidad limitada a MLX y Apple Silicon; no hay pesos en otros formatos en este repositorio.
- No se especifican idiomas soportados; el comportamiento multilingue es desconocido.
- La licencia Apache 2.0 declarada no garantiza que la modificacion respete los terminos del modelo base original; conviene verificar la licencia de Qwen4 antes de un uso comercial.
- Nombre y fechas del repositorio (creado en 2026) no permiten verificar la procedencia real de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t41372/Qwen4-35B-A3B-Abliterated-MLX-6bit-MTP
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
