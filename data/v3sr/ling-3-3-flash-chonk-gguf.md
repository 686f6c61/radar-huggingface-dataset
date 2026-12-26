# V3sr/Ling-3.3-flash-chonk-GGUF

## Resumen

Ling-3.3-flash-chonk-GGUF es una cuantización GGUF del modelo inclusionAI/Ling-3.3-flash, realizada por el usuario V3sr y optimizada para el runtime chonk.cpp. El modelo base es un MoE de arquitectura híbrida bailingmoe3 (KDA + MLA con indexador CSA k-pool) con 564.013.730.368 parámetros totales (unos 560B) y aproximadamente 25B parámetros activos por token. Esta ficha describe específicamente el paquete cuantizado IQ2_XS-Q6p, que reduce el tronco denso no-MoE de 30,56 GiB en BF16p a unos 12,9 GiB, permitiendo su ejecución en GPUs de 24 GB con caché de expertos MoE en VRAM.

La relevancia de este paquete es práctica: permite ejecutar un modelo MoE de escala 560B en una única GPU consumer (RTX 3090 o RTX 4090) mediante una combinación de cuantización agresiva de expertos (IQ2_XS) y preservación en alta precisión del tronco denso (Q6_K, Q8_0, F32 para routers, normas e indexadores). El pack se distribuye en 14 splits con un total de 161,56 GiB e incluye una matriz de importancia (imatrix) calibrada con 4x512 tokens para guiar la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3, híbrida KDA + MLA con indexador CSA k-pool, MoE |
| Parametros totales | 564.013.730.368 (~560B) |
| Parametros activos | ~25B |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa -c 32768) |
| Tipos de cuantizacion | IQ2_XS en expertos; tronco denso Q6_K, Q8_0 (attn_k_b/attn_v_b) y F32 (normas, routers, indexers, gates pequeños, ssm_a, ssm_beta, ssm_dt, attn_gate, ssm_conv1d_*) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (14 splits + imatrix) |

## Arquitectura y entrenamiento

El modelo base, inclusionAI/Ling-3.3-flash, emplea la arquitectura bailingmoe3, descrita en la model card como una combinación híbrida de KDA (atención lineal por decaimiento) y MLA (multi-head latent attention) con un indexador CSA k-pool. Se trata de un modelo de mezcla de expertos con 560B parámetros totales y unos 25B activos por token. El paquete cuantizado conserva en alta precisión los componentes críticos para la estabilidad numérica: normas en F32, routers, indexadores, gates pequeños, parámetros SSM (ssm_a, ssm_beta, ssm_dt, ssm_conv1d_*) y attn_gate, además de los expertos compartidos, las capas densas 0..3, embeddings y lm_head en Q6_K. Los expertos MoE se cuantizan a IQ2_XS.

La cuantización se verificó con el script lint_gguf_schema.py de chonk.cpp, que reportó 0 sesgos exp_probs_b.bias ausentes, 0 normas/routers/indexadores/gates pequeños no-F32 y 0 capas CSA incompletas. La imatrix se calibró con 4x512 tokens en 4 fragmentos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El autor indica que el benchmark de KLD entre la versión cuantizada y la nativa está pendiente.

## Capacidades

- Generación de texto conversacional (tag conversational en el repositorio).
- Razonamiento y generación de código: capacidades inferidas del modelo base, no verificadas en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Decodificación especulativa: el autor publica un drafter companion (V3sr/Ling-3.3-flash-dspark-chonk-GGUF) para acelerar la inferencia.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Inferencia local de un MoE de 560B en una sola GPU de 24 GB: el paquete IQ2_XS-Q6p reduce el tronco denso a ~12,9 GiB y deja ~10+ GiB de VRAM libre para caché de expertos en RTX 3090/4090, permitiendo ejecutar el modelo con chonk.cpp y `--moe-cache-mib 9216`.
- Prototipado e investigación con modelos de gran escala sin infraestructura de centro de datos: investigadores pueden evaluar el comportamiento del modelo base inclusionAI/Ling-3.3-flash en un equipo de escritorio antes de comprometer recursos en despliegues multi-GPU.
- Generación de texto conversacional en entornos con presupuesto de VRAM ajustado: el tag conversational y el pipeline text-generation indican uso previsto para diálogo, con ventana de 32K en el ejemplo de ejecución.
- Aceleración mediante decodificación especulativa: combinando este pack con el drafter V3sr/Ling-3.3-flash-dspark-chonk-GGUF se puede reducir la latencia de generación en el mismo runtime.
- Despliegue con endpoints compatibles: el tag endpoints_compatible sugiere integración con servidores tipo llama-server (el ejemplo usa llama-server con -cmoe -lm none).
- Evaluación de cuantizaciones agresivas en MoE: el paquete sirve como referencia para estudiar el impacto de IQ2_XS en expertos con tronco en Q6_K, con checksums SHA-256 publicados para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el benchmark de KLD entre la versión cuantizada y la nativa está pendiente.

## Requisitos de hardware

- VRAM estimada: ~12,9 GiB para el tronco denso Q6p más ~9 GiB de caché de expertos MoE (`--moe-cache-mib 9216`), total ~22 GiB en el ejemplo del autor.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para ejecución en una sola GPU; el autor menciona explícitamente "single-GPU 24 GB rigs".
- Cabe en GPU consumer: sí, en RTX 3090/4090 con 24 GB usando el ejemplo de configuración proporcionado.
- Opciones de despliegue: chonk.cpp (runtime principal, con llama-server); no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo usa `-ngl 99 -c 32768` y `-cmoe -lm none`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE de ~560B con cuantización GGUF para single-GPU).

## Limitaciones y advertencias

- La cuantización IQ2_XS en expertos es muy agresiva; el impacto en calidad (KLD) no está medido todavía, según el propio autor.
- El paquete está diseñado y verificado específicamente para chonk.cpp; su uso en otros runtimes GGUF (llama.cpp, Ollama) no está garantizado por el autor.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un paquete recién publicado (creado el 2026-12-25) sin validación comunitaria amplia.
- El tamaño total del repositorio es de 176,1 GB, lo que exige almacenamiento considerable para descargar los 14 splits y la imatrix.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni restricciones de uso comercial más allá de la licencia MIT heredada del modelo base.
- La licencia MIT del paquete remite a la del modelo base inclusionAI/Ling-3.3-flash; conviene verificar los términos del modelo original antes de uso en producción.
- El contexto máximo real del modelo base no está documentado en la información disponible; el ejemplo de ejecución usa 32768 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/Ling-3.3-flash-chonk-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Runtime chonk.cpp: https://github.com/V3sr/chonk.cpp
- Releases de chonk.cpp: https://github.com/V3sr/chonk.cpp/releases
- Discusión del pack: https://github.com/V3sr/chonk.cpp/discussions/18
- Drafter especulativo companion: https://huggingface.co/V3sr/Ling-3.3-flash-dspark-chonk-GGUF
- Colección de packs verificados: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
- Contacto del autor: andy@v3sr.ca
