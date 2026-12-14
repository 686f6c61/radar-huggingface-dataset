# phloid777/Qwen4-35B-A3B-Unbound-PH-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-PH-GGUF es un repositorio de cuantizaciones GGUF de precisión mixta del modelo Qwen4-35B-A3B-Unbound v1.4 de nokeep, a su vez derivado de Qwen/Qwen4-35B-A3B de Alibaba Cloud. Lo publica el usuario phloid777 y su propósito es ofrecer variantes optimizadas para ejecutar un modelo MoE de 35B parámetros totales (3B activos) en una única GPU de 8 GB de VRAM, delegando la mayor parte del cálculo de expertos enrutados a la CPU.

El modelo base es un transformer MoE con arquitectura híbrida que combina atención completa con proyecciones Gated DeltaNet (capa SSM) y mezcladores de hiperconexión. El repositorio incluye dos variantes: PH-TRUNK8 (tronco en Q8_0, expertos en IQ4_XS/Q4_K) y PH-K3LITE (igual pero con los expertos gate/up de las capas 10-29 en Q3_K), más una tabla de embeddings n-gram compartida en Q8_0.

Es relevante porque demuestra una técnica de cuantización selectiva orientada a hardware consumer: mantiene en 8 bits las partes críticas del modelo (atención, SSM, experto compartido) y comprime agresivamente los expertos enrutados, con métricas de divergencia KL y perplejidad publicadas frente al Q8_0 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención completa + Gated DeltaNet/SSM + hiperconexiones) |
| Parámetros totales | 35B (metadatos Hub: 20.480.458.752 pesos) |
| Parámetros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (tronco), IQ4_XS (expertos gate/up), Q4_K (expertos down), Q3_K (gate/up capas 10-29 en K3LITE), Q8_0 (tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, con soporte `--keep-split` y `--ple`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token. Combina capas de atención completa con proyecciones Gated DeltaNet (`attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha`), un experto compartido y mezcladores de hiperconexión. El pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de entrada imagen y texto.

Las cuantizaciones de este repositorio se generaron con `llama-quantize --keep-split` a partir del Q8_0 v1.4 publicado por nokeep, usando la importance matrix de bartowski. La receta mantiene el tronco (atención, SSM, experto compartido, hiperconexiones) en Q8_0 y comprime los expertos enrutados a IQ4_XS (gate/up) y Q4_K (down). La variante K3LITE baja gate/up de las capas 10-29 a Q3_K en lugar de IQ3 porque, en CPU con AVX2 (Ryzen 5 3600), los productos punto IQ3 son menos de la mitad de rápidos que Q3_K e IQ4_XS, penalizando la decodificación en CPU. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Ejecución en llama.cpp con soporte de carga dividida (`--keep-split`) y tabla de embeddings n-gram externa (`--ple`).
- Cálculo híbrido GPU/CPU: tronco en GPU y expertos enrutados en CPU, pensado para GPU de 8 GB.
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU consumer de 8 GB: el diseño permite cargar el tronco en VRAM y ejecutar los expertos enrutados en CPU, haciendo viable un MoE de 35B en equipos como una RTX 3060/4060 de 8 GB.
- Prototipado de aplicaciones multimodales en estación de trabajo: el pipeline image-text-to-text permite experimentar con entrada de imagen y texto sin infraestructura de servidor.
- Evaluación de cuantizaciones: los archivos TRUNK8 y K3LITE permiten comparar el compromiso entre tamaño (20,9 GB vs 19,8 GB), calidad (KLD 0,103 vs 0,149) y velocidad en CPU AVX2.
- Despliegue con llama.cpp en entornos con poca VRAM: la tabla n-gram se lee de disco fila a fila por token, sin consumo de VRAM y con poco uso de RAM.
- Investigación sobre cuantización de precisión mixta en MoE: la receta `--tensor-type-file` en `recipes/` sirve como referencia reproducible para otros modelos MoE.
- Uso en pipelines de generación de código y documentación: las mediciones de perplejidad se hicieron sobre documentación y código fuente, lo que indica un uso previsto en esos dominios.

## Benchmarks y rendimiento

Métricas publicadas por el autor frente al Q8_0 v1.4 de nokeep (llama.cpp `llama-perplexity`, 16 chunks de 1024 tokens de documentación y código mezclados):

| Cuantización | KLD vs Q8_0 | Mismo token top | Perplejidad (Q8_0: 3,01) |
|---|---|---|---|
| PH-TRUNK8 | 0,103 | 91,7% | 3,05 |
| nokeep IQ4_XS (referencia) | 0,113 | 91,3% | 3,09 |
| PH-K3LITE | 0,149 | 90,0% | 3,14 |

El autor advierte que estos números provienen de una única muestra de texto en una sola máquina y deben interpretarse como comparación entre estos archivos, no como benchmark. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM: el diseño apunta a una GPU de 8 GB, con el tronco en VRAM y los expertos enrutados en CPU.
- Tamaño en disco: TRUNK8 20,9 GB, K3LITE 19,8 GB, tabla n-gram 21,8 GB (compartida entre ambas variantes); repositorio total 62,5 GB.
- GPU recomendadas: no disponible; el caso objetivo declarado es una GPU de 8 GB.
- CPU: se menciona AVX2 (Ryzen 5 3600) como referencia para la elección de Q3_K frente a IQ3.
- Despliegue: llama.cpp con `--keep-split` y, opcionalmente, `--ple` para la tabla n-gram; el formato GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles; solo se indica cualitativamente que IQ3 en CPU AVX2 es menos de la mitad de rápido que Q3_K e IQ4_XS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PH-TRUNK8 (este repo) | 35B MoE (3B activos) | no disponible | Apache 2.0 | Tronco Q8_0, expertos IQ4_XS/Q4_K; KLD 0,103 |
| PH-K3LITE (este repo) | 35B MoE (3B activos) | no disponible | Apache 2.0 | Gate/up capas 10-29 en Q3_K; KLD 0,149 |
| nokeep Qwen4-35B-A3B-Unbound Q8_0 | 35B MoE (3B activos) | no disponible | Apache 2.0 | Referencia de calidad; perplejidad 3,01 |
| nokeep IQ4_XS | 35B MoE (3B activos) | no disponible | Apache 2.0 | KLD 0,113; perplejidad 3,09 |

## Limitaciones y advertencias

- Las métricas de calidad provienen de una única muestra de texto en una sola máquina; no son un benchmark representativo.
- El rendimiento en CPU depende de las instrucciones del procesador (AVX2); en CPUs sin AVX2 el comportamiento de IQ3/IQ4_XS puede degradarse.
- La tabla n-gram se lee de disco por token: requiere almacenamiento local rápido y añade latencia de E/S.
- El pipeline multimodal (`image-text-to-text`) no está verificado en estas cuantizaciones; el autor solo documenta mediciones de texto.
- No hay información sobre idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- Licencia Apache 2.0 con NOTICE de nokeep que debe conservarse; el uso comercial está permitido por la licencia, pero conviene revisar el NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la comunidad no lo ha validado.
- El nombre del modelo ("Qwen4") y la fecha de creación (2026) no se han podido contrastar con fuentes externas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phloid777/Qwen4-35B-A3B-Unbound-PH-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep: https://nokeep.ai
- Importance matrix de bartowski: https://huggingface.co/bartowski/nokeepai_Qwen4-35B-A3B-Unbound-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
