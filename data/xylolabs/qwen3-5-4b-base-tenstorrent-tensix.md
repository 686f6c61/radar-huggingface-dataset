# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix es una redistribución cuantizada del modelo base Qwen/Qwen3.5-4B-Base, preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent (arquitectura Tensix, chip Blackhole). El modelo original es un transformer híbrido multimodal de Qwen (Alibaba) con 4.000 millones de parámetros, entrenado con fusión temprana de tokens de imagen y texto y soporte declarado de 201 idiomas y dialectos.

El paquete de pesos no es una versión nueva del modelo: contiene los mismos pesos repartidos en dos carpetas según el formato de cuantización de bloques (*block floating point*) empleado por Tenstorrent, `bfloat4_b` y `bfloat8_b`. Los tensores de atención, MLP y DeltaNet se almacenan en esos formatos, mientras que las proyecciones `a`/`b` de DeltaNet (en la variante de 4 bits) y el resto de tensores permanecen en BF16/FP32.

La relevancia es de nicho pero concreta: permite desplegar un modelo de 4B con capacidades de visión y lenguaje sobre hardware Tenstorrent usando `tensix-runner` (v0.2.0 o superior) o el toolkit `tt-metal`/`ttnn`. El repositorio ocupa 9,3 GB, lleva 25 descargas y se publicó en noviembre de 2026 con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y atención, con mezclas dispersas de expertos en el modelo base |
| Parámetros totales | 4B (según el nombre del modelo base; no se detalla la descomposición de parámetros en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Block floating point `bfloat4_b` y `bfloat8_b` (tiles Tensix) en dos carpetas separadas; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible en esta ficha (el modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); convertibles a BF16 con `tensix_bfp.packed unpack` |
| Pipeline declarado | image-text-to-text |
| Tamaño del repositorio | 9,3 GB (5,476 GB y 7,258 GB por carpeta empaquetada) |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-4B-Base, que Qwen describe como un diseño híbrido de *Gated Delta Networks* (aproximación a atención lineal con estado recurrente) combinado con atención y bloques de mezcla de expertos dispersos. El modelo base se entrenó con fusión temprana de tokens multimodales (imagen y texto) y con escalado de aprendizaje por refuerzo en entornos multiagente. Los control tokens del chat template (`<|im_start|>`, `<|im_end|>`) están entrenados para permitir LoRA/PEFT sin necesidad de reentrenar los embeddings, algo relevante dado el vocabulario amplio de Qwen3.5.

El trabajo de Xylolabs no modifica el entrenamiento, sino el empaquetado de pesos: aplica cuantización de bloques en formato `bfloat8_b` y `bfloat4_b` compatible con Tenstorrent mediante el pipeline `tensix-bfp-gptq`. Las métricas de fidelidad publicadas son de divergencia KL frente a BF16 sobre 8.188 posiciones de texto en inglés y coreano: 0,00072 de media para `bfp8-packed` y 0,03398 para `bfp4-packed`. La decodificación greedy reproduce exactamente la salida de `Transformers` en 32 de 32 casos con TP2/TP4 y `bfp4-packed`, y en 31+1 de 32 con `bfp8-packed` a 1 chip, con un PCC mínimo por capa de 0,999962.

## Capacidades

- Generación de texto de tipo *base* (continuación y completado), orientada a fine-tuning, aprendizaje en contexto y uso en investigación más que a interacción directa.
- Procesamiento conjuntos de imagen y texto: el pipeline declarado es `image-text-to-text` y el modelo base incorpora fusión temprana de tokens visuales.
- Racionalización y uso en tareas de código y agentes, heredados del modelo base Qwen3.5.
- Soporte multilingüe amplio según el modelo base (201 idiomas y dialectos), aunque la ficha del paquete cuantizado no detalla la lista.
- Integración con LoRA/PEFT mediante los control tokens de chat template (no es un modelo Instruct; requiere aplicar plantilla y, en su caso, ajuste fino).
- Ejecución en aceleradores Tenstorrent mediante `tensix-runner` en 1, 2 o 4 chips con paralelismo de tensor (`FABRIC_1D_RING`).
- Inferencia con caché de decodificación trazada (*traced text decode*) y MTP desactivado en las pruebas publicadas.

## Casos de uso

- **Investigación sobre modelos multimodales en hardware alternativo**: validar transferencia de capacidades visión-lenguaje de Qwen3.5 sobre Tenstorrent Blackhole mediante el runner oficial, comparando la fidelidad KL frente a BF16 antes de pasar modelos más grandes por la misma tubería.
- **Fine-tuning LoRA con perfil económico**: el modelo base es preentrenado y los control tokens están entrenados para PEFT eficiente, por lo que puede usarse como punto de partida para adaptar tareas de dominio sin reentrenar embeddings; la versión `bfp8-packed` (KL 0,00072) es la candidata natural para la evaluación en BF16.
- **Prototipos de agentes sobre TT-QuietBox 2**: con 2 o 4 chips y `bfp4-packed` se alcanzan entre 116 y 160 tokens/s en `tg128` con paralelismo de tensor, lo que hace viable el bucle de razonamiento multietapa y llamadas a herramientas en entornos de laboratorio o demostración.
- **Despliegue local en clúster de inferencia Tenstorrent**: uso de `bfp8-packed` a 1 chip con 69,03 tokens/s en `tg128` y 3.022 tokens/s en `pp512` como servicio de texto a baja intensidad, manteniendo fidelidad casi idéntica a BF16.
- **Evaluación de cuantización de bloques**: el repositorio publica KL por formato y comparativas detalladas en `BENCHMARKS.md`; es un banco de pruebas útil para medir el impacto de `bfloat4_b` frente a `bfloat8_b` en un modelo híbrido con DeltaNet.
- **Procesamiento de documentación y casos mixtos imagen-texto**: el pipeline `image-text-to-text` permite continuar tareas de descripción y extracción a partir de pares imagen-texto cuando se aplica la plantilla de chat correspondiente y el entorno de ejecución lo soporta.
- **Base para experimentos de destilación o comparativas**: al ser un modelo base cuantizado y de solo 4B, sirve como estudiante o punto de referencia en experimentos de compresión y cuantización en plataformas no-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni GSM8K). Sí se publican métricas de fidelidad y rendimiento de inferencia en Tenstorrent Blackhole p300c (180 W TDP, batch 1, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3.908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5.439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4.787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4.614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

| Métrica de fidelidad | Valor |
|---|---|
| Divergencia KL media a BF16, `bfp4-packed` | 0,03398 |
| Divergencia KL media a BF16, `bfp8-packed` | 0,00072 |
| Conjunto de evaluación KL | 8.188 posiciones de texto en inglés y coreano |
| Coincidencia greedy 32/32 con Transformers | TP2/TP4 y 1 chip `bfp4-packed` |
| Coincidencia greedy 31+1/32 | 1 chip `bfp8-packed` |
| PCC mínimo por capa | ≥ 0,999962 |

## Requisitos de hardware

- **Hardware objetivo**: aceleradores Tenstorrent Tensix con chip Blackhole (por ejemplo, TT-QuietBox 2 con `p300c`), no GPUs convencionales; las pruebas se hicieron en 1, 2 y 4 chips con `FABRIC_1D_RING`.
- **VRAM equivalente**: no disponible como cifra de VRAM de GPU; el peso empaquetado ocupa 5,476 GB (`bfp4-packed`) y 7,258 GB (`bfp8-packed`), más la memoria de estados recurrentes y caché KV en inferencia.
- **GPU de consumo**: no aplica con este paquete de pesos; los tiles Tensix no se cargan directamente en CUDA. Para ejecutar el mismo modelo en GPU hay que usar los pesos originales de `Qwen/Qwen3.5-4B-Base` en Transformers, vLLM o SGLang.
- **Opciones de despliegue**: `tensix-runner` v0.2.0 o superior (repositorio XylolabsInc/tensix-runner), conversión a BF16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`, y la guía del Model Zoo de Xylolabs. Despliegue GPU (vLLM, SGLang, Transformers) solo con el modelo base.
- **Rendimiento y latencia**: de 69 a 160 tokens/s en generación (`tg128`) y de 1.666 a 5.439 tokens/s en `pp512` según formato y número de chips; consumo entre 72,5 W (1 chip, 4 bits) y 227,9 W (4 chips, 8 bits); entre 0,764 y 1,488 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Base (original) | 4B | no disponible | safetensors BF16, Transformers/vLLM/SGLang, GPU | Referencia (KL 0 frente a sí mismo) | Apache 2.0 | Hugging Face, Qwen |
| Xylolabs Qwen3.5-4B-Base-Tenstorrent-Tensix `bfp4-packed` | 4B | no disponible | bfloat4_b en tiles Tensix, Blackhole | 70,5 tok/s tg128 a 1 chip; 177,9 tok/s steady a 4 chips; KL 0,03398 | Apache 2.0 | Hugging Face (25 descargas) |
| Xylolabs Qwen3.5-4B-Base-Tenstorrent-Tensix `bfp8-packed` | 4B | no disponible | bfloat8_b en tiles Tensix, Blackhole | 69,0 tok/s tg128 a 1 chip; 153,2 tok/s steady a 4 chips; KL 0,00072 | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF de modelos de 4B (alternativa de la comunidad) | 4B | no disponible | Q4_K_M / Q8_0, llama.cpp, CPU y GPU de consumo | no disponible | Apache 2.0 (heredada) | no disponible en la información proporcionada |

La comparativa con modelos de otras familias o de tamaños distintos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo de hardware Tenstorrent Tensix: no se ejecuta en CUDA ni en Apple Silicon sin conversiones previas a BF16; su uso fuera de Blackhole requiere reprocesar los pesos.
- Es un modelo *base* preentrenado, no un modelo conversacional ajustado: sin plantilla de chat y ajuste fino, la salida puede ser incoherente en instrucciones directas.
- Riesgo de alucinación inherente a modelos de 4B en tareas de conocimiento abierto; la cuantización a 4 bits introduce además una divergencia KL media de 0,03398, superior en dos órdenes de magnitud a la de 8 bits (0,00072).
- La longitud de contexto máxima no se documenta en la ficha del paquete cuantizado; las pruebas de rendimiento se limitan a `pp512` y `d4096`.
- No se publican listas completas de idiomas para esta versión cuantizada; la evaluación KL solo cubre inglés y coreano.
- Licencia Apache 2.0 heredada del modelo base, con cambios documentados en `NOTICE`; es un proyecto comunitario independiente, sin afiliación ni aval de Tenstorrent Inc., cuyas marcas (Tenstorrent, Tensix, Blackhole, Wormhole) aparecen mencionadas.
- Las pruebas de rendimiento se realizaron con `MTP off` y decodificación greedy, por lo que los números no representan decodificación especulativa ni muestreo con temperatura.
- Popularidad muy baja (25 descargas, 0 likes) y publicación reciente: el soporte de `tensix-runner` v0.2.0 y las fechas de pruebas (diciembre de 2026) indican un ecosistema en cambio rápido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README del modelo base (versión citada): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Toolkit de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Logotipo oscuro: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg
- Logotipo claro: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
