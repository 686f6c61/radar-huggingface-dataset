# North-ML1/Aurora-Proelia

## Resumen

Aurora Proelia es un modelo de lenguaje causal en ingles de 221 millones de parametros publicado por North ML (organizacion North-ML1 en Hugging Face). Se trata de la release del checkpoint Proelia v9, presentado por el autor como el mejor checkpoint preservado de sus experimentos conversacionales previos, empaquetado para funcionar con la API estandar `Auto*` de Hugging Face Transformers mediante codigo personalizado (`trust_remote_code=True`).

El modelo esta disenado explicitamente para inferencia local ligera: conversaciones cortas, respuestas de identidad y explicaciones concisas sobre CPU, Apple Silicon o CUDA. No pretende competir con modelos frontera; el propio autor lo describe como un componente pequeno dentro de sistemas de retrieval o tool-use, donde la busqueda, la seleccion de fuentes y la validacion de respuestas quedan en la aplicacion circundante.

La relevancia de esta ficha es acotada: se trata de un modelo de investigacion con 45 descargas, sin licencia open source, con arquitectura propietaria "Aurora" y un vocabulario de solo 16.000 tokens. Su interes practico esta en experimentacion local de bajo coste y en el estudio de arquitecturas causales compactas, no en despliegues de produccion con requisitos de calidad o soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aurora causal language model (transformer causal, codigo personalizado) |
| Parametros totales | 221.278.208 (segun safetensors); 206.942.208 segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el ejemplo oficial usa `torch.float32`) |
| Idiomas soportados | ingles (en) |
| Licencia | other (North ML reserva derechos; no se concede licencia open source) |
| Formato de pesos | safetensors, con archivos de arquitectura personalizada para `trust_remote_code=True` |
| Vocabulario | 16.000 tokens |
| Decodificacion recomendada | greedy (`do_sample=False`) para salida reproducible |
| Hardware objetivo | CPU, Apple Silicon o CUDA |
| Libreria | transformers |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como "Aurora causal language model", un transformer causal de implementacion propietaria que requiere cargar codigo remoto (`trust_remote_code=True`) junto con los pesos en safetensors. El vocabulario es de 16.000 tokens y la ventana de contexto de 2.048 tokens, cifras coherentes con un modelo compacto orientado a inferencia local. El tokenizador conserva internamente el formato de entrenamiento original `Question: ... Answer:` por detras de la API de chat estandar, lo que implica que `apply_chat_template` actua como capa de adaptacion sobre un esquema de prompts anterior.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, mezcla de expertos). La model card solo indica que esta release corresponde al checkpoint Proelia v9 de la serie de experimentos conversacionales del proyecto. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de esto seria especulativa.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas breves y directas.
- Respuestas a preguntas de identidad e introduccion ("quien eres", presentaciones).
- Explicaciones concisas de conceptos familiares (el autor cita Python y la fotosintesis como ejemplos verificados).
- Conocimiento de hechos comunes y definiciones de nivel introductorio.
- Aplicaciones de retrieval aumentado cuando el texto fuente se proporciona en el prompt.
- Formato de chat mediante `apply_chat_template`, con compatibilidad con la API `AutoModelForCausalLM`.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).
- Multilingue: no; solo ingles.

## Casos de uso

- Asistente local de conversacion corta: el modelo puede mantener intercambios breves en ingles sobre CPU o Apple Silicon sin GPU dedicada, gracias a sus 221 millones de parametros y a la recomendacion de decodificacion greedy. Adecuado para prototipos de interfaz conversacional en local.
- Componente de un pipeline RAG: la aplicacion recupera fragmentos de documentacion, los inserta en el prompt y el modelo redacta una respuesta concisa basada en ese texto. El autor lo plantea explicitamente para este escenario, con validacion posterior en la aplicacion.
- Experimentacion academica con arquitecturas causales compactas: util para estudiar el comportamiento de un transformer de ~200M parametros con vocabulario reducido (16.000 tokens) y contexto de 2.048 tokens en tareas controladas.
- Generacion de respuestas de identidad y onboarding: el checkpoint esta ajustado para preguntas del tipo "quien eres" y presentaciones, por lo que puede emplearse como capa de presentacion en demos de producto o asistentes embebidos.
- Pruebas de integracion con Transformers: sirve como banco de pruebas para validar flujos de `trust_remote_code`, carga de safetensors y plantillas de chat en entornos de CI sin coste de GPU.
- Educacion y divulgacion: explicaciones de una frase sobre conceptos basicos (lenguajes de programacion, biologia elemental) para materiales docentes que requieran respuestas cortas y reproducibles con decodificacion greedy.
- Base para fine-tuning ligero: al ser un modelo pequeno con pesos safetensors, puede ajustarse en un solo equipo para dominios muy acotados, siempre que se respeten las restricciones de licencia.

## Benchmarks y rendimiento

Los unicos datos publicados son comprobaciones internas de ingenieria del autor, no resultados de leaderboards oficiales:

| Comprobacion | Resultado |
|---|---|
| Puerta de chat curada del v9 original | 14/14 |
| Sonda directa de capacidades con 20 prompts | 15/20 |

La sonda cubria identidad, explicaciones cortas, hechos familiares, Python, fotosintesis, transformers, capitales, la Tierra, aprendizaje por refuerzo y aritmetica basica. El autor senala que el modelo fue mas solido en lenguaje conciso y conocimiento familiar, y poco fiable en aritmetica exacta y ciencia abierta. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (221M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica, menos de 2 GB.
- En fp16/bf16 (si se convierte manualmente): alrededor de 0,45 GB de pesos; el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o una RTX 3060 quedan sobredimensionadas para este modelo. Tambien funciona en CPU y Apple Silicon, que es el objetivo declarado.
- Cabe holgadamente en GPU consumer, incluidos portatiles con GPU integrada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI; al requerir codigo personalizado y no publicarse GGUF, estas vias no estan garantizadas.
- Latencia y throughput: no disponibles. El autor recomienda `use_cache=False` en el ejemplo, lo que penaliza la latencia en generaciones largas; con contexto de 2.048 tokens y salidas de 64 tokens, la generacion en CPU es viable pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurora Proelia | 221M | 2.048 | Ingles | other (derechos reservados) | Hugging Face, codigo personalizado |
| GPT-2 small | 124M | 1.024 | Ingles | MIT | Amplia, ecosistema maduro |
| GPT-2 medium | 355M | 1.024 | Ingles | MIT | Amplia, ecosistema maduro |
| SmolLM-135M | 135M | 2.048 | Ingles | Apache 2.0 | Hugging Face, soporte en llama.cpp y Transformers |

La comparativa es orientativa: no se han publicado benchmarks comparables de Aurora Proelia frente a estos modelos, por lo que no es posible establecer una jerarquia de rendimiento. La diferencia principal es de licencia y ecosistema: los alternativos ofrecen licencias permisivas y soporte en multiples runtimes, mientras que Aurora Proelia reserva derechos y depende de codigo personalizado.

## Limitaciones y advertencias

- Licencia restrictiva: no se concede licencia open source; los derechos de licencia y redistribucion estan reservados por North ML. El uso comercial requiere acuerdo explicito con el autor.
- Riesgo de alucinacion: el propio autor advierte que el modelo no verifica hechos y puede equivocarse en aritmetica, temas especializados y ciencia abierta; recomienda validar las respuestas en la aplicacion.
- Sin conocimiento de eventos actuales ni acceso a red; no es un buscador ni una calculadora.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay soporte multilingue declarado.
- Vocabulario reducido de 16.000 tokens, lo que puede penalizar la eficiencia en textos tecnicos o con terminologia poco comun.
- Dependencia de `trust_remote_code=True`: ejecutar codigo remoto implica un riesgo de seguridad que debe evaluarse antes de desplegar; conviene auditar los archivos de arquitectura del repositorio.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita las opciones de despliegue en runtimes ligeros.
- Traccion muy baja (45 descargas, 0 likes) y sin comunidad que valide el comportamiento en produccion.
- Discrepancia menor entre el recuento de parametros de la model card (206.942.208) y el de safetensors (221.278.208); conviene verificar antes de dimensionar recursos.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/Aurora-Proelia
- Organizacion North ML en Hugging Face: https://huggingface.co/North-ML1
- Notas de benchmarks del autor: https://huggingface.co/North-ML1/Aurora-Proelia/blob/main/BENCHMARKS.md
