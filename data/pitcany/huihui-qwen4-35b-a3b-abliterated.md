# pitcany/Huihui-Qwen4-35B-A3B-abliterated

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario pitcany en Hugging Face. La model card hace referencia al trabajo original de huihui-ai, que aplica una tecnica de abliteration sobre los pesos del modelo base para eliminar los comportamientos de rechazo aprendidos durante el alineamiento, sin recurrir a un reentrenamiento completo. El resultado es un modelo conversacional image-text-to-text que conserva la arquitectura y capacidades del original pero con una capa de seguridad practicamente desactivada.

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE (mixture of experts) con 35B parametros nominales y aproximadamente 3B parametros activos por token, disenado para generacion de texto y comprension de imagenes. Segun los safetensors del repositorio, el total real de parametros asciende a 56.823.261.843 (56,8B), lo que sugiere que el recuento "35B" del nombre corresponde a una convencion comercial y no al total almacenado. El repositorio ocupa 136,5 GB en formato safetensors y bfloat16, coherente con ese volumen de parametros.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal MoE de gran tamano con soporte de vision, y por otro advierte de que se trata de una version deliberadamente desalineada, sin datos publicados de benchmarks, sin idiomas declarados y con cero descargas en el momento de la consulta. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (56,8B, segun safetensors) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repositorio incluye pesos safetensors en bfloat16 y parches de abliteration por capas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) y parches de abliteration en el directorio `abliterated-patch-all` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos (MoE) en el que solo una fraccion de los parametros se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. La pipeline declarada es image-text-to-text, lo que implica un codificador visual y un proyector hacia el espacio del modelo de lenguaje, aunque la model card no detalla la configuracion exacta de ese componente. El tag `qwen4_moe` confirma la familia arquitectonica.

El entrenamiento original del modelo base no se documenta en la informacion proporcionada: no hay datos sobre numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. Lo que si se documenta es el proceso de abliteration: se calculan direcciones de rechazo en el espacio de activaciones y se restan de los pesos de las capas 3 a 31 (indexadas desde 0), segun la nota "Only ablated layers 3–31 (0-indexed)". El repositorio incluye ademas el directorio `abliterated-patch-all` con parches para las capas 0 a 39 que permiten ajustar manualmente la intensidad de la ablacion; esos parches no son cargables directamente como modelo. La implementacion se basa en el proyecto remove-refusals-with-transformers, descrito por el autor como una prueba de concepto cruda que no usa TransformerLens.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Comprension de imagenes y respuesta en formato image-text-to-text (pipeline declarada).
- Razonamiento y matematicas: presumiblemente conservadas del base, aunque sin benchmarks publicados que lo confirmen.
- Generacion de codigo: no verificada en la informacion disponible.
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no declaradas; el campo de idiomas aparece vacio.
- Modo thinking: el codigo de ejemplo de la model card detecta la etiqueta de cierre think para medir tokens de razonamiento, lo que indica que el modelo base soporta etiquetas think.
- Comportamiento sin rechazos: la abliteration elimina las respuestas de negativa del alineamiento original, lo que constituye en si mismo una "capacidad" buscada por el autor.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la distribucion de respuestas y a las direcciones de rechazo en un MoE multimodal de 56,8B, comparando capas abliteradas (3-31) frente al base intacto.
- Analisis de robustez de filtros: util para evaluar si los clasificadores de contenido de una plataforma detectan respuestas generadas por un modelo desalineado, en un entorno controlado de laboratorio.
- Experimentos de control de intensidad de ablacion: gracias a los parches de las capas 0-39 en `abliterated-patch-all`, un investigador puede aplicar una ablacion parcial y medir el compromiso entre utilidad y rechazo.
- Prototipado de asistentes multimodales sin restricciones editoriales: en entornos de investigacion donde se necesita que el modelo describa o razone sobre imagenes sin filtros de negativa, por ejemplo analisis de contenido sensible en datasets de seguridad.
- Evaluacion comparativa de cuantizaciones: al ser un MoE de 56,8B con 3B activos, sirve para medir como distintas cuantizaciones afectan a la calidad en tareas de vision y lenguaje.
- Generacion de datos sinteticos para entrenamiento de clasificadores: el modelo puede producir ejemplos de respuestas no filtradas que alimenten datasets de moderacion, siempre bajo supervision humana.
- Despliegue local via Ollama: la model card documenta `ollama run huihui_ai/Qwen4-abliterated` para pruebas rapidas en maquinas con suficiente memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el repositorio no aporta comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 113 GB solo para pesos (56,8B x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o una GPU de 141 GB como la H200.
- Cuantizacion a 8 bits: alrededor de 57 GB, viable en una A100 80GB o H100 80GB.
- Cuantizacion a 4 bits: alrededor de 28-30 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones agresivas y contexto corto, o en una A6000 (48 GB) con margen.
- GPU recomendadas: H100 80GB, H200, A100 80GB para bfloat16 en multi-GPU; RTX 4090 o A6000 para cuantizaciones de 4-8 bits.
- Despliegue: transformers (documentado en la model card con `AutoModelForCausalLM` y `trust_remote_code=True`), Ollama (documentado), y presumiblemente vLLM y TGI si el modelo base los soporta, aunque no se confirma.
- Latencia y throughput: no disponibles. El codigo de ejemplo incluye un `CustomTextStreamer` que mide latencia del primer token y tokens por segundo, lo que sugiere que el autor espera que el usuario haga sus propias mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated | 56,8B | ~3B | no disponible | apache-2.0 | Multimodal, sin rechazos, sin benchmarks |
| Qwen/Qwen4-35B-A3B (base) | 56,8B (presumible) | ~3B | no disponible | apache-2.0 | Multimodal alineado, con rechazos |
| Otras variantes abliterated de huihui-ai | variable | variable | variable | variable | Familia de modelos desalineados; no se dispone de datos concretos de esta generacion |

La comparacion directa mas relevante es contra el modelo base Qwen/Qwen4-35B-A3B, del que esta version hereda arquitectura, pesos y licencia, diferenciandose unicamente por la ablacion de las capas 3-31. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo deliberadamente desalineado: la abliteration elimina los rechazos, por lo que puede generar contenido danino, ilegal o inseguro sin filtros. No debe desplegarse en aplicaciones de cara al publico sin capas de moderacion externas.
- Sin benchmarks: no hay evidencia publicada de que la ablacion preserve las capacidades del base; es plausible una degradacion en razonamiento, codigo o vision.
- Sesgos: al no documentarse el dataset de entrenamiento del base, se desconocen los sesgos heredados; la abliteration puede amplificar sesgos al eliminar respuestas de cautela.
- Riesgo de alucinacion: no cuantificado; en modelos multimodales sin datos de evaluacion el riesgo es especialmente alto en descripcion de imagenes.
- Idiomas no declarados: no se puede garantizar soporte de castellano ni de ninguna otra lengua distinta de la que el base soporte por defecto.
- Contexto desconocido: la longitud de ventana no aparece en la model card, lo que impide planificar casos de uso con documentos largos.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador; conviene revisar tambien la licencia del modelo base Qwen.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Los parches de `abliterated-patch-all` no son cargables directamente; requieren un procedimiento de aplicacion documentado en un README aparte.
- El codigo de ejemplo usa `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; revisar antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pitcany/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- README de parches safetensors: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
- Proyecto remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Releases de Ollama: https://github.com/ollama/ollama/releases
