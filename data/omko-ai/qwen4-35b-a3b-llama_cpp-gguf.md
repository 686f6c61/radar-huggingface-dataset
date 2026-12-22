# omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF

## Resumen

omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF es un conjunto de builds cuantizados en formato GGUF del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, preparado para ejecutarse en llama.cpp. Lo publica el usuario omko-ai, que ofrece cuatro niveles de cuantizacion (IQ2_XS, IQ2_S, IQ4_XS y Q4_K_M) mas un codificador de vision en F16 para entrada de imagen, con el objetivo de reducir el peso del modelo manteniendo la mayor fidelidad posible respecto al BF16 original.

La relevancia de esta publicacion reside en que, segun el autor, sus builds IQ2_XS e IQ2_S permiten ejecutar el modelo completo con 131.072 tokens de contexto, la cabeza de borrador MTP y vision en una GPU de 16 GB, algo que no consiguen otros builds publicos de tamano similar. El autor reporta metricas comparativas frente a 13 builds de terceros (bartowski, Unsloth, ISTA) usando "same top token" y KLD medio sobre 854.335 tokens, con ventajas consistentes en su receta Omko Fit v1.

El modelo base es multimodal (texto e imagen) y conversacional, con licencia OOML. El repositorio ocupa 118,1 GB y los pesos completos declarados en metadatos del Hub ascienden a 56.376.690.560 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (56.376.690.560 pesos completos en metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ4_XS, Q4_K_M; codificador de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | OOML (other) |
| Formato de pesos | GGUF (llama.cpp) |
| Entrada | Texto e imagen (mmproj F16) |
| Runtime | llama.cpp build b12969 o superior |
| Tamano del repo | 118,1 GB |
| Receta | Omko Fit v1 |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de inferencia comparable a un modelo denso de 3B. El modelo base incluye una cabeza de borrador MTP (multi-token prediction) que habilita decodificacion especulativa y un codificador de vision para entrada multimodal. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

El trabajo propio de omko-ai es la cuantizacion: la receta Omko Fit v1 produce builds GGUF que, segun el autor, conservan mejor la distribucion de probabilidades del modelo original que los builds de bartowski, Unsloth e ISTA. La evaluacion se realizo sobre 854.335 tokens generados por el modelo BF16 original a partir de 600 prompts de dominios publicos de chat, codigo, uso de herramientas, matematicas y multilingue, sin que esos prompts se usaran para construir los builds. Las metricas empleadas son "same top token" (coincidencia del siguiente token con el original) y KLD medio sobre los 1.024 tokens mas probables del original. Los tamanos reportados excluyen una tabla de embeddings n-grama de 11,5 GB que todos los builds incorporan.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante el codificador de vision mmproj en F16.
- Razonamiento y resolucion de problemas, segun los dominios evaluados (matematicas, codigo, uso de herramientas).
- Generacion de codigo y soporte de tool calling / function calling, segun los datasets de evaluacion empleados.
- Capacidades multilingues, segun los datasets de evaluacion empleados.
- Contexto largo de hasta 131.072 tokens.
- Decodificacion especulativa mediante la cabeza MTP incluida en el modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta texto e imagen y puede atender conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite arrastrar historiales largos y documentos extensos sin truncar.
- Analisis de documentos e imagenes en entornos sin conexion: con el mmproj F16 se pueden procesar capturas, diagramas o paginas escaneadas junto a preguntas en texto, todo dentro de una GPU de 16 GB con los builds IQ2.
- Generacion de codigo asistida en estaciones de trabajo: el soporte de tool calling y el contexto largo permiten integrar el modelo en editores o pipelines locales para autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube.
- Agentes multi-paso con uso de herramientas: la combinacion de contexto de 131.072 tokens, tool calling y decodificacion especulativa MTP hace viable ejecutar bucles de razonamiento y llamadas a funciones en hardware de consumo.
- Despliegue en servidores con llama.cpp: al ser GGUF y compatible con llama.cpp build b12969 o superior, se puede servir mediante el servidor integrado de llama.cpp en Linux con CUDA o Vulkan, o en Windows con Vulkan.
- Evaluacion y prototipado de investigacion: los cuatro niveles de cuantizacion permiten estudiar el impacto de la compresion (de IQ2_XS a Q4_K_M) sobre la calidad, con metricas KLD y same top token ya publicadas frente a otros builds.
- Razonamiento matematico y resolucion de problemas en local: los builds Q4_K_M e IQ4_XS conservan un 93,5 % y un 92,6 % de coincidencia de siguiente token con el original, adecuados para tareas donde la fidelidad importa mas que el tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica metricas de fidelidad de cuantizacion frente al modelo BF16 original:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| bartowski IQ2_XS | 12,05 | 80,3 % | 0,421 |
| Omko IQ2_XS | 12,95 | 86,2 % | 0,211 |
| Unsloth UD-IQ2_XS | 12,95 | 85,5 % | 0,223 |
| bartowski IQ2_S | 13,02 | 81,6 % | 0,381 |
| ISTA IQ2_S | 13,38 | 84,8 % | 0,274 |
| bartowski IQ2_M | 14,00 | 83,6 % | 0,310 |
| Omko IQ2_S | 14,02 | 87,8 % | 0,171 |
| Unsloth UD-IQ2_S | 14,02 | 86,8 % | 0,185 |
| ISTA Q2_K_XL | 14,45 | 86,8 % | 0,212 |
| ISTA IQ3_XXS | 15,53 | 88,5 % | 0,164 |
| ISTA IQ3_S | 16,60 | 89,8 % | 0,132 |
| Omko IQ4_XS | 20,52 | 92,6 % | 0,065 |
| Unsloth UD-IQ4_XS | 20,52 | 92,1 % | 0,077 |
| bartowski IQ4_XS | 20,70 | 92,1 % | 0,079 |
| bartowski Q4_K_M | 23,23 | 92,6 % | 0,069 |
| Omko Q4_K_M | 23,66 | 93,5 % | 0,052 |
| Unsloth UD-Q4_K_M | 23,66 | 93,3 % | 0,057 |

Medicion: 854.335 tokens, 600 prompts de chat, codigo, tool-use, matematicas y multilingue; KLD sobre los 1.024 tokens mas probables del original; mismo build de llama.cpp y mismos ajustes para todos. Los tamanos excluyen la tabla de embeddings n-grama de 11,5 GB presente en todos los builds.

## Requisitos de hardware

- VRAM estimada: los builds IQ2_XS e IQ2_S caben en una GPU de 16 GB con contexto de 131.072 tokens, cabeza MTP y vision, segun el autor. Los tamanos de fichero son 24,5 GB (IQ2_XS), 25,5 GB (IQ2_S), 32,0 GB (IQ4_XS) y 35,2 GB (Q4_K_M), mas 0,9 GB del mmproj F16 y la tabla de embeddings n-grama de 11,5 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compatibilidad con cualquier GPU o CPU soportada por llama.cpp, y menciona explicitamente Linux con CUDA y Vulkan en Linux y Windows.
- GPU de consumo: los builds IQ2 estan disenados para caber en 16 GB; IQ4_XS y Q4_K_M requieren mas memoria (32 GB y 35,2 GB de pesos, respectivamente).
- Opciones de despliegue: llama.cpp (build b12969 o superior), servidor integrado de llama.cpp, y cualquier frontend compatible con GGUF; el tag endpoints_compatible sugiere uso con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos de la misma categoria fuera de los builds cuantizados del mismo Qwen4-35B-A3B. La comparativa disponible es entre builds GGUF del mismo modelo base:

| Build | Tamano (GB) | Same top token | Mean KLD | Licencia |
|---|---|---|---|---|
| Omko IQ2_XS | 12,95 | 86,2 % | 0,211 | OOML |
| Unsloth UD-IQ2_XS | 12,95 | 85,5 % | 0,223 | no disponible |
| bartowski IQ2_XS | 12,05 | 80,3 % | 0,421 | no disponible |
| Omko IQ4_XS | 20,52 | 92,6 % | 0,065 | OOML |
| Unsloth UD-IQ4_XS | 20,52 | 92,1 % | 0,077 | no disponible |
| bartowski IQ4_XS | 20,70 | 92,1 % | 0,079 | no disponible |
| Omko Q4_K_M | 23,66 | 93,5 % | 0,052 | OOML |
| Unsloth UD-Q4_K_M | 23,66 | 93,3 % | 0,057 | no disponible |
| bartowski Q4_K_M | 23,23 | 92,6 % | 0,069 | no disponible |

## Limitaciones y advertencias

- La licencia es OOML (other), no una licencia estandar abierta; es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.
- Las cuantizaciones de 2 bits (IQ2_XS, IQ2_S) degradan la fidelidad respecto al original: 86,2 % y 87,8 % de coincidencia de siguiente token, frente a 93,5 % en Q4_K_M. Para tareas sensibles a la precision conviene usar IQ4_XS o Q4_K_M.
- El autor advierte de que la metrica KLD depende del texto evaluado y solo debe compararse dentro de la misma columna, no con numeros medidos sobre otros textos.
- Los tamanos de fichero publicados excluyen una tabla de embeddings n-grama de 11,5 GB que todos los builds incorporan, por lo que el espacio real en disco es mayor que el indicado en la tabla de builds.
- Requiere llama.cpp build b12969 o superior; versiones anteriores pueden no soportar el modelo o la cabeza MTP.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fiabilidad para estos builds.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta Omko Fit v1 (changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
