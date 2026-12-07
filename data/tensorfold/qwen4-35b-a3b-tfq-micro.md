# TensorFold/Qwen4-35B-A3B-TFQ-Micro

## Resumen

Qwen4-35B-A3B-TFQ-Micro es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por TensorFold bajo su formato propietario TFQ (TensorFold Quantization) en su variante TFP6 v6. El checkpoint comprime el modelo base BF16 (113,6 GB) hasta un peso total de repositorio de 34 GB, con un footprint de VRAM de texto en GPU de tan solo 11,21 GB, lo que lo hace desplegable en tarjetas graficas de consumo de 12 a 16 GB y en Mac con 36 GB de memoria unificada. El modelo base es un Mixture-of-Experts con 35B de parametros nominales y 3B activos por token.

La relevancia de esta ficha reside en que demuestra una via practica para ejecutar un MoE multimodal de gran tamano en hardware de gama media, a costa de una degradacion medible pero acotada en la fidelidad de distribucion (KL). Segun los datos del autor, mantiene un 82,80% de Top-1 en la prueba WT2 16x2K frente al BF16, con una VRAM un 2,58 GB menor que la cuantizacion EXLR8 K2 de referencia.

Arquitectura hibrida con atencion Gated DeltaNet y GQA, 256 expertos enrutados con top-8, torre de vision y drafter MTP nativo. Licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas decoder (30 Gated DeltaNet + 10 atencion GQA completa con indexadores dispersos), 256 expertos enrutados top-8 + 1 experto compartido con compuerta, 4-stream Hyper-Connections, tabla PLE n-gram en capa 1, torre de vision de 27 capas, drafter MTP nativo |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B nominales, 3B activos |
| Parametros activos | 3B (top-8 de 256 expertos + experto compartido) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta contexto largo; los benchmarks usan ventanas de 2K y 4K) |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 nativo con signo, zero-LUT, pure-ALU, FLAG_A8_HADAMARD) a 2,00 bpw para MoE; FP8 E4M3 para PLE; Q8_g64 affine para pesos no-MoE; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6 v6, 40 shards verificados XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido que combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente) con 10 capas de atencion GQA completa equipadas con indexadores dispersos. El componente MoE consta de 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, sobre 4 corrientes de Hyper-Connections. Incorpora una tabla PLE (n-gram) en la capa 1, una torre de vision de 27 capas y un drafter MTP (multi-token prediction) nativo para decodificacion especulativa.

Esta ficha concreta no entrena el modelo: aplica cuantizacion post-entrenamiento. El autor describe una cuantizacion MCKP (multiple-choice knapsack problem) con relleno de agua sobre SwiGLU-Jacobian para los expertos MoE a 2,00 bpw, alineada con el FP8 oficial de Qwen para el PLE (escala E4M3 `0x3BA8`) y Q8_g64 affine para pesos densos. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multietapa, heredadas del modelo base.
- Generacion de codigo (etiqueta `coding` en el repositorio).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de vision de 27 capas.
- Decodificacion especulativa mediante drafter MTP nativo.
- Soporte de contexto largo (las pruebas del autor usan ventanas de 2K y 4K; el limite exacto no esta disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 12-16 GB: el modelo cabe en VRAM de texto (11,21 GB) en tarjetas como RTX 4070 Ti, RTX 4080 o RTX 4060 Ti de 16 GB, permitiendo ejecutar un MoE de 35B nominales en hardware de consumo.
- Mac con Apple Silicon de 36 GB: el autor indica compatibilidad con 36 GB de memoria unificada, lo que permite ejecutar el modelo completo (texto + PLE) en un MacBook Pro o Mac Studio de gama media.
- Asistente de codigo en local: la etiqueta `coding` y el soporte de contexto de varios miles de tokens lo hacen adecuado para autocompletado y revision de codigo en entornos sin conexion.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios combinando vision y texto.
- Prototipado de agentes conversacionales: el bajo footprint permite levantar varias instancias en un solo servidor para pruebas A/B o entornos de desarrollo.
- Inferencia en el borde con requisitos de privacidad: al caber en hardware de consumo, se puede desplegar en equipos locales sin enviar datos a la nube.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion KL/Top-1 de TFQ frente a otros formatos (EXLR8, GGUF) sobre el mismo modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor (KL y Top-1 frente a BF16, vocabulario de 248.320 tokens, evaluacion FP64):

| Prueba | KL | Top-1 |
|---|---|---|
| WT2 64x4K | 0,179072 | 84,00% |
| WT2 16x2K | 0,205570 | 82,80% |
| 40x4K 5-dominios | 0,110791 | 88,93% |

Comparativa frente a EXLR8 K2 (13,79 GB de VRAM) segun el autor: TFQ 2.00 obtiene un 12,9% menos de KL (0,205570 frente a 0,2359) y un 1,42% mas de Top-1 (82,80% frente a 81,38%) con 2,58 GB menos de VRAM.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de texto en GPU: 11,21 GB (8,31 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atencion/vocab; routers, norms y GDN in_proj_a/b en BF16).
- Texto + PLE en host: 31,69 GB (20,48 GB de PLE FP8 que se pueden mantener en RAM de host o NVMe sin ocupar VRAM discreta).
- Repositorio completo (incluye MTP y vision): 33,97 GB (+1,68 GB drafter MTP, +0,60 GB torre de vision).
- GPU objetivo: 12-16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080, A4000). No cabe en GPUs de 8 GB.
- Mac: 36 GB de memoria unificada segun el autor.
- Opciones de despliegue: el autor enlaza los repos de TensorFold y TFQ en GitHub; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM texto GPU | KL WT2 16x2K | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| TensorFold/Qwen4-35B-A3B-TFQ-2.00 (este) | 24,49B reales / 3B activos | 11,21 GB | 0,205570 | 82,80% | Apache-2.0 |
| TensorFold/Qwen4-35B-A3B-TFQ-2.50 | idem | 13,22 GB | 0,130206 | 86,54% | Apache-2.0 |
| TensorFold/Qwen4-35B-A3B-TFQ-3.00 | idem | 15,23 GB | 0,082105 | 89,15% | Apache-2.0 |
| EXLR8 K2 (referencia publica) | idem | 13,79 GB | 0,2359 | 81,38% | no disponible |

La familia TFQ ofrece un continuo de compromiso VRAM/fidelidad: cada escalon de 2 GB adicionales mejora notablemente el KL. TFQ-2.00 es el punto de menor VRAM de la familia y el unico que cabe comodamente en 12 GB.

## Limitaciones y advertencias

- La cuantizacion a 2,00 bpw introduce una degradacion medible: KL de 0,205570 frente al BF16 en WT2 16x2K y Top-1 del 82,80%, lo que implica aproximadamente un 17% de discrepancia en la prediccion del siguiente token respecto al modelo original.
- El PLE (20,48 GB) debe residir en RAM de host o NVMe; si el sistema no dispone de al menos 32 GB de RAM libre, el rendimiento se degradara por paginacion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion agresiva.
- El formato TFQ es propietario de TensorFold; requiere las herramientas del autor (repositorio TFQ en GitHub) y no es compatible directamente con ecosistemas estandar como llama.cpp o vLLM.
- El modelo base Qwen4-35B-A3B y sus pesos no estan verificados de forma independiente en esta ficha; los datos de benchmarks provienen del propio autor.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado en produccion.
- El tag `inference: false` en la model card indica que el autor no garantiza la inferencia directa a traves del pipeline estandar de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Qwen (sitio oficial): https://qwenlm.github.io/
