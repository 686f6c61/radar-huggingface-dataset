# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP es una conversión cuantizada del modelo de razonamiento Microsoft Phi-4-reasoning, publicada por Xylolabs y empaquetada específicamente para aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). El objetivo no es otro que permitir ejecutar un modelo de 14 mil millones de parámetros de razonamiento (según la nota de oTensix en la model card, donde aparece como `phi4-reasoning:14b`) sobre hardware de Tenstorrent con un formato de coma flotante por bloques propietario de la propia casa.

El modelo mantiene la arquitectura y los pesos lógicos del Phi-4-reasoning original, pero aplica cuantización por bloques de tipo `bfloat4_b` en las capas MLP, `bfloat8_b` en la atención y `bf16` en el resto de componentes. El resultado es un paquete de 11,042 GB en el directorio `bfp4-packed/`, con una divergencia de 0,01581 de KL media frente al BF16 de referencia sobre 14.528 posiciones de texto en inglés y coreano.

Su relevancia reside en ser una de las pocas adaptaciones de un modelo de razonamiento de última generación orientadas a la pila de software abierta de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`), lo que permite desplegar razonamiento en NPUs dedicadas fuera del ecosistema NVIDIA. La licencia MIT heredada del modelo base facilita su uso comercial, aunque el proyecto es una iniciativa comunitaria independiente y no está afiliado a Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Phi-4-reasoning, modelo base de Microsoft) |
| Parámetros totales | ~14B según la nomenclatura de la model card (`phi4-reasoning:14b`); recuento no verificado |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BFP4 por bloques: MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16` |
| Idiomas soportados | inglés (etiquetado como `en` en el repo); KL evaluada también en coreano |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; conversión a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

Este repositorio no contiene un entrenamiento nuevo: es una cuantización post-entrenamiento del Microsoft Phi-4-reasoning original. La arquitectura subyacente es la de Phi-4-reasoning, un transformer denso de alrededor de 14B parámetros con capacidades de razonamiento multi-paso. Lo diferencial está en el esquema de cuantización: Xylolabs aplica GPTQ con formatos de coma flotante por bloques propios de Tenstorrent (`bfloat4_b` y `bfloat8_b`), más agresivos en las capas MLP (4 bits por bloque) que en la atención (8 bits), y deja el resto de tensores en `bf16` para preservar fidelidad.

El paquete se distribuye como tiles Tensix comprimidos, no como tensores estándar de Hugging Face. Los kernels de inferencia están en `tensix-kernels` y el runner en `tensix-runner`, ambos del mismo autor. La model card reporta una fidelidad de greedy-32 32/32 frente a transformers y una PCC por capa >= 0,999992, lo que indica que la cuantización es prácticamente indistinguible del BF16 en generación determinista.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso implícito del modelo base Phi-4-reasoning.
- Razonamiento matemático y de sentido común (capacidades heredadas del modelo base).
- Generación y comprensión de código (heredado del modelo base).
- Salida determinista verificada (greedy-32 idéntico al BF16 de referencia).
- No dispone de tool calling, agentes o visión en esta conversión, ya que la model card no los documenta.
- Idiomas: inglés como idioma principal; la evaluación de KL incluye coreano, pero no se documenta soporte multilingüe oficial.
- No se documenta modo de pensamiento explícito ni etiquetas think en esta cuantización.

## Casos de uso

- Inferencia de razonamiento en NPU Tenstorrent: el modelo está empaquetado en tiles Tensix para ejecutarse en Wormhole y Blackhole con `tensix-runner`, lo que permite acelerar Phi-4-reasoning fuera del ecosistema NVIDIA.
- Despliegue en placas TT-QuietBox 2 con 1, 2 o 4 chips: la model card reporta 1.587,08 tok/s de prefill y 38,85 tok/s de decode en un chip, escalando a 4.198 tok/s y 78,86 tok/s con 4 chips, útil para servicio single-stream de baja latencia.
- Investigación en cuantización BFP4: el modelo sirve como referencia reproducible de cuantización por bloques en MLP con KL medible, útil para estudiar la degradación de un 14B de razonamiento bajo 4 bits.
- Evaluación comparativa de NPUs: el repo incluye métricas de potencia (91,2 W a 1 chip, 248,9 W a 4 chips) y energía por token (2,194 a 3,285 J/tok), adecuadas para benchmarking de eficiencia de hardware.
- Integración en entornos con restricciones de licencia: al ser MIT, encaja en pipelines comerciales que necesiten un modelo de razonamiento sin cláusulas adicionales.
- Conversión y reutilización: el flujo `tensix-bfp-gptq unpack` permite recuperar BF16 si se requiere reempaquetar el modelo para otro formato o para depuración en CPU/GPU.

## Benchmarks y rendimiento

La model card incluye datos de rendimiento de decode y prefill en Tenstorrent Blackhole (TT-QuietBox 2), con `tensix-kernels` de 2026-12-14 y TT-NN 0.83.0:

| Configuración | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| `bfp4-packed/` | 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| `bfp4-packed/` | 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Además, la propia model card reporta una KL media de 0,01581 frente al modelo BF16 original sobre 14.528 posiciones (WikiText-2 test + Wikipedia en coreano). No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole (explicitamente mencionados en la model card; en la práctica Blackhole p300c).
- Placa de referencia: TT-QuietBox 2 con 1, 2 o 4 chips; límite de placa 180 W por p300c.
- VRAM/tamaño: el repo pesa 11,0 GB en `bfp4-packed/`; no aplica VRAM de GPU porque el modelo está empaquetado para Tensix.
- Consumo y eficiencia: 91,2 W a 1 chip y 248,9 W a 4 chips; 2,194 J/tok a 1 chip.
- Latencia estimada a partir del throughput: aproximadamente 13 ms por token en decode single-chip (38,85 tok/s) y ~25,7 ms por token con 4 chips en d4096.
- Despliegue: `tensix-runner` con `tensix-kernels` v0.4.0 (compilación inicial más lenta), y descompresión a BF16 con `tensix-bfp-gptq`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---:|---|---|
| Xylolabs Phi-4-reasoning Tensix BFP4 | ~14B (no verificado) | no disponible | safetensors empaquetados Tensix (BFP4/BFP8/BF16) | MIT | 11,0 GB; solo Tenstorrent Tensix |
| Microsoft Phi-4-reasoning (base) | ~14B | no disponible | safetensors BF16 | MIT | Peso original en BF16 para GPU/CPU |
| Phi-4-reasoning-Tenstorrent-Tensix (BF16) | ~14B | no disponible | Tensix (referencia) | MIT | Referencia de KL 0,01581 |
| Phi-4-mini-reasoning | no disponible | no disponible | safetensors BF16 | MIT | Modelo más pequeño de la familia Phi-4-reasoning |

La única alternativa directa en el mismo formato y hardware es la versión BF16 empaquetada del mismo autor, que sirve de referencia de fidelidad. Frente al modelo base de Microsoft, la cuantización BFP4 reduce notablemente el tamaño (11,0 GB) a costa de una degradación mínima (KL 0,01581), pero pierde portabilidad: no funciona en GPU estándar sin descomprimir.

## Limitaciones y advertencias

- El soporte de hardware está restringido a Tenstorrent Tensix (Wormhole y Blackhole); no se ejecuta en GPU/CPU fuera de la conversión BF16.
- Solo se documenta inglés como idioma principal; el modelo base tiene sesgos conocidos del corpus de entrenamiento, y la cuantización BFP4 introduce una desviación de 0,01581 de KL respecto al BF16.
- Riesgo de alucinación propio de un modelo de razonamiento de 14B, especialmente en dominios fuera de su distribución; la cuantización puede amplificarlo en tareas largas.
- No se documentan capacidades de tool calling, agentes, visión ni modo thinking explícito; si se requieren, debe consultarse el modelo base de Microsoft.
- Las medidas de rendimiento dependen de versiones específicas de `tensix-runner` y `tensix-kernels`; los números pueden variar en otros firmwares.
- Proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; el soporte a largo plazo depende del mantenedor.
- La licencia MIT aplica sobre el paquete, pero los pesos originales proceden de Microsoft Phi-4-reasoning (también MIT); se recomienda revisar el archivo NOTICE y citar al modelo base.
- No debe inferirse el tamaño de VRAM a partir del recuento de parámetros no verificado del repo; usar el tamaño de pesos (11,0 GB) solo en el contexto de Tensix.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Repo Hugging Face (alias corto): https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización/unpack: https://github.com/XylolabsInc/tensix-bfp-gptq
- Orquestador oTensix: https://github.com/XylolabsInc/oTensix
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
