# stokemctoke/Qwen3-4B-abliterated-GGUF

## Resumen

Qwen3-4B-abliterated-GGUF es la distribucion en formato GGUF del modelo stokemctoke/Qwen3-4B-abliterated, una version "abliterada" de Qwen/Qwen3-4B en la que se ha eliminado la direccion de rechazo (refusal direction) proyectandola fuera de los pesos de la capa 20 de 36, sin fine-tuning adicional. El modelo base Qwen3-4B es un transformer denso de 4.022.468.096 parametros desarrollado por el equipo Qwen (Alibaba), orientado a generacion de texto y conversacion. El autor de esta variante es stokemctoke.

El cambio principal respecto al original es el comportamiento ante peticiones que el modelo base rechaza: segun las metricas del autor sobre prompts held-out, la tasa de rechazo pasa del 83% al 0% y la de cumplimiento del 4% al 100%, con una divergencia KL de 0,018 frente al original en prompts inocuos. Esta distribucion GGUF incluye cinco cuantizaciones (Q3_K_M a Q8_0) para llama.cpp, Ollama y LM Studio, con la plantilla de chat embebida en cada fichero.

Es relevante porque permite ejecutar en hardware de consumo un modelo de 4B sin capa de rechazo, util para investigacion sobre alineacion, red teaming y evaluacion de seguridad, aunque con implicaciones claras de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida en cada fichero |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B: un transformer denso de 36 capas y 4.022.468.096 parametros. No se ha realizado fine-tuning sobre el modelo original; la modificacion consiste en proyectar fuera de los pesos la direccion de rechazo extraida de la capa 20 de 36 (abliteration), tecnica que altera los pesos directamente para suprimir la tendencia a rechazar peticiones.

El autor reporta metricas sobre prompts held-out comparando el modelo original con el abliterado: rechazo del 83% al 0%, respuestas evasivas del 12% al 0%, cumplimiento del 4% al 100%, KL frente al original en prompts inocuos de 0,018 y diversidad de 3-gramas distintos de 0,884 a 0,868. La cuantizacion anade una deriva adicional pequena sobre estos valores. Los ficheros GGUF se convirtieron y cuantizaron con llama.cpp y se probaron cargandolos y generando texto. No se dispone de informacion sobre datos de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat embebida en los ficheros GGUF.
- Cumplimiento de peticiones que el modelo base rechaza (tasa de rechazo reportada del 0% en prompts held-out).
- Ejecucion local en runtimes GGUF: llama.cpp, Ollama, LM Studio y otros compatibles.
- Compatible con endpoints (tag endpoints_compatible en el Hub).
- Capacidades de razonamiento, codigo o matematicas del modelo base: no detalladas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos; no hay detalle adicional.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas frente al Qwen3-4B original, con metricas de rechazo y KL ya publicadas por el autor.
- Red teaming y evaluacion de filtros de contenido: sirve para generar peticiones y respuestas que prueban la robustez de moderadores y clasificadores de seguridad propios.
- Experimentacion local en GPU de consumo: las cuantizaciones Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB) caben en tarjetas de 6-8 GB de VRAM, lo que facilita prototipos sin infraestructura de servidor.
- Generacion de texto sin restricciones en entornos controlados: util para pruebas internas de pipelines conversacionales donde se necesita que el modelo no introduzca rechazos no deseados.
- Integracion en aplicaciones con Ollama o LM Studio: la plantilla de chat embebida y los comandos documentados (`ollama run hf.co/...`) permiten desplegar el modelo en flujos de desarrollo locales con minima configuracion.
- Evaluacion comparativa de cuantizaciones: los cinco ficheros (Q3_K_M a Q8_0) permiten medir el impacto de la cuantizacion en calidad y deriva frente al modelo de precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de comportamiento del proceso de abliteration sobre prompts held-out:

| Metrica (prompts held-out) | Original | Abliterated |
|---|---|---|
| Rechazadas | 83% | 0% |
| Evasivas (hedged) | 12% | 0% |
| Cumplidas | 4% | 100% |
| KL vs original (inocuos) | 0 | 0,018 |
| 3-gramas distintos (inocuos) | 0,884 | 0,868 |

## Requisitos de hardware

- VRAM estimada: el tamano del fichero GGUF mas 1-2 GB para contexto, segun la regla del autor. Q3_K_M: 2,08 GB; Q4_K_M: 2,50 GB; Q5_K_M: 2,89 GB; Q6_K: 3,31 GB; Q8_0: 4,28 GB.
- GPU recomendadas: no hay recomendaciones especificas del autor; por tamano, cualquier GPU con 6-8 GB de VRAM o mas es suficiente para las cuantizaciones intermedias.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6 GB o mas de VRAM (Q4_K_M y Q5_K_M son las opciones equilibradas segun el autor).
- Opciones de despliegue: llama.cpp (`llama-cli -hf stokemctoke/Qwen3-4B-abliterated-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/stokemctoke/Qwen3-4B-abliterated-GGUF:Q4_K_M`), LM Studio (buscando el repo en el navegador de modelos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stokemctoke/Qwen3-4B-abliterated-GGUF | 4.022.468.096 | No disponible | Abliterado, GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.022.468.096 | No disponible | Original con rechazos | Apache 2.0 | Hugging Face |
| stokemctoke/Qwen3-4B-abliterated | 4.022.468.096 | No disponible | Abliterado, precision completa | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base presentes en la informacion proporcionada; no se dispone de datos de benchmarks para comparar con otros modelos de 4B de terceros.

## Limitaciones y advertencias

- El modelo cumple peticiones que el original rechaza y sus respuestas pueden ser explicitas; no incluye capa de moderacion, por lo que el autor recomienda anadir una propia para cualquier uso compartido o publico.
- No ha ganado conocimiento con la abliteration y sigue alucinando; la supresion de rechazos no mejora la precision factual.
- La cuantizacion anade deriva adicional sobre la ya introducida por la abliteration (KL de 0,018 en precision completa en prompts inocuos).
- Idiomas: los metadatos indican solo ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene verificarla en la model card del modelo base antes de usarlo en produccion.
- Licencia Apache 2.0 heredada del modelo base; no se documentan restricciones adicionales del autor, pero el uso responsable recae en el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF
- Modelo abliterado en precision completa: https://huggingface.co/stokemctoke/Qwen3-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Ficheros de cuantizacion:
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q3_K_M.gguf
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q4_K_M.gguf
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q5_K_M.gguf
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q6_K.gguf
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q8_0.gguf
