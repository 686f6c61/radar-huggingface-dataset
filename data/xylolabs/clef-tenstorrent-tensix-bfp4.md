# Xylolabs/clef-Tenstorrent-Tensix-BFP4

## Resumen

Clef-Tenstorrent-Tensix-BFP4 es una versión cuantizada de Cloudflare/clef, un modelo de decisión y clasificación de texto, adaptada específicamente para ejecutarse en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El paquete lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y redistribuye los pesos en formato de tiles Tensix empaquetados (carpeta `bfp4-packed/`) con cuantización de punto flotante por bloques (BFP).

La cuantización usa `bfloat4_b` para las capas MLP, `bfloat8_b` para atención y DeltaNet, y mantiene el resto en `bf16`. El objetivo es reducir el peso a 23,371 GB empaquetados manteniendo una divergencia media KL de 0,00939 respecto a BF16 en las distribuciones de opciones permitidas (44 registros, 55 preguntas, entre 152 y 16.384 tokens).

Es relevante porque demuestra un pipeline completo de cuantización BFP orientado a aceleradores Tenstorrent, con métricas de rendimiento y consumo energético publicadas en Blackhole (TT-QuietBox 2), lo que permite evaluar el modelo en hardware alternativo a GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (según referencias a "attention & DeltaNet" en la model card); detalles completos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 16.384 tokens evaluados en benchmarks; longitud máxima oficial no disponible |
| Tipos de cuantizacion | BFP: `bfloat4_b` (MLP), `bfloat8_b` (atención y DeltaNet), `bf16` (resto); empaquetado en tiles Tensix |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; desempaquetable a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef, orientado a clasificación de texto y toma de decisiones (pipeline `text-classification`, etiqueta `decision-model`). La model card menciona explícitamente capas de atención y DeltaNet, lo que sugiere una arquitectura híbrida con mecanismos de estado recurrente o lineal combinados con atención estándar, aunque no se detalla la configuración completa de capas, dimensiones ni número de parámetros.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo etapas de RLHF o DPO. La contribución técnica de esta versión es la cuantización BFP por bloques para Tensix: `bfloat4_b` en las MLP reduce el coste de memoria y cómputo en las capas dominantes, mientras que `bfloat8_b` en atención y DeltaNet preserva la precisión en las operaciones más sensibles. El empaquetado en tiles Tensix permite cargar los pesos directamente en el NPU sin reformateo en tiempo de ejecución.

## Capacidades

- Clasificación de texto y modelos de decisión (selección entre opciones permitidas).
- Generación de texto autoregresiva (la model card muestra un ejemplo de pregunta-respuesta: "What is the capital of France?").
- Razonamiento multi-paso limitado, orientado a tareas de decisión con opciones.
- Soporte multilingüe en inglés y coreano.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y tensix-kernels.
- Compatibilidad con el ecosistema Hugging Face Transformers para el modelo base (librería `transformers`, con `custom-code`).
- No se indica soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de tickets y enrutamiento de soporte: el modelo evalúa texto de entrada y selecciona entre opciones predefinidas (categorías, prioridades), aprovechando su naturaleza de decision-model y su ventana de hasta 16.384 tokens para tickets largos.
- Moderación de contenido con etiquetas discretas: clasificación de mensajes en categorías de riesgo en inglés y coreano, con latencia baja en NPU Tenstorrent para volúmenes altos.
- Enrutamiento de consultas en pipelines RAG: decidir si una pregunta requiere recuperación, qué índice consultar o si debe escalarse, usando la salida de decisión entre opciones permitidas.
- Evaluación automática de respuestas: comparar respuestas candidatas y seleccionar la mejor opción en pipelines de anotación o control de calidad.
- Despliegue en hardware Tenstorrent en entornos con restricciones energéticas: con 4 chips Blackhole se alcanzan 48,42 tok/s sostenidos con 271,3 W (5,602 J/tok), adecuado para servidores de inferencia de bajo consumo.
- Clasificación multilingüe en coreano e inglés: análisis de sentimiento, intención o categoría en productos con usuarios en ambos idiomas.
- Inferencia en edge o entornos sin GPU: el paquete empaquetado para Tensix permite ejecutar el modelo en Wormhole o Blackhole sin depender de CUDA.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización y rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, límite de placa 180 W, batch 1, decode trazado simple, MTP desactivado):

| Configuración | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| `bfp4-packed/` | 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| `bfp4-packed/` | 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

| Métrica de cuantización | Valor |
|---|---|
| Tamaño empaquetado | 23,371 GB |
| KL media a BF16 | 0,00939 |
| Conjunto de evaluación | 44 registros, 55 preguntas, 152 a 16.384 tokens |
| Coincidencia greedy-32 vs. transformers | 32/32 |
| PCC por capa (1c/2c/4c) | >= 0,999992 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, concretamente Wormhole y Blackhole. No está pensado para GPU convencional en su formato empaquetado.
- Tamaño en disco: 23,371 GB para `bfp4-packed/`; el desempaquetado a BF16 ocupará considerablemente más.
- Configuración mínima evaluada: 1 chip Blackhole (p300c, 180 W de límite de placa) con 18,86 tok/s sostenidos y 77,6 W.
- Configuración escalada: 2 chips (29,81 tok/s, 143,6 W) y 4 chips (48,42 tok/s, 271,3 W).
- Despliegue: tensix-runner (`XylolabsInc/tensix-runner`) con tensix-kernels (`XylolabsInc/tensix-kernels`) sobre TT-NN 0.83.0. Versiones de referencia: `ce67aea` (1 chip) y `cdf96e7` (2/4 chips), kernels `02d7470`.
- Desempaquetado: `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- No se dispone de datos de VRAM para GPU ni de soporte en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona "rivals" en BENCHMARKS.md, pero no se incluyen sus datos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clef-Tenstorrent-Tensix-BFP4 | No disponible | Hasta 16.384 tokens evaluados | Apache 2.0 | Hugging Face (Xylolabs) |
| Cloudflare/clef (base) | No disponible | No disponible | Apache 2.0 | Hugging Face (Cloudflare) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de VRAM a partir de él.
- La cuantización BFP introduce una divergencia media KL de 0,00939 respecto a BF16; en tareas sensibles a la precisión de las distribuciones de salida puede haber degradación.
- Soporte lingüístico limitado a inglés y coreano; otros idiomas no están garantizados.
- El modelo está empaquetado para Tensix y requiere tensix-runner y tensix-kernels; no es directamente ejecutable en GPU sin desempaquetar a BF16 y usar el modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las métricas de rendimiento se obtuvieron con batch 1 y decode trazado simple (MTP desactivado); el throughput con batching mayor no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en NOTICE y los scripts auxiliares están bajo CODE_LICENSE.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
