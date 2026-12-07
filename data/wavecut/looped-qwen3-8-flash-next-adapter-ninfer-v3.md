# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3

## Resumen

Looped Qwen3.8-Flash-Next Adapter NInfer v3 es un adaptador de bucle (loop adapter) publicado por WaveCut que se acopla al modelo base Qwen3.8-Flash-Next para convertir sus capas centrales en un transformer recurrente. No es un modelo completo: es un overlay de 70,2 millones de parámetros en FP32 (277.118.976 bytes, 0,26 GiB) que se carga junto a una cuantización del modelo base mediante el motor de inferencia NInfer-all. Su función es hacer que las capas 16 a 31 del core se ejecuten dos veces por token, de modo que la segunda pasada reprocesa el estado que dejó la primera.

El adaptador procede del trabajo de Jason Titus (sliderforthewin/Looped-Qwen3.8-Flash-Next) y WaveCut lo ha reempaquetado como overlay para NInfer-all, el motor propio del autor. Añade mezcladores de entrada y entre pasadas sobre la pila de hiperconexión de cuatro flujos del modelo base, además de actualizaciones de bajo rango en las proyecciones del core, en el router del MoE y en el experto compartido. El resultado es un modelo con profundidad efectiva mayor sin aumentar el número de pesos del core.

Es relevante porque demuestra una vía de escalado en tiempo de inferencia (más pasadas recurrentes en lugar de más parámetros) aplicada a un MoE grande, con licencia MIT y un formato de despliegue reproducible. La contrapartida es que exige una versión concreta del motor (NInfer-all 2026-12-02.2 o posterior) y solo funciona con determinadas cuantizaciones del base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle sobre transformer MoE híbrido (atención dispersa + Gated DeltaNet) con hiperconexión de cuatro flujos; profundidad recurrente en capas 16-31 |
| Parámetros totales | 70,2 M (adaptador, FP32); el modelo base no se incluye en el repo |
| Parámetros activos | no disponible (depende del artefacto base MoE utilizado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El adaptador se distribuye en FP32; las bases compatibles son GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S y UD-IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (277.118.976 bytes, SHA-256 `c3115093505b87f9638e48329715272d43fbac0e2453a05789385a0e0e495d69`) |

## Arquitectura y entrenamiento

El adaptador opera sobre un transformer con mezcla de expertos que combina atención dispersa y capas Gated DeltaNet, organizado en una pila de hiperconexión de cuatro flujos. Su mecanismo central es la profundidad recurrente: las capas 16 a 31 del core se ejecutan dos veces por token. La segunda pasada reentra en el core desde el estado que dejó la primera, a través de un mezclador de entrada (rango 128 sobre la pila de 10.240 valores) y un mezclador entre pasadas antes de cada una de las 16 capas del core (también rango 128).

Las actualizaciones de pesos son de bajo rango: rango 16 con alpha 32 sobre las proyecciones `qkv`, `z`, `a`, `b` y de salida de Gated DeltaNet, sobre las proyecciones query, key, value y output de la atención dispersa, sobre los logits del router del MoE y sobre las proyecciones `gate`, `up` y `down` del experto compartido. Estas actualizaciones están condicionadas por pasada en el core y sin condicionar en las capas 32 a 39. El paquete contiene 854 tensores FP32 empaquetados como 860 objetos. No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con profundidad efectiva ampliada: el bucle sobre las capas 16-31 permite hasta 8 pasadas configurables (`--loop-passes`), con 2 como valor por defecto.
- Razonamiento multi-paso implícito: la segunda pasada reprocesa el estado intermedio, lo que en la práctica equivale a más cómputo por token.
- Servicio compatible con las APIs de OpenAI y Anthropic a través de `ninfer-serve` en el puerto 8080.
- Integración con decodificación especulativa del base: MTP compartido en Q8_0 y DFlash2 de incoai, conservados junto al bucle.
- Soporte de decodificación asistida por tabla n-gram (requiere el artefacto `ngram-table` correspondiente).
- No se documentan capacidades de visión, audio ni tool calling específicas del adaptador; hereda las del modelo base, no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre profundidad recurrente: comparar el mismo modelo base con 1, 2 y 4 pasadas (`--loop-passes`) para medir la ganancia de calidad frente al coste de cómputo, usando el adaptador como variable controlada.
- Despliegue de razonamiento en hardware limitado: con `--expert-residency host` los expertos enrutados viven en memoria del host con caché en GPU, lo que permite servir un MoE grande en una sola GPU de 48 GB.
- Servicio multi-GPU con paralelismo tensorial: `--devices 0,1 --tensor-parallel` reparte UD-IQ2_XS en dos tarjetas de 48 GB, adecuado para entornos con A6000 o L40S emparejadas.
- Backend compatible con OpenAI para herramientas existentes: al responder en el puerto 8080 con esquema OpenAI y Anthropic, se puede colocar detrás de clientes ya desarrollados sin reescribir la capa de integración.
- Evaluación de decodificación especulativa: combinar el bucle con MTP compartido y DFlash2 para medir la tasa de aceptación de drafts en cargas de generación larga.
- Reproducibilidad de artefactos: el paquete incluye informe de conversión, `SHA256SUMS` y `NOTICE`, lo que facilita auditar la cadena de conversión desde `ckpt_final.safetensors` en pipelines de validación internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la documentación de NInfer-all (`docs/looped-qwen.md`) para las mediciones, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- El adaptador en sí ocupa 0,26 GiB en FP32 y se carga en CPU o GPU junto al artefacto base; su huella es marginal frente al modelo.
- El base UD-IQ2_XS se ha medido en dos GPUs de 48 GB con `--devices 0,1 --tensor-parallel`.
- Alternativa de una sola GPU: `--expert-residency host` mantiene los expertos enrutados en memoria del host con caché en GPU, lo que reduce el requisito de VRAM a costa de ancho de banda de host.
- GPU recomendadas: no disponibles de forma explícita; por el perfil de memoria, tarjetas de 48 GB (A6000, L40S, A100 80 GB) son el objetivo razonable para el modo multi-GPU.
- Despliegue: exclusivamente mediante NInfer-all, versión `2026-12-02.2` o posterior, en build de release o imagen Docker. Stock NInfer y versiones anteriores no leen el overlay. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Motor |
|---|---|---|---|---|---|
| Looped Qwen3.8-Flash-Next Adapter NInfer v3 | 70,2 M (adaptador) | no disponible | Bucle recurrente sobre capas 16-31 | MIT | NInfer-all ≥ 2026-12-02.2 |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | MoE híbrido sin bucle | no disponible | NInfer-all y otros |
| Looped Qwen3.8-Flash-Next (sliderforthewin) | 70,2 M (`ckpt_final`) | no disponible | Adaptador original antes del reempaquetado | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de versión: requiere NInfer-all `2026-12-02.2` o superior; versiones anteriores y el NInfer estándar no interpretan el overlay.
- Incompatibilidad con la build Coder IQ1_M con expertos podados: su router puntúa 256 expertos por capa, mientras que las actualizaciones del adaptador asumen 512.
- El repositorio no contiene pesos del modelo base ni tokenizador; sin el artefacto base y la tabla n-gram correspondiente el adaptador no es utilizable.
- Solo funciona con cuatro cuantizaciones concretas del base (GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S, UD-IQ3_XXS); otras geometrías no están soportadas.
- Sin `--loop-adapter` el base se ejecuta como el base: el bucle no está activo por defecto en el artefacto base.
- Los tensores `dflash_bridges` del checkpoint original (pérdida de entrenamiento) se han excluido del paquete.
- No hay información publicada sobre sesgos, tasas de alucinación, cobertura idiomática ni evaluación de seguridad.
- Licencia MIT permite uso comercial, pero la cadena de dependencias (motor NInfer-all, artefactos base de terceros como ISTA-DASLab y Unsloth) puede tener condiciones propias que conviene revisar.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen38-flash-next
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Base GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3
- Base UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3
- Base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Base UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
