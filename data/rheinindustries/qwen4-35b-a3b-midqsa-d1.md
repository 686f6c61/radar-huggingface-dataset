# RheinIndustries/Qwen4-35B-A3B-MidQSA-D1

## Resumen

Qwen4-35B-A3B-MidQSA-D1 es un adaptador LoRA de tipo PEFT desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35B de parametros totales con 3B activos. El adaptador no es un modelo completo: pesa aproximadamente 3,1 MB y contiene 1,55 millones de parametros entrenables (el 0,0044% del modelo base), y se aplica exclusivamente sobre las cuatro capas Full QSA intermedias (11, 15, 19 y 23) de la red. Su proposito es corregir gramatica y traducir en doce idiomas europeos (cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk) con un coste de entrenamiento minimo.

El checkpoint es un estudio de ablacion causal: sirve para verificar la hipotesis del autor de que los gradientes de las capas Full QSA alcanzan su maximo (entre 5 y 14 veces mas) en la capa 19. Esta pensado para reproducibilidad, no para produccion. El propio autor lo marca como archivado y recomienda migrar a sus releases vigentes (EuroPolyglot-LoRA y LangLock-LoRA) para uso real.

La relevancia actual reside en su enfoque de "cirugia de profundidad": demuestra que adaptar solo una fraccion minuscula de las capas puede mejorar tareas especificas (correccion gramatical, traduccion) sin degradar capacidades generales como las matematicas, lo que abre la puerta a adaptaciones de bajo coste sobre modelos MoE grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4 (arquitectura qwen4exp) |
| Parametros totales | 1.679.360 (adaptador); modelo base 35B |
| Parametros activos | 3B en el modelo base (MoE); adaptador: 1,55M entrenables |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF LoRA); BF16 (MLX); el modelo base admite GGUF (UD-Q4_K_XL y otros) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (F16, 3,2 MB), MLX (BF16, 3,0 MB) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen4-35B-A3B, un modelo MoE con 35B de parametros totales y 3B activos por token. La innovacion del adaptador es su selectividad: aplica LoRA (r=16, alpha=32) unicamente a las cuatro capas Full QSA intermedias (11, 15, 19, 23), dejando intacto el resto de la red. Se entreno en BF16 puro durante 250 pasos con batch de 16 sobre 4.000 ejemplos emparejados de los splits publicos de RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L (licencia CC BY-SA 4.0).

El autor incluye conversores matematicamente verificados a GGUF (24 pares de tensores LoRA, con fusion block-diagonal de entrada compartida, reordenacion de cabezas V de DeltaNet y compensacion de escalado alpha/r) y a MLX (20 pares, rank 16, scale 2.0), con coseno de 0.999999-1.000000 frente a PyTorch FP32. El adaptador GGUF resuelve el issue #33843 de llama.cpp relativo a la fusion attn_qkv_gate / ssm_beta_alpha.

## Capacidades

- Correccion gramatical y de estilo (GEC) en 12 idiomas europeos.
- Traduccion multilingue en 66 pares de idiomas (incluidos pares EN-X y X-EN).
- Generacion de texto condicionada por el modelo base.
- Razonamiento y matematicas heredados del modelo base (retencion del 92,5% en la prueba de matematicas, 100% en la metrica de retencion declarada).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en el adaptador.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas.
- Despliegue nativo en llama.cpp (llama-server / llama-cli) y en Apple Silicon via mlx-lm.
- Compatible con todos los GGUF vivos de Qwen4-35B-A3B (unsloth, ggml-org, bartowski, lmstudio-community).

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador reduce la tasa de sobre-edicion al 6,0% en textos limpios, por lo que puede integrarse en pipelines de revision de articulos sin reescribir frases correctas.
- Localizacion de documentacion tecnica: traduce entre 66 pares de idiomas europeos con chrF++ de 61,55, adecuado para borradores que luego revisa un linguista.
- Atencion al cliente multilingue en Europa: cubre 12 idiomas con un unico adaptador de 3 MB, lo que simplifica el despliegue frente a mantener un modelo por idioma.
- Preprocesado de datasets multilingues: normaliza y corrige texto de fuentes diversas antes de entrenar otros modelos, gracias a su bajo coste de inferencia (solo 1,55M de parametros adicionales).
- Despliegue en Apple Silicon: el adaptador MLX permite ejecutar el modelo base cuantizado en Macs con memoria unificada, util para prototipado local.
- Estudio de investigacion sobre adaptacion selectiva: sirve como referencia reproducible para experimentos de cirugia de profundidad en modelos MoE.
- Filtrado de calidad en foros y redes: corrige errores ortograficos y gramaticales en tiempo real sin alterar el contenido limpio, gracias a su baja tasa de sobre-edicion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Edit F0.5 (EuroGEC-Real-12L, test) | 0,7082 |
| Clean Over-Edit Rate (EuroGEC-Real-12L, test) | 0,0667 |
| chrF++ 66 pares (EuroMT-Clean-12L, test) | 61,55 |

Resultados de la ablacion causal del autor (split publico de 4.000 filas, BF16):

| Brazo | Capas entrenables | Parametros | F0.5 | OE | MT All | MT EN-X | Retencion math |
|---|---|---:|---:|---:|---:|---:|---:|
| A0 (base) | ninguna | 0,00M | 0,3757 | 36,0% | 61,91 | 69,90 | 75,0% |
| D1 (este) | Mid-QSA {11,15,19,23} | 1,55M | 0,5506 | 6,0% | 61,62 | 73,37 | 92,5% |
| D2 | Mid-QSA + Late-Shared | 9,34M | 0,5735 | 8,0% | 61,82 | 72,66 | 97,5% |
| D3 (control) | Early-QSA + Early-Shared | 8,56M | 0,5478 | 10,0% | 59,96 | 67,55 | 92,5% |

## Requisitos de hardware

- El adaptador en si ocupa 3,1 MB (PEFT), 3,2 MB (GGUF F16) o 3,0 MB (MLX BF16); el coste real esta en el modelo base de 35B.
- Inferencia del modelo base en BF16: aproximadamente 70 GB de VRAM, requiere A100 80GB, H100 o multi-GPU.
- En cuantizacion GGUF UD-Q4_K_XL: aproximadamente 20-22 GB, cabe en una RTX 4090 (24 GB) o en un Mac con 32 GB de memoria unificada.
- Despliegue: llama.cpp (llama-server, llama-cli) con `--lora`, mlx-lm en Apple Silicon, transformers + peft en GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-MidQSA-D1 | 1,55M (adaptador) | no disponible | GEC + MT europeo | Apache 2.0 |
| Qwen4-35B-A3B-EuroGEC-QSA | 10L QSA (7,4 MB) | no disponible | GEC europeo a escala | Apache 2.0 |
| Qwen4-35B-A3B-DepthSurgical-D2 | 9,34M | no disponible | GEC + MT (mas capas) | Apache 2.0 |
| Qwen4-35B-A3B-EuroPolyglot-LoRA | no disponible | no disponible | Produccion multilingue (recomendado por el autor) | Apache 2.0 |

## Limitaciones y advertencias

- Checkpoint archivado: el autor lo marca como obsoleto y recomienda usar EuroPolyglot-LoRA o LangLock-LoRA en produccion.
- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base Qwen4-35B-A3B.
- Los benchmarks son declaraciones del autor, no verificadas de forma independiente (verified: false).
- Solo se entreno sobre 4.000 ejemplos y 250 pasos; la cobertura de dominios y registros es limitada.
- La retencion de capacidades generales es del 92,5% en matematicas, con cierta degradacion frente al modelo base.
- Riesgo de alucinacion y sesgos heredados del modelo base, no evaluados en el adaptador.
- La correccion gramatical puede introducir sobre-edicion en textos ya limpios (6,0% de tasa).
- El soporte de tool calling y agentes no esta verificado especificamente en el adaptador.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base y de los datasets (CC BY-SA 4.0).

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MidQSA-D1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Estudio interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Conversor GGUF: https://github.com/Rhein-Industries/qwen4-ngram-placement-study/blob/main/scripts/v3/convert_qwen4_lora_to_gguf.py
- Adaptador de produccion GEC: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Adaptador D2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2
- Release recomendado EuroPolyglot: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Release recomendado LangLock: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
