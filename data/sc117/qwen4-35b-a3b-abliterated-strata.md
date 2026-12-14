# SC117/Qwen4-35B-A3B-abliterated-Strata

## Resumen
Qwen4-35B-A3B-abliterated-Strata es una variante "abliterated" (con los mecanismos de rechazo atenuados) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SC117. Se distribuye en el formato nativo `.strata` (version 1.2) y deriva de la version ya transplantada `strata-engine/Qwen4-35B-A3B-Strata`. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, al que se anaden componentes de vision, decodificacion especulativa multi-token (MTP), atencion con bucles (Loop) y un componente PLE de n-gramas por capa de 20.500 millones de parametros.

La intervencion de abliteracion se aplica de forma quirurgica sobre un subconjunto de tensores: los 52 "dense writers" y 6.656 bloques `down_proj` de expertos enrutados en las capas L8-L33. El resto de tensores del tronco (842 de 894), los 3.584 expertos no objetivo y todos los ficheros complementarios permanecen identicos byte a byte a la version oficial. El resultado se reencode en bloques nativos FWHT-128 con cuantizacion de 8 a 1,5 bits.

Es relevante porque ofrece un modelo multimodal (image-text-to-text) de gran contexto y orientado a razonamiento, con licencia Apache 2.0, pensado para tareas de red-teaming y evaluacion de robustez donde se necesita un modelo con menor tendencia al rechazo. El autor advierte de que el formato nativo `.strata` presenta prefill mas lento que GGUF en algunas plataformas y recomienda sus releases GGUF equivalentes para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, MTP (multi-token prediction), atencion Loop y PLE de n-gramas por capa |
| Parametros totales | 35B (MoE); 20.480.395.008 parametros en pesos segun metadatos del Hub |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1M (soporte de contexto largo segun tags y companion releases) |
| Tipos de cuantizacion | Nativo `.strata` FWHT-128: S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5; releases companion en UD-GGUF (8 niveles IQ2_XS-Q8_K_XL) y GSQ-RCO (IQ3_XXS, IQ2_S) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` nativo (v1.2); GGUF en releases companion |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token. Incorpora tres componentes adicionales destacables: un modulo de vision que lo convierte en modelo image-text-to-text, decodificacion especulativa multi-token (MTP) para acelerar la generacion, y un mecanismo de atencion con bucles (Loop). Ademas, anade un componente PLE (probablemente "Per-Layer Embedding" o similar) de n-gramas de 20.500 millones de parametros repartido por capas. Soporta contexto largo de hasta 1M tokens.

La version de SC117 aplica una abliteracion in-place mediante "tensor transplant" sobre el checkpoint `strata-engine/Qwen4-35B-A3B-Strata`. Solo se modifican los 52 dense writers (seccion 1) y los 6.656 bloques `down_proj` de expertos enrutados en las capas L8-L33 (seccion 4), trabajando desde BF16 sin perdida bajo la receta bloqueada `P3` y reencodeando a bloques FWHT-128 con escalas de suavizado WSP por experto preservadas byte a byte. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento multi-paso (tags `reasoning`, `long-context`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Capacidades de codigo y matematicas (heredadas del modelo base Qwen4; no se detallan en la informacion disponible).
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa MTP para acelerar la inferencia.
- Multilinguee limitado a ingles y chino.
- Orientado a red-teaming y evaluacion de robustez por su naturaleza "uncensored"/abliterated.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso
- Red-teaming y evaluacion de seguridad: el modelo, al tener atenuados los mecanismos de rechazo, sirve para probar la robustez de filtros y clasificadores de contenido en pipelines de moderacion.
- Investigacion sobre alineacion y abliteracion: permite comparar el comportamiento del modelo base frente a la version intervenida para estudiar que tensores concentran las respuestas de rechazo.
- Procesamiento de documentos largos con imagenes: su contexto de hasta 1M tokens y su capacidad image-text-to-text permiten analizar informes extensos con figuras y tablas en una sola pasada.
- Analisis de imagenes tecnicas: extraccion de texto y descripcion de diagramas o capturas en flujos de documentacion automatizada.
- Generacion de codigo en pipelines internos: el modelo base Qwen4 esta orientado a codigo; la version abliterated puede integrarse en entornos controlados donde se requiera menor filtrado (con las cautelas de licencia y sesgo).
- Prototipado de asistentes conversacionales en ingles y chino: adecuado para demos multilinguees de dos idiomas con contexto largo.
- Experimentacion con cuantizacion extrema: los releases companion GSQ-RCO (IQ3_XXS, IQ2_S) permiten desplegar en GPUs de 12-16 GB de VRAM para pruebas de razonamiento y codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo nativo ocupa 97,3 GB; las variantes cuantizadas companion permiten bajar a rangos de 12-16 GB de VRAM (segun el autor, GSQ-RCO en IQ3_XXS e IQ2_S).
- GPUs recomendadas: no especificadas; por tamano, el formato nativo completo requiere GPUs de clase A100/H100 (80 GB) o multi-GPU. Las variantes GGUF/IQ permiten GPUs consumer (RTX 4090, 3090, etc.).
- Cabe en GPU consumer: si, mediante los releases UD-GGUF de 8 niveles y GSQ-RCO (12-16 GB VRAM para los niveles mas bajos).
- Opciones de despliegue: motor Strata nativo (formato `.strata`), `llama.cpp` y modo Strata GGUF; releases UD-GGUF compatibles con llama.cpp. El autor advierte de que el prefill nativo `.strata` es mas lento que GGUF en algunas plataformas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B MoE (~3B activos) | hasta 1M | Apache 2.0 | Hugging Face | Abliterated, formato `.strata` nativo, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | hasta 1M | Apache 2.0 | Hugging Face | Modelo original sin intervenir, con filtros de rechazo |
| strata-engine/Qwen4-35B-A3B-Strata | 35B MoE (~3B activos) | hasta 1M | Apache 2.0 | Hugging Face | Version transplantada a `.strata` sin abliterar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE (~3B activos) | hasta 1M | Apache 2.0 | Hugging Face | Misma receta P3 en GGUF, 8 niveles, velocidad nativa en llama.cpp |

## Limitaciones y advertencias
- Modelo abliterated/uncensored: presenta menor tendencia a rechazar peticiones, lo que aumenta el riesgo de generar contenido inapropiado o danino; no apto para despliegue publico sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a los modelos de lenguaje de gran tamano.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia Apache 2.0 permite uso comercial, pero la condicion de abliterated puede incumplir politicas de plataformas o requisitos regulatorios en algunos contextos.
- El formato nativo `.strata` tiene prefill mas lento y limitaciones de motor en algunas plataformas; el autor recomienda GGUF para produccion.
- La abliteracion solo toca un subconjunto de tensores (52 dense writers y 6.656 down_proj de expertos en L8-L33); el resto del modelo conserva el comportamiento del base, por lo que los sesgos del modelo original persisten.
- No hay informacion sobre sesgos especificos medidos ni sobre evaluaciones de seguridad de esta variante.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Release GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Release Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
