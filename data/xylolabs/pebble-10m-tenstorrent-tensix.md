# Xylolabs/Pebble-10M-Tenstorrent-Tensix

## Resumen
Pebble-10M-Tenstorrent-Tensix es una exportación cuantizada del modelo base basically-ai/Pebble-10M, publicada por Xylolabs. Se trata de un modelo de lenguaje autoregresivo híbrido de arquitectura Mamba2/Transformer con aproximadamente 10 millones de parámetros, 8 capas (6 bloques Mamba2 y 2 de atención) y dimensión oculta de 384. Esta versión concreta no modifica la arquitectura, sino que empaqueta los pesos en formatos `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) alineados a bloques (tiles) para su uso en aceleradores Tenstorrent Tensix.

El modelo está pensado para entornos de muy bajo cómputo y para experimentación con cuantización de precisión reducida en hardware Tenstorrent. Cubre 14 matrices lineales alineadas a tiles (las correspondientes a Mamba2 y atención); embeddings, normas, pesos de convolución 1D y las capas `in_proj` de Mamba2 no alineadas a 32 permanecen sin cuantizar. El vocabulario es muy reducido (2.048 tokens con BPE a nivel de byte) y la longitud de contexto es de 512 tokens.

Su relevancia es principalmente técnica: sirve como referencia para validar pipelines de cuantización BFP (block floating point) sobre arquitecturas híbridas SSM/atención y para medir la degradación de fidelidad de pesos en formatos de 8 y 4 bits empaquetados. No es un modelo orientado a producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón repetido 3 bloques Mamba2 : 1 bloque de atención) |
| Parametros totales | ~10 millones (10M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | `bfloat8_b` (bfp8, 8 bits empaquetado) y `bfloat4_b` (bfp4, ~4,5 bits empaquetado); pesos originales en fp32 con autocast bf16 |
| Idiomas soportados | No disponible (vocabulario de 2.048 tokens BPE a nivel de byte, sin lista de idiomas declarada) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en tiles (`bfp8-packed/`, `bfp4-packed/`), con utilidades de desempaquetado vía `tensix-bfp-gptq` |

## Arquitectura y entrenamiento
La arquitectura es un modelo híbrido autoregresivo que alterna bloques de espacio de estados Mamba2 con bloques de atención estándar en proporción 3:1. Consta de 8 capas en total: 6 bloques Mamba2 y 2 bloques de atención, con dimensión oculta de 384 y un vocabulario de 2.048 tokens mediante BPE a nivel de byte. El entrenamiento utilizó aproximadamente 25.000 millones de tokens con un optimizador dividido: Muon para los pesos ocultos bidimensionales y AdamW para embeddings, normas y escalares, con pesos maestros en fp32 y autocast en bf16.

El corpus de entrenamiento es un subconjunto de 25B tokens compuesto por FineWeb-Edu (7,50B, 30%), DCLM (5,00B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3,00B, 12%) y NPset (2,00B, 8%). La innovación de esta ficha concreta es la cuantización BFP empaquetada en tiles: las 14 matrices lineales alineadas a tiles se exportan en `bfloat8_b` y `bfloat4_b`, mientras que embeddings (`wte`, `lm_head`), normas, `conv1d` y las capas `in_proj` de Mamba2 no alineadas a 32 permanecen en precisión completa. La implementación de Mamba2 del modelo base depende de kernels CUDA/Triton (`causal-conv1d` y `mamba-ssm`).

## Capacidades
- Generación de texto autoregresiva en contextos cortos (hasta 512 tokens).
- Modelado de lenguaje básico con vocabulario reducido de 2.048 tokens BPE a nivel de byte.
- Razonamiento elemental y tareas de sentido común muy limitadas (rendimiento cercano a la línea base aleatoria en los benchmarks publicados).
- Aritmética básica de baja complejidad (ArithMark-2.0 y ArithMark-3.0 con precisión ligeramente superior al azar).
- No dispone de soporte declarado de tool calling ni function calling.
- No dispone de soporte declarado de agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.

## Casos de uso
- Validación de pipelines de cuantización BFP: el modelo sirve para comprobar la paridad de pesos entre el checkpoint original y las exportaciones `bfp8-packed/` y `bfp4-packed/` mediante `tensix-bfp-gptq`, midiendo PCC y error relativo L2 por subsistema.
- Experimentación en hardware Tenstorrent Tensix: las exportaciones alineadas a tiles están pensadas para cargarse en aceleradores Tenstorrent (Wormhole/Blackhole) y evaluar el comportamiento de formatos `bfloat8_b`/`bfloat4_b` en silicio real.
- Investigación sobre arquitecturas híbridas SSM/atención: con 8 capas y 384 de dimensión oculta, el modelo permite estudiar el equilibrio entre bloques Mamba2 y bloques de atención en un presupuesto de cómputo mínimo.
- Pruebas de infraestructura de inferencia: al pesar ~29 MB en bfp8 y ~26 MB en bfp4, es adecuado para validar integraciones de `transformers`, `causal-conv1d` y `mamba-ssm` en entornos CUDA sin consumir recursos significativos.
- Educación y demostraciones: su tamaño reducido permite ejecutar el modelo completo en una GPU de gama baja o incluso en CPU para ilustrar cómo funciona un modelo híbrido Mamba2/Transformer.
- Benchmarking de degradación por cuantización: comparando las métricas de paridad (PCC mínimo 0,999928 en bfp8 frente a 0,992589 en bfp4) se puede caracterizar el impacto de reducir precisión en matrices Mamba2 y de atención.

## Benchmarks y rendimiento

Resultados del modelo base Pebble-10M (evaluación zero-shot de opción múltiple, sin fine-tuning específico):

| Benchmark | Precision | Linea base aleatoria |
|---|---|---|
| PIQA | 58,43% | 50,00% |
| ARC-Easy | 37,29% | 25,00% |
| ARC-Challenge | 18,60% | 25,00% |
| HellaSwag | 26,81% | 25,00% |
| ArithMark-2.0 | 27,64% | 25,00% |
| ArithMark-3.0 | 32,80% | 25,00% |

Paridad de pesos de las exportaciones cuantizadas frente al checkpoint original (medida en CPU con PyTorch 2.15.0 sobre las 14 matrices lineales empaquetadas):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | L2 relativo medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 28,82 MB | 14 | 0,999928 | 0,999969 | 0,00774 |
| `bfp4-packed/` | 26,17 MB | 14 | 0,992589 | 0,993578 | 0,11307 |

Notas de evaluación: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en sus splits de entrenamiento por falta de un split de test adecuado.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (modelo de ~10M parámetros); las exportaciones empaquetadas ocupan 28,82 MB (bfp8) y 26,17 MB (bfp4) en disco.
- GPU recomendadas: el modelo base requiere kernels CUDA/Triton de Mamba2 y recomienda GPUs de clase Ampere o superiores. Para las exportaciones Tensix, el destino son aceleradores Tenstorrent Wormhole/Blackhole.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia básica.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y las dependencias `causal-conv1d` y `mamba-ssm`; para las exportaciones empaquetadas, el repositorio `tensix-bfp-gptq` proporciona comandos `verify` y `unpack`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M-Tenstorrent-Tensix | ~10M | 512 | Híbrida Mamba2/Transformer (3:1) | Apache-2.0 | Hugging Face |
| basically-ai/Pebble-10M (modelo base) | ~10M | 512 | Híbrida Mamba2/Transformer (3:1) | Apache-2.0 | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (híbridos Mamba2/Transformer de ~10M parámetros con exportación BFP para Tenstorrent).

## Limitaciones y advertencias
- Rendimiento muy limitado: el modelo base obtiene resultados cercanos a la línea base aleatoria en la mayoría de benchmarks (ARC-Challenge 18,60% frente a 25,00% aleatorio; HellaSwag 26,81% frente a 25,00%).
- Contexto muy corto (512 tokens), lo que restringe tareas que requieran memoria extensa o conversaciones multi-turno largas.
- Vocabulario reducido de 2.048 tokens BPE a nivel de byte, lo que limita la cobertura lingüística y la calidad de generación en idiomas distintos del inglés.
- Riesgo elevado de alucinación y de generación incoherente dado el tamaño y los resultados de evaluación.
- La cuantización bfp4 introduce una degradación notable de pesos (L2 relativo medio 0,11307 frente a 0,00774 en bfp8); para aplicaciones sensibles a la precisión debe preferirse bfp8 o el checkpoint original.
- Requiere `trust_remote_code=True` al cargar el tokenizer y el modelo, lo que implica ejecutar código personalizado del autor.
- Las exportaciones Tensix están pensadas para hardware Tenstorrent; su uso en GPU convencional requiere desempaquetarlas con `tensix-bfp-gptq`.
- Licencia Apache-2.0: permite uso comercial, pero el proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales, por lo que no es adecuado para pipelines de producción que dependan de esas funciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pebble-10M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-10M
- Revisión del modelo base referenciada: https://huggingface.co/basically-ai/Pebble-10M/tree/eebf5dadcf997917c35feb50b3052b3b9f44c0eb
- Repositorio de herramientas de cuantización Tensix BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del repositorio: BENCHMARKS.md (incluido en el repositorio del modelo)
- Informe de cuantización: quant_report.json (incluido en el repositorio del modelo)
- Manifiesto: MANIFEST (incluido en el repositorio del modelo)
