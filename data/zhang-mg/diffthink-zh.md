# Zhang-mg/DiffThink-ZH

## Resumen
DiffThink-ZH es un modelo de lenguaje causal en chino de 65,85 millones de parametros, entrenado desde cero por Mingge Zhang (张铭戈). Propone un enfoque alternativo al chain-of-thought clasico: la planificacion en el espacio latente mediante difusion ("diffusion-planning") y un post-entrenamiento basado en "Bidirectional Weak-Side Margin" (BWSM) sobre pares contrafactuales de vinculacion de roles. El preentrenamiento consume aproximadamente 998,7 millones de tokens unicos de corpus publicos simplificados filtrados en chino (OpenCSG y BAAI) sin pesos preentrenados externos.

El modelo se publica junto a su articulo ("Thinking in Diffusion Latents: DiffThink-ZH (Non-CoT Fast/Slow Thinking) and Bidirectional Weak-Side Margin Learning", version v5.0) y cuatro checkpoints con metricas internas documentadas. Su relevancia radica en la transparencia de su proceso de construccion (reproducible de principio a fin) y en la exploracion de metodos de razonamiento sin trazas explicitas de razonamiento, lo que resulta interesante para investigacion en modelos pequenos con restricciones de datos. El tamano reducido (~66M) facilita la experimentacion en GPU de consumo. La licencia es propietaria modificada ("mit-attribution-no-claude") y el modelo esta destinado principalmente a investigacion, no a despliegue conversacional en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, 8 capas / 768 dimension / 12 cabezas / FFN 3072, sin bias, weight-tied, Pre-RMSNorm + RoPE + GELU + SDPA |
| Parametros totales | 65,85M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino (`zh`) |
| Licencia | mit-attribution-no-claude (licencia personalizada) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only compacto de 65,85M parametros: 8 capas, dimension de modelo 768, 12 cabezas de atencion, dimension FFN de 3072, sin terminos de bias, con pesos enlazados entre entrada y salida y Pre-RMSNorm, RoPE y activacion GELU. El vocabulario es un tokenizador hibrido de 12.000 piezas especifico para chino (6.951 caracteres, 5.044 palabras y 5 tokens especiales).

El preentrenamiento utiliza 998,7M tokens unicos de corpus en chino simplificado filtrados (OpenCSG/chinese-fineweb-edu-v2 y BAAI/CCI3-HQ), sin datos sintetizados por LLM de forma intencionada y sin inicializar desde pesos externos. El post-entrenamiento aplica BWSM (Bidirectional Weak-Side Margin) sobre pares contrafactuales de vinculacion de roles combinado con replay de chino moderno. El checkpoint `0048_r11_1b/ckpt_best.pt` registra una perplejidad de validacion de 31,90 (`v11_val=3.4626`) y un `auroc_mean` de 0,5289. Segun la model card, el planificador latente de difusion (`MMDiT Flow`, version `0030`) esta validado sobre el decoder de 24M pero aun no se ha trasladado al modelo de 65,85M.

## Capacidades
- Generacion de texto en chino simplificado mediante un modelo causal entrenado desde cero.
- Razonamiento sin trazas explicitas de chain-of-thought ("non-CoT fast/slow thinking") mediante planificacion en latentes de difusion.
- Modelado contrafactual y vinculacion de roles mediante post-entrenamiento BWSM (ambiguidades pronominales y pares contrafactuales).
- Puntuacion y comparacion de pares en tareas de resolucion de correferencia (metrica `pair_acc`).
- No consta soporte de tool calling, function calling ni agentes multi-paso.
- No consta soporte multimodal (vision, audio).
- No consta ChatML fine-tuning ni modo conversacional multi-turno (limitacion declarada por el autor).

## Casos de uso
- Investigacion en metodos de razonamiento no-CoT: el modelo sirve como referencia reproducible para comparar planificacion en latentes de difusion frente a chain-of-thought explicito con un presupuesto de 65,85M de parametros.
- Experimentacion sobre correferencia y vinculacion de roles en chino: los checkpoints `0049-A` y `0049-B1` estan evaluados sobre `CLUEWSC2020_dev` y pares contrafactuales, utiles para estudiar sesgos de genero y de rol en modelos pequenos.
- Entrenamiento reproducible desde cero: el autor documenta corpus (OpenCSG/chinese-fineweb-edu-v2, BAAI/CCI3-HQ) y receta, lo que permite replicar el pipeline en entornos academicos con recursos limitados.
- Evaluacion de estrategias de post-entrenamiento alternativas al RLHF/DPO: BWSM se puede estudiar sobre pares contrafactuales para medir su efecto en la calibracion y la sensibilidad al cambio de roles.
- Prototipado de modelos de lenguaje en chino con GPU de consumo: con 65,85M y pesos en `.pt`, cabe en memoria de forma holgada y sirve para validar pipelines de inferencia antes de escalar.
- Analisis de metricas internas de planificacion: los checkpoints documentan metricas como `unb=36/40`, `lend=7/8`, `cross=14/16` o `mod_nll=2.6366`, utiles para estudiar la relacion entre planificacion latente y precision de prediccion.

## Benchmarks y rendimiento

| Modelo / checkpoint | Metrica | Valor |
|---|---|---|
| `0049-C.pt` (recomendado) | `unb` | 36/40 |
| `0049-C.pt` | `mean_sum` | +7,299 |
| `0049-C.pt` | `median_mmin` | -2,317 |
| `0049-C.pt` | `lend` | 7/8 |
| `0049-C.pt` | `S17–S20` dual | 4/4 |
| `0049-C.pt` | `0040-CF outcome` | 0/8 |
| `0049-A.pt` | `pair_acc` | 17/40 (42,5 %) |
| `0049-A.pt` | `cross` | 14/16 |
| `0049-A.pt` | `lend` | 7/8 |
| `0049-B1.pt` | `pair_acc` | 16/40 |
| `0049-B1.pt` | `outcome` | 1/8 |
| `0049-B1.pt` | `mod_nll` | 2,6366 |
| `0049-B1.pt` | `CLUEWSC2020_dev` tasa de acierto | 62,8 % |
| `0048_r11_1b/ckpt_best.pt` | `v11_val` (perplejidad) | 3,4626 (31,90) |
| `0048_r11_1b/ckpt_best.pt` | `auroc_mean` | 0,5289 |

La model card indica que el modelo queda 5,6–8,7 puntos porcentuales por debajo de MiniMind2 (104,03M) en precision de pares en `CLUEWSC2020_dev`. No se han publicado resultados estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: ~264 MB solo de pesos (65,85M x 4 bytes), mas activaciones; en FP16/BF16: ~132 MB.
- Cabe sin problemas en cualquier GPU de consumo (RTX 3060, RTX 4090) e incluso en portatiles con GPU integrada reciente.
- El repositorio ocupa 2,4 GB, por lo que el almacenamiento puede ser la restriccion principal, no la VRAM.
- Formatos de despliegue: pesos `.pt` de PyTorch; no consta soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DiffThink-ZH (65,85M) | 65,85M | no disponible | mit-attribution-no-claude | Entrenado desde cero en chino con planificacion latente BWSM |
| MiniMind2 (gongjy) | 104,03M | no disponible | MIT (segun su repositorio) | Supera a DiffThink-ZH en 5,6–8,7 pp en `CLUEWSC2020_dev` pair accuracy, segun la model card |
| Qwen2.5-0.5B | ~500M | 32.768 tokens (tipico) | Apache 2.0 (segun publicacion) | Modelo generalista chino mucho mayor, con soporte tool calling |
| SmolLM2-135M | 135M | 8.192 tokens (tipico) | Apache 2.0 (segun publicacion) | Referencia en ingles de pequeno tamano; no chino |

## Limitaciones y advertencias
- Sin fine-tuning ChatML: no es un modelo conversacional multi-turno y no deberia usarse como chatbot directo.
- Rinde 5,6–8,7 pp por debajo de MiniMind2 en `CLUEWSC2020_dev` y obtiene 0/8 en `0040-CF outcome` para el checkpoint recomendado.
- El planificador latente `MMDiT Flow` aun no se ha portado al modelo de 65,85M, por lo que sus cifras no muestran el efecto completo del enfoque en este tamano.
- Riesgo de alucinacion alto dado el corpus de ~1.000M de tokens y la ausencia de RLHF o datos sinteticos: el conocimiento factico sera limitado.
- Solo idioma chino (`zh`); no hay soporte multi-idioma.
- La licencia `mit-attribution-no-claude` es una licencia personalizada (con una clausula que parece prohibir el uso en productos de Anthropic/Claude); el resto de terminos debe revisarse en el `LICENSE` del repositorio antes de uso comercial.
- Descargas y likes en Hugging Face son 0 en la fecha de consulta, por lo que no hay comunidad que haya validado el modelo en produccion.
- La documentacion solo proporciona metricas internas y privadas (`unb`, `lend`, `cross`), no benchmarks publicos estandar, lo que dificulta comparaciones independientes.

## Enlaces
- [Hugging Face: Zhang-mg/DiffThink-ZH](https://huggingface.co/Zhang-mg/DiffThink-ZH)
- Repositorio GitHub citado en la model card: `https://github.com/COVID-19godie/ThinkDiff-ZH` (anteriormente `miniDiffusion-ZH`)
- Licencia: `https://github.com/COVID-19godie/DiffThink-ZH/blob/main/LICENSE`
- Referencias del autor: [MiniMind](https://github.com/jingyaogong/minimind) y [gongjy/MiniMind2](https://huggingface.co/gongjy/MiniMind2)
- Datasets de preentrenamiento: `OpenCSG/chinese-fineweb-edu-v2`, `BAAI/CCI3-HQ`
- Evaluacion: `CLUEbenchmark` / `CLUEWSC2020`
