# Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Tenstorrent-Tensix es una exportación cuantizada en `bfloat8_b` del modelo NVIDIA Nemotron 3.5 Bolt 74B-A9B-BF16, empaquetada en tiles para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole). La publica Xylolabs, autor independiente no afiliado a Tenstorrent, y se distribuye como pesos listos para el runtime `tensix-runner` (v0.5.2 o superior).

El modelo base es un híbrido de capas Mamba-2, atención y mezcla de expertos (MoE) con 74.000 millones de parámetros totales y 9.000 millones activos, diseñado por NVIDIA para agentes que se ejecutan en local. Esta versión no cambia la arquitectura: aplica cuantización de bloque en coma flotante (`bfloat8_b`, formato BFP8 propietario de Tensix) a todas las matrices de pesos y mantiene en `bf16` el router, las normas y las proyecciones de estado de Mamba.

Es relevante porque demuestra que un MoE de 74B puede servirse en hardware no GPU (cuatro chips Blackhole p300c) con una pérdida de calidad medida de KL media 0,0055 y 96,60 % de coincidencia top-1 frente al modelo en `bf16`, a razón de 59,92 tok/s en decodificación por usuario. El repositorio ocupa 79,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención + mezcla de expertos (MoE) |
| Parametros totales | 74B (según el nombre del modelo) |
| Parametros activos | 9B (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (block-floating-point BFP8 de Tensix) en todas las matrices de pesos; `bf16` en router, normas y proyecciones de estado de Mamba |
| Idiomas soportados | no disponible en la model card; las evaluaciones mencionan inglés, chats y Wikipedia en coreano |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors empaquetado en tiles (`bfp8-packed/`), 79,265 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de espacio de estado Mamba-2, capas de atención y capas MoE con 9.000 millones de parámetros activos sobre un total de 74.000 millones. Esta ficha describe la exportación cuantizada, no el entrenamiento del modelo base: no se publican en la información disponible datos sobre el corpus de entrenamiento, el número de tokens procesados ni si hubo RLHF o DPO.

La innovación de esta publicación es la cuantización para Tensix: todas las matrices de pesos se almacenan en `bfloat8_b`, un formato de block-floating-point con exponente compartido por bloque que encaja con el flujo de datos de los núcleos Tensix, mientras que los componentes sensibles a precisión (router del MoE, capas de normalización y proyecciones de estado de Mamba) se conservan en `bf16`. Los pesos se empaquetan en tiles específicos del hardware. La fidelidad frente al modelo BF16 se evalúa con 24 ventanas de 512 tokens extraídas de WikiText-2, chats en inglés y Wikipedia en coreano.

## Capacidades

- Generación de texto en modo decodificación autoregresiva (pipeline `text-generation`).
- Razonamiento y uso como agente local sobre MoE con 9B de parámetros activos.
- Soporte de tool calling y function calling: no disponible en la información de la model card.
- Soporte de agentes multi-paso: la model card describe el modelo base como orientado a "agentes que se ejecutan en local" y la propia card se acompaña de un prompt de arranque para agentes de programación, pero no se detalla el protocolo de herramientas.
- Capacidades multilingües: no disponibles; la evaluación incluye datos en inglés y en coreano.
- Capacidades especiales: ejecución nativa con `tensix-runner` sobre Blackhole con trazas (`--trace`) y kernels compilados de `tensix-kernels`; conversión a `bf16` para uso con Transformers mediante `tensix_bfp.packed unpack`.

## Casos de uso

- Asistencia de programación en local para agentes: el modelo activa 9B de parámetros y se distribuye con un flujo de arranque pensado para agentes de código que clonan `tensix-kernels` y lanzan `tensix-runner run ... --chips 4`. Es adecuado cuando se quiere evitar la GPU y mantener el inferencia dentro de la máquina.
- Inferencia privada en servidor con aceleradores Tenstorrent: despliegue de un LLM de 74B en cuatro chips Blackhole p300c con 224,3 W de consumo y 3,39 J/token, útil en entornos que priorizan el consumo energético por token frente a la densidad de un clúster de GPUs.
- Evaluación de calidad de cuantización: comparación reproducible del impacto de BFP8 midiendo KL y top-1 sobre ventanas fijas de WikiText-2, chats en inglés y Wikipedia en coreano, sin necesidad de reentrenar el modelo.
- Generación de texto por lotes con alto rendimiento de prompt: 245 tok/s en `pp512` (prefill de 512 tokens) sobre cuatro chips, adecuado para cargas con prompts largos y respuestas moderadas.
- Prototipado de pipelines de agentes multilingües: validación de flujos de conversación en inglés y coreano antes de llevarlos a producción, aprovechando que el empaquetado mantiene el router, las normas y las proyecciones de Mamba en `bf16`.
- Experimentación de software con `tensix-forge` y `tt-forge`: uso de un modelo grande ya empaquetado para probar kernels, trazar la decodificación y ajustar la pila `tt-metal`/`ttnn` sin partir del modelo BF16 original.
- Conversión a `bf16` para evaluación en GPUs: el repositorio incluye la utilidad `tensix_bfp.packed unpack`, que permite reconstruir los pesos en `bf16` y ejecutarlos con Transformers como paso previo a una migración a otras plataformas.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al modelo BF16 en cuatro chips Blackhole, 24 ventanas de 512 tokens (WikiText-2, chats en inglés y Wikipedia en coreano):

| Carpeta | Precision | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp8-packed/` (BFP8 de Xylolabs) | Matrices en `bfloat8_b`; router, normas y proyecciones de estado de Mamba en `bf16` | 79,265 | 0,0055 | 96,60 |

Rendimiento en cuatro chips Blackhole p300c (QuietBox 2), decodificación trazada, un usuario, mediana de tres ejecuciones con tensix-runner y tensix-kernels v0.5.2:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 4 | 245 | 59,92 | 224,3 | 3,39 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo se ejecuta sobre cuatro chips Tenstorrent Blackhole p300c. El tamaño de los pesos empaquetados es de 79,265 GB, suficiente en cuatro Blackhole.
- GPU recomendadas: el formato tile-packed `bfloat8_b` está pensado para tensix-runner sobre Blackhole; para uso en GPU hay que desempaquetar previamente a `bf16`.
- Inferencia en GPU de consumo: no es posible sin volver antes a `bf16` con `python -m tensix_bfp.packed unpack` y disponer de memoria suficiente para 74B en `bf16` (muy por encima de una única GPU de consumo).
- Despliegue: `tensix-runner` v0.5.2 o superior con kernels de `tensix-kernels` v0.5.2; la carga tarda aproximadamente 17 minutos y la primera ejecución compila los kernels.
- Latencia y rendimiento estimados: 245 tok/s en `pp512`, 59,92 tok/s en `tg128 d0` por usuario, 224,3 W y 3,39 J/token en cuatro Blackhole p300c.
- No se menciona soporte en la información disponible para vLLM, llama.cpp, Ollama ni TGI para estos pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Tenstorrent-Tensix (esta ficha) | 74B totales / 9B activos | no disponible | KL media 0,0055 y top-1 96,60 % frente a BF16; 59,92 tok/s en tg128 d0 sobre 4 Blackhole | OpenMDW 1.1 | Hugging Face, 79,3 GB |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B totales / 9B activos | no disponible | referencia de fidelidad del modelo cuantizado (no se publican cifras propias) | OpenMDW 1.1 (según la exportación) | Hugging Face |
| Otros modelos de la misma categoría (MoE ~70B activando ~9B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar esta exportación con su modelo base en `bf16`; no se aportan otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- La cuantización BFP8 no es sin pérdida: la medición publicada da una KL media de 0,0055 y un top-1 del 96,60 %, lo que implica alrededor de un 3,4 % de divergencias de token respecto al modelo `bf16`.
- El formato `bfp8-packed` es específico de Tensix y requiere cuatro chips Blackhole; no funciona en GPU ni en otros aceleradores sin desempaquetar a `bf16`.
- El flujo de carga es lento (aproximadamente 17 minutos) y la primera ejecución compila kernels, lo que complica arranques en frío y despliegues con escalado frecuente.
- Las evaluaciones de fidelidad se hicieron con 24 ventanas de 512 tokens; es una muestra reducida que puede no representar dominios ajenos a WikiText-2, chats en inglés y Wikipedia en coreano.
- No se documenta la longitud de contexto del modelo ni la disponibilidad de tool calling, razonamiento multi-paso o capacidades multilingües, por lo que no deben asumirse en producción sin pruebas propias.
- Riesgo de alucinación y sesgos: no hay documentación específica en la model card; son los habituales del modelo base de NVIDIA y deben evaluarse con conjuntos propios.
- Licencia OpenMDW 1.1: hay que revisar `LICENSE` y `NOTICE` antes de uso comercial; la card indica que los cambios de la exportación se detallan en `NOTICE`.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; los nombres Tensix, Blackhole o Wormhole son marcas de esa empresa.
- El repositorio tiene 0 descargas y 1 me gusta en la fecha de consulta, y el id incluye "Nemotron-3.5" sin más trazabilidad publicada del lado de NVIDIA en esta card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-bolt-74b-a9b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq (herramienta de cuantización/desempaquetado `tensix_bfp.packed`) y https://github.com/XylolabsInc/tensix-kernels
- Documento de benchmarks incluido en el repositorio: `BENCHMARKS.md`
