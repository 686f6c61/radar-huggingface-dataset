# Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF es una cuantización GGUF derivada de Swift-Qwen4-35B-A3B (fine-tune de UkisAI sobre Qwen4-35B-A3B), pasada por un proceso de abliteración de SC117 y reconstruida parcialmente por el usuario Plebestrian. El modelo combina capas densas y cabezales de salida en Q8_0 con expertos enrutados en IQ3_S, una receta bautizada como "D8H" (dense Q8_0, head Q8_0) pensada para acelerar la inferencia en GPUs Pascal sin hardware dp4a ni tensor cores, como la Tesla P100.

El problema que resuelve es de rendimiento y despliegue: en una P100 de 16 GB, las capas densas en baja precisión son lentas, por lo que sustituirlas por Q8_0 aumenta el throughput hasta aproximadamente 90 t/s en chat y 117 t/s generando código con contexto de 256k usando el motor Strata. Además, el modelo hereda el comportamiento abliterado (refusals eliminados) de SC117 y una capa MTP para decodificación especulativa.

Es relevante ahora por su perfil híbrido MoE con estado (SSM/atención), su ventana de 256k, y porque demuestra una técnica práctica de cuantización selectiva por tipo de tensor para hardware antiguo. Es un proyecto de hobby, con mediciones en una sola máquina, no revisado línea a línea y con advertencias explícitas sobre el uso responsable del modelo abliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con SSM, MTP y token embedding por capa (PLE) |
| Parametros totales | 56.376.690.560 (metadatos Hub); etiquetado como 35B-A3B |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | 256k (según model card, con Strata) |
| Tipos de cuantizacion | IQ3_S (mayoría de experts enrutados), Q8_0 (densas, output head, MTP, capa 2 down), BF16 (PLE tabla), Q6_K/Q4_K en tensores heredados |
| Idiomas soportados | no disponibles |
| Licencia | other / mixed-per-file (por archivo, en LICENSES/README.md) |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con bloques híbridos que combinan módulos SSM (`ssm_out`) y atención (`attn_output`), con expertos compartidos y enrutados. El fine-tune Swift-Qwen4-35B-A3B de UkisAI reduce los tokens de razonamiento ("thinking") del modelo original. Sobre esa base, ISTA-DASLab aplicó una asignación de tipos GSQ-RCO, y SC117 realizó una edición de abliteración sobre 78 tensores en las capas 8–33 (26 `ssm_out`/`attn_output`, 26 proyecciones down de expertos compartidos y 26 de expertos enrutados).

El D8H de Plebestrian sustituye las proyecciones densas (74 tensores `attn_qkv_gate`, `attn_q`, `attn_output`, `ssm_out`), la `output.weight` (de Q6_K a Q8_0), `blk.2.ffn_down_exps` (de IQ2_S a Q8_0) y la capa MTP `blk.40` (de Q4_K a Q8_0) por tensores Q8_0 abliterados, reconstruidos aplicando la edición de SC117 (dos direcciones por capa y tipo de tensor, con intensidades 1.75 y 1.50) sobre los pesos BF16 originales de Swift. La capa 2 y la capa MTP se ajustan por precisión o compatibilidad con versiones antiguas de Strata. Los routers, el token embedding y los expertos no editados son idénticos byte a byte a los de ISTA, lo que preserva el orden de expertos y permite reutilizar el perfil de expertos y el vocabulario del draft del repositorio Qwen4 D8H. La reconstrucción Q8_0 es responsabilidad del autor del repo y no está avalada por SC117 ni por UkisAI.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" reducido respecto al Qwen4 base (por el fine-tune Swift).
- Generación y edición de código en contexto largo: benchmark reportado por el autor con edición de archivos de 30k tokens en una P100.
- Capacidad multimodal: no disponible en la información (no se menciona vision ni audio).
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la decodificación especulativa vía capa MTP está soportada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Contexto largo de hasta 256k tokens con el motor Strata.
- Comportamiento abliterado: responde a solicitudes que modelos estándar rechazarían (ver advertencias).
- Decodificación especulativa mediante la capa MTP (blk.40) en Q8_0.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 256k) y una tasa de generación de aproximadamente 90 t/s en chat sobre una P100, lo que resulta adecuado para despliegues en una única GPU de gama profesional antigua.
- Asistencia y generación de código en producción: alcanza aproximadamente 117 t/s escribiendo código en una P100 de 16 GB, y sus capacidades de edición de archivos de 30k tokens permiten integrarlo en flujos de revisión automática o parcheo de código.
- Despliegue en hardware legacy (Pascal): pensado específicamente para Tesla P100 sin dp4a ni tensor cores, donde la cuantización D8H es hasta un 16% más rápida que la IQ3_S original de SC117 (19% en código, 14% en edición de archivos).
- Análisis y resumen de documentos extensos: con ventana de 256k tokens, permite procesar informes, contratos o bases de código sin fragmentación, útil en entornos con una sola GPU de 16 GB.
- Investigación sobre abliteración y seguridad: el repositorio documenta métodos (TESTING.md), divergencia KL frente a Q8_0 y tasas de refusal, por lo que sirve como material de estudio de técnicas de edición de modelos.
- Evaluación de cuantizaciones selectivas por tipo de tensor: el modelo es un ejemplo reproducible de mezcla IQ3_S/Q8_0/BF16 con scripts y parches proporcionados, útil para investigadores que comparan estrategias de cuantización.
- Prototipado de agentes con decodificación especulativa: la capa MTP en Q8_0 y los archivos `draft_vocab_en_code.bin` y `expert-profile-scream.bin` permiten experimentar con pipelines de inferencia acelerada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta mediciones internas de throughput y fidelidad:

| Metrica | Valor reportado |
|---|---|
| Velocidad en chat (P100 16 GB, 256k, Strata) | ~90 t/s |
| Velocidad escribiendo código (P100 16 GB, 256k) | ~117 t/s |
| Mejora vs. IQ3_S abliterado de SC117 (chat) | +16% |
| Mejora vs. IQ3_S abliterado de SC117 (código) | +19% |
| Mejora vs. IQ3_S abliterado de SC117 (edición de archivo de 30k tokens) | +14% |
| Mejora media vs. IQ3_S abliterado | +16% |
| Cercanía a Q8_0 abliterado (divergencia KL media) | ~5% más cerca |
| Rendimiento en RX 6600 XT | ~8,5% más lento que IQ3_S de SC117 |

## Requisitos de hardware

- VRAM estimada: el shard principal D8H ocupa 17,8 GB y el segundo shard (tabla PLE en BF16) 41 GB, por lo que la inferencia completa en esta configuración excede una P100 de 16 GB si se cargan todos los shards; el autor reporta ejecución en P100 de 16 GB con Strata, lo que implica una gestión específica de memoria y offload (detalles no disponibles).
- GPU recomendadas: Tesla P100 (objetivo principal del D8H). En GPUs con dp4a o tensor cores, el autor recomienda usar los cuantizados GSQ-RCO de SC117 o cuantizaciones de mayor bit.
- Cabe en consumer GPU: no está confirmado para GPUs de consumo; en RX 6600 XT el rendimiento es ~8,5% peor que IQ3_S de SC117.
- Opciones de despliegue: motor Strata (con el parche `strata-local-fixes.patch` opcional); se asume compatibilidad con el formato GGUF, pero no se documenta en la información el uso con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: ~90 t/s en chat y ~117 t/s en código sobre una P100 a 256k de contexto, con decodificación especulativa MTP activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF | 56,4B totales, ~3B activos | 256k (con Strata) | ~90 t/s chat, ~117 t/s código en P100 | other / mixed-per-file | GGUF en HF (3.169 descargas) |
| SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | ~35B totales, ~3B activos | no disponible | Base del D8H; ~16% más lento en P100 | no disponible | GGUF en HF |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | ~35B totales, ~3B activos | no disponible | Versión no abliterada; sirve como referencia de cuantización | no disponible | GGUF en HF |
| Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF | ~35B totales, ~3B activos | 256k | Misma receta D8H sobre Qwen4 (no Swift) | no disponible | GGUF en HF |

## Limitaciones y advertencias

- Modelo abliterado: el proceso elimina las respuestas de rechazo, por lo que puede responder a solicitudes que otros modelos rechazarían. El autor declara no ser responsable de contenido generado peligroso o ilegal.
- Reconstrucción Q8_0 propia: los tensores abliterados Q8_0 no fueron publicados por SC117 y son una reconstrucción a partir del BF16; en dos tensores de baja precisión (`blk.27.attn_output` y `blk.33.ssm_out`) la edición puede estar desviada unos 20°, con un 45–50% de error aproximado.
- Licencia mixta por archivo: no es Apache 2.0 ni MIT; las condiciones exactas están en LICENSES/README.md y hay restricciones por uso comercial que deben consultarse archivo por archivo.
- Proyecto de hobby: las mediciones se hicieron en una sola máquina y con el motor Strata; no hay garantía de reproducibilidad en otras configuraciones.
- Código sin revisar: los scripts y el parche de Strata "son casi vibe coded con Claude" y no se han revisado línea a línea.
- Idiomas y capacidades no documentadas: no se especifican idiomas habilitados ni soporte de tool calling o multimodalidad.
- Rendimiento dependiente del contexto y del motor: a 256k exige el motor Strata; en GPUs modernas la IQ3_S de SC117 o cuantizaciones superiores probablemente sean mejores opciones.

## Enlaces

- Repositorio HF: https://huggingface.co/Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF
- Licencias por archivo: https://huggingface.co/Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF/blob/main/LICENSES/README.md
- Modelo base abliterado: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización GSQ-RCO de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante D8H sobre Qwen4: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Nerds/instrucciones de usuario no disponibles; TESTING.md se menciona en la model card pero su URL no está incluida en la información.
