# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic es un ajuste fino del modelo Mistral Small 3.2 de 24.000 millones de parametros, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored": el ajuste fino elimina o atenua los mecanismos de rechazo y alineacion de seguridad del modelo original, de modo que responde a peticiones que el modelo base declinaria. El modelo conserva la arquitectura multimodal imagen-texto del Mistral Small 3.2 original, con capacidad de procesar imagenes y texto.

El modelo parte de la version publicada por Unsloth (unsloth/Mistral-Small-3.2-24B-Instruct-2506), que a su vez deriva del Mistral Small 3.2 Instruct 2506 de Mistral AI. Con 24.011.361.280 parametros y un repositorio de 48,1 GB en safetensors, esta pensado para despliegue con vLLM. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia es acotada: se trata de un modelo de nicho orientado a investigacion sobre alineacion, robustez y comportamiento de modelos sin censura, no a produccion general. El autor lo etiqueta como "reproducible", lo que sugiere que documenta el procedimiento de ablacion, si bien esa documentacion no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (mistral3), vision-lenguaje |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | apache-2.0 (acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mistral3 del Mistral Small 3.2, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni detalles del encoder visual en la informacion proporcionada.

El ajuste fino consiste en una ablacion ("abliterated") aplicada sobre el checkpoint de Unsloth, orientada a suprimir el comportamiento de rechazo del modelo alineado. No se detallan en la informacion disponible el dataset utilizado, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO en esta variante. La etiqueta "reproducible" sugiere que el autor publica el metodo, pero su contenido no esta accesible en los datos facilitados.

## Capacidades

- Generacion de texto conversacional multi-turno en 25 idiomas, incluidos espanol, ingles, frances, aleman, chino, arabe, hindi y bengali.
- Procesamiento de imagenes junto con texto (image-text-to-text), heredado del modelo base multimodal.
- Razonamiento y respuesta a instrucciones sin los rechazos tipicos del modelo alineado (comportamiento "uncensored").
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante concreta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como cambia el comportamiento de un modelo al eliminar los mecanismos de rechazo, comparando respuestas con el modelo base alineado en un entorno controlado.
- Evaluacion de robustez de filtros: util para probar si los sistemas de moderacion externos detectan contenido que un modelo abliterated genera y el original rechaza.
- Analisis de sesgos y toxicidad: al no autorrechazar peticiones, facilita la generacion de conjuntos de datos para auditar sesgos en modelos de lenguaje.
- Experimentos academicos de red-teaming: sirve como modelo "sin restricciones" de referencia en estudios comparativos de seguridad, siempre en entornos aislados.
- Pruebas de pipelines multimodales con vLLM: permite validar el despliegue de un modelo imagen-texto de 24B en infraestructura de inferencia de alta concurrencia.
- Desarrollo de prototipos de investigacion en generacion creativa sin filtros: util para explorar estilos o tematicas que el modelo alineado evita, con revision humana posterior.
- Evaluacion comparativa de cuantizacion: al ser un modelo de 24B en safetensors, sirve para medir degradacion de calidad al cuantizar a 8 o 4 bits en tareas abiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 48 GB solo para pesos, mas overhead de cache KV y activaciones; se recomienda al menos 80 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 24-28 GB; en 4 bits: en torno a 14-16 GB (estimaciones teoricas, no verificadas para esta variante).
- GPU recomendadas: A100 80 GB o H100 para BF16; L40S o A6000 para cuantizaciones intermedias.
- En GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva (4 bits) y contexto reducido; en RTX 3090 con las mismas condiciones.
- Opciones de despliegue: vLLM (libreria declarada del repositorio), llama.cpp u Ollama para cuantizaciones GGUF si se generan, y TGI como alternativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic | 24B | no disponible | Si | Apache 2.0 | Gated |
| Mistral Small 3.2 Instruct 2506 (original) | 24B | no disponible | Si | Apache 2.0 | Abierto |
| unsloth/Mistral-Small-3.2-24B-Instruct-2506 | 24B | no disponible | Si | Apache 2.0 | Abierto |
| Otras variantes abliterated de la familia Mistral Small | 24B | no disponible | Variable | Variable | Variable |

La diferencia principal frente al modelo original y al checkpoint de Unsloth es el comportamiento sin rechazos; en parametros, contexto y licencia son equivalentes segun los datos disponibles. No se dispone de comparativas de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La ablacion elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o toxico sin filtro. No es apto para produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion y de respuestas inseguras, agravado por la ausencia de mecanismos de rechazo.
- No se dispone de informacion sobre el contexto maximo efectivo ni sobre el rendimiento en contextos largos.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade una capa de control de uso.
- Aunque la licencia declarada es Apache 2.0, el uso comercial de una variante decensored conlleva riesgos legales y reputacionales; conviene revisar las condiciones del modelo base y del autor.
- La calidad del ajuste fino no esta validada con benchmarks publicos; el rendimiento real frente al modelo original es desconocido.
- Solo 152 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic
- Modelo base (Unsloth): https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506
- Referencia arXiv citada en las etiquetas: arxiv:2611.17846 (no verificable en la informacion disponible)
