# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es una exportación cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para ejecutarse sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El modelo base es una arquitectura MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, y el export emplea cuantización en bloque de coma flotante (`bfloat4_b`, formato BFP4) empaquetada en tiles nativos de Tensix.

El problema que resuelve es la ejecución eficiente de un modelo MoE grande y multimodal sobre hardware NPU de bajo consumo (180 W TDP por chip), un nicho tradicionalmente dominado por GPUs. El export pesa 23,6 GB y requiere el runtime `tensix-runner` (commit `e4361257` o posterior) para cargar los pesos empaquetados. Su relevancia actual radica en que demuestra que modelos de 35B con visión y contexto largo pueden desplegarse en clústeres NPU de 1 a 4 chips con throughput de decodificación cercano a 100 tok/s y consumo energético de 0,6 J/token en configuración de un solo chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.6), con módulos DeltaNet, atención y expertos enrutados y compartidos |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base, sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4, block floating point) en atención, DeltaNet y expertos; `bf16` en el resto; empaquetado en tiles Tensix |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), descomprimibles a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, e incluye módulos DeltaNet (atención lineal) junto con atención estándar y capas de expertos enrutados y compartidos. El export de Xylolabs aplica cuantización BFP4 en bloque (`bfloat4_b`) a las capas de atención, DeltaNet y expertos, manteniendo el resto en `bf16`, y empaqueta los tensores en tiles nativos de Tensix para su carga directa en NPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La cuantización se evaluó con una divergencia KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), lo que indica una degradación moderada respecto al modelo original en `bf16`.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.6-35B-A3B.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`), aunque la torre de visión no se ejecuta aún en dispositivo según la model card.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en el export).
- Razonamiento multi-paso y uso como agente (heredado del modelo base, no verificado en el export).
- Capacidades multilingües del modelo base; la evaluación de la cuantización cubre inglés y coreano.
- Ejecución en NPU Tensix con decodificación trazada (`--kernels`) y paralelismo tensorial TP4 en 4 chips.

## Casos de uso

- Inferencia de bajo consumo en clústeres NPU: despliegue en TT-QuietBox 2 con 1 o 4 chips Blackhole p300c para servir un MoE de 35B con 80-98 tok/s de decodificación y 0,6-1,7 J/token, adecuado para entornos con restricciones energéticas.
- Evaluación de cuantización BFP4 en hardware: uso del export para medir el impacto de `bfloat4_b` frente a `bf16` en tareas de generación, aprovechando la métrica KL publicada como referencia.
- Investigación en aceleradores alternativos: banco de pruebas para desarrolladores que comparan NPU Tensix frente a GPU en cargas MoE con atención lineal (DeltaNet).
- Prototipado de pipelines multimodal en dispositivo: aunque la torre de visión no corre aún en NPU, el export permite preparar la integración imagen-texto y validar el flujo de datos antes de que la visión esté soportada.
- Servicio de chat de texto en producción sobre hardware Tenstorrent: con prompts de texto únicamente y contexto de hasta 4.096 tokens (medido en tg128 d4096), apto para asistentes conversacionales en entornos embebidos o de borde.
- Fine-tuning o destilación posterior: descomprimiendo el export a `bf16` con `tensix_bfp.packed unpack`, se obtiene un checkpoint utilizable en Transformers como punto de partida para ajuste.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación simple, `ttnn 0.83.0`; 1 chip coincide con eager 32/32). Solo prompts de texto.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 54,8 | 0,606 |
| `bfp4-packed/` | 4 (TP4) | 2.947 | 97,86 | 96,02 | 167,2 | 1,712 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica de calidad es la KL media de 0,05013 sobre 8.188 posiciones en inglés y coreano.

## Requisitos de hardware

- VRAM equivalente: el export pesa 23,586 GB en `bfp4-packed/`; el modelo base en `bf16` requeriría aproximadamente el doble.
- GPU recomendadas: no aplica; el export está diseñado para NPU Tenstorrent Tensix (Blackhole p300c, Wormhole).
- Configuración mínima: 1 chip Blackhole p300c (54,8 W medidos en decodificación); escalado a 4 chips en TP4 (167,2 W).
- No cabe en GPU de consumo en formato empaquetado Tensix; para ejecutarlo en GPU habría que descomprimir a `bf16` y usar un runtime estándar, con requisitos de VRAM no especificados.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) para ejecución en NPU; `tensix_bfp.packed unpack` para convertir a `bf16` y cargar en Transformers.
- Latencia y throughput: pp512 de 1.958 tok/s (1 chip) y 2.947 tok/s (4 chips); decodificación de 80,31 tok/s (1 chip) y 97,86 tok/s (4 chips) a d0; 81,43 y 96,02 tok/s a d4096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tenstorrent-Tensix (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face, 252 descargas | Export BFP4 para NPU Tensix |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo original en precisión completa |
| Alternativas MoE de ~30-40B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo; el pipeline `image-text-to-text` no es funcional en NPU pese a la etiqueta del repositorio.
- La cuantización BFP4 introduce una divergencia KL media de 0,05013 frente al modelo base; puede degradar tareas sensibles a precisión numérica.
- El export requiere `tensix-runner` en un commit específico (`e4361257` o posterior); versiones anteriores no son compatibles.
- Los benchmarks publicados son solo de texto y con batch 1; no hay datos de concurrencia, latencia en cola ni rendimiento multimodal.
- No se especifica la longitud de contexto soportada ni los idiomas oficiales del modelo base en la información disponible.
- Licencia Apache 2.0 heredada del modelo base; los cambios del export se documentan en `NOTICE`. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.
- Riesgo de alucinación y sesgos del modelo base no cuantificados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks completas: `./BENCHMARKS.md` (en el repositorio)
