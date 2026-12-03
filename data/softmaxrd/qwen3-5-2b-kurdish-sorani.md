# SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani

## Resumen

Qwen3.5-2B-Kurdish-Sorani es un modelo de lenguaje de 2.213 millones de parametros especializado en kurdo central (sorani, codigo ISO `ckb`), desarrollado por la division de I+D de SoftMax (soft-max.com). Parte del modelo base Qwen/Qwen3.5-2B-Base y se ha adaptado mediante un pipeline de tres etapas: preentrenamiento continuado (CPT) sobre 503,14 millones de tokens, ajuste supervisado (SFT) con 80.000 ejemplos y optimizacion por preferencias (DPO) con 10.000 pares. El objetivo es cubrir la brecha de calidad que los modelos generalistas presentan en una lengua de bajos recursos como el sorani, tanto en generacion como en traduccion y normalizacion ortografica.

El modelo conserva la arquitectura multimodal del Qwen3.5 base (pipeline `image-text-to-text`, clase `AutoModelForImageTextToText`), aunque durante el CPT se congelo la torre de vision y solo se entrenaron 1.880 millones de parametros. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el autor distribuye pesos en `safetensors` (bf16) y cuantizaciones GGUF calibradas con `imatrix` sobre texto sorani nativo.

Su relevancia practica reside en dos factores: por un lado, la reduccion de la perplexity de validacion en sorani de 9,24 a 3,42 (un factor de 2,70) tras el CPT; por otro, la disponibilidad de un GGUF Q4_K_M de 1.285 MB que permite inferencia 100% offline en navegador via WASM y en dispositivos de borde, algo poco habitual en modelos con cobertura real de una lengua minoritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-2B-Base (pipeline image-text-to-text, vision congelada durante el CPT) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (original), GGUF Q4_K_M con imatrix sorani, GGUF Q8_0 |
| Idiomas soportados | ckb (kurdo central/sorani), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-2B-Base, que en su variante multimodal expone la clase `AutoModelForImageTextToText` e incluye una torre de vision. Durante la etapa de CPT se congelo dicha torre y se ajustaron completamente 1.880 millones de parametros sobre 503,14 millones de tokens unicos, con una composicion del 85,1% en sorani y un 14,9% de replay en ingles y codigo para mitigar el olvido catastrofico. El resultado medido es una reduccion de la perplexity de validacion en sorani de 9,24 a 3,42, manteniendo una perplexity de replay de 12,76.

La etapa de SFT utilizo 80.000 ejemplos ChatML en sorani (matematicas verificadas, codigo limpio, comprension lectora, QA en kurdo y pares EN↔CKB), con 2 epocas y agrupacion por longitud (length-bucketed), bajando la perdida de validacion de 1,0244 a 0,6826 (frente al 0,8114 de la version v1). La etapa final de DPO empleo 10.000 pares de preferencia centrados en seis modos de fallo del sorani: errores matematicos, ortografia arabe, cliticos, fuga de idioma, bucles y truncamiento. La perdida DPO cayo de 0,6931 a 0,0959, con una precision de recompensa del 98,2%, un margen de 12,18 y cero caracteres arabes o persas sin normalizar en las generaciones de muestra. Las cuantizaciones GGUF se calibraron con `llama-imatrix` sobre texto sorani reservado para preservar la morfologia bajo cuantizacion de 4 bits.

## Capacidades

- Generacion de texto conversacional en kurdo sorani con ortografia normalizada (sin caracteres arabes o persas no estandar).
- Traduccion bidireccional EN↔CKB, con ejemplos verificados en la model card.
- Correccion ortografica y normalizacion de texto sorani (por ejemplo, conversion de variantes arabizadas a la forma estandar).
- Razonamiento matematico de varios pasos con explicacion en sorani (ejemplo verificado de calculo de distancia).
- Generacion creativa y redaccion literaria en sorani.
- Comprension lectora y QA sobre textos en kurdo.
- Generacion de codigo (incluida en el dataset de SFT como "clean coding").
- Soporte de plantilla de chat ChatML con rol de sistema y control de modo thinking mediante `enable_thinking`.
- Capacidad multimodal heredada del base (entrada image-text-to-text), aunque la torre de vision no se entreno en este ajuste.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente en kurdo sorani: el modelo puede gestionar conversaciones multi-turno con rol de sistema personalizado y respuestas en sorani estandar, adecuado para empresas que operan en la region del Kurdistan iraqui.
- Traduccion de documentacion tecnica EN→CKB: util para localizar manuales, guias y material formativo, con la ventaja de que el modelo ha sido ajustado especificamente en pares de traduccion.
- Normalizacion ortografica de corpus: procesamiento por lotes de textos sorani con variantes arabizadas para producir texto estandarizado, gracias al entrenamiento DPO contra caracteres arabes no normalizados.
- Despliegue en navegador sin conexion: el GGUF Q4_K_M de 1.285 MB permite ejecutar el modelo via `@wllama/wllama` en WASM, util para aplicaciones educativas o de consulta en zonas con conectividad limitada.
- Asistente educativo en dispositivos de borde: el GGUF Q8_0 de 2.012 MB cabe en moviles y portatiles modestos para tutorizacion en kurdo, con explicaciones paso a paso de matematicas y ciencia.
- Generacion de contenido editorial en sorani: redaccion de parrafos literarios, articulos y material divulgativo con calidad ortografica verificada.
- Investigacion en procesamiento de lenguas de bajos recursos: punto de partida para experimentos de CPT, SFT y DPO en sorani, con dataset y pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos aportados por el autor son metricas internas del pipeline de entrenamiento:

| Metrica | Antes | Despues |
|---|---|---|
| Perplexity validacion sorani (CPT) | 9,24 | 3,42 |
| Perplexity replay EN/codigo (CPT) | no disponible | 12,76 |
| Perdida validacion SFT | 1,0244 | 0,6826 (v1: 0,8114) |
| Perdida DPO | 0,6931 | 0,0959 |
| Precision de recompensa DPO | no disponible | 98,2% |
| Margen DPO | no disponible | 12,18 |
| Caracteres arabes no normalizados | no disponible | 0 |

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 4,5-5 GB (2.213 millones de parametros a 2 bytes por parametro, mas overhead de activaciones y cache KV).
- VRAM para Q8_0: aproximadamente 2,2-2,5 GB.
- VRAM para Q4_K_M: aproximadamente 1,5-1,8 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas para bf16 (RTX 3060, RTX 4060, RTX 4070); A100 o H100 para despliegues de alto throughput con bf16.
- Cabe en GPU consumer: si, en todas las cuantizaciones; Q4_K_M funciona incluso en entornos WASM sin GPU dedicada.
- Opciones de despliegue: `transformers` (bf16), `llama.cpp` (GGUF), Ollama (via GGUF), `@wllama/wllama` para navegador WASM. El autor menciona compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-Kurdish-Sorani | 2,21B | no disponible | ckb, en | Apache 2.0 | safetensors, GGUF |
| Qwen/Qwen3.5-2B-Base | 2,21B (aprox.) | no disponible | multilingue general | no disponible | safetensors |
| Modelos especializados en sorani de tamano comparable | no disponible | no disponible | ckb | no disponible | no disponible |

La comparativa con alternativas especificas en sorani no esta disponible en la informacion proporcionada. Frente al base Qwen3.5-2B, la diferencia medible es la perplexity en sorani (3,42 frente a 9,24 antes del CPT) y la normalizacion ortografica verificada.

## Limitaciones y advertencias

- Modelo de 2B parametros: capacidad de razonamiento complejo y conocimiento factual limitados en comparacion con modelos de mayor tamano; riesgo de alucinacion en dominios especializados.
- Cobertura limitada a dos idiomas (ckb y en); no se documenta rendimiento en otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, por lo que no se puede garantizar el comportamiento en conversaciones muy largas.
- La torre de vision se congelo durante el CPT: las capacidades multimodales no se han ajustado para sorani y su calidad en este idioma es incierta.
- Los benchmarks son metricas internas del pipeline (perplexity, perdida, precision de recompensa), no evaluaciones estandar comparables con otros modelos.
- El dataset de entrenamiento (`SoftMaxRD/kurdish-sorani-tier-c`) y el proceso de curacion no se detallan; posibles sesgos del corpus sorani subyacente no estan documentados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en produccion; se recomienda evaluacion propia antes de desplegar.
- El modelo tiene 0 likes y 1.505 descargas en el momento de la ficha, lo que indica adopcion temprana y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c
- Rama CPT: https://huggingface.co/SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani/tree/cpt
- Rama SFT: https://huggingface.co/SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani/tree/sft
- Sitio del autor: https://soft-max.com/
- Repositorio de wllama (runtime WASM): https://github.com/ngxson/wllama
