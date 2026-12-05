# Snowsh1ne/DeepSeek-V4.1-Flash-1017-GSQ-217-Strixolotl

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-217-Strixolotl es una cuantización de 3 bits del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Snowsh1ne. No se trata de un modelo nuevo entrenado desde cero, sino de una compilación de pesos cuantizados con la técnica GSQ (pipeline estilo GPTQ de Xolotl) que asigna un formato de cuantización distinto a cada experto enrutado según estadísticas de calibración. El resultado se empaqueta en un GGUF de 23 partes que suma unos 243 GB, más un stack de borradores MTP para decodificación especulativa.

El objetivo es ejecutar el modelo completo en una única máquina AMD Ryzen AI Max (Strix Halo, gfx1151) con 128 GB de memoria unificada, mediante el motor Strixolotl, un port HIP/ROCm de Xolotl. El modelo base cuenta con 14.225.362.530 parámetros totales según los safetensors publicados, aunque la model card describe una arquitectura MoE con expertos enrutados cuantizados a Q3_K en un 99,4 % y una mitad densa (atención, router, experto compartido) en Q8_0.

Es relevante porque demuestra que es posible servir un MoE de gran tamaño en hardware de consumo de gama alta con memoria unificada, a costa de sacrificar velocidad (unos 11 tok/s con decodificación especulativa) y de depender de un motor propio que no es compatible con llama.cpp, Ollama ni LM Studio. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base DeepSeek-V4.1-Flash-1017), con expertos enrutados y experto compartido |
| Parametros totales | 14.225.362.530 (safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 36-190K) |
| Tipos de cuantizacion | Expertos enrutados: PTQ1_0 (ternario, 1,75 bpw), Q2_0 (2,25 bpw), Q3_K (3,44 bpw); este archivo usa 99,4 % Q3_K. Mitad densa: Q8_0. Borrador MTP: IQ3_XXS en expertos y Q8_0 en el resto |
| Idiomas soportados | no disponible (la calibración incluye datos en chino e inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF dividido en 23 partes (no compatible con gguf-split de llama.cpp), más safetensors del modelo base y archivos auxiliares (experts.json, rank-217.bin, tokenizer, dspark) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incluye un experto compartido y dos tablas Engram de n-gramas de gran tamaño (layers.1 y layers.14, 202,8 GB de filas FP8) que se leen en tiempo de ejecución y no forman parte de esta cuantización. Los expertos nativos del checkpoint están en MXFP4 a unos 4,25 bpw; esta compilación los reduce a Q3_K a 3,44 bpw, manteniendo la mitad densa en Q8_0 para preservar calidad.

La cuantización se realizó con el pipeline GSQ de Xolotl (tools/v41/), que asigna a cada experto enrutado un formato distinto a partir de estadísticas de calibración. La calibración usó 48 secuencias de 8.192 tokens con una composición concreta: agentic_long 18, agent 4, code 8, reason 6, web 2, zh 3, chat 4 y multi 3, con fuentes como flujos reales de coding agéntico con uso de herramientas, prompts imatrix de antirez/ds4, Wikipedia en chino y pile-10k. El profesor fue el checkpoint FP8/FP4 original ejecutado capa por capa en torch. El proceso GPTQ no es reproducible bit a bit, por lo que los checksums identifican este archivo exacto.

Como innovación destacable, el repo incluye un stack de borradores MTP (mtp.0-2) para decodificación especulativa DSpark, que propone hasta 4 tokens y los verifica en una pasada batcheada con muestreo especulativo exacto, preservando la distribución del modelo a cualquier temperatura.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Generación de código y flujos de trabajo agénticos con uso de herramientas (la calibración se centró en coding agéntico multi-turno).
- Razonamiento multi-paso y sesiones de agente largas, con reutilización de caché de prompt (alrededor del 99 % de tokens reutilizados al extender una conversación).
- Decodificación especulativa con el stack MTP propio del checkpoint (DSpark).
- Soporte multilingüe parcial: la calibración incluye datos en chino e inglés, aunque no se detalla la cobertura completa.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistente de coding agéntico local: el modelo puede gestionar sesiones multi-turno con uso de herramientas sobre un único equipo Strix Halo, aprovechando la reutilización de caché de prompt para mantener contexto entre turnos.
- Servicio de generación de texto en estación de trabajo personal: con 128 GB de memoria unificada se puede ejecutar el modelo completo sin GPU dedicada, adecuado para desarrolladores que quieren privacidad total sin depender de la nube.
- Prototipado de agentes con contexto largo: la model card reporta solicitudes en vivo con contextos de 36-190K tokens, lo que permite probar flujos de agente con documentos extensos.
- Evaluación de cuantizaciones de 3 bits: investigadores pueden comparar la fidelidad de GSQ-217 frente al profesor usando las métricas de ppl y acuerdo top-1 publicadas.
- Investigación en decodificación especulativa: el stack MTP y DSpark permiten estudiar el impacto del muestreo especulativo exacto en la distribución de salida.
- Despliegue de bajo presupuesto en hardware AMD: alternativa a clústeres de GPU para equipos que ya dispongan de Ryzen AI Max y quieran servir un MoE grande con licencia MIT.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas de fidelidad frente al profesor y velocidad medida.

| Metrica | Resultado |
|---|---|
| Brecha de perplejidad frente al profesor (GSQ-217, modo calidad) | +1,61 % |
| Acuerdo top-1 con el profesor (GSQ-217) | 0,874 (mejor en 16 de 17 filas) |
| Brecha de perplejidad de la cuantización anterior GSQ-200 | +2,74 % |
| Acuerdo top-1 de GSQ-200 | 0,854 |
| Perplejidad en el conjunto de calibración (6 secuencias x 8K) | 6,374 frente a 6,365 del profesor (+0,15 %) |
| Acuerdo top-1 en calibración | 0,675 frente a 0,676 |
| Decodificación con DSpark | ~11 tok/s (11,0-11,6 en respuestas de 700 tokens; 10,5 en sesión de 8 turnos) |
| Decodificación sin DSpark | ~9 tok/s (8,8-9,2; 8,3 en 100 solicitudes agénticas) |
| TTFT de turno agéntico | +0,8K ~19-24 s; +2,5K ~44 s; +6,5K ~81-84 s; frío 5,6K ~73 s; frío 15K ~147 s |
| Prefill rápido opcional (--fast-prefill, MMQ) | +2,5K ~27-30 s; +6,5K ~39 s; frío 15K ~67 s |
| Carga del motor | ~33-50 s |

## Requisitos de hardware

- Memoria: se necesita un equipo con 128 GB de memoria unificada (Ryzen AI Max+ 395 / Radeon 8060S, gfx1151) para ejecutar el modelo completo.
- Almacenamiento: SSD NVMe rápido (PCIe 4.0 x4, ~6 GB/s) porque la decodificación depende de lecturas de expertos desde disco; unos 6.000 expertos (80-86 GiB) permanecen en RAM y el resto se lee bajo demanda.
- GPU dedicadas: no aplica; el modelo no está pensado para A100, H100 ni RTX 4090, y no cabe en GPUs de consumo convencionales.
- Despliegue: exclusivamente con el motor Strixolotl (release 0.1.0); no es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: ~11 tok/s con DSpark y ~9 tok/s sin él; un token plano tarda ~112 ms, de los cuales ~32 ms son lecturas de expertos. Un disco más lento reduce la velocidad de decodificación.
- Las tablas Engram (203,1 GB) deben descargarse aparte desde el repo de DeepSeek (shards model-00047 y model-00048, revisión 1bae0e1088993b9b82de08f59de5be5a34e42170) y verificarse con los sha256 indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-217-Strixolotl | 14.225.362.530 | no disponible | 3 bits (Q3_K dominante) | MIT | Hugging Face, motor Strixolotl |
| DeepSeek-V4.1-Flash-1017 (base) | 14.225.362.530 | no disponible | FP8/FP4 (MXFP4 en expertos) | MIT | Hugging Face, requiere ~510 GB |
| GSQ-200 (cuantización anterior del mismo autor) | 14.225.362.530 | no disponible | 3 bits clase | MIT | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría; la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- No es un GGUF estándar: los expertos usan tipos de cuantización por experto que llama.cpp, Ollama y LM Studio no cargan; solo funciona con Strixolotl.
- La decodificación está limitada por el disco (~32 ms de lecturas de expertos por token); un SSD más lento degrada el rendimiento.
- El proceso GPTQ no es reproducible bit a bit: una repetición de la misma receta produce un archivo distinto, por lo que los checksums solo identifican esta versión concreta.
- La cuantización a 3 bits introduce una brecha de perplejidad de +1,61 % y un acuerdo top-1 de 0,874 frente al profesor; no es equivalente al modelo original.
- La decodificación especulativa DSpark no es bit-idéntica a la decodificación greedy plana (alrededor del 1,4 % de tokens greedy difieren), aunque la distribución de salida se preserva a cualquier temperatura.
- Las tablas Engram (203,1 GB) no están incluidas y deben descargarse aparte desde el repo de DeepSeek, con verificación de checksums obligatoria.
- No se documentan sesgos conocidos, cobertura idiomática completa ni resultados de benchmarks estándar; la información sobre idiomas es "no disponible".
- La licencia MIT permite uso comercial, pero el modelo base y sus tablas Engram provienen de DeepSeek y conviene revisar sus términos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snowsh1ne/DeepSeek-V4.1-Flash-1017-GSQ-217-Strixolotl
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de Strixolotl: https://github.com/snowsh1ne/strixolotl
- Release 0.1.0 de Strixolotl: https://github.com/snowsh1ne/strixolotl/releases/tag/0.1.0
- Motor Xolotl original: https://github.com/Indras-Mirror/Xolotl
