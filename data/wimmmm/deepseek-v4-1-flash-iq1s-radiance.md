# wimmmm/deepseek-v4.1-flash-iq1s-radiance

## Resumen

DeepSeek-V4.1-Flash-1017 en contenedor Radiance es una distribución cuantizada del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1017`, empaquetada por el usuario wimmmm en formato `.rad` (RAD2) para su despliegue sobre GPUs AMD con arquitectura RDNA4 (gfx1201). El objetivo del autor es ofrecer una versión "vanilla", es decir, byte-fiel al comportamiento del modelo oficial, sin el paso de abliteration que sí aplica la receta hermana `bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad`. Se trata, por tanto, de una conversión de pesos orientada a inferencia en hardware AMD más que de un modelo nuevo entrenado desde cero.

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con identificador de arquitectura `deepseek41` en el runtime Radiance. El contenedor ocupa 243 GiB y sirve 393.216 tokens de contexto (frente a los 1.048.576 nativos del checkpoint original), con plantilla de chat embebida y sin necesidad de ficheros jinja externos. La cuantización sigue la receta UD-IQ1_S de Unsloth: expertos enrutados en iq1_s/iq2_xxs, atención y capas compartidas en q6_K–q8_0, tabla Engram en iq4_nl y drafter DSpark omitido.

Su relevancia es doble. Por un lado, demuestra la viabilidad de ejecutar un MoE de gran tamaño en cuatro AMD Radeon AI PRO R9700 con decodificación de 71,5 tok/s en un solo stream y 172,7 tok/s agregados en cuatro. Por otro, ejemplifica el ecosistema emergente de runtimes alternativos (Radiance) y formatos de contenedor (`.rad`) que compiten con GGUF/llama.cpp en el terreno de la inferencia de modelos masivos sobre hardware no NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), arch `deepseek41` en runtime Radiance |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 393.216 tokens servidos (nativo 1.048.576) |
| Tipos de cuantizacion | UD-IQ1_S: expertos enrutados iq1_s/iq2_xxs, atención/shared q6_K–q8_0, tabla Engram iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor RAD2), 243 GiB |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Herramienta de conversion | `rad-convert` en `stilldeadcode/radiance:2.4.1` |
| Repo total | 261,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), identificado en el runtime como `deepseek41`. La receta de cuantización distingue entre expertos enrutados (iq1_s/iq2_xxs), capas de atención y compartidas (q6_K–q8_0) y una "tabla Engram" en iq4_nl, lo que sugiere un componente de memoria o tabla de embeddings con tratamiento diferenciado. El drafter DSpark, presumiblemente un módulo de decodificación especulativa, se omite en este contenedor, y la configuración de servicio fija `num-speculative-tokens: 0` y `spec-ngram: 0`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el checkpoint original, ya que la model card del autor se limita a documentar el proceso de conversión y empaquetado. La conversión se realizó con `rad-convert` en la imagen `stilldeadcode/radiance:2.4.1` y la plantilla se rehorneó con la rama `deepseek41-wip` del proyecto `bakon/radiance` (commit `b8542e34455d`, rama `ds41-novl`). El resultado es un contenedor byte-fiel al modelo oficial, sin abliteration.

## Capacidades

- Generación de texto y razonamiento multi-turno, con plantilla de chat embebida.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), lo que implica capacidad multimodal de entrada.
- Soporte de contexto largo: hasta 393.216 tokens servidos, con recuperación verificada de una aguja en 100k tokens (PASS).
- Capacidad de servir múltiples secuencias concurrentes (hasta 4 configuradas, `max-num-seqs: 4`).
- Compatibilidad con caché de prefijo (`prefix-cache-mib: 4096`) para reutilización de contexto.
- Colocación de expertos en tiers (`expert_tiered`) con pool de host de 16 GiB y tier de disco para pesos.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Recuperación de información en documentos largos: con 393.216 tokens de contexto y recuperación verificada de aguja a 100k, el modelo puede responder preguntas sobre contratos, informes o bases de código extensas sin fragmentación.
- Asistencia conversacional multi-turno: la plantilla de chat embebida y la caché de prefijo de 4 GiB permiten mantener sesiones largas con reutilización de contexto entre turnos.
- Procesamiento de documentos escaneados con imagen: el pipeline image-text-to-text habilita la extracción de información de capturas, formularios o diagramas combinados con texto.
- Despliegue en infraestructura AMD: organizaciones con clústeres RDNA4 (Radeon AI PRO R9700) pueden servir un MoE de gran tamaño sin depender de CUDA, usando el runtime Radiance y el formato `.rad`.
- Evaluación comparativa de cuantizaciones extremas: útil para investigadores que quieran medir el impacto de IQ1_S frente a recetas menos agresivas sobre el mismo checkpoint base.
- Servicio de inferencia con concurrencia moderada: con 172,7 tok/s agregados en 4 streams, adecuado para cargas de trabajo de equipo pequeño o prototipado interno.
- Reproducción de resultados del modelo oficial: al ser byte-fiel y sin abliteration, sirve como referencia para validar que las diferencias observadas en variantes censuradas provienen del paso de abliteration y no de la cuantización.

## Benchmarks y rendimiento

Rendimiento medido por el autor sobre 4× AMD Radeon AI PRO R9700 (gfx1201), sin límite de potencia o a 300 W, el 2026-12-05:

| Metrica | Valor |
|---|---|
| Decodificacion, 1 stream | 71,5 tok/s |
| Decodificacion, 4 streams | 172,7 tok/s agregados (43,2 por stream) |
| Prefill @ 2k | 1.234 tok/s |
| Prefill @ 8k | 2.489 tok/s |
| Prefill @ 32k | 3.412 tok/s |
| Recuperacion de aguja a 100k tokens | PASS (prefill 2.227 tok/s) |
| Sondas de humo | 6/8 limpias, 2 ruidosas pero correctas |

Como referencia, la variante sin censura de la misma receta mide 69,6 tok/s en 1 stream y 171,6 tok/s en 4, dentro del margen de ruido. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el contenedor pesa 243 GiB; con `tp: 4` sobre 4 GPUs, cada una aloja aproximadamente 60 GiB de pesos, más KV cache en bf16 y pool de host de 16 GiB.
- GPUs recomendadas: 4× AMD Radeon AI PRO R9700 (gfx1201, RDNA4) según la configuración validada por el autor.
- No cabe en GPU de consumo individual; requiere un nodo multi-GPU con interconexión `tp-wire: exact`.
- Despliegue: runtime Radiance mediante podman, imagen `quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d`, con acceso a `/dev/kfd` y `/dev/dri`, `--privileged` y `memlock` ilimitado.
- Opciones de disco: `disk-tier` y `weights-disk-tier: true` permiten descargar pesos a disco; `ngram-placement: disk` coloca la tabla n-gram en disco.
- Latencias y throughput: ver tabla de benchmarks; `load-timeout` configurado a 3600 s por el tamaño del contenedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Este contenedor (DeepSeek-V4.1-Flash-1017 IQ1_S Radiance) | no disponible | 393.216 | 71,5 tok/s x1 en 4× R9700 | MIT | `.rad` |
| bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad | no disponible | no disponible | 69,6 tok/s x1 en 4× R9700 | no disponible | `.rad` |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (oficial) | no disponible | 1.048.576 | no disponible | no disponible | safetensors (presumible) |

La comparativa se limita a las variantes documentadas en la información disponible; no se dispone de datos de modelos de la competencia con los que contrastar parámetros o benchmarks.

## Limitaciones y advertencias

- Cuantización extremadamente agresiva (IQ1_S en expertos): puede degradar la calidad frente al checkpoint oficial; las sondas de humo reportan 2 de 8 "ruidosas pero correctas".
- Contexto reducido a 393.216 tokens frente a los 1.048.576 nativos, lo que limita casos de uso que requieran la ventana completa.
- Sin decodificación especulativa (`num-speculative-tokens: 0`), por lo que el throughput depende enteramente del decodificado autorregresivo.
- Requiere hardware AMD RDNA4 específico y el runtime Radiance; no es portable a CUDA ni a llama.cpp sin reconversión.
- La licencia MIT del contenedor no necesariamente cubre los términos del checkpoint base; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1017` antes de uso comercial.
- Sin datos publicados sobre sesgos, tasas de alucinación o cobertura idiomática; no se puede evaluar su comportamiento multilingüe.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- El despliegue exige `--privileged` y acceso a dispositivos KFD/DRI, lo que puede no ser admisible en entornos con políticas de seguridad estrictas.

## Enlaces

- Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-iq1s-radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante sin censura de referencia: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad
- Imagen del runtime: `quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d`
- Proyecto Radiance (rama `deepseek41-wip`, commit `b8542e34455d`): no disponible como URL directa en la información proporcionada
- Imagen de conversión: `stilldeadcode/radiance:2.4.1`
