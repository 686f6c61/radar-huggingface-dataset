# richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic-GGUF

## Resumen

Olmo-3.1-32B-Instruct-MPOA-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic, un ajuste fino derivado de la familia Olmo 3.1 de Allen Institute for AI (Ai2). El autor, richardyoung, aplica tecnicas de "abliteration" y "heretic" sobre la variante Instruct de 32.000 millones de parametros, con el objetivo declarado de eliminar los mecanismos de rechazo y moderacion del modelo original, dando lugar a una variante "uncensored" orientada a investigacion. El resultado se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y Ollama.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 32B con licencia Apache 2.0 y ventana de contexto amplia (heredada de Olmo 3.1); por otro, ilustra el fenomeno creciente de las variantes "abliterated" que modifican el comportamiento de seguridad de modelos abiertos. El repositorio tiene un volumen reducido de adopcion (127 descargas, 0 likes en el momento de la consulta) y acceso restringido, lo que exige aceptar condiciones en Hugging Face antes de la descarga.

La informacion disponible no incluye detalles sobre el proceso de entrenamiento, los datos utilizados en el ajuste fino ni los benchmarks del modelo resultante, por lo que muchos campos de esta ficha se marcan como "no disponible". Se recomienda tratar cualquier afirmacion de rendimiento con cautela y validar el modelo en el caso de uso concreto antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Olmo 3.1; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 32.233.522.176 (32,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Olmo 3.1; consultar model card del modelo base) |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion segun el repo; niveles especificos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Olmo 3.1 32B Instruct, un transformer decoder-only desarrollado por Ai2. Sobre esa base, el autor aplica una combinacion de tecnicas etiquetadas como "MPOA" y "heretic", orientadas a la modificacion de direcciones de activacion para suprimir comportamientos de rechazo. La nomenclatura "abliterated" y "uncensored" en las etiquetas confirma que el objetivo del ajuste es alterar la politica de seguridad del modelo original. No se dispone de informacion sobre el volumen de datos de ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en esta variante.

La cuantizacion se ha realizado con el metodo imatrix (matriz de importancia) de llama.cpp, segun las etiquetas del repositorio, lo que suele mejorar la calidad de las cuantizaciones de baja precision respecto a la cuantizacion ingenua. No se especifican los niveles concretos de cuantizacion publicados ni el tamano de cada archivo GGUF. Tampoco hay informacion sobre innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, mezcla de expertos) mas alla de las heredadas del modelo base Olmo 3.1.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste Instruct de Olmo 3.1.
- Razonamiento y respuesta a instrucciones (variante Instruct del modelo base).
- Comportamiento "uncensored": el ajuste heretic/abliterated reduce o elimina los rechazos ante peticiones que el modelo original declinaria.
- Compatibilidad con llama.cpp, Ollama y endpoints compatibles (segun etiquetas del repo).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como varian las respuestas de un mismo modelo base tras aplicar tecnicas de abliteration, comparando la variante heretic con el Olmo 3.1 Instruct original en conjuntos de prompts controlados.
- Analisis de robustez de filtros: util para evaluar si los sistemas de moderacion externos (clasificadores, guardrails) detectan contenido generado por un modelo sin rechazos internos, en entornos de laboratorio aislados.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde el modelo original podria declinar; requiere revision humana posterior.
- Experimentacion con cuantizacion GGUF: al ser un modelo de 32B en formato GGUF con imatrix, sirve para medir el impacto de distintas cuantizaciones en la calidad de un modelo grande en hardware consumer.
- Despliegue local con Ollama o llama.cpp: integracion en flujos de trabajo offline o con requisitos de privacidad, donde no se desea enviar prompts a APIs externas.
- Evaluacion comparativa de variantes: banco de pruebas para comparar el comportamiento del modelo base frente a la variante heretic en tareas de instruccion, razonamiento y generacion de codigo, documentando diferencias cualitativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no detallarse los niveles de cuantizacion publicados. Como referencia orientativa para un modelo de 32B en GGUF, las cuantizaciones de 4 bits suelen requerir en torno a 18-22 GB, las de 5-6 bits entre 24 y 30 GB, y las de 8 bits alrededor de 35 GB, sin contar el contexto.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o RTX 3090 pueden ser suficientes; para cuantizaciones mayores se recomienda A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: probablemente en RTX 4090/3090 con cuantizaciones de 4 bits y contexto moderado; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y endpoints compatibles (segun etiquetas del repositorio). vLLM y TGI no se mencionan como soportados para este formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic-GGUF | 32,2B | no disponible | Apache 2.0 | GGUF | Variante abliterated, acceso restringido |
| Olmo 3.1 32B Instruct (Ai2) | 32B | no disponible en esta ficha | Apache 2.0 (segun familia Olmo) | safetensors | Modelo original con alineacion de seguridad |
| Otras variantes heretic/abliterated de 32B | variable | variable | variable | GGUF/safetensors | Comportamiento sin rechazos, calidad variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El ajuste heretic/abliterated elimina o reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, ofensivo o inexacto sin advertencia.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad para esta variante.
- Soporte limitado al ingles segun la etiqueta del repositorio; el rendimiento en castellano no esta evaluado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso automatizado.
- Adopcion muy baja (127 descargas, 0 likes): no hay evidencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante "uncensored" conlleva riesgos legales y reputacionales; se recomienda revision legal antes de desplegarla en productos.
- No se especifican los niveles de cuantizacion ni el impacto de cada uno en la calidad; conviene validar la cuantizacion elegida en la tarea objetivo.
- La informacion sobre la arquitectura y el entrenamiento del modelo base no se detalla en la informacion proporcionada; consultar la model card de Olmo 3.1 de Ai2 para datos verificados.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic
- Referencia arXiv citada en las etiquetas: arxiv:2611.17846 (no verificada en la informacion proporcionada)
- Familia Olmo de Ai2: no disponible en la informacion proporcionada
