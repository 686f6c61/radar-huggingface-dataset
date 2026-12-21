# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix es una exportación cuantizada del modelo microsoft/Phi-4-mini-reasoning, preparada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de razonamiento de la familia Phi-4 de Microsoft, orientado a tareas de razonamiento matemático y de varios pasos, con soporte nativo de modo de pensamiento.

La relevancia de esta ficha reside en que no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue especializado: un export en formato block-floating-point empaquetado en tiles de Tensix (`bfloat4_b` para las capas MLP, `bfloat8_b` para la atención y `bf16` para el resto). Esto permite ejecutar el modelo sobre hardware de aceleración no-GPU con el runtime `tensix-runner`, reduciendo el tamaño del repositorio a 4,7 GB y manteniendo una paridad greedy de 32/32 frente al modelo original.

La ficha documenta tanto el modelo base (parámetros, contexto, licencia) como las particularidades del artefacto cuantizado (precisión, métricas de calidad KL, rendimiento medido en Blackhole p300c y procedimiento de despliegue). El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning); export en tiles Tensix con block-floating-point |
| Parametros totales | No disponible en la información proporcionada (el modelo base Phi-4-mini-reasoning es de ~3.8B, pero no se confirma en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto); block-floating-point empaquetado en tiles Tensix |
| Idiomas soportados | Inglés (etiqueta `en`); la evaluación KL incluye también posiciones en coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); convertible a `bf16` para Transformers mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-mini-reasoning, es un transformer de la familia Phi-4 de Microsoft orientado a razonamiento, con modo de pensamiento y entrenamiento específico para tareas de varios pasos. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

El artefacto de Xylolabs aplica una cuantización block-floating-point (BFP) específica para los tiles de Tensix: las capas MLP se cuantizan a `bfloat4_b`, las capas de atención a `bfloat8_b` y el resto de pesos permanecen en `bf16`. El empaquetado en tiles está diseñado para el runtime `tensix-runner` (requiere la revisión `e4361257` o posterior) y para ejecutarse con `ttnn` sobre las NPU Tensix. La calidad de la cuantización se mide con una divergencia KL media de 1,1629 sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). El export mantiene paridad greedy 32/32 en un chip y 32/32 entre ejecución eager y trazada (`--kernels`) en configuraciones de 2 y 4 chips, con una PCC mínima por capa de 0,999986.

## Capacidades

- Generación de texto con razonamiento explícito en varios pasos (modo de pensamiento del modelo base).
- Razonamiento matemático y resolución de problemas estructurados, herencia directa de Phi-4-mini-reasoning.
- Generación y comprensión de código, según las capacidades del modelo base.
- Ejecución sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner` y `ttnn`.
- Soporte de paralelismo tensorial en 2 y 4 chips (TP2 y TP4) con kernels trazados.
- Conversión a `bf16` para su uso en Transformers si se necesita portabilidad fuera de Tensix.
- Idiomas: inglés como idioma declarado; evaluación de calidad con posiciones en coreano, aunque no se declara soporte multilingüe oficial.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de solo texto).

## Casos de uso

- Despliegue en hardware Tenstorrent para inferencia de bajo consumo: el export está optimizado para chips Blackhole p300c con un TDP de 180 W, alcanzando 117,64 tok/s de generación en un chip con 77,2 W de consumo y 0,653 J/token, lo que lo hace adecuado para entornos con restricciones energéticas.
- Servicio de razonamiento matemático en producción sobre NPU: el modelo base está entrenado para razonamiento multi-paso; el export mantiene paridad greedy 32/32 frente al original, por lo que se puede usar en pipelines de resolución de problemas sin degradación funcional.
- Evaluación de cuantización BFP en investigación: el repositorio incluye métricas de KL y comparativas de precisión que permiten estudiar el impacto de `bfloat4_b`/`bfloat8_b` en tareas de razonamiento.
- Escalado multi-chip con TP2/TP4: para cargas que requieren mayor throughput, el export soporta paralelismo tensorial en 2 y 4 chips, con 123,62 y 135,20 tok/s respectivamente en Blackhole p300c.
- Integración en pipelines de CI para validación de modelos: la paridad eager/trazada y la PCC mínima por capa permiten usar el export como referencia de regresión en pruebas de runtime.
- Prototipado de asistentes de razonamiento en entornos con NPU: gracias a la conversión a `bf16` mediante `tensix_bfp.packed unpack`, se puede alternar entre ejecución en Tensix y en Transformers para desarrollo y depuración.
- Benchmarking de eficiencia energética: las métricas de J/token y potencia medida permiten comparar configuraciones de 1, 2 y 4 chips en términos de coste energético por token generado.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Calidad de cuantización:

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 4,689 | 1,1629 |

La KL se calcula sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); benchmarks en Blackhole p300c sobre TT-QuietBox 2.
- Tamaño del repositorio: 4,7 GB (carpeta `bfp4-packed/` de 4,689 GB).
- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en memoria de la NPU Tensix, no en GPU.
- GPU recomendadas: no aplica para el export Tensix; para el modelo base en `bf16` se requeriría una GPU con memoria suficiente para ~3.8B parámetros (no confirmado en esta ficha).
- Cabe en GPU consumer: no aplica al export Tensix; el modelo base en cuantización baja podría caber, pero no se dispone de datos.
- Opciones de despliegue: `tensix-runner` (revisión `e4361257` o posterior) con `ttnn 0.83.0`; conversión a `bf16` para Transformers mediante `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Latencia y throughput: 117,64 tok/s (1 chip), 123,62 tok/s (2 chips TP2), 135,20 tok/s (4 chips TP4) en tg128; pp512 de 5.876, 2.732 y 5.149 tok/s respectivamente.
- Eficiencia energética: 0,653 J/token en 1 chip (77,2 W), 0,736 J/token en 2 chips (130,7 W), 1,242 J/token en 4 chips (209,9 W).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix (este) | No disponible (base ~3.8B) | No disponible | MIT | Tenstorrent Tensix (Wormhole/Blackhole) | Export BFP empaquetado en tiles; 4,7 GB |
| microsoft/Phi-4-mini-reasoning | ~3.8B (no confirmado en esta ficha) | No disponible | MIT | GPU/CPU (Transformers) | Modelo base original en `bf16` |
| Otros exports de Phi-4-mini-reasoning para Tensix | No disponible | No disponible | MIT | Tenstorrent Tensix | No se dispone de información sobre alternativas comparables |

No se dispone de información sobre modelos comparables de la misma categoría (exports para NPU Tensix) en la búsqueda web proporcionada.

## Limitaciones y advertencias

- El artefacto está diseñado exclusivamente para NPU Tensix; no es ejecutable directamente en GPU o CPU sin conversión previa a `bf16`.
- Requiere `tensix-runner` en la revisión `e4361257` o posterior y `ttnn 0.83.0`; versiones anteriores pueden no ser compatibles.
- La cuantización `bfloat4_b` en MLP introduce una divergencia KL media de 1,1629, lo que puede afectar a tareas sensibles a precisión numérica.
- El modelo base está declarado solo en inglés; la evaluación incluye coreano, pero no se garantiza soporte multilingüe oficial.
- Riesgo de alucinación inherente al modelo base Phi-4-mini-reasoning; no se han publicado evaluaciones de seguridad específicas para este export.
- Licencia MIT heredada del modelo base; se deben citar microsoft/Phi-4-mini-reasoning y revisar `NOTICE` para los cambios introducidos.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El rendimiento medido corresponde a batch 1 y decodificación simple; no se han publicado métricas para batch mayor ni para cargas de trabajo con tool calling o agentes.
- No se dispone de información sobre longitud de contexto máxima, parámetros exactos ni datos de entrenamiento del modelo base en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: `BENCHMARKS.md` (en el repositorio de Hugging Face)
