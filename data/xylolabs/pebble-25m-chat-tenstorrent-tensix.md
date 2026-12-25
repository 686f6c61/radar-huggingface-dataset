# Xylolabs/Pebble-25M-Chat-Tenstorrent-Tensix

## Resumen

Pebble-25M-Chat-Tenstorrent-Tensix es una exportación cuantizada en formatos nativos de Tenstorrent Tensix (`bfloat8_b` y `bfloat4_b`) del modelo de chat basically-ai/Pebble-25M-Chat, publicada por Xylolabs. Se trata de un modelo autoregresivo híbrido Mamba2/Transformer de unos 25 millones de parámetros (26M según la model card del export), pensado para ejecutarse en hardware Tensix (Blackhole y Wormhole) mediante pesos empaquetados en tiles ("tile-packed").

El modelo base combina bloques de espacio de estados (Mamba2) con capas de atención en un patrón repetitivo 3:1, con 8 capas en total (6 Mamba2 y 2 de atención), dimensión oculta de 608 y una ventana de contexto de 2048 tokens. Su vocabulario es muy reducido (2048 tokens, BPE a nivel de byte), lo que lo hace extremadamente compacto: el repositorio ocupa unos 0,1 GB.

La relevancia de esta ficha radica en que muestra un caso concreto de cuantización orientada a aceleradores de Tenstorrent sobre un modelo pequeño de código abierto bajo licencia Apache-2.0, con métricas de paridad en espacio de pesos publicadas (PCC mínimo de 0,999925 en bfp8 y 0,992846 en bfp4). Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención) |
| Parametros totales | ~25M en el modelo base (26M según la model card del export) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed), empaquetado en tiles Tensix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); el flujo de uso incluye desempaquetado a BF16 |

## Arquitectura y entrenamiento

El modelo base es un híbrido de Mamba2 y atención: 8 capas en total, 6 de ellas Mamba2 y 2 de atención, con dimensión oculta de 608 y un vocabulario de 2048 tokens mediante BPE a nivel de byte. Se entrenó con un optimizador dividido Muon + AdamW (Muon para pesos bidimensionales ocultos, AdamW para embeddings, normas y escalares), con pesos maestros en fp32 y autocast en bf16.

El preentrenamiento utilizó ~25.000 millones de tokens procedentes de FineWeb-Edu (7,50B, 30%), DCLM (5,00B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3,00B, 12%) y NPset (2,00B, 8%). Posteriormente se aplicó SFT con ~250 millones de tokens de smol-smoltalk.

La versión publicada en este repositorio es un export cuantizado: se empaquetan en tiles 14 matrices lineales de Mamba2 y atención alineadas a tile (32-aligned). Quedan sin cuantizar los embeddings (`wte`, `lm_head`), las normas, los pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32. La paridad en espacio de pesos medida en CPU (PyTorch 2.15.0) sobre esas 14 matrices es de PCC mínimo 0,999925 y rel-L2 medio 0,00770 para bfp8, y PCC mínimo 0,992846 y rel-L2 medio 0,11131 para bfp4.

## Capacidades

- Generación de texto autoregresiva en modo chat (modelo ajustado con SFT sobre smol-smoltalk).
- Razonamiento básico y respuesta a preguntas de opción múltiple (evaluado en PIQA, ARC, HellaSwag y ArithMark).
- Aritmética elemental (evaluado con ArithMark-2.0 y ArithMark-3.0).
- Soporte limitado de contexto: ventana de 2048 tokens.
- Vocabulario muy pequeño (2048 tokens BPE a nivel de byte), lo que restringe la riqueza léxica y el multilingüismo.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito.
- Cuantización nativa para hardware Tenstorrent Tensix (bfp8 y bfp4), con empaquetado en tiles.

## Casos de uso

- Prototipado de modelos ligeros en hardware Tenstorrent: sirve para validar pipelines de inferencia en Blackhole o Wormhole con pesos bfp8/bfp4 antes de pasar a modelos mayores.
- Evaluación de técnicas de cuantización en tiles: útil como banco de pruebas reproducible para comparar bfp8 frente a bfp4 con las métricas de paridad ya publicadas.
- Investigación educativa sobre arquitecturas híbridas SSM-atención: al ser un modelo de 25M con código y datos bien documentados, permite estudiar el efecto del patrón 3:1 Mamba2/atención a escala reducida.
- Fine-tuning rápido en entornos con recursos muy limitados: el tamaño de 25M permite iterar en una sola GPU de consumo y sirve como base para tareas específicas de dominio acotado.
- Generación de texto muy ligera en entornos embebidos o de borde: su reducido huella (59 MB en bfp8, 52,34 MB en bfp4) permite desplegarlo donde otros modelos no caben.
- Experimentación con tokenizadores de vocabulario reducido: el vocabulario de 2048 tokens facilita estudios sobre los intercambios entre tamaño de vocabulario, longitud de secuencia y calidad.
- Demostraciones de flujos de cuantización: el proceso de descarga, verificación y desempaquetado con `tensix-bfp-gptq` sirve como caso práctico de despliegue de pesos cuantizados.

## Benchmarks y rendimiento

La model card del modelo base publica resultados de evaluación por opción múltiple zero-shot. No hay resultados específicos del export cuantizado en la información disponible; los datos de paridad de pesos se han incluido en la sección de arquitectura.

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | **59,63%** | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | **39,86%** | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | **25,68%** | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | **29,72%** | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | **27,64%** | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | **34,90%** | 25,00% |

Notas de las evaluaciones: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 en sus splits de entrenamiento por falta de un split de test adecuado. Los resultados son de opción múltiple zero-shot. En general los valores se acercan a la línea base aleatoria, lo que refleja la pequeña escala del modelo.

## Requisitos de hardware

- Inferencia nativa: hardware Tenstorrent Tensix (Blackhole, Wormhole), con pesos empaquetados en tiles en `bfp8-packed/` o `bfp4-packed/`.
- Huella de memoria de pesos: 59,00 MB en bfp8-packed y 52,34 MB en bfp4-packed. Con el vocabulario de 2048 tokens y 8 capas, el modelo cabe con holgura en cualquier GPU de consumo tras desempaquetar a BF16.
- GPU recomendadas para el modelo base sin cuantizar: la model card del modelo base indica que la implementación Mamba2 depende de kernels CUDA/Triton y recomienda GPUs Ampere o superiores (RTX 30/40, A100, H100); también puede ejecutarse en CPU para tareas pequeñas.
- Despliegue: procesos nativos de Tenstorrent Tensix para los pesos empaquetados; para el modelo base, `transformers` con `trust_remote_code=True`, y vías alternativas GGUF/Ollama no documentadas en la información disponible.
- Latencia y throughput: no disponible. No se han publicado mediciones de latencia ni de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Pebble-25M-Chat-Tenstorrent-Tensix | ~26M | 2048 | Apache-2.0 | Export bfp8/bfp4 para Tenstorrent Tensix |
| Pebble-25M-Chat | ~25M | 2048 | Apache-2.0 | Modelo base del export, SFT sobre smol-smoltalk |
| Pebble-10M | ~10M | No disponible | No disponible | Modelo más pequeño del mismo autor; cierto rendimiento comparable en ArithMark |
| BananaMind-2-Mini | No disponible | No disponible | No disponible | Mejor resultado en 5 de 6 benchmarks de la tabla del modelo base |

## Limitaciones y advertencias

- Escala muy reducida: los benchmarks de opción múltiple se acercan a la línea base aleatoria; no es adecuado para tareas que requieran razonamiento amplio o conocimiento factual.
- Vocabulario de 2048 tokens BPE a nivel de byte: limita la riqueza léxica y el rendimiento multilingüe; los idiomas soportados no están documentados.
- Riesgo alto de alucinación: un modelo de 25M con 25B tokens de preentrenamiento no puede sostener conversaciones generales fiables.
- Contexto de solo 2048 tokens, restrictivo para documentos largos o conversaciones prolongadas.
- La cuantización bfp4 introduce una pérdida notable en espacio de pesos (rel-L2 medio 0,11131, frente a 0,00770 en bfp8); se recomienda validar tareas específicas antes de usar la variante bfp4 en producción.
- Requiere `trust_remote_code=True` en el modelo base; conviene auditar el código antes de ejecutarlo.
- Licencia Apache-2.0: uso comercial permitido con la debida atribución; revisar `NOTICE` para la revisión de origen y las modificaciones aplicadas en el export.
- El export es nativo de Tenstorrent Tensix y no funciona directamente en GPU sin el proceso de desempaquetado a BF16 mediante `tensix-bfp-gptq`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- No se han documentado mediciones de latencia ni de throughput del export cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pebble-25M-Chat-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M-Chat
- Revisión concreta del modelo base citada: https://huggingface.co/basically-ai/Pebble-25M-Chat/tree/a0ab3a2ea0b8bc1b3fa9ea3bf113ae2f40d5b79e
- Herramienta de verificación y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
