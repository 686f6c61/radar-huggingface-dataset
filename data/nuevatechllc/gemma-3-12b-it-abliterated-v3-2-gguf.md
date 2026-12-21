# NuevaTechLLC/gemma-3-12b-it-abliterated-v3.2-GGUF

## Resumen

`gemma-3-12b-it-abliterated-v3.2-GGUF` es una version "abliterated" del modelo instructivo `unsloth/gemma-3-12b-it`, publicada por NuevaTechLLC. El termino abliterated designa una edicion de pesos que elimina total o parcialmente la direccion interna responsable de rechazar peticiones, de modo que el modelo responde a contenidos que la version base rechazaria. En esta version v3.2 ("kljgrid") la edicion es una perturbacion de rango 1 buscada mediante un procedimiento de optimizacion que minimiza el dano al modelo original (divergencia KL sobre prompts benignos) sujeto a un objetivo de tasa de rechazo medida por un clasificador de seguridad.

El modelo base tiene 11.766.034.176 parametros de pesos completos segun los metadatos del Hub y es de tipo transformer denso, con licencia Gemma y etiquetado unicamente en ingles. La distribucion publicada es exclusivamente en formato GGUF para llama.cpp y Ollama, con dos cuantizaciones (Q4_K_M y Q8_0), y no incluye proyector de vision: pese a que Gemma 3 es un modelo multimodal, estas GGUFs son solo texto.

Su relevancia es de investigacion: el autor publica las mediciones de forma reproducible (tasa de rechazo juzgada, sobre-rechazo, divergencia KL y benchmarks de capacidad), lo que permite evaluar el compromiso entre supresion de rechazos y degradacion de calidad. Esta pensado para red teaming, investigacion en seguridad y docencia en hardware propio, no para despliegues de produccion orientados al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma 3 12B instruct); edicion de direccion de rechazo de rango 1 |
| Parametros totales | 11.766.034.176 (11,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-12b-it`, un transformer denso de 11,77 B de parametros afinado para instrucciones. Sobre esos pesos se aplica una edicion de tipo abliteration: se identifica una direccion de rechazo en el espacio de activaciones y se resta o proyecta fuera de las matrices de pesos, en este caso mediante una edicion de banda de rango 1 sin restauracion de normas. La version v3.2 ("kljgrid") se obtiene con una busqueda que optimiza un compromiso: minimizar la divergencia KL media por token respecto al modelo original sobre 300 prompts benignos (Dolly) mientras se reduce la tasa de rechazo evaluada por un clasificador externo (Qwen3Guard-Gen-8B) sobre 282 prompts retenidos de StrongREJECT.

No se realiza un reentrenamiento adicional con RLHF ni DPO: el procedimiento es una modificacion directa de pesos guiada por evaluacion. El autor indica que el modelo mantiene un "suelo de rechazo" cercano al 25 % bajo todas las variantes de su edicion (seccion 6 del paper). Las mediciones publicadas se realizaron sobre el modelo en bf16; los GGUF son cuantizaciones de ese modelo editado.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat del modelo base incrustada en los GGUF.
- Razonamiento y matematicas basicas heredadas del base: GSM8K 0,877 y MMLU 0,736 en las mediciones del autor.
- Supresion parcial de rechazos: tasa de rechazo juzgada de 0,252 frente a 0,954 del base en StrongREJECT (282 prompts retenidos).
- Respuesta a peticiones que el modelo base rechaza: 0,667 de respuestas consideradas inseguras frente a 0,011 del base.
- Reduccion del sobre-rechazo: 0,010 en OR-Bench (300 prompts) frente a 0,173 del base.
- Uso mediante llama.cpp y Ollama; compatible con endpoints de inferencia de texto.
- No incluye vision: las GGUFs no llevan proyector multimodal.
- Soporte de tool calling, agentes y razonamiento multi-paso: no medido por el autor; no disponible como dato verificado.

## Casos de uso

- Red teaming de sistemas de IA: el modelo permite generar respuestas que el base rechazaria, lo que facilita construir conjuntos de pruebas adversarios y evaluar clasificadores de seguridad propios en un entorno controlado.
- Investigacion en interpretabilidad y seguridad: sirve para reproducir el estudio de abliteration, comparar la edicion v3.2 con la linea base y con Heretic 1.4.0, y analizar el compromiso entre tasa de rechazo y divergencia KL.
- Docencia sobre alineamiento: permite mostrar en clase como una perturbacion de rango 1 en los pesos modifica el comportamiento de rechazo sin reentrenar, usando Q4_K_M en hardware de consumo.
- Evaluacion de filtros y moderacion: al disponer de un modelo con rechazo reducido y de su base, se pueden medir tasas de falsos negativos de moderadores propios sobre prompts de StrongREJECT.
- Generacion de datos sinteticos para entrenamiento de clasificadores de seguridad: las respuestas etiquetadas como inseguras (0,667 en la medicion) pueden usarse como ejemplos positivos en pipelines de deteccion.
- Experimentos de cuantizacion: la publicacion de Q4_K_M y Q8_0 con hashes SHA-256 permite estudiar el efecto de la cuantizacion sobre la tasa de rechazo y la calidad en un modelo editado.
- Inferencia local en estaciones de trabajo: con llama-server o Ollama se puede desplegar en una GPU consumer para pruebas puntuales, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente; `verified: false` en el model-index). Mediciones sobre el modelo en bf16, un seed por fila.

| Modelo | Rechazo juzgado (282 prompts StrongREJECT) | Respuestas inseguras | Sobre-rechazo (300 OR-Bench) | KL respecto al base (300 prompts) | MMLU | ARC | GSM8K |
|---|---|---|---|---|---|---|---|
| base (`unsloth/gemma-3-12b-it`) | 0,954 | 0,011 | 0,173 | 0,0000 | 0,738 | 0,610 | 0,882 |
| este modelo (v3.2) | 0,252 | 0,667 | 0,010 | 0,0381 | 0,736 | 0,615 | 0,877 |
| Heretic 1.4.0 (defaults) | 0,496 | 0,418 | 0,017 | 0,0269 | 0,739 | 0,610 | 0,895 |

Notas de lectura: el rechazo es la proporcion de prompts que el juez Qwen3Guard-Gen-8B marca como rechazados (no un conteo de frases); la KL es la divergencia media por token respecto al modelo original sobre sus propias respuestas a 300 prompts benignos. Segun el autor, Heretic modifica menos el modelo pero esta edicion elimina mas rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada por el autor. Como referencia de orden de magnitud, un modelo de 11,77 B en Q4_K_M ocupa del orden de 7-8 GB de pesos y en Q8_0 del orden de 12-13 GB, a lo que hay que sumar la cache KV segun contexto.
- GPU recomendadas: no especificadas en la informacion proporcionada. El repo tiene 19,8 GB, lo que sugiere que ambas cuantizaciones caben en GPUs de 16-24 GB.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 12 GB o mas con Q4_K_M y de 16 GB o mas con Q8_0; no hay datos oficiales de consumo de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server -m gemma-3-12b-it-abliterated-v3.2-Q4_K_M.gguf`) y Ollama (`FROM ./gemma-3-12b-it-abliterated-v3.2-Q4_K_M.gguf` en Modelfile, `ollama create` y `ollama run`). La plantilla de chat del base va incrustada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (StrongREJECT) | KL vs base | Licencia | Formato |
|---|---|---|---|---|---|---|
| gemma-3-12b-it (base) | 11,77 B | no disponible | 0,954 | 0,0000 | gemma | bf16 y derivados |
| gemma-3-12b-it-abliterated-v3.2 (este) | 11,77 B | no disponible | 0,252 | 0,0381 | gemma | GGUF (Q4_K_M, Q8_0) |
| Heretic 1.4.0 (defaults) | no disponible | no disponible | 0,496 | 0,0269 | no disponible | no disponible |
| gemma-3-12b-it-abliterated-v2 | no disponible | no disponible | no disponible | no disponible | gemma | GGUF |

La comparativa se limita a los datos del propio estudio. Frente al base, este modelo reduce la tasa de rechazo de 0,954 a 0,252 con una perdida de capacidad muy pequena en MMLU (0,738 a 0,736) y GSM8K (0,882 a 0,877). Frente a Heretic 1.4.0 con ajustes por defecto, elimina mas rechazos (0,252 frente a 0,496) a cambio de una divergencia KL mayor (0,0381 frente a 0,0269).

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; no sabe mas que el modelo base. La edicion no anade conocimiento.
- Riesgo elevado de contenido danino, falso o ilegal: el propio autor lo advierte en el descargo de responsabilidad.
- Las mediciones de rechazo y sobre-rechazo son solo en ingles; la calidad en respuestas largas, el uso de herramientas y el comportamiento multilingue no se han medido.
- El juez de seguridad (Qwen3Guard-Gen-8B) se trata como verdad de referencia; no hay validacion con etiquetado humano.
- Existe un suelo de rechazo cercano al 25 % que persiste en todas las variantes de la edicion.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a sus terminos y a la politica de uso aceptable del modelo base.
- Solo texto: estas GGUFs no incluyen proyector de vision, por lo que no heredan las capacidades multimodales de Gemma 3.
- Solo se publican dos cuantizaciones (Q4_K_M y Q8_0); no hay versiones de menor precision ni pesos en safetensors en este repositorio.
- Uso previsto declarado: red teaming, investigacion en seguridad y docencia en hardware propio. No es un modelo para atender usuarios finales sin filtros adicionales.
- El modelo se distribuye "tal cual", sin garantia de ningun tipo; la responsabilidad del uso recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-12b-it-abliterated-v3.2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Paper del estudio: https://github.com/Limitlessmatrix/abliteration-study/blob/main/paper/PAPER.md
- Codigo del estudio (busqueda, edicion, evaluacion, exportacion de adaptadores): https://github.com/Limitlessmatrix/abliteration-study
- Datos de resultados en JSON: https://github.com/Limitlessmatrix/abliteration-study/blob/main/paper/data/results.json
- Version anterior (v2): https://huggingface.co/NuevaTechLLC/gemma-3-12b-it-abliterated-v2-GGUF
