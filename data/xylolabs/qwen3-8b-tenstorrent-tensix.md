# Xylolabs/Qwen3-8B-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Tenstorrent-Tensix es una exportación cuantizada y empaquetada en tiles de Qwen/Qwen3-8B, publicada por Xylolabs, pensada para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitectura Tensix, familia Blackhole/Wormhole) mediante la herramienta tensix-runner. El modelo resuelve un problema muy concreto: llevar un LLM denso de 8.200 millones de parámetros a hardware NPU no convencional, usando formato de bloque de coma flotante (block-floating-point) con tipos bfloat4_b y bfloat8_b propios del silicio Tensix.

El repositorio ofrece dos variantes empaquetadas: `bfp4-packed` (7,164 GB, MLP en bfloat4_b, atención en bfloat8_b y resto en bf16) y `bfp8-packed` (9,881 GB, atención y MLP en bfloat8_b y resto en bf16). La pérdida de calidad medida como KL medio es de 0,0342 y 0,0010 respectivamente, sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Es relevante ahora porque demuestra inferencia de un modelo de la familia Qwen3 sobre NPU de Tenstorrent con rendimiento medido en Blackhole p300c (hasta 3.864 tok/s de prefill y 109,79 tok/s de decodificación con tensor parallelism de 2 chips en `bfp4-packed`), manteniendo la licencia Apache 2.0 del modelo base. El contexto nativo del modelo base es de 32.768 tokens, ampliable a 131.072 con YaRN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (base Qwen3-8B): 36 capas, GQA con 32 cabezas Q y 8 KV; exportación en tiles Tensix con cuantización block-floating-point |
| Parametros totales | 8.200 millones (8,2B); 6.950 millones sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b, bf16 (block-floating-point de Tensix); variantes `bfp4-packed` y `bfp8-packed` |
| Idiomas soportados | 100+ idiomas y dialectos (según model card de Qwen3); el propio repo no publica lista específica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); descomprimibles a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer causal denso de 36 capas con 8.200 millones de parámetros totales (6.950 millones sin contar embeddings), atención con grouped-query attention (32 cabezas de consulta y 8 de clave-valor) y una ventana nativa de 32.768 tokens que se extiende a 131.072 mediante YaRN. Qwen3 se entrenó en dos fases, preentrenamiento y postentrenamiento, con soporte para conmutar entre modo de razonamiento ("thinking mode", con etiquetas think) y modo directo dentro del mismo modelo.

La contribución de esta ficha es la exportación para Tensix: Xylolabs reempaqueta los pesos en tiles compatibles con tt-metal/ttnn/tt-forge y aplica cuantización block-floating-point específica de la NPU. En `bfp4-packed` el MLP se cuantiza a bfloat4_b y la atención a bfloat8_b, con el resto en bf16; en `bfp8-packed` tanto atención como MLP van a bfloat8_b. La model card menciona que el proceso se apoya en el repositorio tensix-bfp-gptq y que requiere tensix-runner v0.2.0 o superior. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, más allá de lo que figura en la documentación del modelo base.

## Capacidades

- Generación de texto en modo directo y en modo de razonamiento con etiquetas think, conmutables dentro del mismo modelo.
- Razonamiento matemático y lógico, con mejora reportada por el autor del modelo base frente a QwQ en modo thinking.
- Generación de código y seguimiento de instrucciones.
- Soporte de tool calling / function calling y capacidades de agente, tanto en modo thinking como sin él.
- Conversaciones multi-turno con contexto nativo de 32.768 tokens (131.072 con YaRN).
- Multilingüe: más de 100 idiomas y dialectos, con instrucción y traducción.
- Capacidad de ejecución en NPU Tenstorrent Tensix con tensor parallelism (TP2 y TP4 validadas) y paridad greedy 32/32 frente a la referencia en 1 chip, TP2 y `bfp8-packed` TP4.
- Sin capacidades de visión ni audio documentadas en la información disponible.

## Casos de uso

- Asistente de razonamiento en servidor NPU de bajo consumo: con 80,8 W medidos en un chip Blackhole p300c y 68,86 tok/s en decodificación, encaja en despliegues donde la eficiencia energética (1,109 J/tok en `bfp4-packed`) es el criterio dominante.
- Atención al cliente multi-turno: la ventana de 32.768 tokens permite mantener conversaciones largas con historial completo sin truncar, y la conmutación entre modo thinking y directo permite derivar consultas complejas a razonamiento y las simples a respuestas rápidas.
- Generación de código en pipelines internos: el soporte de tool calling y agentes permite integrar el modelo en flujos de CI/CD para autocompletado, revisión de parches o generación de tests, siempre que el despliegue sea sobre NPU Tenstorrent.
- Razonamiento matemático y análisis estructurado en modo thinking: útil en tareas de verificación de cálculos, resolución de problemas paso a paso y extracción de datos con validación intermedia.
- Traducción y atención multilingüe: el soporte de más de 100 idiomas del modelo base permite atender usuarios en múltiples lenguas desde un único despliegue en NPU.
- Despliegue en inferencia de borde o entornos con restricciones de potencia: la combinación de NPU de 180 W TDP (TT-QuietBox 2) con modelos de 7-10 GB empaquetados habilita inferencia local sin GPU tradicional.
- Evaluación comparativa de cuantización BFP: la disponibilidad de dos variantes con KL medio publicado (0,0342 frente a 0,0010) permite medir el compromiso calidad/rendimiento en hardware Tensix antes de fijar una configuración de producción.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Calidad de cuantización:

| Carpeta | Precisión | Tamano (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | MLP bfloat4_b, atención bfloat8_b, resto bf16 | 7,164 | 0,0342 |
| `bfp8-packed/` | Atención y MLP bfloat8_b, resto bf16 | 9,881 | 0,0010 |

El KL medio se calculó sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c validado; la model card menciona Blackhole y Wormhole como marcas de Tenstorrent, sin listar compatibilidad explícita de Wormhole).
- Huella de pesos: 7,164 GB (`bfp4-packed`) y 9,881 GB (`bfp8-packed`), más overhead de ejecución.
- Un solo chip Blackhole p300c es suficiente para inferencia: 68,86 tok/s en decodificación en `bfp4-packed` y 53,64 tok/s en `bfp8-packed`.
- Tensor parallelism TP2 y TP4 disponibles, con ganancias en prefill (hasta 7.859 tok/s en pp512 con TP4) y descenso en decodificación por chip al aumentar el número de chips.
- No cabe en GPU de consumo convencional como formato directo: los pesos están empaquetados en tiles Tensix y requieren tensix-runner (v0.2.0 o superior).
- Para ejecución en GPU se puede descomprimir a bf16 con `python -m tensix_bfp.packed unpack` desde tensix-bfp-gptq y usar Transformers; en ese caso aplican los requisitos del Qwen3-8B original (no detallados en la información disponible).
- Opciones de despliegue: tensix-runner (ejecución nativa en NPU), Transformers tras desempaquetado a bf16. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Potencia y energía: 80,8 W y 1,109 J/tok en un chip con `bfp4-packed`; 239,1 W y 2,343 J/tok con TP4 y `bfp8-packed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---:|---:|---|---|
| Xylolabs/Qwen3-8B-Tenstorrent-Tensix (`bfp4-packed`) | 8,2B | 32.768 (131.072 con YaRN) | Apache 2.0 | Repo safetensors en Tenstorrent Tensix, 7,164 GB, KL medio 0,0342 |
| Xylolabs/Qwen3-8B-Tenstorrent-Tensix (`bfp8-packed`) | 8,2B | 32.768 (131.072 con YaRN) | Apache 2.0 | Repo safetensors en Tenstorrent Tensix, 9,881 GB, KL medio 0,0010 |
| Qwen/Qwen3-8B | 8,2B | 32.768 (131.072 con YaRN) | Apache 2.0 | Modelo base en Hugging Face; requiere Transformers ≥ 4.51.0 |
| Otros modelos de 8B del mismo rango (no cuantizados) | ~8B | no disponible | no disponible | Comparativa numérica de benchmarks no disponible en la información |

La diferencia clave entre las dos variantes es el compromiso calidad/tamaño: `bfp4-packed` ocupa un 27,5 % menos de disco y logra mayor throughput (68,86 frente a 53,64 tok/s en un chip), pero con KL medio de 0,0342 frente a 0,0010 de `bfp8-packed`.

## Limitaciones y advertencias

- El repo es una exportación empaquetada para Tensix: no se puede cargar directamente en Transformers, vLLM, llama.cpp ni Ollama sin desempaquetado previo a bf16.
- Requiere tensix-runner v0.2.0 o superior y ttnn 0.83.0 según las mediciones; versiones distintas podrían no ser compatibles.
- La cuantización bfloat4_b en el MLP de `bfp4-packed` introduce un KL medio de 0,0342, notablemente superior al 0,0010 de `bfp8-packed`; en tareas de razonamiento sensible conviene validar la variante de 8 bits.
- No se documentan sesgos conocidos específicos del modelo cuantizado; aplican los del modelo base Qwen3-8B, no detallados en la información disponible.
- Riesgo de alucinación estándar en modelos generativos de 8B; no hay evaluaciones de fiabilidad publicadas en el repo.
- La ventana de 131.072 tokens requiere configuración YaRN; sin ella, el límite es 32.768 tokens.
- El proyecto es independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; el repo incluye archivo LICENSE y NOTICE con los cambios realizados.
- Muy baja adopción pública (2 descargas, 0 likes en el momento de la consulta): conviene validar estabilidad y soporte antes de uso en producción.
- El rendimiento medido corresponde a batch 1 y decodificación simple; el comportamiento con batch grande o mayor longitud de contexto no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- arXiv 2309.00071: https://arxiv.org/abs/2309.00071
- arXiv 2505.09388: https://arxiv.org/abs/2505.09388
