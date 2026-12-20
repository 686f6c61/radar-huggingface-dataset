# rasyosef/LFM3-1.7B-DSpark-GGUF

## Resumen

LFM3-1.7B-DSpark-GGUF es la version cuantizada en formato GGUF de un modelo borrador (draft model) disenado para decodificacion especulativa con el algoritmo DSpark sobre el modelo objetivo LFM3-1.7B de LiquidAI. Lo publica el usuario rasyosef y su proposito no es generar texto de forma autonoma, sino acelerar la inferencia del modelo objetivo proponiendo bloques de tokens que el modelo grande verifica de forma exacta.

El artefacto es un "sidecar" independiente que contiene unicamente el drafter: 4 capas de atencion, una cabeza Markov de rango 256, una cabeza de confianza, tamano de bloque 8 y un vocabulario de borrador de 32.000 tokens. Los embeddings de tokens y la LM head se comparten con el modelo objetivo en el momento de la carga, por lo que debe emparejarse obligatoriamente con un GGUF de LFM3-1.7B.

Su relevancia actual radica en que la decodificacion especulativa DSpark ya esta integrada en la rama principal de llama.cpp (PR ggml-org/llama.cpp #25173), lo que permite obtener aceleraciones de generacion sin sacrificar exactitud: el modelo objetivo verifica cada token propuesto, de modo que la salida greedy es identica a la del objetivo en solitario. El repositorio ocupa 1,6 GB y acumula 6.056 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft model con 4 capas de atencion, cabeza Markov de rango 256 y cabeza de confianza (decodificacion especulativa DSpark) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado y no debe inferirse el tamano a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo LFM3-1.7B) |
| Tipos de cuantizacion | BF16, F16, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter especializado para decodificacion especulativa por bloques. Consta de 4 capas de atencion, una cabeza Markov de rango 256 que modela las dependencias entre tokens consecutivos dentro del bloque propuesto, una cabeza de confianza que estima la probabilidad de aceptacion de cada token y un tamano de bloque de 8. El vocabulario de borrador se limita a 32.000 tokens, mientras que los embeddings de entrada y la LM head se toman prestados del modelo objetivo LFM3-1.7B en tiempo de carga, lo que reduce drasticamente el numero de parametros propios del sidecar.

No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO; la model card remite al repositorio del modelo base (rasyosef/LFM3-1.7B-DSpark) para los detalles de entrenamiento y las metricas de longitud de aceptacion. La innovacion tecnica clave es que la decodificacion especulativa es exacta: el modelo objetivo verifica cada token propuesto, por lo que la salida greedy coincide con la del objetivo sin drafter, y los tiempos por respuesta reportan `draft_n` y `draft_n_accepted` para monitorizar la tasa de aceptacion.

## Capacidades

- Generacion de texto acelerada como drafter en decodificacion especulativa DSpark sobre LFM3-1.7B.
- Propuesta de bloques de hasta 8 tokens con verificacion exacta por parte del modelo objetivo.
- Cabeza de confianza para estimar la aceptacion de cada token propuesto.
- Cabeza Markov de rango 256 para modelar dependencias intra-bloque.
- Integracion nativa con llama.cpp en la rama principal (PR #25173).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No es un modelo de proposito general: no genera texto de forma autonoma ni soporta tool calling, agentes o vision por si mismo; esas capacidades dependen del modelo objetivo LFM3-1.7B.

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: emparejando este sidecar con un GGUF de LFM3-1.7B (por ejemplo Q8_0) y activando `--spec-type draft-dspark`, se reduce la latencia por token en tareas de generacion interactiva sin alterar la salida greedy.
- Servidores de chat de baja latencia: con `llama-server` y el sidecar cargado, se mejora el tiempo hasta el primer token percibido en conversaciones multi-turno, manteniendo la exactitud del modelo objetivo.
- Despliegue en hardware con presupuesto de memoria ajustado: la variante Q8_0 de 345 MB permite anadir especulacion a un servidor que ya sirve LFM3-1.7B sin un coste de VRAM significativo.
- Evaluacion de tasas de aceptacion: los contadores `draft_n` y `draft_n_accepted` permiten medir la eficacia del drafter en un dominio concreto antes de fijar la configuracion de produccion.
- Investigacion sobre decodificacion especulativa: sirve como referencia reproducible para comparar algoritmos de drafting (DSpark frente a EAGLE, Medusa o draft models clasicos) sobre un objetivo de 1,7B.
- Pipelines de generacion por lotes en CPU o GPU consumer: al ser un sidecar pequeno, se puede combinar con cuantizaciones agresivas del objetivo para maximizar el throughput en equipos modestos.
- Integracion en aplicaciones de codigo o texto tecnico: cualquier flujo que use LFM3-1.7B como generador puede beneficiarse del sidecar sin cambiar el modelo ni el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo base (rasyosef/LFM3-1.7B-DSpark) para las metricas de longitud de aceptacion y los detalles de entrenamiento.

## Requisitos de hardware

- VRAM del sidecar: 641 MB en BF16 o F16; 345 MB en Q8_0. Es memoria adicional a la del modelo objetivo.
- VRAM total: la del GGUF de LFM3-1.7B elegido mas la del sidecar. Con un objetivo Q8_0 de ~1,7B parametros, el conjunto cabe holgadamente en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: cualquier GPU con soporte CUDA, Metal o Vulkan en llama.cpp; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son validas, aunque el cuello de botella sera el modelo objetivo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6-8 GB de VRAM o mas, y tambien en CPU con `-ngl 0` si se acepta menor throughput.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con `--spec-type draft-dspark`; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica que la cuantizacion del objetivo es la principal palanca de velocidad y calidad, independiente de este archivo, y que el tamano de bloque se lee de los metadatos del sidecar (n-max se limita a ese valor).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DSpark-GGUF (este) | Draft sidecar DSpark para LFM3-1.7B | 641 MB (BF16/F16) / 345 MB (Q8_0) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Llama-3.2-1B-Instruct-DSpark-GGUF | Draft sidecar DSpark para Llama-3.2-1B-Instruct | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Qwen3-1.7B-DSpark-GGUF | Draft sidecar DSpark para Qwen3-1.7B | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Phi-4-mini-instruct-DSpark-GGUF | Draft sidecar DSpark para Phi-4-mini-instruct | No disponible | No disponible | No disponible | GGUF en Hugging Face |

Los modelos comparables pertenecen a la misma familia DSpark GGUF del mismo autor y se diferencian unicamente por el modelo objetivo al que acompanan; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un GGUF de LFM3-1.7B como objetivo, el sidecar no puede generar texto.
- Los embeddings y la LM head se comparten con el objetivo en tiempo de carga; emparejarlo con un objetivo distinto de LFM3-1.7B producira resultados incorrectos.
- La salida greedy es exacta respecto al objetivo, pero la decodificacion especulativa no garantiza la misma salida en muestreo con temperatura si cambia la implementacion del muestreo.
- El vocabulario de borrador esta limitado a 32.000 tokens, por lo que la tasa de aceptacion puede degradarse en dominios con vocabulario especializado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del drafter; estos dependen del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo LFM3-1.7B de LiquidAI antes de desplegar en produccion.
- La cuantizacion del objetivo es la principal palanca de calidad y velocidad; el sidecar solo aporta aceleracion.
- El recuento de parametros del Hub no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark-GGUF
- Modelo base (drafter sin cuantizar): https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- Modelo objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- PR de llama.cpp con soporte DSpark: https://github.com/ggml-org/llama.cpp/pull/25173
- Llama-3.2-1B-Instruct-DSpark-GGUF: https://huggingface.co/rasyosef/Llama-3.2-1B-Instruct-DSpark-GGUF
- Llama-3.2-3B-Instruct-DSpark-GGUF: https://huggingface.co/rasyosef/Llama-3.2-3B-Instruct-DSpark-GGUF
- Qwen3-1.7B-DSpark-GGUF: https://huggingface.co/rasyosef/Qwen3-1.7B-DSpark-GGUF
- Qwen3.5-2B-DSpark-GGUF: https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-GGUF
- gemma-4-E2B-it-dspark-GGUF: https://huggingface.co/rasyosef/gemma-4-E2B-it-dspark-GGUF
- gemma-4-E4B-it-dspark-GGUF: https://huggingface.co/rasyosef/gemma-4-E4B-it-dspark-GGUF
- Phi-4-mini-instruct-DSpark-GGUF: https://huggingface.co/rasyosef/Phi-4-mini-instruct-DSpark-GGUF
