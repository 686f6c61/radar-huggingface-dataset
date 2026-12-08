# TimeSeriesDave/clearleaf-qwen3-1.7b-referral-GGUF

## Resumen

Clear Leaf Qwen3 1.7B (referral reading) es un ajuste fino de Qwen/Qwen3-1.7B desarrollado por TimeSeriesDave para una tarea muy concreta dentro de la aplicacion Clear Leaf de admision de derivaciones (referrals): extraer datos de las lineas de un documento que las reglas escritas de la aplicacion no han podido interpretar. No es un asistente general ni un modelo medico: no diagnostica, no triage y no da consejos. Su funcion es rellenar huecos en una extraccion de informacion estructurada.

El modelo parte de la arquitectura transformer densa de Qwen3 con 1.720.574.976 parametros totales y se ha afinado mediante LoRA (rango 16, todas las capas lineales) sobre 2.482 peticiones de entrenamiento y 241 de validacion generadas a partir de 2.000 derivaciones ficticias. El resultado se ha fusionado con la base y convertido a GGUF de 8 bits (Q8_0), con un unico archivo de 1,83 GB pensado para ejecutarse en Ollama.

Su relevancia es acotada pero ilustrativa: demuestra un patron de uso de modelos pequenos como complemento determinista de un pipeline basado en reglas, con validacion estricta de cada valor devuelto (debe aparecer palabra por palabra en la linea citada) y temperatura cero. La licencia es no comercial (CC BY-NC 4.0) sobre las contribuciones de ajuste, mientras que el material upstream de Qwen conserva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), unico archivo publicado (1,83 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC 4.0 para las contribuciones de ajuste; Apache 2.0 para el material upstream de Qwen |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B sin modificaciones estructurales. Sobre la base en 16 bits sin cuantizar se aplico un LoRA plano de rango 16 sobre todas las capas lineales. Los datos de entrenamiento consisten en 2.482 peticiones de entrenamiento y 241 de validacion, capturadas del propio codigo de peticiones de la aplicacion sobre 2.000 derivaciones ficticias generadas. No se uso ningun modelo profesor ni datos reales de pacientes. El entrenamiento consistio en 2 pasadas durante 137 minutos en una RTX 4070 Laptop de 8 GB.

El adaptador se fusiono con la base, se convirtio a GGUF con llama.cpp y se cuantizo a 8 bits (Q8_0). Las 25 derivaciones de test no se usaron ni para entrenamiento ni para seleccion del checkpoint. No se documentan innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, etc.); la contribucion es exclusivamente el ajuste de comportamiento para la tarea de extraccion.

## Capacidades

- Extraccion de informacion estructurada a partir de lineas de texto no interpretadas por reglas, en el dominio concreto de derivaciones medicas ficticias.
- Relleno de huecos: solo puede completar campos vacios, nunca sobrescribir valores ya encontrados por las reglas.
- Citacion de la linea de origen: cada valor devuelto debe aparecer literalmente en la linea citada o se descarta.
- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Procesamiento por lotes pequenos: la aplicacion le muestra como maximo 24 lineas por peticion.
- Ejecucion con thinking desactivado, prompt corto y temperatura cero en el pipeline de la aplicacion.
- Idiomas: unicamente ingles, con formatos de direccion, fechas y estructuras de derivacion de estilo australiano.
- No soporta de forma declarada tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso fuera del pipeline descrito.

## Casos de uso

- Extraccion de campos en admision de derivaciones: el modelo recibe solo las lineas que las reglas no pudieron leer (hasta 24) y devuelve valores para campos vacios, validados contra la linea citada. Es el caso de uso principal y el unico probado por el autor.
- Complemento de pipelines deterministas: se inserta como ultimo paso despues de un motor de reglas, actuando solo sobre el residuo no interpretado, lo que limita el riesgo de errores a un subconjunto acotado del documento.
- Procesamiento de lineas de fax empaquetadas o encabezados de carta: la model card indica que las reglas cubren estos formatos y el modelo solo interviene en lo que queda sin leer.
- Despliegue en hardware modesto: con Q8_0 (1,83 GB) cabe completo en una GPU consumer de 8 GB (RTX 4070 Laptop) y funciona en CPU con 8 hilos, con 3,5 GB de memoria pico en Ollama, lo que permite ejecutarlo en portatiles o equipos sin GPU dedicada.
- Prototipado de asistentes de extraccion en dominios regulados: sirve como referencia de patron (reglas primero, modelo despues, validacion literal, temperatura cero) para construir sistemas de captura de datos con supervision humana.
- Evaluacion de ajustes finos pequenos: util como caso de estudio de LoRA de rango 16 sobre un modelo de 1,7B para una tarea estrecha, con metricas de precision y recall documentadas.

## Benchmarks y rendimiento

Los unicos datos publicados son los del pipeline de la aplicacion sobre 25 derivaciones ficticias con 242 detalles, no benchmarks estandar (MMLU, HumanEval, GSM8K no disponibles).

| Ejecucion | Correctos | Erroneos | En blanco | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Solo reglas, sin modelo | 204 | 0 | 38 | 100% | 84,3% |
| Reglas + este modelo (por defecto) | 221 | 0 | 21 | 100% | 91,3% |

Comparativa previa (antes de anadir una regla posterior, mismo prompt corto):

| Ejecucion | Correctos | Erroneos | En blanco | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Reglas + Qwen3 1.7B sin ajustar | 206 | 2 | 34 | 99,0% | 85,1% |
| Reglas + este modelo | 215 | 0 | 27 | 100% | 88,8% |

Frente al modelo sin ajustar, el ajuste gano 10 detalles y perdio 1 (test exacto de McNemar, p = 0,012).

Rendimiento de ejecucion (25 derivaciones, Ollama 0.17.1, Intel Core i9-14900HX, 32 GB RAM, Windows 11):

| Ejecucion | Segundos (25 derivaciones) | Precision | Recall | Memoria pico Ollama |
|---|---:|---:|---:|---:|
| GPU (RTX 4070 Laptop, 8 GB) | 26,0 | 100% | 91,3% | no medida |
| Solo CPU (8 hilos) | 136,6 | 100% | 91,3% | 3,5 GB |
| Solo CPU, Ollama limitado a 4 GB | 138,1 | 100% | 91,7% | 3,5 GB |

Latencia aproximada de 1 a 1,5 segundos por derivacion en la RTX 4070 Laptop. No se midieron equipos con 8 GB de RAM total ni otros procesadores.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 1,83 GB; en la RTX 4070 Laptop (8 GB) el modelo cabe completo en la tarjeta.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (probado en RTX 4070 Laptop); no se documentan pruebas en A100, H100 u otras GPU de datacenter.
- Cabe en GPU consumer: si, en tarjetas de 8 GB como la RTX 4070 Laptop.
- CPU: funciona en CPU con 8 hilos; memoria pico de Ollama de 3,5 GB (probado en Core i9-14900HX con 32 GB de RAM).
- Opciones de despliegue: Ollama (metodo documentado, con Modelfile incluido y nombre `clearleaf-qwen3-1.7b:q8`); al ser GGUF, es compatible con llama.cpp y otros runners GGUF, aunque no se documentan pruebas con vLLM ni TGI.
- Latencia y throughput: 26,0 s para 25 derivaciones en GPU (aprox. 1,04 s por derivacion) y 136,6 s en CPU (aprox. 5,46 s por derivacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clear Leaf Qwen3 1.7B (este modelo) | 1,72B | no disponible | Extraccion de informacion en derivaciones, ajuste LoRA | CC BY-NC 4.0 (ajuste) / Apache 2.0 (upstream) | GGUF en Hugging Face, instalable con Ollama |
| Qwen/Qwen3-1.7B (base sin ajustar) | 1,72B | no disponible | Modelo generalista de texto y razonamiento | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3 1.7B + reglas sin ajuste (referencia del autor) | 1,72B | no disponible | Mismo pipeline sin ajuste fino | Apache 2.0 | Disponible como base |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria; la unica comparacion publicada es contra el Qwen3 1.7B sin ajustar dentro del mismo pipeline (ver seccion de benchmarks).

## Limitaciones y advertencias

- Todos los documentos de entrenamiento y prueba son sinteticos; el rendimiento en derivaciones reales, escaneos o escritura manuscrita es desconocido.
- El test de 242 detalles es pequeno; diferencias de pocos detalles son ruido estadistico.
- Las reglas de la aplicacion se escribieron mirando las 25 derivaciones de test, por lo que la parte de las reglas en cada puntuacion es optimista.
- Solo ingles, con formatos de derivacion, direcciones y fechas de estilo australiano.
- Las puntuaciones corresponden al pipeline completo (reglas, modelo y comprobaciones), no al modelo de forma aislada.
- Fuera del pipeline de la aplicacion el modelo no ha sido probado; sin las comprobaciones de validacion literal nada impide que devuelva un valor incorrecto.
- No es un modelo medico: no diagnostica, no triage y no da consejos; no debe usarse en entorno clinico sin validacion propia y revision por personal de cada resultado.
- Licencia no comercial: las contribuciones de ajuste se ofrecen bajo CC BY-NC 4.0 y no se concede uso comercial de las mismas; el material upstream de Qwen conserva Apache 2.0.
- Riesgo de alucinacion mitigado solo por la validacion externa del pipeline (el valor debe aparecer palabra por palabra en la linea citada); no se documentan evaluaciones de sesgo.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse que las hereda de la base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimeSeriesDave/clearleaf-qwen3-1.7b-referral-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Aplicacion Clear Leaf: https://github.com/DWPortfolioProject/ClearLeaf
- Ollama: https://ollama.com
