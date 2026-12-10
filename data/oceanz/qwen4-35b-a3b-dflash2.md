# OceanZ/Qwen4-35B-A3B-DFlash2

## Resumen

OceanZ/Qwen4-35B-A3B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa por difusión de bloques, diseñado para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B-FP8. No es un modelo generativo autónomo, sino un componente auxiliar que propone tokens candidatos que el modelo grande verifica en paralelo, reduciendo la latencia en cargas de trabajo agénticas de contexto largo, código y razonamiento de alto esfuerzo.

El modelo lo desarrolla el usuario OceanZ y se deriva por ajuste fino (continued pretraining) de incoai/Qwen4-35B-A3B-DFlash2, que a su vez procede de RadixArk/Qwen4-35B-A3B-Dflash2. Consta de 395,1 millones de parámetros: una columna vertebral de 5 capas con ventana deslizante (267,5 M) más un CandidateSelector disperso (127,7 M). Utiliza una estrategia de difusión de bloques con tamaño de bloque 8 y 7 tokens especulativos por paso.

Su relevancia radica en que consigue mejoras medibles de aceptación en todos los 7/7 puestos de borrador frente a sus predecesores, con un recetario de entrenamiento documentado de forma inusualmente detallada (92,3 M de tokens únicos, fusión WiSE-FT desacoplada). Está publicado bajo licencia Apache 2.0 y pensado para servirse con vLLM o Liyue Harbor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de difusión de bloques (block-diffusion) para decodificación especulativa; backbone de 5 capas con ventana deslizante + CandidateSelector |
| Parametros totales | 395.158.784 (267,5 M backbone + 127,7 M CandidateSelector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | diseñado para el objetivo de hasta 524.288 tokens; ventana de entrenamiento de 16.384 (ronda 1) y 24.576 (ronda 2) |
| Tipos de cuantizacion | pesos en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (81 tensores BF16, 790,3 MB) |

## Arquitectura y entrenamiento

El modelo es un borrador de difusión de bloques con `block_size = 8` y `d = 7` tokens especulativos. Se compone de un backbone de 5 capas con atención de ventana deslizante (267,5 M de parámetros) y un CandidateSelector disperso (127,7 M) que elige entre candidatos. Los metadatos de tapping están incrustados en `config.json` con `"aux_hidden_state": "block_input"` y `"target_layer_ids": [19, 23, 27, 31, 35]` sin desplazar, de modo que la utilidad `eagle3_utils` de vLLM aplica el desplazamiento +1 y lee las capas [20, 24, 28, 32, 36].

El entrenamiento se realizó en dos rondas sobre 92.330.451 tokens únicos acumulados, en 8 fragmentos disjuntos de shisuiki/Qwen4-35B-A3B-Traces con `prompt_id % 100 == 0` estrictamente reservado. La ronda 1 (42,14 M tokens, longitud máxima 16.384) aplicó continued pretraining on-policy `dpace` con LR coseno de 4e-5 a 4e-6. La ronda 2 (50,19 M tokens nuevos, longitud máxima 24.576, 384 anclas máximas, 2 pasadas por documento, 180 pasos, acumulación de gradiente 8) usó `dpace` puro con γ = 4,0 y un currículo equilibrado: 35% swe_think, 22% longalign_think, 20% code_think, 18% math_think y 5% swe_nothink/código crudo. La fusión final es un WiSE-FT desacoplado en BF16 con λ_bb = 0,74 en el backbone y λ_sel = 1,0 en el selector, calculado en FP32 y convertido de nuevo a BF16 para preservar el 100% de la ganancia del selector y las direcciones de tarea de 1 ULP y 3+ ULP, podando la deriva ruidosa de 2 ULP.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen/Qwen4-35B-A3B-FP8; no genera texto de forma autónoma.
- Aceleración de cargas agénticas de contexto largo (hasta 524.288 tokens) y razonamiento de alto esfuerzo.
- Soporte de tool calling y flujos multi-paso a través del modelo objetivo verificado.
- Mejora de aceptación en tareas de código (swe), matemáticas (math_think) y razonamiento largo (longalign_think).
- Integración con vLLM mediante configuración `speculative-config` con método `dflash`.
- Integración con el servidor Liyue Harbor mediante el flag `--drafter`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Aceleración de agentes de código en producción: el borrador propone 7 tokens por bloque que el modelo Qwen4-35B-A3B-FP8 verifica, reduciendo la latencia en pipelines de auditoría de repositorios (mc-repo-audit-fix) donde se midió una aceptación por puesto de hasta 0,83 en el primer token.
- Razonamiento de alto esfuerzo con contexto largo: en ventanas de 524.288 tokens con reutilización de caché KV del 99,4%-99,9%, el borrador mantiene la aceptación en tareas de síntesis larga, adecuado para análisis de documentos extensos.
- Servicio de atención al cliente multi-turno: al reducir el coste por token generado en el modelo objetivo, permite conversaciones largas con contexto acumulado sin disparar la factura de GPU.
- Generación de código en CI/CD: con tool calling soportado por el modelo objetivo, el borrador acelera la generación de parches y la verificación de tests en pipelines automatizados.
- Despliegue en vLLM con decodificación especulativa: configuración directa mediante `--speculative-config` con `num_speculative_tokens: 7`, `rejection_sample_method: block` y `draft_sample_method: greedy`.
- Investigación en decodificación especulativa: el recetario de entrenamiento y la fusión WiSE-FT documentada permiten reproducir y extender el método en otros modelos objetivo.
- Evaluación comparativa de borradores: útil como referencia para medir la aceptación por puesto (p1..p7) frente a incoai y RadixArk en despliegues reales.

## Benchmarks y rendimiento

Evaluado en una RTX PRO 6000 Blackwell (96 GiB) con Qwen4-35B-A3B-FP8, `reasoning_effort = xhigh`, T = 1,0 y ventana de 524.288 tokens.

| Modelo | rp_all (T=1) | rp_t0 (greedy) | rp_macro | rp_tools | rp_fold | rp_synth | rp_kl | rp_sce | sh_all (swe) | Aceptación p1..p7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| incoai/Qwen4-35B-A3B-DFlash2 | 4,5192 | 4,7177 | 4,7328 | 5,1235 | 4,2078 | 4,0858 | 1,7110 | 1,3776 | 4,2189 (3,8672) | [.821, .680, .567, .472, .393, .321, .264] |
| r2_r2 (completo, sin fusión) | 4,5444 | 4,7251 | 4,7984 | 5,2671 | 4,1609 | 4,0299 | 1,3348 | 0,9904 | 4,4223 (4,8063) | [.829, .693, .578, .479, .392, .318, .255] |
| OceanZ/Qwen4-35B-A3B-DFlash2 | 4,5753 | 4,7643 | 4,8341 | 5,3064 | 4,2030 | 4,0480 | 1,3511 | 1,0332 | 4,3986 (4,6535) | [.830, .694, .580, .482, .399, .326, .265] |

El modelo supera estrictamente a ambos predecesores en los 7/7 puestos de borrador (14/14 comparaciones por pares). La repetición bit-exacta de la evaluación se verificó (incoai == incoai_repeat en 4,5192). El uso de `hc_mean` por defecto reduce el throughput en ~112-127 tok/s.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador ocupa 790,3 MB en BF16; debe sumarse la VRAM del modelo objetivo Qwen4-35B-A3B-FP8.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GiB) validada en la evaluación; A100 y H100 compatibles por capacidad, aunque no se documentan pruebas.
- Cabe en GPU de consumo: el borrador por sí solo sí; el modelo objetivo de 35B en FP8 requiere al menos ~35 GiB, por lo que no cabe en GPU de consumo de 24 GiB.
- Opciones de despliegue: vLLM 0.35.0rc1.dev744 con PRs #72364 y #72096; Liyue Harbor (`liyue serve`).
- Latencia y throughput: no se publican cifras absolutas; se documenta una caída de ~112-127 tok/s al usar `hc_mean` en lugar del tapping configurado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto objetivo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OceanZ/Qwen4-35B-A3B-DFlash2 | 395,1 M | 524.288 | Apache 2.0 | Hugging Face | Mejor aceptación 7/7 puestos |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | 524.288 | no disponible | Hugging Face | Predecesor, warm-start |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Hugging Face | Origen de la cadena de derivación |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: solo produce tokens candidatos que el modelo objetivo debe verificar.
- Requiere fijar `draft_sample_method: greedy` con `rejection_sample_method: block`; la combinación `probabilistic` + `block` entró en bucle de repetición en 2/2 ejecuciones en pruebas de 524k.
- Depende de metadatos de tapping específicos en `config.json`; un cambio de revisión del modelo objetivo o de la configuración puede degradar el throughput.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: heredado del modelo objetivo, no del borrador.
- Limitaciones de idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 debe verificarse por separado.
- Sin descargas ni likes en el momento de la ficha; validación comunitaria inexistente.
- La evaluación se limita a una única GPU (RTX PRO 6000 Blackwell) y a un conjunto de tareas acotado (storm-harness, mc-repo-audit-fix).

## Enlaces

- Hugging Face: https://huggingface.co/OceanZ/Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Predecesor: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Dataset de entrenamiento: https://huggingface.co/datasets/shisuiki/Qwen4-35B-A3B-Traces
- vLLM: https://github.com/vllm-project/vllm
- PR vLLM #72364: https://github.com/vllm-project/vllm/pull/72364
- PR vLLM #72096: https://github.com/vllm-project/vllm/pull/72096
