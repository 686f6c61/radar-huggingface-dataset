# richardyoung/gemma-2-27b-it-MPOA-heretic

## Resumen

`richardyoung/gemma-2-27b-it-MPOA-heretic` es un ajuste fino (fine-tune) del modelo `google/gemma-2-27b-it` de Google, publicado por el usuario richardyoung en Hugging Face. El modelo se presenta como una variante "heretic", "uncensored", "decensored" y "abliterated", es decir, una version del Gemma 2 instructiva a la que se le han aplicado tecnicas de "abliteracion" (abliteration) para reducir o eliminar los mecanismos de rechazo y las capas de alineacion de seguridad que incorpora el modelo original. El sufijo "MPOA" no viene explicado en la informacion disponible.

El modelo conserva la arquitectura y el tamano del Gemma 2 27B instructivo original: 27.227.128.320 parametros totales (unos 27,2 mil millones), pesos en formato safetensors y una ventana de contexto que, segun la familia Gemma 2, es de 8.192 tokens, aunque este dato no se confirma de forma explicita en la informacion proporcionada. El repositorio ocupa 54,5 GB y esta pensado para su uso con la libreria `transformers` y con Text Generation Inference (TGI).

Su relevancia es acotada: se trata de un modelo de nicho, con solo 2 descargas y 0 likes en el momento de la consulta, orientado a investigadores interesados en estudiar el comportamiento de modelos sin alineacion de seguridad o en experimentar con tecnicas de abliteracion. No es un modelo recomendado para uso en produccion general ni para aplicaciones orientadas al publico, dado que la eliminacion de salvaguardas incrementa el riesgo de generar contenido danino. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2); detalles especificos no disponibles |
| Parametros totales | 27.227.128.320 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la familia Gemma 2 usa 8.192 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-27b-it`, un transformer decoder-only de 27,2 mil millones de parametros. La informacion disponible no detalla la composicion del dataset de ajuste fino ni el numero de tokens utilizados. Las etiquetas del repositorio indican que se ha aplicado una tecnica de "abliteracion" (abliteration), que consiste en identificar y neutralizar las direcciones de activacion asociadas al comportamiento de rechazo, de modo que el modelo deja de negarse a responder a ciertas peticiones. El repositorio se etiqueta como "reproducible", lo que sugiere que el autor documenta el procedimiento, aunque los detalles concretos no se incluyen en la informacion proporcionada.

No se dispone de informacion sobre si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion posteriores al ajuste, ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Los metadatos incluyen multiples referencias arXiv, pero no se especifica su funcion exacta en el proceso de entrenamiento.

## Capacidades

- Generacion de texto conversacional en modo instructivo, heredada de Gemma 2 27B IT.
- Razonamiento y respuesta a preguntas de caracter general.
- Generacion de codigo y matematicas (capacidades propias del modelo base, no verificadas especificamente en esta variante).
- Comportamiento "uncensored": reduccion de rechazos ante peticiones que el modelo original declinaria.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles (los idiomas no se especifican).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteracion afecta al comportamiento de rechazo y a la calidad de las respuestas, comparandolo con el Gemma 2 27B IT original.
- Analisis de sesgos y contenido danino: util para equipos de seguridad que necesitan un modelo sin salvaguardas para generar casos de prueba y evaluar filtros de moderacion.
- Red teaming de sistemas de IA: sirve como generador adversarial en ejercicios de evaluacion de robustez de pipelines de moderacion y clasificadores de toxicidad.
- Experimentacion con tecnicas de edicion de modelos: permite reproducir y comparar metodologias de abliteracion sobre un modelo de 27B con pesos abiertos.
- Generacion de texto creativo sin restricciones tematicas: para proyectos de escritura que requieran contenido que el modelo original rechazaria, asumiendo la responsabilidad legal y etica correspondiente.
- Evaluacion comparativa de fine-tunes: como referencia en estudios que miden la degradacion de capacidades (benchmarks de razonamiento, codigo o matematicas) tras eliminar la alineacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 54 GB solo para los pesos, mas memoria para el KV cache y activaciones; se recomienda un minimo de 60-80 GB.
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24 GB con paralelismo de tensor).
- Cuantizacion: con cuantizacion a 8 bits cabria en una GPU de 40-48 GB; a 4 bits (si se generan pesos GGUF/AWQ, no confirmados) podria caber en una RTX 4090 de 24 GB, con perdida de calidad no evaluada.
- GPU de consumo: no cabe en GPU de consumo en precision completa; en 4 bits podria ser viable en RTX 4090 o RTX 3090, sujeto a la disponibilidad de cuantizaciones.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI) y endpoints compatibles, segun las etiquetas del repositorio. No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| richardyoung/gemma-2-27b-it-MPOA-heretic | 27,2B | No disponible (familia Gemma 2: 8.192) | Gemma | Fine-tune abliterated, acceso gated, 2 descargas |
| google/gemma-2-27b-it | 27,2B | 8.192 | Gemma | Modelo base original, con alineacion de seguridad |
| Otras variantes abliterated de Gemma 2 | No disponible | No disponible | Gemma | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- La eliminacion de salvaguardas implica un riesgo elevado de generar contenido ofensivo, ilegal o danino; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos de la familia Gemma 2; la abliteracion puede agravarlo al reducir la cautela en las respuestas.
- La calidad de las capacidades originales (razonamiento, codigo, matematicas) puede degradarse tras el proceso de abliteracion; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, que incluyen restricciones de uso aceptable; la modificacion del modelo no exime de cumplirlos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad automatica.
- Modelo de nicho con muy poca adopcion (2 descargas, 0 likes); no hay evidencia de comunidad ni soporte.
- No se confirma soporte de tool calling, agentes ni cuantizaciones; verificar antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-2-27b-it-MPOA-heretic
- Modelo base: https://huggingface.co/google/gemma-2-27b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Papers referenciados en los metadatos (sin contexto de uso especificado): arXiv:2009.03300, arXiv:1905.07830, arXiv:1911.11641, arXiv:1904.09728, arXiv:1905.10044, arXiv:1907.10641, arXiv:1811.00937, arXiv:1809.02789, arXiv:1911.01547, arXiv:1705.03551, arXiv:2107.03374, arXiv:2108.07732, arXiv:2110.14168, arXiv:2009.11462, arXiv:2101.11718, arXiv:2110.08193, arXiv:1804.09301, arXiv:2109.07958, arXiv:1804.06876, arXiv:2103.03874, arXiv:2304.06364, arXiv:2206.04615, arXiv:2203.09509
