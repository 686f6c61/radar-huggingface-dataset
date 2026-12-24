# strangelab/Sweep-Next-Edit-1.5B-GGUF

## Resumen

Sweep-Next-Edit-1.5B-GGUF es la version cuantizada en formato GGUF del modelo sweepai/sweep-next-edit-1.5B, un modelo de 1.445.014.016 parametros (~1,5B) especializado en prediccion de ediciones de codigo ("next edit"), es decir, sugerir el siguiente cambio en un fichero de codigo dado el contexto y las ediciones previas del desarrollador. Lo publica el usuario strangelab en Hugging Face bajo licencia Apache 2.0, con fecha de creacion el 15 de diciembre de 2026 y ultima actualizacion el 24 de diciembre de 2026.

El modelo esta disenado para integrarse en editores de codigo como Neovim, Zed o el flujo equivalentes a CursorTab, ejecutandose en local mediante llama.cpp u Ollama. Su propuesta de valor es el tamano: el quant Q4_K_M ocupa 883.289.056 bytes (~883 MB), lo que permite inferencia local con latencias medianas de unos 759 ms en Apple M4 segun los datos declarados por el autor. Las etiquetas del repositorio incluyen gguf, llama.cpp, ollama, zed, code-completion, next-edit, edit-prediction, autocomplete, neovim, cursortab y q4_k_m.

La relevancia actual radica en su enfoque de tarea especializada (edicion predictiva en lugar de generacion generalista) con un footprint reducido, lo que lo hace apto para entornos de desarrollo sin GPU dedicada o con GPUs de gama consumer, a costa de una capacidad muy limitada fuera de su dominio de codigo. Los idiomas soportados no estan declarados y la arquitectura concreta no detalla mas alla de la derivacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de sweepai/sweep-next-edit-1.5B; arquitectura del modelo base no especificada en la informacion proporcionada) |
| Parametros totales | 1.445.014.016 (~1,5B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M y Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base sweepai/sweep-next-edit-1.5B (tipo transformer, MoE, SSM o hibrido), el numero de capas, la dimension oculta ni la longitud maxima de contexto. Lo unico conocido es que se trata de un modelo de 1.445.014.016 parametros y que la variante publicada es una cuantizacion GGUF (relacion "quantized" respecto al modelo base), generada con llama.cpp.

En cuanto al entrenamiento, la model card no describe el dataset, el numero de tokens, la composicion de los datos, ni si se emplearon tecnicas de RLHF, DPO o ajuste instruccional. La tarea para la que el autor evalua el modelo es "Local next edit in CursorTab", lo que indica un entrenamiento orientado a prediccion de ediciones de codigo; los conjuntos de evaluacion empleados incluyen "cursortab-eval" (25 ediciones y 25 controles) y "paired-nearby-changes" (20 fragmentos publicos de commits y 20 controles completados), pero no se aportan detalles sobre la procedencia ni la construccion de estos datos.

## Capacidades

- Prediccion de la siguiente edicion de codigo (next-edit) en un fichero abierto: el modelo sugiere cambios a partir del contexto del codigo y de ediciones previas.
- Autocompletado de codigo orientado a editores (code-completion) en flujos tipo CursorTab.
- Integracion con editores de codigo mediante servidores o plugins de llama.cpp/Ollama (etiquetas zed y neovim).
- Generacion de texto en general (pipeline: text-generation), aunque orientada a la tarea de edicion.
- Inferencia local en hardware consumer o Apple Silicon (evaluado por el autor en Apple M4).
- Soporte de cuantizacion Q4_K_M (tamano ~883 MB) y Q8_0 (~1,54 GB) para equilibrar calidad y recursos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues (idiomas naturales): no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Asistente de edicion en Neovim: el modelo puede integrarse mediante llama.cpp u Ollama como proveedor de sugerencias de next-edit, prediciendo el siguiente cambio coherente tras una edicion manual, con un quant Q4_K_M de ~883 MB apto para portatiles.
- Autocompletado en Zed: la etiqueta "zed" indica compatibilidad con flujos de edicion de Zed; se usaria como backend local de sugerencias sin enviar codigo a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Edicion predictiva en entornos sin GPU: al caber en 883 MB con Q4_K_M, puede ejecutarse en CPU o en Apple Silicon (evaluado en M4 con mediana de 759 ms en cursortab-eval), lo que permite editores locales en equipos modestos.
- Revision de cambios repetitivos en refactorizaciones: cuando un desarrollador aplica un cambio en una parte del codigo, el modelo puede sugerir la edicion analoga en otras localizaciones, aprovechando su entrenamiento en prediccion de ediciones.
- Prototipado de plugins de autocompletado: el modelo sirve como base para evaluar ideas de UX de sugerencias (aceptar/rechazar, latencia percibida) antes de invertir en modelos mas grandes, gracias a su tamano reducido y a los datos de latencia declarados.
- Pipelines internos de asistencia al desarrollo en organizaciones: se puede desplegar con Ollama o llama.cpp en estaciones de trabajo y usar como asistente de edicion de codigo con licencia Apache 2.0 sin restricciones de redistribucion para uso comercial, aunque con alcance limitado a edicion/autocompletado.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Los datos declarados por el autor (no verificados) corresponden a evaluaciones propias de la tarea de next-edit en Apple M4:

| Conjunto | Quant | Tamano (bytes) | Mediana (ms) | p90 (ms) | CursorTab score | deltaChrF | Ediciones exactas | Sugerencias no deseadas | Cambios extra |
|---|---|---|---|---|---|---|---|---|---|
| cursortab-eval (25 ediciones y 25 controles, decodificacion estandar) | Q4_K_M | 883.289.056 | 759 | 1159 | 0.33 | 42.6 | 3/25 | 3/25 | no disponible |
| cursortab-eval (25 ediciones y 25 controles, decodificacion estandar) | Q8_0 | 1.537.269.856 | 1029 | 1581 | 0.33 | 43.5 | 3/25 | 3/25 | no disponible |
| paired-nearby-changes (20 fragmentos y 20 controles, decodificacion estandar) | Q4_K_M | no disponible | 2435 | 3434 | 0.6 | 70.4 | 13/20 | 0/20 | 2/20 |
| paired-nearby-changes (20 fragmentos y 20 controles, decodificacion estandar) | Q8_0 | no disponible | 3102 | 4777 | 0.61 | 71.6 | 14/20 | 0/20 | 1/20 |
| cursortab-eval (ngram-cache y ngram-simple) | Q4_K_M | no disponible | 669 | 1225 | 0.33 | 42.6 | 3/25 | 3/25 | no disponible |
| cursortab-eval (ngram-cache y ngram-simple) | Q8_0 | no disponible | 937 | 2577 | 0.33 | 43.5 | 3/25 | 3/25 | no disponible |
| paired-nearby-changes (ngram-cache y ngram-simple) | Q4_K_M | no disponible | 2319 | 3424 | 0.6 | 70.4 | 13/20 | 0/20 | 2/20 |
| paired-nearby-changes (ngram-cache y ngram-simple) | Q8_0 | no disponible | 1715 | 3994 | no disponible | no disponible | no disponible | no disponible | no disponible |

Observacion: el incremento de Q4_K_M a Q8_0 mejora marginalmente la calidad (deltaChrF 42,6 frente a 43,5 en cursortab-eval; 13/20 frente a 14/20 de ediciones exactas en paired-nearby-changes) a costa de un tamano casi 1,74 veces mayor y latencias superiores en la mayoria de los casos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano de los ficheros GGUF, un despliegue de Q4_K_M (~883 MB de pesos) deberia requerir del orden de 1-2 GB de memoria total considerando el contexto y el runtime; Q8_0 (~1,54 GB de pesos) del orden de 2-3 GB. Estas cifras son estimaciones derivadas del tamano del fichero, no datos declarados.
- GPU recomendadas: no disponible. El autor evalua en Apple M4 (SoC con memoria unificada), sin datos para NVIDIA u otras.
- Cabe en GPU consumer: si, por tamano de pesos (Q4_K_M < 1 GB; Q8_0 ~1,5 GB), cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente; no hay mediciones publicadas por el autor para tarjetas concretas.
- Opciones de despliegue: llama.cpp y Ollama (ambos en los tags del repositorio); endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput estimados: segun datos del autor en Apple M4, mediana de 759 ms y p90 de 1159 ms en cursortab-eval con Q4_K_M (669 ms / 1225 ms con ngram-cache y ngram-simple); en paired-nearby-changes, mediana de 2435 ms y p90 de 3434 ms con Q4_K_M. Con Q8_0, medianas de 1029 a 3102 ms segun conjunto. No se reportan tokens/s ni throughput.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables de la misma categoria (modelos de next-edit de ~1,5B en GGUF). Como referencia estructural dentro de la propia informacion:

| Modelo | Parametros | Formato | Tamano Q4_K_M | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sweepai/sweep-next-edit-1.5B | 1.445.014.016 (~1,5B) | no disponible (modelo base sin cuantizar) | no aplica | no disponible en la informacion proporcionada | Hugging Face (modelo base referenciado) |
| strangelab/Sweep-Next-Edit-1.5B-GGUF (este modelo) | 1.445.014.016 (~1,5B) | GGUF | 883.289.056 bytes | Apache 2.0 | Hugging Face, 562 descargas |

Alternativas como CodeGemma, StarCoder2-3B, Qwen2.5-Coder-1.5B o DeepSeek-Coder-1.3B son modelos de autocompletado/generacion de codigo de tamano comparable, pero no se dispone en la informacion proporcionada de datos que permitan una comparacion numerica rigurosa con este modelo; por tanto, la comparativa con alternativas se considera no disponible.

## Limitaciones y advertencias

- Alcance de tarea: el modelo esta especializado en next-edit y autocompletado de codigo; no hay evidencia en la informacion disponible de capacidades de chat, razonamiento general, matematicas o tool calling.
- Contexto: la longitud de contexto no esta declarada, lo que impide planificar su uso en ficheros grandes o repositorios con mucho contexto.
- Idiomas: los idiomas soportados no estan declarados; no se garantiza un buen comportamiento multilingue.
- Calidad medida por el autor: los resultados (CursorTab score 0,33 en cursortab-eval y 0,60-0,61 en paired-nearby-changes) proceden de evaluaciones propias, marcadas como no verificadas; deben tomarse como orientativas.
- Sugerencias no deseadas: en cursortab-eval se registran 3/25 sugerencias no deseadas con Q4_K_M y Q8_0, advertencia relevante para integrarlo en editores sin un mecanismo de filtrado o aceptacion explicita.
- Latencia: las medianas reportadas (759-3102 ms en Apple M4) pueden ser altas para UX de autocompletado inmediato; conviene validar en el hardware objetivo.
- Licencia: Apache 2.0 permite uso comercial y redistribucion, con las obligaciones habituales de la licencia (mantener avisos y la licencia); no obstante, el modelo base sweepai/sweep-next-edit-1.5B no declara su licencia en la informacion proporcionada, lo que conviene verificar antes de un uso comercial.
- Produccion: sin datos sobre sesgos, riesgo de alucinacion en codigo, ni pruebas de robustez; se recomienda limitar su uso a sugerencias revisables por el desarrollador.
- Arquitectura y entrenamiento desconocidos: impiden evaluar riesgos especificos de datos de entrenamiento (por ejemplo, inclusion de codigo con licencias copyleft).

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Sweep-Next-Edit-1.5B-GGUF
- Modelo base: https://huggingface.co/sweepai/sweep-next-edit-1.5B (referenciado en los metadatos como base_model)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
