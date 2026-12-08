# vikzzY2K/Qwen3.8-27B-EntroLUT

## Resumen

Qwen3.8-27B-EntroLUT es una compresión extrema del checkpoint Qwen/Qwen3.8-27B publicada por el usuario vikzzY2K bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una destilación en formato propietario `.elut` que reduce los pesos lineales del transformer a 0,8355 bits efectivos por peso, empaquetando bitstream, offsets, tablas de búsqueda (lookup tables), escalas y residuales SVD de rango 32 en INT8. El resultado ocupa 2,366 GiB frente a los 45,31 GiB del checkpoint BF16 original, es decir, una reducción de 19,15 veces.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización sub-1-bit aplicada a un modelo de 27B de la familia Qwen3.8, con kernels CUDA propios y soporte de decodificación especulativa nativa (MTP). Por otro, expone con transparencia sus límites: el autor reconoce que el modelo se entrenó solo con 1,1 millones de tokens de destilación en formato y que los pesos ternarios permanecen congelados, lo que degrada gravemente el razonamiento multi-paso. Es, por tanto, un artefacto de investigación sobre compresión, no un modelo listo para producción general.

El contexto de publicación (diciembre de 2026) y la ausencia de descargas o likes indican que se trata de un lanzamiento temprano y de nicho. La información disponible sobre idiomas, pipeline y benchmarks completos es limitada, y varios datos se marcan como no disponibles a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), pesos lineales comprimidos en formato `.elut` con residuales SVD INT8 rango 32 |
| Parametros totales | 27B (heredados del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sub-1-bit: 0,8355 bits efectivos por peso en las 400 capas lineales del transformer; incluye bitstream, offsets, lookup tables, escalas y residuales SVD INT8 rango 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.elut` (formato propietario del proyecto EntroLUT); requiere kernels CUDA propios |
| Tamano del repo | 3,3 GB |
| Tamano de pesos lineales | 2,366 GiB (frente a 45,31 GiB en BF16) |
| VRAM activa en servicio (L40S) | 6,12 GiB (5,96 GiB con pesos MTP en `.elut`) |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer del Qwen3.8-27B y sustituye los pesos de las 400 capas lineales por una representación comprimida basada en tablas de búsqueda entrenables (EntroLUT). Cada capa almacena un bitstream de baja entropía, offsets, lookup tables, escalas y un residual SVD de rango 32 en INT8 que corrige el error de la aproximación ternaria. El cómputo se realiza mediante kernels CUDA específicos del proyecto EntroLUT, no mediante operadores estándar de PyTorch, lo que condiciona el despliegue a entornos con GPU NVIDIA y el paquete `entrolut` instalado.

El entrenamiento de compresión consistió en una destilación de 1,1 millones de tokens en el propio formato, ajustando únicamente las matrices U, V, las escalas y las RMSNorm 1D, mientras los pesos ternarios permanecían congelados. No se documenta en la información disponible el uso de RLHF, DPO ni una fase de alineación adicional. La innovación técnica principal es doble: la compresión sub-1-bit con residuales SVD y el soporte nativo de decodificación especulativa mediante MTP (multi-token prediction) con `k=4` combinado con n-gram, que eleva el throughput de 69,73 tok/s a 212,62 tok/s en una L40S.

## Capacidades

- Generación de texto y sintaxis: el autor indica que la sintaxis y la aritmética simple funcionan correctamente tras la destilación.
- Razonamiento multi-paso: capacidad muy limitada, con GSM8K al 5 % y ARC-C al 18 %, según la propia model card.
- Decodificación especulativa: soporte nativo de MTP con `k=4` y n-gram para acelerar la generación.
- Inferencia de bajo consumo de VRAM: 6,12 GiB activos en L40S, lo que permite servir el modelo en GPU de gama media-alta.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad fiable; el propio autor advierte de su debilidad en multi-step reasoning.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Investigación en compresión de modelos: el artefacto sirve como banco de pruebas para medir el impacto de la cuantización sub-1-bit en un transformer de 27B, comparando PPL y benchmarks frente al BF16.
- Despliegue en GPU con VRAM limitada: con 6,12 GiB activos en L40S, permite ejecutar un modelo de 27B en tarjetas donde el BF16 no cabría, útil para prototipos y demos.
- Generación de texto con sintaxis controlada: plantillas, formateo de datos, normalización de cadenas y tareas de transformación textual simple donde la coherencia sintáctica prima sobre el razonamiento.
- Aritmética simple y extracción de campos: el autor confirma que la aritmética básica funciona, por lo que puede emplearse en pipelines de parsing ligero con validación posterior.
- Benchmarking de kernels CUDA y decodificación especulativa: el soporte MTP con `k=4` y n-gram permite evaluar técnicas de aceleración de inferencia sobre pesos comprimidos.
- Educación y divulgación: como ejemplo didáctico de cuantización extrema, residuales SVD y formatos propietarios de pesos en un modelo de gran tamaño.
- Servicio de bajo throughput en entornos de investigación: 69,73 tok/s sin especulación en L40S es suficiente para experimentación por lotes pequeños, no para atención al cliente en producción.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-27B-EntroLUT | Baseline BF16 (Qwen3.8-27B) |
|---|---|---|
| WikiText-2 PPL (32x512) | 23,2149 | 7,0243 |
| GSM8K | 5 % | no disponible |
| ARC-C | 18 % | no disponible |
| Decode speed L40S, B=1, sin especulación | 69,73 tok/s | no disponible |
| Decode speed L40S, MTP k=4 + n-gram | 212,62 tok/s (pico) | no disponible |
| VRAM activa en servicio (L40S) | 6,12 GiB (5,96 GiB con MTP) | no disponible |
| Tamano de pesos lineales | 2,366 GiB | 45,31 GiB |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,12 GiB activos en NVIDIA L40S según el autor; 5,96 GiB si se cargan los pesos MTP en `.elut`.
- GPU recomendadas: NVIDIA L40S (medición oficial). Al no documentarse otras GPUs, no se confirma compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí por VRAM (6 GiB), pero requiere kernels CUDA del proyecto EntroLUT y no se confirma soporte para arquitecturas consumer.
- Opciones de despliegue: paquete `entrolut` (instalación con `pip install -e .` desde el repositorio), CLI `entrolut info`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 69,73 tok/s sin especulación y 212,62 tok/s en pico con MTP `k=4` + n-gram, ambos en L40S con `B=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-EntroLUT | 27B | no disponible | `.elut`, 0,8355 bpw | Apache 2.0 | Hugging Face (repo 3,3 GB) |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | safetensors BF16 (45,31 GiB) | no disponible en esta ficha | Hugging Face |
| Alternativas sub-1-bit de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Degradación severa del razonamiento: GSM8K al 5 % y ARC-C al 18 % frente a un modelo BF16, según el propio autor.
- Perplejidad muy superior al baseline: 23,2149 en WikiText-2 frente a 7,0243 del BF16, lo que indica pérdida notable de fluidez y coherencia.
- Entrenamiento de destilación muy corto: solo 1,1 millones de tokens, con pesos ternarios congelados, lo que limita la recuperación de capacidad.
- Formato propietario `.elut`: requiere el paquete `entrolut` y kernels CUDA propios; no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe aceptable.
- Longitud de contexto no documentada: no se conoce la ventana efectiva ni su comportamiento en contextos largos.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la degradación de PPL sugiere un riesgo elevado.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y los benchmarks publicados desaconsejan su uso en producción sin validación adicional.
- Artefacto de investigación: 0 descargas y 0 likes en el momento de la ficha, sin comunidad que valide su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikzzY2K/Qwen3.8-27B-EntroLUT
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del proyecto EntroLUT (código, kernels CUDA, CLI y scripts de evaluación): https://github.com/Sceeps/entrolut
