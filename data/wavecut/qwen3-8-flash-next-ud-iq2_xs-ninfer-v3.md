# WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Qwen3.8-Flash-Next, un mixto de expertos (MoE) de 125 000 millones de parametros con unos 6 000 millones de parametros activos, distribuido por WaveCut a partir de la publicacion de Unsloth (Unsloth Dynamic v3.1 UD-IQ2_XS). No es un modelo original: es un empaquetado especifico para el motor de inferencia NInfer-all, un fork de NInfer mantenido por el propio autor (iamwavecut), con el bloque MTP y el borrador especulativo DFlash2 de incoai ya integrados.

El interes practico radica en que permite ejecutar un MoE multimodal de 125B con cuantizacion agresiva de ~2 bits en los expertos enrutados sobre una GPU de consumo, concretamente una RTX 5090 segun las etiquetas del repositorio, manteniendo en precision superior (Q6_K, Q8_0, BF16) las capas sensibles: atencion esparsa QSA, capas Gated DeltaNet, router y torre de vision. El repositorio ocupa 50,9 GB e incluye torre de vision BF16 (0,9 GB), bloque MTP (2,8 GB) y borrador DFlash2 (339 MB).

Es relevante ahora porque demuestra una via de despliegue local de modelos frontera cuantizados con decodificacion especulativa y reutilizacion de prefijo, aunque con la restriccion fuerte de depender de un fork concreto del motor (las builds estandar de NInfer rechazan este archivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) con 48 capas: 12 capas de atencion esparsa (QSA) y 36 capas Gated DeltaNet; hyper-connections; bloque MTP y borrador DFlash2 |
| Parametros totales | 125 000 millones (aproximadamente, segun la model card) |
| Parametros activos | ~6 000 millones (10 de 512 expertos enrutados activos por token) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ2_XS en gate/up de expertos (40 capas IQ2_S, 8 capas IQ2_XXS); down: IQ4_NL (24 capas), Q2_0 (23), Q5_0 (1); expertos compartidos Q8_0; QSA: Q6_K con indexador BF16; GDN: Q8_0 en query/key/value/output y Q6_K en gate; output head Q6_K; token table IQ4_XS; router BF16; hyper-connections Q8_0; torre de vision BF16; MTP Q8_0; DFlash2 Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | GGUF (50,9 GB), mas mmproj-BF16.gguf y MTP/mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf |

## Arquitectura y entrenamiento

El modelo original Qwen3.8-Flash-Next es un transformer MoE de 48 capas con 512 expertos enrutados por capa y 10 activos por token. La arquitectura combina dos tipos de capa: 12 capas con atencion esparsa QSA (projections en Q6_K con indexador BF16) y 36 capas Gated DeltaNet, un mecanismo de atencion lineal-recurrente con controles GDN, normalizaciones, convolucion, A_log y dt_bias en BF16/FP32. Ademas incorpora projectiones de hyper-conexion (down, up e inject) y una torre de vision para entradas image-text-to-text.

Este artefacto concreto es una re-cuantizacion del GGUF de Unsloth, no un reentrenamiento: conserva byte a byte los bloques ggml de cada tensor salvo las matrices inject de hyper-conexion, que se recuantizan de BF16 a Q8_0 con el redondeo de referencia de ggml; los expertos se almacenan en orden expert-major para que cada experto ocupe un rango contiguo de bytes y el motor multiplique los bloques en su sitio. Se incluyen el bloque MTP y el borrador DFlash2 (incoai) para decodificacion especulativa. No se dispone en la informacion proporcionada de datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 125B con ~6B activos por token.
- Procesamiento multimodal de imagen y video: la torre de vision BF16 (0,9 GB) se acompaña de las configuraciones de preprocesador de imagen y video del checkpoint (pipeline image-text-to-text).
- Decodificacion especulativa mediante borrador DFlash2 y bloque MTP; con expertos en host, NInfer-all usa DFlash2 salvo que se indique `--spec`.
- Reutilizacion de prefijo de prompt y hasta 64 peticiones concurrentes en la release 2026-11-09.2 del motor.
- Salida estructurada (structured output) segun la model card del artefacto.
- Modo de razonamiento con etiquetas think: no se menciona explicitamente en la model card de este artefacto; no disponible como confirmacion.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas y cobertura multilingue: no disponible.

## Casos de uso

- Asistencia multimodal local sobre RTX 5090: analisis de imagenes y fotogramas de video junto a texto con el modelo entero en 50,9 GB de disco y cuantizacion de 2 bits en expertos, para entornos donde no se permite enviar datos a la nube.
- Code review y analisis de documentacion tecnica: el modelo cabe en una unica GPU de consumo y permite procesar repositorios y diagramas como entrada image-text-to-text en un flujo local de CI.
- Investigacion en cuantizacion extrema: el artefacto sirve para medir el impacto de IQ2_XS/IQ2_XXS/Q2_0 en expertos frente a Q8_0/BF16 en router y GDN, con el bloque MTP y DFlash2 ya integrados para evaluar calidad con decodificacion especulativa.
- Servicio de inferencia con concurrencia moderada: NInfer-all soporta hasta 64 peticiones concurrentes y reutilizacion de prefijo, util para un endpoint interno de chat multimodal con prompts compartidos.
- Purga y resumen de video: la torre de vision y el preprocesador de video permiten transcodificar y resumir contenido audiovisual en lotes locales.
- Evaluacion de decodificacion especulativa: comparar DFlash2 frente a MTP (`--spec`) sobre el mismo checkpoint para decidir la configuracion de produccion.
- Prototipado de agentes con salida estructurada: la funcionalidad de structured output del motor facilita generar JSON validado en pipelines de extraccion de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 50,9 GB; con overhead del motor y la torre de vision en BF16, la inferencia se plantea sobre GPU de 32 GB o mas en configuracion de consumo segun la etiqueta rtx-5090. No se indica la VRAM exacta ni el reparto con expertos en RAM de host.
- La model card menciona explicitamente ejecucion con "host experts", lo que implica que parte de los expertos pueden residir en RAM del sistema si no caben en VRAM.
- GPU recomendadas: RTX 5090 (referencia del autor); no se proporcionan recomendaciones para A100, H100 u otras.
- Cabe en GPU de consumo: si, segun la etiqueta rtx-5090, siempre que se acepte la cuantizacion IQ2_XS en expertos y el posible offload a host.
- Despliegue: exclusivamente NInfer-all (fork iamwavecut/ninfer-all, release 2026-11-09.2 o posterior a 57395b20b para tablas n-gram alternativas); imagenes Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 y cuda12.9 para Pascal y Volta. Las builds estandar de NInfer rechazan el archivo. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se menciona soporte de hasta 64 peticiones concurrentes y decodificacion especulativa DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3 (este) | 125B totales / ~6B activos | No disponible | GGUF, IQ2_XS en expertos | qwen-community-license-1.0 | Solo NInfer-all |
| unsloth/Qwen3.8-Flash-Next-GGUF | 125B totales / ~6B activos | No disponible | GGUF de origen, con UD-IQ2_XS | qwen-community-license-1.0 (segun base) | Generico, con llama.cpp y otros segun el GGUF |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Borrador especulativo (no es un modelo completo) | No disponible | DFlash2 | No disponible | Uso como drafter con NInfer-all |
| nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF | Borrador especulativo | No disponible | GGUF Q4_0 (339 MB) | No disponible | Incluido dentro de este artefacto |

## Limitaciones y advertencias

- Dependencia critica del motor: el archivo solo funciona con NInfer-all; las builds upstream de NInfer lo rechazan. No es portable a llama.cpp, Ollama, vLLM ni TGI.
- Cuantizacion muy agresiva: los expertos enrutados usan IQ2_S, IQ2_XXS, Q2_0 e IQ4_NL; es esperable degradacion de calidad frente al checkpoint BF16, aunque no hay datos de benchmarks que la cuantifiquen.
- Requiere la tabla n-gram externa WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all (SHA-256 dd55c289...6cc3) o cualquier tabla compatible con los mismos hash constants y geometria, como la tabla FP8 de Edge0.
- Licencia qwen-community-license-1.0: hay que revisar sus terminos antes de uso comercial; no es una licencia permisiva tipo MIT/Apache.
- Contexto maximo, idiomas soportados, tool calling y modo de razonamiento no estan documentados en la informacion disponible; conviene verificarlos antes de disenar un producto.
- Sesgos y riesgo de alucinacion: no documentados en la model card; aplican los riesgos habituales de un LLM multimodal generativo.
- Artefacto con 291 descargas y 1 like en el momento de la consulta: soporte comunitario muy limitado y alto riesgo de mantenimiento por parte de un autor individual que ademas solicita patrocinio para costear sus GPU.
- Requiere entorno CUDA 13.4 (o 12.9 en Pascal/Volta) y una version concreta del motor; actualizaciones del fork pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3
- GGUF base: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release que ejecuta el artefacto: https://github.com/iamwavecut/ninfer-all/tree/2026-11-09.2
- Ultima release: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor para patrocinio: https://selit.ski/#contact
