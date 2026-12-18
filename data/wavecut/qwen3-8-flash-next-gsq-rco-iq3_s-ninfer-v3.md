# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros desarrollado por el equipo Qwen, con 48 capas y 512 expertos enrutados por capa, de los cuales 10 se activan por token, lo que resulta en aproximadamente 6.000 millones de parametros activos. La ficha que nos ocupa es el artefacto NInfer v3 publicado por WaveCut, una conversion del GGUF GSQ-RCO IQ3_S de ISTA-DASLab (3,50 bits por peso sobre los pesos del transformer) para el motor de inferencia NInfer, en su bifurcacion `ninfer-all`.

El artefacto mantiene los bloques ggml originales byte a byte (salvo las proyecciones de hyper-connection, recuantizadas de BF16 a Q8_0) e incluye el bloque MTP y el drafter DFlash2 de incoai, lo que permite decodificacion especulativa en el motor. Su relevancia radica en que ofrece una via de despliegue de un modelo multimodal de 125B con cuantizacion mixta agresiva en GPU de consumo (RTX 3090, RTX 5090) y profesionales (RTX Pro 6000), con un tamano de repositorio de 397,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 48 capas, 512 expertos enrutados por capa (10 activos por token); 36 capas Gated DeltaNet (GDN) y 12 capas de atencion dispersa (QSA); bloque MTP y drafter DFlash2 |
| Parametros totales | 125.000 millones |
| Parametros activos | ~6.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3,50 bits por peso de media); expertos enrutados: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS (gate/up) e IQ4_NL, Q2_0 (down); expertos compartidos: IQ4_NL, Q8_0, Q4_K, Q5_K, Q6_K, IQ4_XS; cabezal de salida Q6_K e IQ4_XS; router en BF16; hyper-connection en Q8_0; torre de vision en BF16 (0,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (motor NInfer v3; requiere la bifurcacion `ninfer-all`) |
| Tamano del repositorio | 397,7 GB |
| Pipeline | image-text-to-text (multimodal texto-imagen) |

## Arquitectura y entrenamiento

La arquitectura combina capas Gated DeltaNet (36 de las 48) con capas de atencion dispersa QSA (12), dentro de un esquema MoE con 512 expertos enrutados y 10 activos por token. El bloque MTP (multi-token prediction) y el drafter DFlash2 de incoai estan incluidos en el artefacto para habilitar decodificacion especulativa con expertos en host. La torre de vision es la de Qwen3.5/3.6: 27 bloques de anchura 1152, con fusion 2x2 de parches sobre la dimension 2560 del modelo de texto, y configuraciones de preprocesado de imagen y video tomadas del checkpoint original.

La cuantizacion es mixta por tensor y por capa: los expertos enrutados usan IQ2_S en 20 capas, IQ3_XXS en 17, IQ3_S en 10 e IQ4_XS en 1 para gate/up, mientras que down usa IQ4_NL en 39 capas y Q2_0 en 9. Los controles GDN, normas, convolucion, `A_log` y `dt_bias` se restauran en BF16/FP32 segun las convenciones del exportador de llama.cpp. No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) empleadas.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y video junto a texto) mediante la torre de vision en BF16.
- Procesamiento de imagen y video con preprocesado configurado desde el checkpoint original.
- Decodificacion especulativa mediante bloque MTP y drafter DFlash2 (con expertos en host, NInfer usa DFlash2 por defecto salvo que `--spec` indique otra cosa).
- Servicio concurrente de hasta ocho peticiones simultaneas en NInfer.
- Reutilizacion de prefijo de prompt (prompt-prefix reuse) y salida estructurada.
- Componente de tabla n-grama externa (hash SHA-256 `dd55c289…6cc3`) para el componente `ngram` del modelo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir imagenes de capturas, facturas o productos junto a texto conversacional y responder en un unico flujo, aprovechando la torre de vision de 27 bloques y la ventana de contexto del modelo de texto (longitud no publicada).
- Analisis de documentos con imagen: procesamiento de capturas de pantalla, formularios o tablas escaneadas combinando el preprocesado de imagen del checkpoint con la generacion de texto del MoE de 125B.
- Asistentes de codigo con contexto visual: el modelo puede analizar diagramas de arquitectura, capturas de errores o interfaces de usuario junto a fragmentos de codigo, si bien las capacidades de codigo no estan verificadas en la informacion disponible.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a la cuantizacion IQ3_S (3,50 bits por peso) y a los ~6B parametros activos, es viable en RTX 3090, RTX 5090 o RTX Pro 6000 con NInfer-all, lo que permite prototipar un modelo de 125B en hardware no de centro de datos.
- Servicio de inferencia con concurrencia moderada: NInfer soporta hasta ocho peticiones concurrentes con reutilizacion de prefijo, adecuado para equipos pequenos o entornos de investigacion con carga sostenida.
- Investigacion en cuantizacion mixta: el artefacto conserva los bloques ggml originales byte a byte (salvo hyper-connection), lo que lo convierte en una referencia reproducible para estudiar el impacto de IQ2_S/IQ3_XXS/IQ3_S/IQ4_XS por capa en calidad y velocidad.
- Evaluacion de decodificacion especulativa: la inclusion del bloque MTP y del drafter DFlash2 permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 397,7 GB en disco con cuantizacion IQ3_S (3,50 bits por peso); la VRAM necesaria depende del reparto entre GPU y host, ya que el artefacto esta disenado para ejecutarse con expertos en host.
- GPU mencionadas por el autor en las etiquetas: RTX 3090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: si, segun las etiquetas del autor, en RTX 3090 y RTX 5090, con el modelo completo probablemente requiriendo offload de expertos a memoria del host.
- Opciones de despliegue: exclusivamente NInfer-all (bifurcacion `master` de iamwavecut/ninfer-all, build `2026-12-17.4` o superior, commit `5395ec30b` en adelante); las builds estandar de NInfer rechazan estos ficheros. Imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO IQ3_S (NInfer v3, este artefacto) | 125B totales / ~6B activos | no disponible | no disponible | qwen-community-license-1.0 | GGUF para NInfer-all; 397,7 GB |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 125B totales / ~6B activos | no disponible | no disponible | qwen-community-license-1.0 | GGUF generico; motor no especificado |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia estricta del motor: el artefacto solo funciona en NInfer-all, la bifurcacion de iamwavecut/ninfer-all; las builds estandar de NInfer lo rechazan y no hay soporte en llama.cpp, vLLM, Ollama ni TGI segun la informacion disponible.
- Requiere una build concreta: `master` desde el commit `5395ec30b` (build `2026-12-17.4` o posterior); versiones anteriores fallan al cargar el modelo.
- Componente n-grama externo: la tabla n-grama no esta incluida en este repositorio y debe descargarse por separado desde WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all (hash SHA-256 `dd55c289…6cc3`).
- Cuantizacion muy agresiva: IQ2_S e IQ3_XXS en los expertos enrutados de 37 de las 48 capas implican perdida de calidad no cuantificada en la informacion disponible; no hay benchmarks que la midan.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; aplicable el riesgo general de los modelos generativos multimodales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: qwen-community-license-1.0 es una licencia comunitaria con terminos especificos; debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- Concurrencia limitada: NInfer sirve hasta ocho peticiones concurrentes, insuficiente para cargas de produccion de alta demanda.
- Tamano en disco de 397,7 GB: requiere almacenamiento NVMe de gran capacidad y tiempos de carga considerables.
- El autor solicita financiacion para mantener las GPU de pruebas, lo que sugiere que el mantenimiento del motor depende de un unico desarrollador.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base (GGUF GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-grama: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible (2026-12-17.4): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit minimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Contacto del autor: https://selit.ski/#contact
