# viai957/align

## Resumen

`viai957/align` no es un modelo de pesos al uso, sino una instantánea de código de una librería de post-entrenamiento (SFT, DPO, PPO, GRPO/Dr.GRPO/DAPO, CISPO y expert iteration) con un verificador Lean 4 integrado en el bucle de entrenamiento. El repositorio de Hugging Face tiene un tamaño de 0.0 GB y declara la librería `align`, lo que confirma que se publica como snapshot de código (árbol de trabajo y bundle de git) y no como checkpoint de parámetros.

Su relevancia es metodológica: documenta un resultado negativo reproducible. Tres rondas de expert iteration filtrada por verificador sobre Goedel-Prover-V2-8B no produjeron ganancia medible en miniF2F-valid (solved@8 de 188/226 en la base a 185/226 en la ronda 3), con un p de McNemar exacto de 0.51. La pila se apoya solo en `torch`, `triton`, `numpy` y `safetensors`, con FSDP2, MoE dropless (OLMoE) y una ruta de modelo Qwen3.

La licencia es Apache-2.0 para el código. Los modelos ejercitados durante la campaña (Goedel-Prover-V2-8B de 8.19B y OLMoE-1B-7B-0125 de 6.92B) son objetos separados, no incluidos en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Librería de post-entrenamiento; soporta transformers densos (Mistral, Qwen3 con QK-norm y GQA) y MoE dropless top-k (OLMoE). No es un modelo con pesos propios |
| Parametros totales | No aplica (snapshot de código, 0.0 GB). Modelos ejercitados: Goedel-Prover-V2-8B (8.19B) y OLMoE-1B-7B-0125 (6.92B) |
| Parametros activos | No disponible (OLMoE-1B-7B-0125 es MoE, pero la card no detalla parámetros activos) |
| Longitud de contexto | No disponible como spec del modelo; en evaluación se usan límites de 16.384, 30.000 y 40.960 tokens |
| Tipos de cuantizacion | No disponible (el entrenamiento usa bf16 con reduce-scatter fp32 y AdamW de 8 bits en el repo) |
| Idiomas soportados | Inglés (`language: en`) |
| Licencia | Apache-2.0 (código); licencias de datos de terceros referenciadas en la sección 10 de la card |
| Formato de pesos | No aplica: código fuente y `align.bundle` (git bundle). Los checkpoints se gestionan con `safetensors` |

## Arquitectura y entrenamiento

La pila implementa SFT con entropía cruzada enmascarada y media global de tokens; DPO en variantes `sigmoid`, `ipo`, `sigmoid_norm` y `dpop` con log-probabilidades de referencia precalculadas; PPO con LoRA, cabeza de valor, GAE y recompensas por paso de PRM (`clip_delta`); GRPO (vendorizado de open-instruct, con denominador constante Dr.GRPO, clip-higher de DAPO y corrección ρ); CISPO con cabeza LM en FP32; RL de un turno sobre Lean (`cispo`, `dr_grpo`, `ei`); y expert iteration con promediado de pesos. El entrenador usa FSDP2 con parámetros bf16, reduce-scatter fp32 y un AdamW de 8 bits por bloques con ficheros de optimizador por rango; los checkpoints se sincronizan con fsync y se verifican, con códigos de salida 80-83 propagados mediante `HALT.json`.

El verificador Lean 4 (`align/verify/lean/`) combina una capa estricta (puerta léxica, coincidencia exacta del enunciado, lista blanca de axiomas `{propext, Classical.choice, Quot.sound}`, comprobación de cabeceras) con un pool de REPL con límites de memoria y tiempo y un presupuesto de 180 s por prueba. Acepta 177/178 pruebas conocidas como correctas y 0/61 adversarias, frente a 51/61 de una comprobación ingenua de solo compilación. Los timeouts, cierres inesperados y kills por memoria se cuentan como "sin señal" y nunca como fallo. El entorno es Lean 4.9.0-rc1 con Mathlib en el commit `d1d1e4b7` y REPL `v4.9.0-rc1`. El rollout se delega a vLLM en un entorno virtual aparte (`extras/vllm_rollout`, TP=4, T=1.0, top_p 0.95) que intercambia JSONL con el entrenador; existe además un motor nativo de KV paginado validado solo en CPU.

## Capacidades

- Entrenamiento de post-entrenamiento: SFT, DPO, PPO, GRPO/Dr.GRPO/DAPO-clip, CISPO y expert iteration.
- Verificación formal de pruebas en Lean 4 con lista blanca de axiomas y control de cabeceras.
- Evaluación de generación de pruebas completas en Lean 4 con el harness incluido.
- Rollout a escala mediante vLLM en proceso separado y motor de KV paginado nativo.
- Soporte de modelos densos Mistral y Qwen3, y de MoE dropless (OLMoE) con combine en orden fijo.
- Paridad con `transformers` verificada en OLMoE: diferencia máxima de logit en fp32 de 1.4e-5 a 3.0e-5, acuerdo top-1 de 74/74 y conjuntos top-8 del router al 100% en las 16 capas.
- Reanudación coordinada tras SIGTERM o límite de tiempo, con supervisión y relanzamiento automático.
- Firewall de dependencias en tiempo de ejecución (solo `torch`, `triton`, `numpy`, `safetensors`), impuesto por un test de AST.

## Casos de uso

- Investigación en RL para demostración de teoremas: usar el verificador estricto como recompensa en GRPO o CISPO sobre Lean 4, evitando el 51/61 de falsos positivos de una comprobación de solo compilación.
- Reproducción de resultados negativos: reejecutar la campaña de expert iteration sobre Goedel-Prover-V2-8B con los mismos límites (16.384, 30.000 y 40.960 tokens) para contrastar el resultado publicado.
- Evaluación estandarizada en miniF2F: emplear el harness para obtener pass@1, pass@8 y pass@32 sobre miniF2F-test (244 problemas) y miniF2F-valid (226), con entorno Lean 4.9.0-rc1 y Mathlib fijados.
- Entrenamiento con FSDP2 en hardware modesto: la campaña se ejecutó en un host con 4 GPU de 23 GB por PCIe sin NVLink, con 27,2 horas-máquina en 3 rondas (sin contar la generación de la ronda 1), lo que permite reproducir el flujo en clústeres pequeños.
- Integración de DPO o PPO con recompensas por paso de PRM: aplicar `clip_delta` y GAE sobre modelos de razonamiento para ajustar políticas con señales densas.
- Auditoría de dependencias en pipelines de entrenamiento: el firewall de AST permite garantizar que el entorno de entrenamiento no arrastra dependencias pesadas, manteniendo vLLM y W&B en entornos separados.
- Experimentación con MoE dropless: validar rutas de modelo OLMoE con paridad frente a `transformers` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`), obtenidos ejecutando el harness `align`:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de prueba completa en Lean 4 | miniF2F-test (244, Lean 4.9.0-rc1) | Goedel-Prover-V2-8B base, pass@8, n=8, cap 16.384 | 78.7 |
| Generacion de prueba completa en Lean 4 | miniF2F-test (244, Lean 4.9.0-rc1) | Goedel-Prover-V2-8B base, pass@1, n=8, cap 16.384 | 62.1 |
| Generacion de prueba completa en Lean 4 | miniF2F-test (244, Lean 4.9.0-rc1) | Goedel-Prover-V2-8B base, pass@32, n=32, cap 40.960 | 82.8 |
| Generacion de prueba completa en Lean 4 | miniF2F-valid (226) | Goedel-Prover-V2-8B base, solved@8, n=8, cap 30.000 | 83.2 |
| Generacion de prueba completa en Lean 4 | miniF2F-valid (226) | align expert iteration ronda 1, solved@8, n=8, cap 30.000 | 83.2 |
| Generacion de prueba completa en Lean 4 | miniF2F-valid (226) | align expert iteration ronda 3, solved@8, n=8, cap 30.000 | 81.9 |

En recuento absoluto sobre miniF2F-valid: 188 (base) → 188 → 187 → 185 de 226 en tres rondas. La comparación base frente a ronda 3 da un p de McNemar exacto de 0.51. La cifra publicada para Goedel-Prover-V2-8B es 84.6% pass@32, frente al 82.8% medido aquí con el harness.

## Requisitos de hardware

- La campaña medida se ejecutó en un host con 4 GPU de 23 GB cada una, conectadas por PCIe sin NVLink (27,2 horas-máquina en 3 rondas, sin contar la generación de la ronda 1).
- El modelo ejercitado principal es Goedel-Prover-V2-8B (8.19B) con LoRA r64, por lo que el entrenamiento completo de pesos no se realizó; OLMoE-1B-7B-0125 (6.92B MoE) se entrenó con ajuste completo.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo denso de 8B en bf16 requiere del orden de 16 GB solo para pesos, más KV cache según el límite de contexto (hasta 40.960 tokens en las evaluaciones declaradas).
- GPU recomendadas: no disponible. El requisito documentado es el de 4 GPU de 23 GB para el entrenamiento con FSDP2; no se especifica familia ni modelo.
- Despliegue: el rollout usa vLLM en un entorno virtual propio (`extras/vllm_rollout`, TP=4); existe un motor nativo de KV paginado validado solo en CPU. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | align (viai957) | Goedel-Prover-V2-8B | OLMoE-1B-7B-0125 |
|---|---|---|---|
| Naturaleza | Librería de post-entrenamiento y verificador | Modelo de demostración de teoremas | Modelo MoE de propósito general |
| Parametros | No aplica (código) | 8.19B | 6.92B (MoE dropless top-k) |
| Contexto | No disponible (límites de eval. de 16.384 a 40.960) | No disponible en la información | No disponible en la información |
| Rendimiento relevante | miniF2F-test pass@32 82.8% con el harness | 84.6% pass@32 publicado | No disponible |
| Licencia | Apache-2.0 (código) | No disponible en la información | No disponible en la información |
| Disponibilidad | Snapshot de código en HF, 0 descargas | Usado como base en la campaña | Usado como modelo de prueba MoE |

No se dispone de datos suficientes para comparar con otras pilas de post-entrenamiento (TRL, open-instruct) más allá de que GRPO está vendorizado de open-instruct.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un snapshot de código con 0.0 GB y 0 descargas. No puede usarse directamente para inferencia.
- El resultado principal es negativo: la expert iteration filtrada por verificador no mejora la base en miniF2F-valid (p de McNemar 0.51). No debe citarse como estado del arte.
- Todos los benchmarks declarados tienen `verified: false` y provienen del propio autor.
- La evaluación con el harness queda por debajo de la cifra publicada del modelo base (82.8% frente a 84.6% pass@32), lo que sugiere diferencias de configuración de evaluación no documentadas.
- El motor nativo de KV paginado está validado solo en CPU; su uso en GPU no está contrastado.
- El idioma declarado es únicamente inglés.
- Las licencias de los datasets de terceros se remiten a la sección 10 de la model card, no detallada aquí; conviene revisarlas antes de uso comercial.
- La campaña se midió en un único host de 4 GPU de 23 GB por PCIe, sin NVLink; el comportamiento a mayor escala no está documentado.
- Existe un bug documentado en el combine de MoE en orden fijo (sección 7 de la card), no detallado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/viai957/align
- Dataset: https://huggingface.co/datasets/viai957/lean-prover-data
- Dataset: https://huggingface.co/datasets/Goedel-LM/Goedel-Pset-v1
- Dataset: https://huggingface.co/datasets/HangHor/RL-Goedel-Pset-Level-4-5
- Dataset: https://huggingface.co/datasets/SphereLab/FormalMATH-All
- Dataset: https://huggingface.co/datasets/iiis-lean/NuminaMath-LEAN-Sol
- Dataset: https://huggingface.co/datasets/nvidia/Nemotron-Math-Proofs-v1
