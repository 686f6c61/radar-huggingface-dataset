# steampunque/Inkling-2-Mini-MP-GGUF

## Resumen

Inkling-2-Mini-MP-GGUF es una cuantizacion GGUF de precision mixta del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario steampunque. Se trata de un modelo MoE hibrido con capacidad de vision, entrenado con RL (modo thinking), que acepta entradas de texto e imagen y produce salidas de texto. El repositorio contiene unicamente los pesos cuantizados en formato GGUF, no el checkpoint original.

La relevancia de esta publicacion radica en su estrategia de cuantizacion por capas: aplica Q4_K a las capas FFN de la 0 a la 19 y Q6_K de la 20 a la 23, imitando la distribucion del checkpoint fuente (que usaba QAT NVFP4 en 0..19 y MXFP8 en 20..23). El objetivo es ofrecer un tamano reducido y ejecucion eficiente en CPU offload para equipos con poca VRAM o backends sin soporte para NVFP4/MXFP8.

El modelo base tiene 28.788.294.144 parametros totales segun los safetensors reportados, aunque el autor indica 3.4G parametros por experto MoE y un coste computacional por token de aproximadamente 5.4G parametros debido al bucle de las capas 6..17 (repetidas 3 veces). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con capas bucleadas (loop 6..17 x3) y componentes SSM/attention |
| Parametros totales | 28.788.294.144 |
| Parametros activos | ~3.4G por experto MoE; ~5.4G por token (por el bucle de capas) |
| Longitud de contexto | no disponible (el autor menciona ~85k tokens F16 y ~128k Q8_0 en VRAM de 12G con offload) |
| Tipos de cuantizacion | GGUF mixed precision: Q4_K_664, Q4_K_654, Q4_K_666, Q6_K embedding/output, Q6_K en FFN capas 20..23 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un MoE hibrido con atencion y componentes SSM, con una estructura de capas dividida en preludio (0..5), bucle (6..17, repetido 3 veces) y coda (18..23). El FFN de los expertos tiene longitud 1152 en el modelo original, pero el cuantizador la rellena a 1280 para permitir el uso de cuantizaciones K (bloques de escala de longitud 32 en superbloques de 256) en el tensor ffn_down en lugar de recurrir a cuantizaciones legacy. El checkpoint fuente fue entrenado con QAT usando NVFP4 en las capas 0..19 y MXFP8 en las 20..23.

El modelo base esta entrenado con RL (modo thinking) y tiene capacidad de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion se optimizo sobre un conjunto curado de prompts de test con muestreo greedy, y se dimensiono a aproximadamente 5 bits por peso (bpw) para minimizar la perdida de entropia.

## Capacidades

- Generacion de texto con modo thinking (razonamiento RL).
- Procesamiento de imagenes: acepta entradas de texto e imagen y produce texto (el autor indica que el modo imagen es funcional pero poco preciso en identificacion de aves).
- Razonamiento multi-paso mediante el bloque de pensamiento RL.
- Generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible; el autor menciona "stilted english reasoning" en el bloque RL.
- Capacidad especial: modelo MoE con vision y modo thinking.

## Casos de uso

- Inferencia en equipos con poca VRAM: el autor documenta que con offload de expertos a CPU (`-ot exps=CPU -ngl 99`) se liberan ~85k tokens de contexto F16 o ~128k en Q8_0 en una GPU de 12G (RTX 4070), lo que permite ejecutar el modelo en estaciones de trabajo modestas.
- Despliegue en backends sin soporte NVFP4/MXFP8: al usar exclusivamente cuantizaciones K, el modelo es ejecutable en llama.cpp sobre GPUs y backends que no soportan los formatos del checkpoint original.
- Tareas de razonamiento con modo thinking: util para prompts que requieren descomposicion multi-paso, aunque el autor advierte de inestabilidad con muestreo greedy.
- Procesamiento de imagenes con texto: entrada multimodal para tareas de descripcion o analisis, con precision limitada segun el autor.
- Experimentacion e investigacion: al ser una cuantizacion de un modelo con arquitectura nueva, sirve para evaluar el comportamiento de llama.cpp con capas bucleadas y MoE hibridos.
- Generacion de texto conversacional: el tag `conversational` y `endpoints_compatible` sugieren uso en endpoints de chat, aunque la calidad de formato es irregular segun el autor.
- Pruebas de robustez de cuantizacion: el repositorio documenta comparativas de PPL entre Q4_K_M y Q4_E_H, util para estudiar el impacto de la precision mixta.

## Benchmarks y rendimiento

El autor proporciona una comparativa de perplejidad entre dos cuantizaciones, con la advertencia explicita de que la PPL es "inutil en el mejor de los casos y enganosa en el peor" para estimar el rendimiento del modelo.

| Cuantizacion | Tamano | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 17.5e9 | 6.6 | FFN rellenado para K quants, embedding por defecto |
| Q4_E_H | 17.8e9 | 6.6 | FFN rellenado para K quants, embedding Q6_K, salida Q6_K |

El autor indica que Q4_K_M es ligeramente mas pequeno con la misma perplejidad y flops, pero falla en preguntas simples que Q4_E_H resuelve facilmente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta que con offload de expertos a CPU en una RTX 4070 (12G) se obtienen ~85k tokens de contexto F16 y ~128k en Q8_0.
- GPU recomendadas: RTX 4070 (12G) como minimo documentado; GPUs con soporte CUDA para offload de expertos.
- Cabe en consumer GPU: si, con offload de expertos a CPU (`-ot exps=CPU -ngl 99`).
- Opciones de despliegue: llama.cpp (build b12833 mencionado por el autor); no se confirma soporte de vLLM, Ollama o TGI.
- Latencia y throughput: ~11 tokens/s en un equipo con i9-9900K y RTX 4070 con offload de expertos a CPU; ~1 tps con CUDA+RPC en llama.cpp b12833 (calificado como inutilizable por el autor).
- El coste computacional por token se duplica a ~5.4G parametros por el bucle de capas 6..17, lo que ralentiza la generacion con offload en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico punto de comparacion interno es la cuantizacion Q4_K_M del mismo modelo:

| Modelo | Parametros | Contexto | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MP-GGUF (Q4_E_H) | 28.8B totales, ~5.4G/token | no disponible | 6.6 | Apache-2.0 | Hugging Face |
| Inkling-2-Mini-MP-GGUF (Q4_K_M) | 28.8B totales | no disponible | 6.6 | Apache-2.0 | Hugging Face |
| Modelos alternativos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Inestabilidad con muestreo greedy: el modelo entra en bucles de repeticion y generaciones infinitas en algunos prompts; se mitiga con muestreo por temperatura.
- Formato de salida irregular: el autor describe el formato como "goofy", con tokens especiales de formato inconsistentes y sin seguir el prefijo estandar de bloque think / resultado.
- Precision limitada en vision: el modo imagen es funcional pero poco preciso en identificacion de aves.
- Perplejidad no fiable: el propio autor advierte que la PPL es enganosa para estimar el rendimiento real del modelo.
- Rendimiento lento con offload: ~11 tps con CPU offload en un 9900K/4070; ~1 tps con CUDA+RPC, lo que lo hace inutilizable en esa configuracion.
- Arquitectura nueva y soporte en evolucion: llama.cpp esta anadiendo caracteristicas rapidamente; el comportamiento puede cambiar entre versiones.
- Idiomas: no se documentan; el razonamiento RL parece limitado al ingles.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre calidad ni sobre el checkpoint base.
- Similitudes subjetivas con gpt-oss en estilo de razonamiento y uso de tokens especiales, segun el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/Inkling-2-Mini-MP-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
