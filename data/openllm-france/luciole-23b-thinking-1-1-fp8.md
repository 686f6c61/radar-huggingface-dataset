# OpenLLM-France/Luciole-23B-Thinking-1.1-FP8

## Resumen

Luciole-23B-Thinking-1.1-FP8 es una version cuantizada en FP8 del modelo Luciole-23B-Thinking-1.1, desarrollado por LINAGORA dentro del consorcio OpenLLM-France (proyecto France 2030 financiado por Bpifrance). Se trata de un modelo de generacion de texto y conversacion de 23.216.467.968 parametros, orientado a los idiomas frances e ingles, que incorpora un modo de razonamiento explicito ("thinking"). Esta variante FP8 se ha generado con LLM Compressor y se distribuye en formato compressed-tensors, pensado para servirse con vLLM sobre GPU con soporte nativo de FP8.

El modelo base Luciole-23B-Thinking-1.1 se etiqueta con el tag "nemotron", lo que sugiere que su arquitectura deriva de la familia Nemotron de NVIDIA, aunque la model card disponible no detalla la composicion del dataset de entrenamiento ni el proceso de alineacion. La version FP8 reduce el peso del repositorio a aproximadamente 24,8 GB, lo que facilita el despliegue en infraestructura con memoria limitada frente a los pesos en BF16.

Su relevancia actual radica en que ofrece un modelo de razonamiento de ~23B parametros con licencia Apache 2.0 y foco explicito en frances, un nicho con relativamente pocas opciones abiertas de este tamano. La cuantizacion FP8 permite ademas aprovechar el rendimiento de las GPU Hopper, Ada Lovelace y Blackwell en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag "nemotron"; detalles no disponibles) |
| Parametros totales | 23.216.467.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors, generada con LLM Compressor) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base pertenece a la familia Nemotron (tag "nemotron" en el repositorio), lo que apunta a una arquitectura transformer derivada de los disenos de NVIDIA, pero la model card no especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: la variante FP8 se ha producido con LLM Compressor y se empaqueta en el formato compressed-tensors, compatible con transformers y con el servidor vLLM. Esta cuantizacion reduce el espacio en disco y memoria respecto a los pesos originales, y requiere hardware con soporte nativo de FP8 (NVIDIA Hopper, Ada Lovelace o Blackwell) para aprovechar su aceleracion. No se dispone de informacion sobre el esquema exacto de cuantizacion (por ejemplo, granularidad por canal o por tensor) mas alla de la referencia a compressed-tensors.

## Capacidades

- Generacion de texto y conversacion multi-turno en frances e ingles.
- Modo de razonamiento explicito ("thinking"), segun el nombre del modelo; la model card no detalla el formato exacto de las etiquetas think.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues limitadas a frances e ingles segun los metadatos.
- Vision o audio: no disponible.

## Casos de uso

- Asistencia conversacional en frances: el modelo puede gestionar dialogos multi-turno en frances con un tono natural, adecuado para chatbots de atencion al ciudadano o servicios publicos donde el idioma principal es el frances.
- Razonamiento asistido en documentacion tecnica: gracias a su modo thinking, puede emplearse para descomponer problemas y justificar respuestas paso a paso en tareas de analisis o sintesis de textos.
- Generacion de contenido bilingue frances-ingles: util para redaccion, traduccion asistida y adaptacion de materiales entre ambos idiomas en entornos corporativos.
- Despliegue en produccion con vLLM: al estar en formato compressed-tensors FP8, se integra directamente en pipelines de inferencia con vLLM sobre GPU Hopper, Ada Lovelace o Blackwell, reduciendo coste de memoria frente a BF16.
- Investigacion en IA francesa: sirve como base para experimentos de ajuste fino o evaluacion de modelos abiertos en frances dentro del ecosistema OpenLLM-France.
- Prototipado de asistentes internos: su licencia Apache 2.0 permite integrarlo en herramientas internas de empresas sin restricciones de uso comercial derivadas de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 24,8 GB en FP8, por lo que se necesita al menos ~25 GB de VRAM solo para los pesos, mas memoria para el KV cache y overhead del runtime.
- GPU recomendadas: NVIDIA H100, H200, B200 (Hopper/Blackwell) para aprovechar la aceleracion FP8 nativa; tambien GPU Ada Lovelace como L40S o RTX 4090 (24 GB, al limite y probablemente insuficiente para contexto largo).
- GPU de consumo: una RTX 4090 de 24 GB queda justo por debajo del tamano de los pesos, por lo que no es una opcion comoda; se requeriria cuantizacion adicional (por ejemplo, a 4 bits) no incluida en este repositorio.
- Opciones de despliegue: vLLM es el runtime recomendado explicitamente por el autor (`vllm serve OpenLLM-France/Luciole-23B-Thinking-1.1-FP8`); tambien es compatible con transformers via compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa fiable con otros modelos de ~23B parametros. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse presumiblemente con corpus web, es esperable que herede sesgos presentes en los datos, aunque no se detalla.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de 23B, presenta riesgo de fabricar informacion, especialmente en dominios especializados.
- Limitaciones de contexto e idioma: solo se declaran frances e ingles; la longitud de contexto no esta publicada, lo que impide planificar su uso en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del proyecto OpenLLM-France y de los datos de entrenamiento originales, no detalladas.
- Requisito de hardware: la aceleracion FP8 exige GPU Hopper, Ada Lovelace o Blackwell; en GPU mas antiguas el rendimiento puede degradarse o no ser compatible.
- Falta de informacion sobre tool calling, agentes y contexto: limita su adopcion en pipelines agenticos sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-23B-Thinking-1.1-FP8
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-23B-Thinking-1.1
- Proyecto OpenLLM-France: https://openllm-france.fr/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
