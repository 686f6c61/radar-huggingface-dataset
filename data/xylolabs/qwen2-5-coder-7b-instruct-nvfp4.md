# Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 es una cuantizacion NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Qwen/Qwen2.5-Coder-7B-Instruct, publicada por Xylolabs. El modelo base es un transformer de tipo Qwen2.5 orientado a generacion de codigo y conversacion, con 7.000 millones de parametros, desarrollado originalmente por Alibaba Qwen. La cuantizacion reduce el peso total del repositorio a 5,851 GB en dos shards, manteniendo `embed_tokens`, `lm_head` y las layer norms en BF16.

La relevancia de esta ficha radica en que se trata de una cuantizacion de precision muy baja (W4A16 NVFP4, generada con ModelOpt) que conserva una fidelidad alta frente al modelo BF16 original: segun la model card, la divergencia KL media en WikiText-2 es de 0,012874 con un 94,41% de coincidencia top-1, y en texto de chat la KL baja a 0,011796 con un 95,68% de top-1. Esta pensada para despliegues en GPUs NVIDIA que soporten NVFP4 (arquitecturas Blackwell y posteriores), donde el ahorro de memoria y el mayor throughput de los nucleos FP4 resultan criticos.

El modelo hereda la licencia Apache 2.0 del modelo base y esta etiquetado como compatible con text-generation-inference y endpoints. La informacion disponible sobre idiomas, contexto y detalles de entrenamiento del modelo base no se incluye en la model card de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B (modelo base; recuento sin verificar en el repo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16) generada con ModelOpt; embed_tokens, lm_head y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 5,851 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer denso de la familia Qwen2.5 con 7.000 millones de parametros, especializado en generacion de codigo y ajustado para instrucciones. Esta cuantizacion concreta no reentrena el modelo: aplica cuantizacion de pesos NVFP4 (4 bits en pesos, 16 bits en activaciones, esquema W4A16) mediante NVIDIA ModelOpt sobre la revision `c03e6d358207e414f1eca0bb1891e29f1db0e242` del modelo base. Las capas de embedding, la cabeza de salida (`lm_head`) y las layer norms se mantienen en BF16 para preservar la precision en las zonas mas sensibles del modelo.

La model card no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica informacion tecnica verificable es la relativa al proceso de cuantizacion y a las metricas de fidelidad medidas en NVIDIA H200 con PyTorch y transformers 5.27.0.

## Capacidades

- Generacion de texto y codigo: el modelo base Qwen2.5-Coder-7B-Instruct esta especializado en tareas de programacion y conversacion tecnica.
- Razonamiento y matematicas: capacidades heredadas del modelo base, no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Asistencia de autocompletado de codigo en IDE: el modelo puede generar sugerencias y completar funciones en editores integrados, aprovechando su especializacion en codigo y su tamano de 7B, que permite inferencia de baja latencia en GPUs Blackwell con NVFP4.
- Generacion de codigo en pipelines de CI/CD: puede integrarse en flujos automatizados para generar tests, documentacion o parches, con el ahorro de memoria de la cuantizacion NVFP4 en servidores con GPU NVIDIA compatible.
- Chat tecnico y soporte a desarrolladores: el modelo esta ajustado para instrucciones y puede gestionar conversaciones multi-turno sobre APIs, frameworks y depuracion de errores.
- Revision y explicacion de codigo: puede analizar fragmentos de codigo y explicar su funcionamiento, detectar patrones problematicos o proponer refactorizaciones.
- Generacion de consultas SQL y scripts de automatizacion: util en herramientas internas que traducen lenguaje natural a consultas o scripts, con la ventaja de un modelo pequeno desplegable en una sola GPU.
- Prototipado rapido de asistentes de programacion en entornos con memoria limitada: la cuantizacion W4A16 reduce el peso a 5,851 GB, lo que permite servir el modelo en GPUs con menos VRAM que el BF16 original (14-15 GB).
- Evaluacion de cuantizacion en investigacion: util como referencia para estudiar el impacto de NVFP4 en modelos de codigo, dado que la model card publica metricas de KL y top-1 frente a BF16.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16 en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16):

| Metrica | Xylolabs NVFP4 | BF16 (referencia) |
|---|---|---|
| Tamano | 5,851 GB | no disponible en la tabla |
| WikiText-2 KL | 0,012874 | 0 (referencia) |
| WikiText-2 top-1 | 94,41% | 100% (referencia) |
| Chat KL | 0,011796 | 0 (referencia) |
| Chat top-1 | 95,68% | 100% (referencia) |
| Held-out KL | 0,010772 | 0 (referencia) |
| Held-out top-1 | 95,14% | 100% (referencia) |
| Answer check | 27/33 | 29/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden la divergencia respecto al modelo BF16, no el rendimiento absoluto del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del modelo es de 5,851 GB; con overhead de activaciones y KV cache, se estima un uso de entre 7 y 10 GB segun longitud de contexto y batch, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de la model card); el formato NVFP4 requiere GPUs NVIDIA con soporte de ese formato (arquitecturas Blackwell y posteriores).
- Compatibilidad con GPU consumer: no disponible; las GPUs consumer actuales (RTX 4090, etc.) no soportan NVFP4 de forma nativa, por lo que se requeriria emulacion o conversion a otro formato.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del repo. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 | 7B | no disponible | NVFP4 (W4A16), 5,851 GB | Apache 2.0 | Cuantizacion de Qwen2.5-Coder-7B-Instruct; requiere GPU con soporte NVFP4 |
| Qwen/Qwen2.5-Coder-7B-Instruct (BF16) | 7B | no disponible | BF16 | Apache 2.0 | Modelo base original; mayor memoria y precision de referencia |
| Otras cuantizaciones de Qwen2.5-Coder-7B-Instruct (GGUF, AWQ, GPTQ) | 7B | no disponible | 4-8 bits | Apache 2.0 | No disponibles en la informacion proporcionada; comparacion cualitativa por formato |

La informacion disponible solo permite comparar con el modelo base BF16 y con cuantizaciones genericas de la misma familia. No se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no disponible; se hereda el comportamiento del modelo base Qwen2.5-Coder-7B-Instruct, no evaluado en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; no se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y cumplimiento de la licencia; ver LICENSE y NOTICE en el repositorio.
- Caveat de produccion: el formato NVFP4 requiere hardware NVIDIA compatible (Blackwell o posterior); en GPUs sin soporte nativo puede no ejecutarse o requerir conversion. Ademas, la cuantizacion introduce divergencia respecto al BF16 (KL de hasta 0,012874 en WikiText-2 y 27/33 frente a 29/33 en answer check), lo que puede afectar tareas sensibles a la precision.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- El modelo tiene 89 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/NOTICE
