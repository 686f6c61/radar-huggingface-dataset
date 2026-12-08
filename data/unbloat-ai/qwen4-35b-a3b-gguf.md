# unbloat-ai/Qwen4-35B-A3B-GGUF

## Resumen

unbloat-ai/Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF dinamicas del modelo base Qwen/Qwen4-35B-A3B, publicada por unbloat.ai. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen, con 56.376.690.560 parametros totales segun los pesos en safetensors y, por el nombre comercial, del orden de 3.000 millones de parametros activos por token (designacion A3B). La contribucion de este repositorio no es el modelo en si, sino el proceso de cuantizacion: unbloat.ai aplica cuantizacion dinamica con matrices de importancia (imatrix) para reducir el tamano de fichero manteniendo la divergencia KL respecto al BF16 original por debajo de la de otras cuantizaciones comparables.

El repositorio cubre la gama completa de 1 a 8 bits en fichero unico: UB-IQ1_S, UB-IQ2_XXS, UB-Q4_K_XL, UB-Q6_K_XL y UB-Q8_K_XL. Segun la model card, la variante de 4 bits ocupa 33,75 GiB y puede ejecutarse en GPUs de 24-32 GB con la capa de embeddings en CPU, o en una GPU de 16 GB con offload parcial de expertos MoE a RAM. La variante de 1 bit ocupa 19,80 GiB y, segun el autor, cabe entera en una GPU de 16 GB. El modelo base se distribuye bajo licencia Apache 2.0.

La relevancia practica esta en que permite ejecutar un MoE de gran tamano en hardware de consumo con llama.cpp estandar, sin forks ni modelos draft externos, gracias al soporte nativo de decodificacion especulativa MTP (multi-token prediction) incluido en el propio fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); detalles de capas y atencion no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | 3B (deducido de la designacion A3B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en configuracion nativa segun la model card; no confirmado en ficha oficial del modelo base |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q4_K_XL, Q6_K_XL, Q8_K_XL (dinamicas, con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio (qwen4_moe). Esto implica que en cada paso de inferencia solo se activa una fraccion de los parametros totales, lo que reduce el coste computacional por token a cambio de requerir memoria para el conjunto completo de pesos. La model card del repositorio cuantizado no detalla el numero de capas, la dimension del modelo, el numero de expertos ni el mecanismo de enrutamiento; esa informacion corresponderia a la ficha del modelo base, que no se ha proporcionado.

En cuanto al entrenamiento, no hay datos disponibles sobre el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La unica innovacion tecnica documentada en este repositorio es la cuantizacion dinamica con imatrix de unbloat.ai, que asigna precision de forma no uniforme por tensores, y la inclusion de cabeceras MTP (multi-token prediction) que permiten decodificacion especulativa sin modelo draft separado. El autor afirma que esta combinacion reduce la divergencia KL respecto al BF16 entre un 7,8 % y un 46,8 % frente a las cuantizaciones UD de Unsloth, en ficheros estrictamente mas pequenos, aunque estos datos provienen de la propia model card y no de una evaluacion independiente.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como conversational y text-generation.
- Razonamiento y matematicas: la model card menciona dominios de evaluacion especificos de Math y Code, lo que sugiere capacidad para tareas de razonamiento y codigo, aunque sin cifras de benchmarks publicadas en la informacion disponible.
- Capacidades multilingues: la evaluacion del autor incluye un dominio Multilingual, lo que indica soporte de varios idiomas, pero la lista concreta no esta disponible.
- Decodificacion especulativa nativa: soporte de MTP integrado en el fichero GGUF, con velocidades declaradas de hasta 267,6 t/s en RTX 5090.
- Compatibilidad con llama.cpp, Ollama y LM Studio sin modificaciones (stock runtime).
- Soporte de plantillas de chat mediante --jinja en llama-server.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: la variante UB-IQ1_S ocupa 19,80 GiB y, segun el autor, cabe entera en una RTX 5060 Ti de 16 GB con 14,6 GiB de VRAM efectiva gracias al uso de MTP, lo que permite ejecutar un MoE de 56B parametros en hardware de gama media.
- Asistente conversacional de larga duracion: con contexto nativo de hasta 1M tokens en configuracion de memoria unificada, el modelo puede mantener sesiones extensas con historial completo sin truncamiento, adecuado para analisis de documentos largos o soporte tecnico multi-turno.
- Servidor de inferencia en estacion de trabajo: la variante UB-Q4_K_XL con --n-cpu-moe 18 permite ejecutar el modelo en una GPU de 16 GB mas 32 GB de RAM del sistema, util para entornos de desarrollo donde no hay GPUs de datacenter.
- Prototipado y evaluacion de modelos MoE: al ser cuantizaciones con distintos niveles de fidelidad (desde IQ1_S hasta Q8_K_XL), permite comparar el impacto de la cuantizacion en la calidad de salida sobre una misma tarea antes de comprometerse con un despliegue.
- Generacion de codigo en local: el dominio Code forma parte de la evaluacion del autor; el modelo puede integrarse en editores o pipelines locales mediante llama-server con API compatible con OpenAI (endpoints_compatible), aunque no hay datos de HumanEval ni de tool calling que confirmen su idoneidad para agentes de codigo.
- Razonamiento matematico asistido: el dominio Math tambien aparece en la evaluacion del autor, lo que permite usar el modelo para resolver problemas paso a paso en entornos sin conectividad, con la salvedad de que no se han publicado resultados numericos.
- Despliegue en Apple Silicon: la variante UB-Q6_K_XL cabe en Mac con 64 GB de memoria unificada y rinde a 44,1 t/s en un M3 Ultra segun el autor, adecuado para desarrollo en portatiles o estaciones Mac Studio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos numericos son de rendimiento de inferencia y de divergencia KL, medidos por el propio autor:

| Metrica | UB-IQ1_S | UB-IQ2_XXS | UB-Q4_K_XL | UB-Q6_K_XL | UB-Q8_K_XL |
|---|---|---|---|---|---|
| Tamano de fichero | 19,80 GiB | 21,77 GiB | 33,75 GiB | 48,62 GiB | 57,91 GiB |
| Reduccion de KLD vs BF16 | -46,8 % | -35,9 % | -13,1 % | -8,8 % | -7,8 % |
| Velocidad RTX 5090 | 260,5 t/s | 265,3 t/s | 267,6 t/s | no disponible | no disponible |
| Velocidad RTX 5060 Ti 16GB | 120,8 t/s | 66,1 t/s | 62,2 t/s | no disponible | no disponible |
| Velocidad M3 Ultra | 120,1 t/s | 114,0 t/s | 42,9 t/s | 44,1 t/s | 35,9 t/s |
| Velocidad NVIDIA GB10 | 100,3 t/s | 97,8 t/s | 88,8 t/s | 81,0 t/s | 58,0 t/s |

Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,6 GiB con UB-IQ1_S y MTP en GPU de 16 GB; 22,8-23,2 GiB con UB-Q4_K_XL y embeddings en CPU en GPUs de 24-32 GB; 33,75 GiB de fichero para UB-Q4_K_XL en configuracion completa.
- GPUs recomendadas: RTX 5090 (32 GB) para las variantes de 4 bits con maxima velocidad; RTX 4090 y RTX 3090 (24 GB) para UB-Q4_K_XL con CPU-PLE; RTX 5060 Ti y RTX 4060 Ti de 16 GB para UB-IQ1_S completa o UB-Q4_K_XL con offload de expertos a RAM.
- Cabe en GPU de consumo: si, en RTX 5060 Ti, 4060 Ti, 4080 y 5080 de 16 GB con las variantes de 1 y 2 bits, y en RTX 3090, 4090 y 5090 de 24-32 GB con la variante de 4 bits.
- Memoria unificada: Mac Studio y M3 Ultra con 48-64 GB para UB-Q4_K_XL y UB-Q6_K_XL; NVIDIA GB10 con 128 GB para hasta UB-Q8_K_XL.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio, todos en version estandar sin forks. No se menciona soporte de vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput: hasta 267,6 t/s en RTX 5090 con UB-Q4_K_XL y MTP; 120,8 t/s en RTX 5060 Ti con UB-IQ1_S; 120,1 t/s en M3 Ultra con UB-IQ1_S; 42,9-44,1 t/s en M3 Ultra con las variantes de 4 y 6 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| unbloat-ai/Qwen4-35B-A3B-GGUF | 56,4B totales, ~3B activos | hasta 1M (segun autor) | Apache 2.0 | GGUF | Cuantizacion dinamica con imatrix y MTP nativo |
| Unsloth UD-* (Qwen4-35B-A3B) | mismos | mismos | Apache 2.0 | GGUF | Referencia de comparacion del autor; este repositorio afirma superarla en KLD y tamano en 25 de 25 pruebas |
| Qwen/Qwen4-35B-A3B (BF16) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar; requiere hardware de datacenter |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Los datos de divergencia KL y de velocidad provienen exclusivamente del autor del repositorio; no hay evaluacion independiente que los respalde.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no es posible cuantificar la degradacion real de las variantes de 1 y 2 bits en tareas concretas.
- Las cuantizaciones de 1 y 2 bits (UB-IQ1_S, UB-IQ2_XXS) implican perdida de fidelidad respecto al BF16; el propio autor reporta una reduccion de KLD del 46,8 % y 35,9 % respectivamente, lo que indica desviaciones medibles que pueden afectar a tareas sensibles.
- La lista de idiomas soportados no esta disponible; el soporte multilingue se infiere de la evaluacion del autor pero no se detalla.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de tool calling o uso agentico.
- El contexto de 1M tokens solo se ha verificado en configuraciones de memoria unificada con -ngl 99; en GPUs de 16 GB el contexto practico se reduce (16.384 tokens en los ejemplos de la model card).
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B en su ficha oficial, no incluida en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unbloat-ai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio web del autor: https://unbloat.ai
