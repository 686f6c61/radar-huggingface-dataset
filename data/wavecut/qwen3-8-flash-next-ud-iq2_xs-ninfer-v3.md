# WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros desarrollado por el equipo Qwen (Alibaba). Con 48 capas y 512 expertos enrutados por capa, activa aproximadamente 6.000 millones de parametros por token (10 expertos activos), lo que lo situa en la categoria de modelos de gran capacidad con coste de inferencia contenido. Este artefacto concreto es una conversion del GGUF de Unsloth (cuantizacion dinamica UD-IQ2_XS) al formato propietario `.ninfer` de NInfer v3, realizada por el desarrollador independiente WaveCut.

El modelo resuelve tareas multimodales de imagen-texto a texto (pipeline `image-text-to-text`) e incorpora mecanismos avanzados de decodificacion especulativa: un bloque MTP (multi-token prediction) y un drafter DFlash2 de incoai, ademas de una tabla n-gram para aceleracion. La relevancia de esta ficha radica en que documenta un artefacto de inferencia altamente especializado, pensado para ejecutarse en GPUs de consumo como la RTX 5090, con un peso total de 47,43 GiB que lo hace viable en configuraciones de VRAM alta de gama consumer.

La licencia es la Qwen Community License 1.0, que impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en produccion. El formato `.ninfer` es incompatible con motores estandar como llama.cpp, vLLM u Ollama: requiere la rama `master` de NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 48 capas, atencion hibrida: 12 capas de sparse-attention (QSA) y 36 capas Gated DeltaNet |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones (6B) por token; 10 de 512 expertos enrutados activos por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, IQ2_XXS, IQ4_NL, Q2_0, Q5_0, Q6_K, Q8_0, IQ4_XS, BF16, FP32 (mezcla por tensor); cuantizacion base UD-IQ2_XS |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-license-1.0`) |
| Formato de pesos | `.ninfer` (NInfer v3); derivado de GGUF; incluye vision tower BF16 (0,9 GB) y bloque MTP Q8_0 (2,8 GB) |

## Arquitectura y entrenamiento

La arquitectura combina dos tipos de capas: 12 capas de sparse-attention (QSA) con proyecciones Q6_K e indexer en BF16, y 36 capas Gated DeltaNet (GDN) con query, key, value y output en Q8_0 y compuerta `z` en Q6_K. El enrutador (router) se mantiene en BF16, igual que en el GGUF original. Los expertos enrutados se almacenan en formato expert-major (cada experto es un rango contiguo de bytes), lo que permite al motor multiplicar los bloques in situ sin descomprimir. Las proyecciones de hiper-conexion se guardan en Q8_0, con las matrices de inyeccion recuantizadas desde BF16.

El artefacto incorpora tres componentes adicionales de aceleracion: un bloque MTP (multi-token prediction) de 2,8 GB en Q8_0, un drafter DFlash2 de incoai en GGUF Q4_0 (339 MB) y una tabla n-gram externa (no incluida en el archivo, publicada por separado). El proceso de conversion parte de la revision `084c631a` de `unsloth/Qwen3.8-Flash-Next-GGUF` y usa el conversor de NInfer-all. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Procesamiento de imagenes y video mediante el vision tower BF16 incluido (0,9 GB).
- Decodificacion especulativa con bloque MTP y drafter DFlash2, que acelera la generacion token a token.
- Soporte de hasta ocho peticiones concurrentes segun la model card del motor NInfer-all.
- Reutilizacion de prefijos de prompt (prompt-prefix reuse) para conversaciones multi-turno.
- Salida estructurada (structured output) segun las capacidades del motor NInfer-all.
- Tabla n-gram para aceleracion de decodificacion (componente externo referenciado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia multimodal en local: el modelo puede procesar imagenes y video junto con texto en una RTX 5090, gracias al vision tower BF16 y al peso total de 47,43 GiB, lo que permite desplegar un modelo de 125B en hardware de consumo con cuantizacion agresiva.
- Generacion de texto acelerada en produccion: el bloque MTP y el drafter DFlash2 permiten decodificacion especulativa, adecuada para escenarios donde la latencia por token es critica y se dispone de la rama NInfer-all.
- Servicio de inferencia con concurrencia moderada: el motor admite hasta ocho peticiones simultaneas, apto para equipos pequenos o entornos de investigacion que necesitan servir un modelo grande sin infraestructura de centro de datos.
- Analisis de documentos con imagenes: la combinacion de vision tower y contexto multimodal permite extraer informacion de capturas, diagramas o fotogramas de video en pipelines de procesamiento batch.
- Experimentacion en investigacion de MoE: la representacion expert-major y la mezcla de cuantizaciones por tensor permiten estudiar el comportamiento de modelos de 125B con 6B activos en hardware asequible.
- Pruebas de decodificacion especulativa: el artefacto incluye MTP, DFlash2 y tabla n-gram, lo que lo convierte en un banco de pruebas para comparar estrategias de aceleracion en modelos MoE grandes.
- Desarrollo de agentes con salida estructurada: la reutilizacion de prefijos y la salida estructurada del motor facilitan la construccion de agentes multi-paso con contexto persistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo `.ninfer` ocupa 47,43 GiB, por lo que se necesita una GPU con al menos 48 GB de VRAM para cargar los pesos, mas margen para el contexto y el vision tower (0,9 GB) y el bloque MTP (2,8 GB) ya incluidos en el total.
- GPU recomendadas: RTX 5090 (32 GB) no es suficiente por si sola para el archivo completo; se requiere una GPU de 48 GB o mas (A6000, RTX 6000 Ada, A100 80 GB, H100) o bien configuraciones multi-GPU. La model card menciona la RTX 5090 como objetivo, lo que sugiere que el motor NInfer-all puede usar offload a RAM del host para los expertos.
- Cabe en consumer GPU: no de forma completa en una sola GPU de consumo; es necesario offload o configuraciones multi-GPU.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, release 2026-11-09.2 o posterior). No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que el formato `.ninfer` y la familia de modelos solo existen en NInfer-all.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (este artefacto) | 125B | ~6B (MoE) | no disponible | Qwen Community License 1.0 | NInfer-all exclusivamente |
| Qwen3.8-Flash-Next (GGUF de Unsloth) | 125B | ~6B (MoE) | no disponible | Qwen Community License 1.0 | llama.cpp y derivados |
| Modelos MoE de ~100B-130B de la familia Qwen | no disponible | no disponible | no disponible | Qwen Community License 1.0 | no disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El principal diferencial de este artefacto frente al GGUF original es el formato `.ninfer` y la integracion de MTP, DFlash2 y tabla n-gram en un unico archivo, a costa de perder compatibilidad con el ecosistema llama.cpp.

## Limitaciones y advertencias

- El formato `.ninfer` solo lo lee NInfer-all (rama `master`); las builds estandar de NInfer rechazan el archivo.
- La licencia Qwen Community License 1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- La cuantizacion IQ2_XS es muy agresiva: la perdida de calidad frente a BF16 no esta cuantificada en la informacion disponible y puede ser significativa en tareas de razonamiento complejo.
- La tabla n-gram no esta incluida en el archivo; se referencia por hash SHA-256 y debe descargarse por separado del repositorio `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3`.
- El motor NInfer-all esta financiado por el autor con alquiler de GPUs, lo que plantea un riesgo de mantenimiento y soporte a largo plazo.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni rendimiento en benchmarks.
- El uso de decodificacion especulativa con DFlash2 y MTP puede alterar la distribucion de salida respecto a la decodificacion estandar; debe validarse en cada caso de uso.
- La dependencia de un motor no estandar limita la portabilidad y el soporte de herramientas del ecosistema (monitorizacion, batching, integracion con frameworks de agentes).

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-09.2
- Commit del conversor (split release): https://github.com/iamwavecut/ninfer-all/commit/2531b663a
- Commit de lectura de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla n-gram NInfer v3: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla n-gram FP8 de Edge0: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor: https://selit.ski/#contact
