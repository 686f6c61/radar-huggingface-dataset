# OpenLLM-France/Luciole-23B-Instruct-1.1-FP8

## Resumen

Luciole-23B-Instruct-1.1-FP8 es la versión cuantizada a FP8 del modelo Luciole-23B-Instruct-1.1, desarrollado por LINAGORA dentro del consorcio OpenLLM-France, un proyecto financiado por Bpifrance en el marco de France 2030. El modelo base es un transformer de 23.216.467.968 parámetros (aproximadamente 23,2 mil millones) orientado a generación de texto y conversación, con especial atención al francés y al inglés. Esta variante FP8 reduce el peso del repositorio a 24,8 GB y está pensada para servirse con vLLM sobre GPUs con soporte nativo de FP8.

La relevancia de esta ficha radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) para despliegues en producción de un modelo de tamano medio-grande con acento explícito en el idioma francés, un nicho tradicionalmente cubierto por modelos propietarios o por adaptaciones de modelos angloparlantes. La cuantización FP8 permite reducir los requisitos de VRAM y aumentar el throughput sin recurrir a formatos de menor precisión como INT4, manteniendo una calidad cercana al modelo original en pesos de 16 bits.

El modelo se distribuye en formato safetensors con el esquema compressed-tensors y está etiquetado con el tag "nemotron", lo que sugiere una arquitectura derivada de la familia Nemotron de NVIDIA, aunque la model card no detalla la arquitectura interna. Esta ficha se limita a los datos disponibles publicamente en Hugging Face y en la web del proyecto OpenLLM-France.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag "nemotron"; detalles internos no disponibles) |
| Parametros totales | 23.216.467.968 (≈23,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato compressed-tensors); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag "nemotron" y la designacion como transformer de 23,2 mil millones de parametros. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni si emplea tecnicas como attention lineal o decodificacion especulativa. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

Lo que si se documenta es el proceso de cuantizacion: esta variante FP8 se genero con LLM Compressor (herramienta del proyecto vLLM) y se empaqueta en el formato compressed-tensors de Neural Magic, compatible con transformers y con vLLM. La cuantizacion FP8 requiere hardware con soporte nativo, es decir, GPUs NVIDIA Hopper (H100), Ada Lovelace (L40S, RTX 4090) o Blackwell. El modelo base Luciole-23B-Instruct-1.1 se distribuye por separado y presumiblemente contiene los detalles completos de entrenamiento, no incluidos en esta ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno en frances e ingles.
- Modelo ajustado para instrucciones (variante Instruct), lo que implica seguimiento de directrices y formato conversacional.
- Razonamiento y respuesta a preguntas en los dos idiomas soportados.
- Generacion de codigo: no confirmada explicitamente en la model card, pero plausible en un modelo Instruct de este tamano; se indica como no verificada.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues limitadas a frances e ingles segun los tags oficiales.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en frances: el modelo puede gestionar conversaciones multi-turno en frances con calidad nativa, adecuado para empresas que operan en Francia y necesitan un asistente que no dependa de traduccion automatica desde el ingles.
- Generacion de contenido editorial en frances: redaccion de articulos, resumenes y textos corporativos, aprovechando el enfasis del modelo en este idioma y su licencia Apache 2.0 para uso comercial sin restricciones.
- Asistentes internos bilingues frances-ingles: despliegue en vLLM sobre GPUs Hopper o Ada para servir a empleados de organizaciones con presencia en ambos mercados.
- Clasificacion y extraccion de informacion: procesamiento de documentos en frances (contratos, informes) para tareas de resumen y extraccion estructurada, con la ventaja de la cuantizacion FP8 para reducir costes de inferencia.
- Investigacion en PLN francesa: uso como baseline o modelo de referencia en experimentos academicos gracias a su licencia permisiva y a su disponibilidad en Hugging Face.
- Despliegue en produccion con vLLM: el formato compressed-tensors y la cuantizacion FP8 permiten servirlo con `vllm serve` en infraestructura con GPUs Hopper, Ada Lovelace o Blackwell, obteniendo mayor throughput que la version en 16 bits.
- Chatbot educativo o de soporte tecnico: integracion en plataformas de helpdesk para responder consultas en frances con contexto conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 24-26 GB solo para los pesos (23,2 B parametros a 1 byte por parametro mas overhead), mas la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: NVIDIA H100 (Hopper), L40S o RTX 4090 (Ada Lovelace), o GPUs Blackwell, ya que la aceleracion FP8 requiere soporte nativo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) de forma ajustada, con posible necesidad de limitar la longitud de contexto o el tamano de lote; en GPUs con 32 GB o mas (por ejemplo, RTX 5090 si soporta FP8, o A100 40 GB) con mayor holgura.
- Opciones de despliegue: vLLM es el metodo recomendado por el autor (`vllm serve OpenLLM-France/Luciole-23B-Instruct-1.1-FP8`); tambien es compatible con transformers via compressed-tensors. No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con modelos como Mistral, Llama o Gemma. A continuacion se ofrece una comparacion cualitativa basada unicamente en los datos disponibles de cada modelo.

| Modelo | Parametros | Contexto | Licencia | Enfoque idiomatico |
|---|---|---|---|---|
| Luciole-23B-Instruct-1.1-FP8 | 23,2 B | no disponible | Apache 2.0 | Frances e ingles |
| Mistral Small (referencia) | ~24 B | no disponible en esta ficha | Apache 2.0 | Multilingue |
| Llama 3.1 8B Instruct (referencia) | 8 B | 128 K (segun documentacion publica) | Llama Community License | Multilingue |
| Gemma 2 27B (referencia) | 27 B | no disponible en esta ficha | Gemma Terms | Multilingue |

Los datos de los modelos de referencia no proceden de la informacion proporcionada y se incluyen solo como orientacion; se recomienda verificar cada uno en su model card oficial.

## Limitaciones y advertencias

- Idiomas limitados a frances e ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo Instruct sin informacion sobre alineamiento, existe riesgo de respuestas sesgadas o inapropiadas.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- La cuantizacion FP8 puede introducir una ligera degradacion de calidad respecto al modelo base en 16 bits; no se han publicado comparativas de rendimiento entre ambas versiones.
- La aceleracion FP8 exige hardware especifico (Hopper, Ada Lovelace o Blackwell); en GPUs sin soporte nativo el modelo puede no funcionar o degradar su rendimiento.
- No se documenta la longitud de contexto, lo que dificulta planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye sin garantias y el autor no ofrece soporte de produccion documentado.
- El tag "nemotron" sugiere una base derivada de NVIDIA Nemotron, pero no se detallan las condiciones de la licencia original ni posibles obligaciones adicionales; conviene revisar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-23B-Instruct-1.1-FP8
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-23B-Instruct-1.1
- Proyecto OpenLLM-France: https://openllm-france.fr/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
