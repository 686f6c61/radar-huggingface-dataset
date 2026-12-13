# paraSmaug15/Swift-Qwen4-35B-A3B-GSQ-RCO-Fixed-file

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Fixed-file es un repositorio de pesos cuantizados en formato GGUF para llama.cpp, publicado por el usuario paraSmaug15. No se trata de un modelo entrenado desde cero, sino de un reempaquetado ("repack") de la release `ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF`, que a su vez deriva del trabajo de cuantizacion mixta GSQ-RCO de ISTA-DASLab sobre el modelo base Qwen/Qwen4-35B-A3B. El autor declara explicitamente que no hay recuantizacion ni modificacion de tensores: solo se reorganizan los ficheros para permitir la carga directa en Unsloth Studio.

El modelo base es un Mixture-of-Experts de Qwen con 35B de parametros totales y 3B activos por token (denominacion A3B), lo que lo situa en la categoria de MoE disperso de gran contexto. El repositorio incluye dos shards del cuantizado IQ3_XXS y un fichero de proyeccion multimodal (`mmproj`) en BF16, lo que indica soporte de entrada de imagen ademas de texto.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de distribucion de un MoE grande en cuantizacion agresiva (IQ3_XXS) con vision integrada, pensada para desplegarse en hardware modesto mediante offload de capas MoE a CPU. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado del repositorio (0,9 GB) es incoherente con los ficheros descritos en la model card, lo que se detalla en las advertencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Qwen4-35B-A3B; cuantizacion mixta GSQ-RCO |
| Parametros totales | 35B declarados en el nombre del modelo base (el campo safetensors del repo indica 446.571.248, dato no coherente con el nombre) |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card sugiere configurar 4096 en T4 por limitaciones de VRAM, no por limite del modelo) |
| Tipos de cuantizacion | IQ3_XXS (tier incluido en este repo); GSQ-RCO de precision mixta por tensor; KV cache q4_0 recomendada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) + mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B de parametros totales con 3B activos por token, lo que reduce el coste computacional por inferencia a costa de mantener una huella de memoria cercana a la de un modelo denso de 35B. Sobre esa base, ISTA-DASLab aplico GSQ-RCO, un esquema de cuantizacion de precision mixta que asigna bits por tensor segun su sensibilidad, y UkisAI construyo la release "Swift" con asignaciones por tensor propias. Este repositorio concreto no aporta entrenamiento ni ajuste: es un reempaquetado de los mismos tensores GSQ-RCO sin recuantizar.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones de decodificacion (decodificacion especulativa, atencion lineal) mas alla de la propia arquitectura MoE y del esquema de cuantizacion mixta. La model card menciona un parametro "MTP 2" en la configuracion recomendada para T4, que sugiere soporte de prediccion multi-token, pero no se detalla su funcionamiento.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin validacion independiente en este repo.
- Vision imagen-texto: el repo incluye `mmproj-Qwen4-35B-A3B-BF16.gguf` (903 MB), lo que habilita entrada de imagenes en llama.cpp cuando la vision esta activada.
- Modo texto rapido: la model card indica desactivar la vision para inferencia solo-texto y ganar velocidad.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local de un MoE de 35B en GPU de consumo: con cuantizacion IQ3_XXS y offload de capas MoE a CPU (16-19 capas en el ejemplo de la model card), el modelo puede ejecutarse en una T4 de 15 GB de VRAM y 11 GB de RAM, lo que permite probar un MoE grande sin infraestructura de datacenter.
- Prototipado de asistentes multimodales en local: el `mmproj` incluido permite pasar imagenes junto a texto en llama.cpp, util para demos de captioning, extraccion de datos de capturas o preguntas sobre documentos escaneados.
- Evaluacion de cuantizacion mixta GSQ-RCO: investigadores que quieran medir la degradacion de un MoE bajo IQ3_XXS frente a otros tiers pueden cargar este repo directamente en Unsloth Studio sin renombrar ficheros ni crear carpetas personalizadas.
- Pipelines de generacion de texto por lotes en hardware limitado: al ser un MoE con 3B activos, el coste por token es bajo comparado con un denso de 35B, adecuado para procesar volumenes moderados de texto en una sola GPU pequena.
- Base para fine-tuning con adaptadores sobre GGUF: aunque el repo no documenta entrenamiento, el formato y la licencia Apache 2.0 permiten usarlo como punto de partida en flujos de Unsloth.
- Educacion y experimentacion: ejemplo didactico de como se empaqueta un MoE cuantizado en shards con fichero de vision separado y configuracion de offload por capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. La model card cita una configuracion funcional en T4 de 15 GB de VRAM con 11 GB de RAM, contexto 4096, KV cache q4_0, capas MoE 16-19 en CPU, cache MoE de 4096 MiB y MTP 2.
- GPU recomendadas: no disponibles. La unica referencia concreta es NVIDIA T4 (15 GB).
- GPU de consumo: la configuracion de referencia (T4) es una GPU de gama profesional de bajo consumo; no se confirma funcionamiento en RTX 4090, 3090 u otras consumer.
- Despliegue: llama.cpp y Unsloth Studio (carga directa de los dos shards). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-Fixed-file | 35B (nominal) | 3B | no disponible | IQ3_XXS, GSQ-RCO | Apache 2.0 | GGUF en HF, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B (nominal) | 3B | no disponible | GSQ-RCO, varios tiers | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | safetensors (BF16 y otros) | Apache 2.0 | HF |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- Incoherencia de datos: el campo safetensors del repo indica 446.571.248 parametros, mientras que el nombre del modelo y la model card hablan de 35B. El tamano del repositorio (0,9 GB) tampoco cuadra con dos shards IQ3_XXS de un modelo de 35B ni con un shard BF16 de 41 GB citado en la model card.
- Repo sin validacion: 0 descargas y 0 likes; no hay evidencia de que la carga directa en Unsloth Studio funcione mas alla de la afirmacion del autor.
- Cuantizacion agresiva: IQ3_XXS degrada la calidad frente a Q4_K_M o Q5_K_M, especialmente en razonamiento y codigo; no se aportan mediciones de perplexity ni benchmarks.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones especificas para este cuantizado.
- Idiomas: no se documenta que idiomas soporta el modelo base ni si la cuantizacion afecta de forma desigual a lenguas distintas del ingles.
- Contexto: la configuracion recomendada (4096 tokens) es muy inferior al contexto nativo probable del modelo base; usarlo en produccion con ventanas largas requiere mas VRAM de la disponible en T4.
- Licencia: Apache 2.0 permite uso comercial, pero el repo no incluye un fichero LICENSE verificable en la informacion proporcionada; conviene revisar los terminos del modelo base Qwen y de la release original de ISTA-DASLab.
- Cadena de autoría: al ser un repack de terceros sin recuantizar, cualquier problema de los tensores GSQ-RCO originales se hereda sin posibilidad de correccion en este repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/paraSmaug15/Swift-Qwen4-35B-A3B-GSQ-RCO-Fixed-file
- Release original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ISTA-DASLab (GSQ-RCO): no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
