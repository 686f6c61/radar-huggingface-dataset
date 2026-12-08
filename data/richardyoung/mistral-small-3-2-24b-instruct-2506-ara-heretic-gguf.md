# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF del modelo Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic, un derivado del Mistral Small 3.2 Instruct de 24B de parametros al que se le ha aplicado una tecnica de "abliteration" (eliminacion de rechazos) mediante la herramienta Heretic, con el objetivo de producir un modelo sin censura ("uncensored") orientado a investigacion. El autor de la cuantizacion y del derivado es el usuario de Hugging Face richardyoung, no Mistral AI, que es quien desarrollo el modelo original.

El modelo base Mistral Small 3.2 es un transformer denso de aproximadamente 23.570 millones de parametros con una ventana de contexto nativa de 128.000 tokens, disenado para tareas de instruccion, razonamiento, codigo y function calling multilingue. La variante aqui publicada conserva esa arquitectura y ese contexto, pero modifica el comportamiento de alineacion para reducir las negativas a peticiones que el modelo original rechazaria.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con 153 descargas y 0 likes en el momento de la consulta, con acceso restringido (gated) y empaquetado en formato GGUF para su uso con llama.cpp y Ollama. No es un modelo oficial ni cuenta con evaluaciones publicadas por el autor de la cuantizacion. Ademas, el nombre del repositorio incluye el sufijo "ARA", que no aparece explicado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3.2 Instruct) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral Small 3.2 declara 128.000 tokens) |
| Tipos de cuantizacion | GGUF con cuantizacion asistida por imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (segun la model card); el modelo base es multilingue, pero el derivado solo declara "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Small 3.2 Instruct 2506: un transformer denso de 24B parametros, sin mezcla de expertos, entrenado por Mistral AI con un pipeline que combina preentrenamiento, ajuste supervisado y optimizacion por preferencias. Sobre ese modelo, el autor aplico la herramienta Heretic para producir la variante "abliterated", que modifica los pesos en las direcciones de activacion asociadas al rechazo de peticiones, reduciendo la tasa de respuestas negativas sin reentrenar desde cero.

La cuantizacion a GGUF se realizo con calibracion imatrix, una tecnica que estima la importancia de cada tensor a partir de estadisticas de activacion para minimizar la perdida de calidad en precision reducida. No se dispone de informacion sobre el numero de tokens adicionales de entrenamiento, la composicion del dataset de abliteration ni si se aplico RLHF o DPO especifico sobre el derivado. Tampoco se documenta que variantes de cuantizacion (Q4_K_M, Q5_K_M, Q8_0, etc.) se incluyen en el repositorio de 56,2 GB, aunque el tamano sugiere que contiene varias.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct original.
- Razonamiento y resolucion de problemas de nivel medio-alto, propio de un modelo de 24B.
- Generacion y explicacion de codigo, con soporte para lenguajes habituales.
- Matematicas y calculo paso a paso, con calidad inferior a modelos especializados.
- Function calling y tool calling, si el template de chat GGUF lo preserva correctamente.
- Flujos de agente y razonamiento multi-paso, limitados por la calidad de la cuantizacion.
- Capacidades multilingues del modelo base, aunque la model card solo declara ingles.
- Modo "uncensored": menor tasa de rechazos ante peticiones sensibles, por diseno.
- No se documenta soporte de vision ni de audio en este derivado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como responde un modelo de 24B cuando se eliminan las capas de rechazo, comparandolo con el original en tareas controladas de red teaming.
- Evaluacion de tecnicas de abliteration: sirve para medir la degradacion de capacidades (MMLU, HumanEval) tras aplicar Heretic y cuantizacion imatrix frente al modelo base.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer de 24 GB o en CPU con RAM suficiente, sin depender de la nube.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o narrativa que requiera tono adulto o temas sensibles, siempre con revision humana.
- Prototipado de asistentes conversacionales: permite iterar rapidamente sobre prompts y templates de chat en local antes de pasar a un modelo alojado.
- Analisis de sesgos y contenido: al ser un modelo "uncensored", facilita la generacion de ejemplos adversarios para entrenar clasificadores de seguridad o moderacion.
- Pruebas de pipelines de inferencia: sirve para validar integraciones con vLLM, llama.cpp u Ollama y medir throughput en hardware concreto antes de adoptar el modelo oficial de Mistral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con el modelo base, y la model card del repositorio no aporta metricas de degradacion por cuantizacion.

## Requisitos de hardware

- VRAM estimada: entre 14 y 16 GB para cuantizaciones de 4 bits (Q4_K_M), entre 17 y 19 GB para 5 bits y en torno a 25-27 GB para 8 bits, sin contar el espacio de contexto.
- Con contexto largo (32K-128K tokens), la KV cache anade varios GB adicionales de VRAM, por lo que conviene reservar margen.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones de 4-5 bits con contexto moderado; A100 40/80 GB, H100 o L40S para precisiones mayores y contexto completo.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones de 4 bits y contexto limitado; en GPUs de 16 GB solo con cuantizaciones agresivas y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama (el repositorio incluye la etiqueta ollama), servidores compatibles con la API de endpoints y, potencialmente, vLLM si se convierte el GGUF, aunque vLLM no consume GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantizacion y el backend. En una RTX 4090 con Q4_K_M es razonable esperar decenas de tokens por segundo, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506 (original) | 23,57B | 128K (segun Mistral) | Apache 2.0 | safetensors | Modelo oficial, alineado, con benchmarks publicados por Mistral |
| Este derivado (ARA-heretic GGUF) | 23,57B | No disponible | Apache 2.0 | GGUF | Abliterated, sin benchmarks, acceso restringido |
| Mistral-Small-3.1-24B-Instruct | 23,57B | 128K | Apache 2.0 | safetensors, GGUF | Generacion anterior, ampliamente cuantizada por la comunidad |
| Gemma 3 27B Instruct | 27B | 128K | Gemma license | safetensors, GGUF | Alternativa de tamano similar con vision, licencia mas restrictiva |

La comparacion directa con el original es la mas relevante: este repositorio no aporta mejoras medibles y su interes es exclusivamente la modificacion de alineacion. Frente a Gemma 3 27B, la licencia Apache 2.0 del derivado es mas permisiva, pero la falta de benchmarks y el caracter "uncensored" limitan su uso en produccion.

## Limitaciones y advertencias

- Modelo "uncensored" por diseno: la abliteration reduce los rechazos, lo que aumenta el riesgo de generar contenido danino, ilegal o sexualmente explicito sin advertencia.
- Riesgo elevado de alucinacion, agravado por la cuantizacion y por la perdida de calibracion tras la modificacion de pesos.
- No hay benchmarks publicados: se desconoce la degradacion real frente al Mistral Small 3.2 original en razonamiento, codigo y matematicas.
- La model card solo declara ingles; el multilingueismo del modelo base puede haberse degradado y no esta verificado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso automatizado o en produccion.
- Licencia Apache 2.0 declarada, pero el uso comercial de un modelo abliterated puede chocar con politicas de plataformas, proveedores cloud y normativa de moderacion de contenido.
- El sufijo "ARA" del nombre no esta documentado; se desconoce si implica un ajuste adicional, un dataset concreto o una variante regional.
- El repositorio tiene muy poca traccion (153 descargas, 0 likes) y no hay garantia de mantenimiento ni de soporte por parte del autor.
- No se documentan los niveles de cuantizacion incluidos ni el template de chat, lo que puede romper el formato de instruccion si se usa con Ollama o llama.cpp sin configuracion manual.

## Enlaces

- Repositorio GGUF: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF
- Modelo base del derivado: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Herramienta Heretic (abliteration): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
