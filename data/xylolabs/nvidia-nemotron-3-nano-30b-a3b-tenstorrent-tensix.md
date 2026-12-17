# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix es una exportación cuantizada en punto flotante por bloques (block-floating-point) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole, Wormhole) mediante el stack tt-metal/ttnn. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (denominación A3B), pensado para generación de texto y razonamiento multilingüe.

La relevancia de esta variante radica en que habilita la inferencia del Nemotron-3 Nano sobre hardware Tenstorrent, una alternativa no-GPU al despliegue de modelos grandes. La cuantización utiliza formatos propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`), con un tamaño empaquetado de 19,006 GB y una divergencia KL media de 0,0543 frente al modelo BF16, medida sobre 8.188 posiciones de texto plano en inglés y coreano.

El proyecto es de carácter comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. La licencia del modelo base es la NVIDIA Nemotron Open Model License, mientras que los scripts auxiliares se distribuyen bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas Mamba-2 y atención; modelo base Nemotron-3 Nano |
| Parametros totales | 30B (aproximado, según denominación 30B-A3B) |
| Parametros activos | ~3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (Mamba-2 entrada, expertos enrutados y compartidos up/down), `bfloat8_b` (atención y salida Mamba-2), `bf16`/`fp32` para el resto |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (código auxiliar bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (formato Tensix/ttnn) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con capas de atención y capas Mamba-2, configurado como Mixture-of-Experts con 30B parámetros totales y aproximadamente 3B activos por token. Esta combinación de atención con state-space models (Mamba-2) está orientada a reducir el coste computacional en secuencias largas manteniendo capacidad de razonamiento. La cuantización realizada por Xylolabs aplica formatos de punto flotante por bloques específicos de Tenstorrent: los tensores de mayor sensibilidad (atención y salida de Mamba-2) se mantienen en `bfloat8_b`, mientras que las proyecciones de expertos y la entrada de Mamba-2 se comprimen a `bfloat4_b`, y el resto permanece en `bf16`/`fp32`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La validación de la cuantización reporta una KL media de 0,0543 sobre 8.188 posiciones de texto plano (WikiText-2 y Wikipedia en coreano), y en hardware Blackhole p300c se alcanza una PCC por capa de 0,999989 con paridad greedy en 31 de 32 casos.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, japonés e italiano).
- Razonamiento y respuesta a instrucciones heredados del modelo base Nemotron-3 Nano.
- Capacidad de mezcla de expertos (MoE) con activación dispersa, lo que reduce el coste por token.
- Ejecución sobre aceleradores Tenstorrent Tensix mediante tt-metal/ttnn y el runner `tensix-runner`.
- Soporte de decodificación trazada (`--kernels`) para optimización de inferencia.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en placas Blackhole p300c o Wormhole para entornos que buscan alternativas a GPU NVIDIA, aprovechando el soporte nativo de tt-metal/ttnn y el runner `tensix-runner`.
- Servicio de generación de texto multilingüe: atención a usuarios en inglés, español, francés, alemán, japonés e italiano con un único modelo MoE de 30B totales y ~3B activos, lo que reduce el coste computacional por token.
- Procesamiento por lotes en entornos de bajo consumo: con 61,8 W medidos en una sola placa Blackhole p300c a 132,84 tok/s (tg128), el modelo es adecuado para cargas de generación continua donde la eficiencia energética (0,459 J/tok) es crítica.
- Escalado horizontal con tensor parallelism: el soporte TP2 y TP4 permite distribuir el modelo en 2 o 4 placas, alcanzando 185,60 tok/s en TP2, útil para servir a múltiples usuarios concurrentes.
- Evaluación e investigación de cuantización: el repositorio incluye tablas de KL y benchmarks que permiten estudiar el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 en tareas de generación.
- Prototipado de asistentes conversacionales: la ventana de contexto no está documentada, pero el modelo base está orientado a generación de texto multi-turno; se recomienda validar el contexto efectivo antes de producción.
- Integración en pipelines de código abierto: al distribuirse en safetensors con scripts Apache 2.0 y un runner público, puede integrarse en flujos de CI para pruebas de regresión de calidad de generación.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, ttnn 0.83.0; PCC por capa 0,999989, paridad greedy 31/32):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| bfp4-packed | 2 (TP2) | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| bfp4-packed | 4 (TP4) | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Calidad de cuantización: KL media de 0,0543 sobre 8.188 posiciones de texto plano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: el repositorio empaquetado ocupa 19,006 GB, por lo que se requiere al menos esa capacidad de memoria en el acelerador o en el host para cargar los pesos.
- GPU recomendadas: no aplica; el modelo está diseñado para aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole) mediante tt-metal/ttnn.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras GPU NVIDIA/AMD en esta variante.
- Opciones de despliegue: `tensix-runner` (repositorio público de Xylolabs) sobre tt-metal/ttnn; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 365 tok/s en prefill (pp512) y 132,84 tok/s en decodificación (tg128) en una placa Blackhole p300c; 185,60 tok/s en TP2 y 127,17 tok/s en TP4.
- Consumo: 61,8 W (1 chip), 111,1 W (TP2) y 177,8 W (TP4) en las condiciones de benchmark indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix (este) | 30B totales / ~3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face, orientado a Tenstorrent |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face, BF16 para GPU |
| Alternativas MoE de ~30B con ~3B activos | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base BF16 del que deriva esta exportación: misma arquitectura y licencia, pero la variante Tensix reduce el tamaño a 19,006 GB empaquetados y habilita ejecución en hardware Tenstorrent con una KL media de 0,0543. No se dispone de datos de benchmarks comparativos frente a otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a `bfloat4_b`/`bfloat8_b` introduce una divergencia medible frente al BF16 (KL media 0,0543); en tareas sensibles a precisión conviene validar la calidad antes de producción.
- La longitud de contexto no está documentada en la información disponible; debe verificarse en el modelo base antes de desplegar cargas de contexto largo.
- El modelo está orientado exclusivamente a aceleradores Tenstorrent Tensix; no se documenta soporte para GPU NVIDIA, AMD ni CPU, lo que limita su portabilidad.
- La licencia NVIDIA Nemotron Open Model License es de tipo "other" y puede imponer restricciones específicas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar.
- Proyecto comunitario independiente: no está respaldado por Tenstorrent Inc. ni por NVIDIA, por lo que el soporte y las actualizaciones dependen de Xylolabs.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no se documentan mecanismos específicos de mitigación.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no deben asumirse.
- Los benchmarks publicados se limitan a hardware Blackhole p300c en condiciones concretas (batch 1, decodificación simple); el rendimiento en otros escenarios puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE y CODE_LICENSE (en el repositorio de Hugging Face)
