# staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B desarrollada por el usuario staccs (con artefactos complementarios publicados por jakeatx). El modelo base, Qwen4-35B-A3B, es un transformer de tipo mixture-of-experts (MoE) con 35.896.231.808 parametros totales y 3B parametros activos por token, disenado para tareas de imagen-texto-a-texto y conversacion, con una ventana de contexto de 262.144 tokens (256K).

La aportacion de esta ficha no es el modelo base sino el empaquetado: una cuantizacion mixta de 3,5 bits por peso que comprime los 35,9B de parametros en un unico archivo GGUF de 15,51 GB (14,44 GiB), pensado para ejecutarse en tarjetas graficas de 12 GB de VRAM manteniendo el contexto completo de 256K. El autor emplea una disposicion por capas (atención sensible y cabezas en 6,5 y 5 bits, los 120 tensores de expertos enrutados en 3 bits, embeddings en Q8_0 y normas en BF16) y delega la tabla de embeddings N-grama de 20B por capa a un archivo externo que se transmite desde SSD.

Es relevante ahora porque demuestra que un MoE multimodal de 35,9B puede desplegarse en hardware de consumo de 12 GB con contexto largo, algo que hasta hace poco requeria GPUs de 24-48 GB. La licencia Apache 2.0 del modelo base facilita su uso comercial, si bien el ecosistema de ejecucion (llamAmpere, TensorFold) y los manifiestos de "circuitos" del autor siguen en estado abierto y no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atencion sensible, expertos compartidos, cabezas MTP y tabla de embeddings N-grama por capa |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | ATX-3.5bpw (3,5 bits por peso, layout mixto: AI6.5NL, AmpInt+, Q8_0, BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 15,51 GB / 14,44 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35,9B de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificacion. La model card de la cuantizacion describe componentes especificos: atencion sensible, expertos compartidos, 120 tensores de expertos enrutados y una cabeza MTP (multi-token prediction) integrada en el archivo. Ademas, el modelo incorpora una tabla de embeddings N-grama de 20B por capa que el autor separa en un archivo externo (qwen4_ple_q8_0.gguf, 21,76 GB) para no inflar el GGUF principal.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base; la model card proporcionada solo cubre la cuantizacion. La innovacion tecnica destacable de este empaquetado es la cuantizacion por capas con pesos de Hessian para los expertos (3 bits), preservando mayor precision en atencion y cabezas, y el uso de una cache de expertos en VRAM con el resto de expertos en RAM del sistema (--cpu-moe). El autor menciona un modo "thinking" del modelo base con sampling recomendado (temperature=1.0, top_p=0.95, top_k=20).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 256K tokens.
- Procesamiento de imagen y video mediante el proyector multimodal externo mmproj-Qwen4-35B-A3B-BF16.gguf (pipeline image-text-to-text).
- Razonamiento en modo "thinking" del modelo base, con parametros de sampling especificos recomendados.
- Prediccion multi-token (cabeza MTP integrada) para decodificacion especulativa.
- Servidor compatible con la API de OpenAI a traves de llama-server (http://127.0.0.1:8080).
- Soporte de ejecucion en llama.cpp, HIP, Vulkan y Metal; builds ATX no son llama.cpp estandar.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo agente y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en estacion de trabajo de 12 GB: con 256K tokens de ventana, el modelo puede mantener hilos de conversacion extensos o procesar documentos completos sin truncar, manteniendo los expertos en RAM y la cache KV en GPU.
- Analisis de documentos e imagenes combinados: usando el proyector mmproj, se pueden enviar capturas, diagramas o paginas escaneadas junto con preguntas de texto para extraccion de informacion estructurada.
- Procesamiento de video o transcripciones largas: el contexto de 256K permite ingerir transcripciones extensas o secuencias de fotogramas y resumirlas en una sola pasada.
- Desarrollo local sin conexion: al ejecutarse con llama.cpp sobre Vulkan, HIP o Metal, el modelo puede desplegarse en portatiles o equipos de sobremesa con GPU de 12 GB para tareas de generacion de codigo y texto sin depender de la nube.
- Prototipado de pipelines multimodales: el servidor compatible con OpenAI permite integrar el modelo en aplicaciones existentes que ya consumen esa API, sustituyendo el endpoint por el local.
- Evaluacion de cuantizaciones agresivas: util para investigadores que quieran medir la degradacion de un MoE de 35,9B a 3,5 bits por peso frente al modelo base en BF16, con la tabla N-grama en distintas precisiones (8, 5 y 4 bits).
- Inferencia en hardware Strix Halo (128 GB): el autor indica compatibilidad con esta plataforma, lo que permite ejecutar el modelo con toda la tabla de embeddings en memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion respecto a la tabla N-grama en BF16 (diferencias de KLD de 0,0002 a 0,0008 segun la precision elegida), no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 12 GB con margen; el autor dimensiona el contexto de 256K dentro de un limite de 11.264 MiB (unos 11 GB), reservando aproximadamente 1 GB para el escritorio. Los pesos no experto ocupan unos 1,9 GiB, la cache KV de 256K en 4 bits unos 1,3 GiB y quedan unos 6,7 GB para la cache de expertos en VRAM.
- RAM del sistema: al menos el tamano del archivo (15,51 GB) libre, ademas del sistema operativo, porque los expertos enrutados se mantienen en RAM con --cpu-moe.
- Almacenamiento: el GGUF principal (15,51 GB) mas la tabla N-grama externa (21,76 GB en 8 bits, 15,36 GB en 5 bits o 11,52 GB en 4 bits); el autor recomienda transmitirla desde SSD NVMe.
- GPU recomendadas: tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070, RTX 5070), 24 GB y 36 GB; tambien Strix Halo de 128 GB. En tarjetas sin pantalla conectada hay unos 500 MB mas de margen para la cache de expertos.
- Cabe en GPU de consumo: si, en modelos de 12 GB, segun el autor.
- Opciones de despliegue: llama.cpp (version >= b12971 con soporte nativo qwen4), builds llamAmpere v0.8.1+ para el streaming de la tabla N-grama y la cache de expertos, HIP, Vulkan y Metal. TensorFold (ROCm, MLX, MPS) esta anunciado pero aun no genera tokens desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-12GB-3.5bpw (esta ficha) | 35,9B | 3B | 256K | Apache 2.0 | GGUF 3,5 bpw | Requiere tabla N-grama externa y llamAmpere para el streaming |
| Qwen/Qwen4-35B-A3B (base) | 35,9B | 3B | 256K | Apache 2.0 | safetensors | Precision completa; requiere hardware muy superior |
| Otras cuantizaciones GGUF del mismo base | 35,9B | 3B | 256K | Apache 2.0 | GGUF | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- El estado "bake" del autor esta abierto: los "circuitos" anunciados en la model card anterior se han retirado y no hay manifiesto qwencoin-circuits.json que cubra el archivo model-qwencoin-circuits.safetensors incluido en el repo. No hay evidencia de que las afirmaciones de circuitos se cumplan en los pesos.
- El repositorio incluye un archivo safetensors de circuitos que ningun manifiesto cubre; tratarlo con cautela en produccion.
- La cuantizacion a 3,5 bits por peso, con expertos a 3 bits, implica perdida de calidad frente al modelo base en BF16; no se han publicado evaluaciones de tareas que cuantifiquen esa degradacion.
- Dependencia de un runtime no estandar (llamAmpere v0.8.1+ y builds ATX) para el streaming de la tabla N-grama y la cache de expertos; llama.cpp estandar solo cubre el soporte nativo qwen4 desde b12971.
- La tabla N-grama externa es obligatoria y anade entre 11,5 y 21,8 GB de descarga y almacenamiento, ademas del GGUF principal.
- El soporte de vision requiere descargar aparte el proyector mmproj en BF16.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las afirmaciones no verificadas del autor sobre "Qwencoin" o "Leanify" no deben interpretarse como garantias tecnicas.
- TensorFold (ROCm, MLX, MPS) esta en pull requests abiertos y no ha generado tokens desde ningun checkpoint, por lo que no es una via de despliegue funcional.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-grama y proyector multimodal: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
