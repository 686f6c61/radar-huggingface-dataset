# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP es una cuantización de los pesos de microsoft/Phi-4-reasoning empaquetada específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es hacer ejecutable el modelo de razonamiento de Microsoft sobre NPUs Tensix mediante formatos de bloque de punto flotante (block floating point) optimizados para el hardware.

La cuantización aplica `bfloat4_b` (4 bits en bloque) a las capas MLP, `bfloat8_b` (8 bits en bloque) a la atención y mantiene el resto en `bf16`. El resultado se distribuye como tiles Tensix empaquetados en la carpeta `bfp4-packed/`, con un tamaño de 11,042 GB. La fidelidad medida frente al modelo en BF16 es de un KL medio de 0,01581 sobre 14.528 posiciones de texto en inglés y coreano, y la verificación greedy-32 coincide 32/32 con transformers (PCC por capa >= 0,999992).

Es relevante porque demuestra que un modelo de razonamiento de la familia Phi-4 puede desplegarse en hardware alternativo a GPU con consumo energético contenido (91,2 W en una sola placa Blackhole p300c, 2,194 J/token), abriendo la puerta a inferencia local de modelos de razonamiento en aceleradores Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-reasoning); pesos empaquetados en tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` en MLP, `bfloat8_b` en atención, `bf16` en el resto |
| Idiomas soportados | inglés (etiqueta `en`); la evaluación KL incluye coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/` (11,042 GB); convertible a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) de microsoft/Phi-4-reasoning, no un modelo entrenado desde cero. La arquitectura subyacente es la del transformer Phi-4-reasoning de Microsoft, con capacidad de razonamiento explícito (modo de pensamiento). Xylolabs aplica un esquema de cuantización por bloques en punto flotante (`bfloat4_b` / `bfloat8_b`) diseñado para la unidad de cómputo Tensix de Tenstorrent, donde los formatos de bloque reducen el ancho de banda de memoria y aprovechan las operaciones matriciales del acelerador.

Los pesos se empaquetan como tiles Tensix en la carpeta `bfp4-packed/` y se ejecutan mediante `tensix-runner` con kernels `tensix-kernels` sobre TT-NN 0.83.0. La cuantización se calibró y evaluó con KL sobre 14.528 posiciones de WikiText-2 test y Wikipedia en coreano, obteniendo un KL medio de 0,01581 frente a BF16. La decodificación trazada (traced decode) con MTP desactivado coincide con transformers en 32/32 tokens greedy y PCC por capa >= 0,999992. No se dispone de detalles del dataset de entrenamiento original de Phi-4-reasoning ni de si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think del modelo base).
- Razonamiento multi-paso y resolución de problemas, heredado de Phi-4-reasoning.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en esta cuantización).
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Ejecución en configuraciones de 1, 2 y 4 chips Blackhole con escalado de throughput.
- Conversión a BF16 para inspección o reutilización mediante `tensix-bfp-gptq`.
- Soporte de decodificación greedy verificada frente a transformers (32/32 coincidencia).
- No se documentan tool calling, function calling ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Inferencia local de razonamiento en hardware Tenstorrent: desplegar Phi-4-reasoning en placas Blackhole p300c (180 W) o TT-QuietBox 2 sin depender de GPU, con 38,85 tok/s de decodificación en un chip y 78,86 tok/s en cuatro.
- Servicio de bajo consumo energético: con 2,194 J/token en una placa, es adecuado para entornos con restricciones de energía o refrigeración, como edge computing o laboratorios con presupuesto térmico limitado.
- Evaluación de cuantización block floating point: usar el modelo como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 (KL 0,01581) en pipelines de investigación sobre formatos de baja precisión.
- Prototipado en TT-Forge/TT-NN: integrar los tiles empaquetados en flujos de compilación de Tenstorrent para validar kernels y operadores antes de portar modelos mayores.
- Investigación en razonamiento eficiente: ejecutar tareas de razonamiento multi-paso en un acelerador de 91,2 W para estudiar el equilibrio entre precisión y consumo.
- Generación de código y matemáticas en entornos aislados: al ser MIT y ejecutarse en hardware dedicado, encaja en entornos on-premise sin GPU donde se requiera razonamiento estructurado.
- Benchmarking de escalado multi-chip: comparar 1, 2 y 4 chips (1.587,08 / 3.425,86 / 4.198,00 tok/s de prefill pp512) para dimensionar despliegues.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificación trazada sin MTP, placa p300c con límite de 180 W:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| `bfp4-packed/` | 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| `bfp4-packed/` | 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Fidelidad de la cuantización:

| Métrica | Valor |
|---|---|
| Tamaño empaquetado | 11,042 GB |
| KL medio a BF16 | 0,01581 |
| Posiciones evaluadas | 14.528 (WikiText-2 test + Wikipedia coreano) |
| Coincidencia greedy-32 | 32/32 frente a transformers |
| PCC por capa | >= 0,999992 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está empaquetado para NPUs Tenstorrent Tensix, no para GPU. El tamaño empaquetado es de 11,042 GB.
- GPU recomendadas: no aplica. El hardware objetivo son placas Tenstorrent Wormhole y Blackhole (p300c, TT-QuietBox 2).
- Cabe en consumer GPU: no está soportado de forma nativa; sería necesario desempacar a BF16 con `tensix-bfp-gptq` y ejecutar con transformers, lo que requeriría memoria equivalente a un modelo Phi-4-reasoning en BF16 (no disponible en la información).
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; conversión a BF16 con `tensix-bfp-gptq` para su uso con transformers.
- Latencia y throughput: 38,85 tok/s de decodificación (tg128) en 1 chip Blackhole, 65,48 tok/s en 2 chips y 78,86 tok/s en 4 chips; prefill pp512 de 1.587,08 a 4.198,00 tok/s según número de chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP | no disponible | no disponible | Tenstorrent Tensix (Wormhole/Blackhole) | MIT | Hugging Face, 40 descargas |
| microsoft/Phi-4-reasoning (base) | no disponible | no disponible | GPU (transformers) | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning (GGUF, AWQ, etc.) | no disponible | no disponible | GPU/CPU | MIT (heredada) | no disponible en la información |

La comparativa se limita al modelo base y a cuantizaciones genéricas; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés de forma declarada; la evaluación KL incluye coreano, pero no hay garantía de calidad multilingüe.
- El formato empaquetado es específico de Tenstorrent Tensix; no es ejecutable directamente en GPU ni CPU sin desempacar a BF16.
- La cuantización a `bfloat4_b` en MLP introduce una divergencia medible (KL 0,01581) que puede afectar a tareas sensibles a precisión.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta cuantización; el rendimiento en tareas reales no está verificado.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; el soporte y la compatibilidad con futuras versiones de TT-NN no están garantizados.
- Licencia MIT heredada del modelo base; se debe citar microsoft/Phi-4-reasoning y respetar las notas de modificación en `NOTICE`.
- Riesgo de alucinación inherente al modelo base de razonamiento; no se documentan mitigaciones específicas en esta cuantización.
- La longitud de contexto no está especificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
