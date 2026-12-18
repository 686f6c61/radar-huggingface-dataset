# WaveCut/Edge0-120B-NVFP4-NInfer-v3

## Resumen

Edge0-120B-NVFP4-NInfer-v3 es un artefacto de inferencia en formato propietario `.ninfer` (version 3) publicado por WaveCut sobre el modelo base Edge0/Edge0-120B-NVFP4. No es un modelo nuevo: es una conversion de pesos del release de Edge0 a un formato optimizado para NInfer-all, un fork del motor NInfer. El modelo subyacente es un transformer MoE multimodal (image-text-to-text) de 120.000 millones de parametros que conserva el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atencion dispersa, hyper-connections, embedding de n-gramas, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos de anchura latente 1280, proyectados desde y hacia los 2560 del modelo mediante un encoder y un decoder de grupo.

Su relevancia es de nicho pero tecnica: permite ejecutar un modelo de 120B en cuantizacion NVFP4 (bloques ggml de 64 valores en 36 bytes con cuatro escalas UE4M3) con un motor que multiplica los bloques en sitio, sin descomprimir. El repositorio ocupa 84,1 GB y el fichero de pesos es un unico `Edge0-120B-NVFP4-ninfer-v3.ninfer`, que incluye torre de vision en BF16 (0,9 GB) y bloque MTP, pero no la tabla de n-gramas, que se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet, atención dispersa, hyper-connections y expertos latentes en 8 grupos; bloque MTP y torre de visión |
| Parametros totales | 120B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`gguf_nvfp4`) en expertos enrutados, Q4_0 en encoders/decoders de grupo, Q2_0 y Q8_0 en el bloque MTP, BF16 en la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (categoría `other`) |
| Formato de pesos | `.ninfer` v3 (formato propietario de NInfer-all); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base sigue el esqueleto de Qwen3.8-Flash-Next: capas con Gated DeltaNet, atención dispersa, hyper-connections, un embedding de n-gramas, router, experto compartido y un bloque MTP (multi-token prediction). La modificacion clave de Edge0 es que las 48 capas de texto, cada una con 512 expertos enrutados, reemplazan esos expertos por expertos latentes: cada experto pertenece a uno de 8 grupos y calcula en la anchura latente de su grupo (1280), que un encoder y un decoder de grupo proyectan desde y hacia los 2560 del modelo. Esto reduce el coste de memoria y computo de los expertos manteniendo la capacidad del MoE.

Este artefacto concreto conserva los bloques del release byte a byte y los cuantiza: los expertos enrutados en bloques `gguf_nvfp4` (64 valores en 36 bytes, cuatro escalas UE4M3) para gate, up y down, con los multiplicadores FP32 de las colas de registro del release (34,0 GB); los encoders y decoders de grupo en `latent_dense_q4.bin` con filas Q4_0 (1,42 GB); el esqueleto (Gated DeltaNet, atención dispersa, hyper-connections, router, expertos compartidos, head, tabla de tokens) tomado de `model-skeleton.gguf`; el bloque MTP en Q2_0 para expertos y Q8_0 para matrices; y la torre de visión de Qwen3.8-Flash-Next en BF16 (27 bloques de anchura 1152, fusionando parches 2x2 sobre los 2560 del modelo de texto). El tokenizer y la plantilla de chat son los de Qwen/Qwen3.8-Flash-Next. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 120B con expertos latentes.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de vision de Qwen3.8-Flash-Next, con preprocesadores de imagen y video.
- Prediccion multi-token (bloque MTP) integrada en el artefacto.
- Capacidad de usar la tabla de n-gramas opcional (identificada por SHA-256) para reducir perplejidad.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia multimodal de alto rendimiento en servidores con GPU: el artefacto esta pensado para NInfer-all, que multiplica los bloques NVFP4 en sitio, de modo que se puede servir un modelo de 120B con vision sin descomprimir los pesos a FP16.
- Evaluacion de arquitecturas MoE con expertos latentes: util para investigadores que quieran medir el efecto de agrupar 512 expertos en 8 grupos de anchura 1280 frente a un MoE convencional.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all` permite levantar el modelo en un entorno reproducible para pruebas de integracion.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 y los preprocesadores de imagen y video permiten tareas de image-text-to-text, como descripcion de imagenes o extraccion de informacion de capturas.
- Investigacion sobre cuantizacion NVFP4: el formato `gguf_nvfp4` (64 valores en 36 bytes, cuatro escalas UE4M3) es un caso de estudio para medir el impacto de la cuantizacion de 4 bits en expertos MoE.
- Prediccion multi-token en generacion: el bloque MTP incluido permite experimentar con decodificacion especulativa o generacion multi-token en el motor NInfer-all.
- Benchmarking de tablas de n-gramas: el artefacto referencia la tabla FP8 `WaveCut/Edge0-ngram-table-FP8-NInfer-all` y permite comparar su perplejidad (4,795757) frente a la tabla IQ4_NL de Flash-Next (4,850954, +1,15% en los primeros 40 KB de WikiText con KV INT8).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es de perplejidad sobre los primeros 40 KB de WikiText con KV INT8: 4,850954 con la tabla de n-gramas IQ4_NL de Flash-Next frente a 4,795757 con la tabla FP8 de Edge0 (+1,15%).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 84,1 GB; el fichero de pesos es un unico `.ninfer` de ese orden, por lo que se necesita al menos ~85 GB de VRAM o memoria unificada para cargarlo completo. Los expertos enrutados suman 34,0 GB y los encoders/decoders de grupo 1,42 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encajan GPU de centro de datos con 80 GB o mas (A100 80GB, H100 80GB) o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPU consumer de 48 GB sin offloading; no se documenta soporte de offloading.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde el commit `72d1d8e04` en adelante; imagen Docker `ghcr.io/iamwavecut/ninfer-all`; build compatible `2026-12-17.4`. Las builds estandar de NInfer rechazan el fichero porque los expertos latentes y los formatos `gguf_*` solo existen en el fork. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Edge0-120B-NVFP4-NInfer-v3 (este) | 120B (MoE, expertos latentes) | no disponible | `.ninfer` v3 | edge0-community-model-license-1.0 | NInfer-all |
| Edge0/Edge0-120B-NVFP4 (base) | 120B (MoE) | no disponible | release original de Edge0 | edge0-community-model-license-1.0 | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | GGUF / BF16 | no disponible | llama.cpp, etc. |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de parametros activos, contexto ni benchmarks para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all; las builds estandar de NInfer lo rechazan. Depende de un fork mantenido por un particular que pide patrocinadores para costear las GPU.
- La tabla de n-gramas no esta incluida en el fichero; hay que descargarla por separado (`WaveCut/Edge0-ngram-table-FP8-NInfer-all`) o usar una tabla compatible de la misma geometria y hash. Sin ella, el comportamiento del modelo puede degradarse.
- La licencia es `edge0-community-model-license-1.0` (categoria `other`); no se detallan en la informacion disponible las restricciones para uso comercial.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El formato `.ninfer` v3 es propietario y no es portable a otros motores; el modelo queda ligado a una unica implementacion.
- El modelo base es un release de terceros; este artefacto es una cuantizacion, por lo que hereda las limitaciones del base no documentadas aqui.
- La torre de vision proviene de `ISTA-DASLab/mmproj-Qwen3.8-Flash-Next-BF16.gguf`, un tercero distinto del autor del modelo base.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-NVFP4
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de soporte de expertos latentes: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas de n-gramas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guia de Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Contacto del autor (patrocinio): https://selit.ski/#contact
