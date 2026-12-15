# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all

## Resumen
Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all es un adaptador LoRA-like para modelos DeepSeek-V4.1-Flash, publicado por el usuario WaveCut. No es un modelo completo, sino un artefacto de 0,3 GB que contiene dos checkpoints en FP32 (141.725.696 bytes cada uno) que modifican el comportamiento de los bloques 24-35 de un transformer MoE recurrente: el adaptador hace que esos bloques se ejecuten dos veces por token mediante un mecanismo de "recurrent depth" o looped transformer.

El adaptador está pensado exclusivamente para NInfer-all, un fork de NInfer mantenido por el propio autor (iamwavecut/ninfer-all), y no funciona con NInfer estándar ni con versiones anteriores a 2026-12-03.1. Los checkpoints provienen del trabajo de Jason Titus titulado Looped DeepSeek-V4.1-Flash y añaden actualizaciones de rango 16 a las proyecciones query, key/value y output de la atención, así como al experto compartido, tanto en el núcleo como en los bloques 36-39.

La relevancia de este artefacto es acotada: sirve para investigadores que quieran experimentar con arquitecturas recurrentes en profundidad sobre DeepSeek-V4.1-Flash cuantizado (IQ1_M o IQ2_XXS) usando el runtime NInfer-all. Su licencia MIT permite uso comercial, pero las dependencias de software y los modelos base condicionan su aplicabilidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador para transformer MoE recurrente (looped transformer) sobre DeepSeek-V4.1-Flash |
| Parametros totales | 35,4 M por checkpoint (FP32); 488 tensores por archivo |
| Parametros activos | No aplica (es un adaptador, no un MoE completo) |
| Longitud de contexto | No disponible (depende del modelo base DeepSeek-V4.1-Flash) |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; los modelos base compatibles son IQ1_M e IQ2_XXS |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | .ninfer (formato propietario de NInfer-all), 141.725.696 bytes por checkpoint |

## Arquitectura y entrenamiento
El adaptador implementa un mecanismo de "recurrent depth" sobre los bloques 24-35 del modelo base: en cada token, esos bloques se ejecutan dos veces, de modo que la segunda pasada reentra en el núcleo desde el estado que dejó la primera. La reentrada se realiza mediante una entrada sobre cada uno de los cuatro flujos de hyper-connection del modelo, y añade actualizaciones de rango 16 a las proyecciones query, key/value y output de la atención, así como al experto compartido, tanto en el núcleo como en los bloques 36-39.

El entrenamiento del adaptador se realizó sobre DeepSeek-V4.1-Flash-1017 y su variante Looped-DeepSeek-V4.1-Flash. El repositorio incluye dos checkpoints: `r5a-000250` (opción por defecto para la receta de 1,75 bits, con dos pasadas y LoopCD 0,3) y `r5a-000300` (opción por defecto para pesos en precisión completa, con dos pasadas y sin LoopCD). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento: hereda las capacidades del modelo base DeepSeek-V4.1-Flash, aunque el adaptador no las amplía por sí mismo.
- Ejecución recurrente en profundidad: permite que los bloques 24-35 se ejecuten dos veces por token, lo que puede mejorar el razonamiento en tareas que se benefician de más cómputo por token.
- Compatibilidad con modelos base cuantizados: funciona sobre builds IQ1_M e IQ2_XXS de DeepSeek-V4.1-Flash-1017.
- Soporte de tool calling y agentes: no disponible en la información proporcionada; depende del modelo base.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no se mencionan vision, audio ni modo thinking en la información del adaptador.

## Casos de uso
- Investigación en arquitecturas recurrentes en profundidad: el adaptador permite experimentar con looped transformers sobre un modelo MoE grande sin necesidad de reentrenar desde cero, usando NInfer-all y los modelos base cuantizados.
- Evaluación comparativa de recetas de cuantización: al ofrecer dos checkpoints (uno para IQ1_M con LoopCD y otro para precisión completa), permite comparar el impacto del adaptador en distintas configuraciones de pesos.
- Pruebas de razonamiento con cómputo extra por token: en escenarios donde el modelo base se queda corto en tareas de razonamiento multi-paso, la segunda pasada por los bloques 24-35 puede aportar capacidad adicional sin cambiar el modelo base.
- Desarrollo de pipelines de inferencia con NInfer-all: sirve como caso de prueba para validar la integración de `--loop-adapter` en despliegues con `ninfer-serve` y las APIs compatibles con OpenAI y Anthropic.
- Experimentación con modelos de código: el adaptador es compatible con la build Coder IQ2_XXS (expertos podados), por lo que puede probarse en tareas de generación de código con ese modelo base.
- Benchmarking de latencia y throughput en configuraciones con expertos en host: al usar `--expert-residency host`, permite medir el coste de la doble pasada frente a la residencia en GPU o disco.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para el adaptador en sí (0,13 GiB por checkpoint en FP32); la VRAM real depende del modelo base DeepSeek-V4.1-Flash y de su cuantización (IQ1_M o IQ2_XXS).
- GPU recomendadas: no disponibles en la información proporcionada; el autor menciona que paga alquileres de GPU para NInfer-all, pero no especifica modelos concretos.
- Cabe en consumer GPU: no disponible; depende del modelo base y de la configuración de residencia de expertos.
- Opciones de despliegue: NInfer-all (release build o imagen Docker `ghcr.io/iamwavecut/ninfer-all` desde 2026-12-03.1), mediante `ninfer-serve` con `--loop-adapter` y `--expert-residency host` o `disk`. No es compatible con NInfer estándar ni con versiones anteriores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. El adaptador es un artefacto específico para NInfer-all y no existen alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias
- Dependencia exclusiva de NInfer-all: el artefacto no funciona con NInfer estándar ni con versiones anteriores a 2026-12-03.1; requiere el fork `iamwavecut/ninfer-all`.
- No es un modelo completo: no incluye pesos base ni tokenizador; necesita un modelo base DeepSeek-V4.1-Flash-1017 en formato compatible (IQ1_M o IQ2_XXS) y la tabla Engram IQ4_NL.
- Requiere la tabla Engram: ambos modelos base leen la tabla Engram IQ4_NL, que es el único formato de fila que NInfer-all lee para este modelo.
- Sesgos conocidos: no disponibles; hereda los del modelo base.
- Riesgo de alucinación: no disponible; hereda el del modelo base.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: el adaptador tiene licencia MIT, pero el uso comercial está condicionado por las licencias de los modelos base y de NInfer-all.
- Caveat para producción: el autor indica que paga los alquileres de GPU de su bolsillo y busca patrocinadores a largo plazo, lo que puede afectar a la sostenibilidad del proyecto.
- Advertencia de compatibilidad: el repositorio contiene dos archivos `.ninfer`, por lo que `--loop-adapter` debe nombrar uno tras dos puntos.

## Enlaces
- Hugging Face: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all
- Modelo base Looped DeepSeek-V4.1-Flash: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Modelo base DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentación de Looped DeepSeek-V4.1: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-deepseek-v41
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Modelo base GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer.all
- Modelo base GSQ-RCO Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer.all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer.all
- Contacto del autor para patrocinio: https://selit.ski/#contact
