# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 es un adaptador de bucle (looped adapter) publicado por WaveCut para el modelo DeepSeek-V4.1-Flash, empaquetado en formato `.ninfer` y destinado exclusivamente a NInfer-all, un fork del motor de inferencia NInfer mantenido por el mismo autor. El adaptador no contiene pesos base ni tokenizador: son 488 tensores en FP32 (unos 35,4 millones de parámetros por checkpoint, 141.725.696 bytes por fichero) que se acoplan en tiempo de arranque mediante la opción `--loop-adapter`.

Su función es convertir un transformer MoE estándar en un transformer con profundidad recurrente: los bloques 24 a 35 se ejecutan dos veces por token, de modo que la segunda pasada reentra en el núcleo desde el estado que dejó la primera, a través de una entrada sobre cada uno de los cuatro flujos de hiperconexión, y añade actualizaciones de rango 16 a las proyecciones query, key/value y output de la atención, así como al experto compartido, tanto en el núcleo como en los bloques 36 a 39. Es relevante porque permite obtener ganancias de razonamiento con un coste de parámetros mínimo (0,3 GB de repositorio) sobre un modelo base ya cuantizado, sin necesidad de reentrenar los pesos principales.

El repositorio incluye dos checkpoints: `r5a-000250`, elección del autor para su receta de 1,75 bits (dos pasadas, LoopCD 0,3), y `r5a-000300`, elección para pesos en precisión completa (dos pasadas, sin LoopCD). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de transformer con profundidad recurrente (looped transformer) sobre base MoE DeepSeek-V4.1-Flash |
| Parametros totales | 35,4 M por checkpoint (488 tensores en FP32); no incluye pesos base |
| Parametros activos | No disponible (depende del modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos del adaptador en FP32; el modelo base se distribuye en IQ1_M e IQ2_XXS (GGUF de ISTA-DASLab) y tabla Engram en IQ4_NL |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all), 141.725.696 bytes por fichero |

## Arquitectura y entrenamiento

El adaptador implementa profundidad recurrente sobre los bloques 24-35 del modelo base: cada token atraviesa ese tramo dos veces, con la segunda pasada condicionada por el estado residual de la primera. La inyección se realiza mediante una entrada adicional sobre cada uno de los cuatro flujos de hiperconexión del modelo y mediante actualizaciones de bajo rango (rank-16) en las proyecciones de atención (query, key/value, output) y en el experto compartido, aplicadas tanto en el núcleo recurrente como en los bloques 36-39. Los expertos enrutados no se modifican, lo que permite que el adaptador funcione también sobre builds con expertos podados como la variante Coder.

El entrenamiento se realizó sobre el modelo base `sliderforthewin/Looped-DeepSeek-V4.1-Flash` y `deepseek-ai/DeepSeek-V4.1-Flash-1017`. La model card menciona dos checkpoints con configuraciones distintas de LoopCD (0,3 en `r5a-000250`, desactivado en `r5a-000300`), pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Tampoco se especifica la innovación de decodificación especulativa más allá de la mención al drafter STQ DSpark presente en los artefactos base.

## Capacidades

- Razonamiento mejorado mediante profundidad recurrente: los bloques 24-35 se ejecutan dos veces por token, lo que incrementa la capacidad de cómputo efectivo sin añadir parámetros al modelo base.
- Generación de texto y razonamiento multi-paso heredados del modelo base DeepSeek-V4.1-Flash.
- Soporte de tool calling y function calling: heredado del modelo base; la model card menciona que el servidor NInfer-all responde a peticiones con formato OpenAI y Anthropic.
- Capacidades de agente: el incremento de profundidad recurrente está orientado a tareas de razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base, no documentadas aquí).
- Compatibilidad con builds de expertos podados (variante Coder IQ2_XXS) y con el drafter STQ DSpark y la torre de visión presentes en los artefactos base.
- Modo de dos pasadas configurable (dos pasadas por defecto; LoopCD 0,3 o desactivado según checkpoint).

## Casos de uso

- Razonamiento matemático y de código en producción: el adaptador añade una segunda pasada sobre los bloques 24-35, lo que permite resolver problemas de varios pasos con el mismo presupuesto de memoria que el modelo base cuantizado a IQ1_M o IQ2_XXS.
- Despliegue en hardware con VRAM limitada: al ser un adaptador de 0,13 GiB sobre un modelo base ya cuantizado, se puede activar o desactivar con `--loop-adapter` sin cambiar el artefacto base, útil para entornos donde no cabe un modelo de mayor tamaño.
- Evaluación comparativa de profundidad recurrente: investigadores que quieran medir el efecto de una segunda pasada sobre los bloques 24-35 frente al modelo base sin adaptador, usando los dos checkpoints publicados (con y sin LoopCD).
- Pipelines de agentes con tool calling: el servidor NInfer-all expone API compatible con OpenAI y Anthropic, por lo que el modelo adaptado se integra en orquestadores de agentes existentes sin cambios en el cliente.
- Generación de código asistida: la variante Coder IQ2_XXS con expertos podados acepta el adaptador, lo que permite usar profundidad recurrente en tareas de programación con un presupuesto de memoria reducido.
- Investigación sobre transformers recurrentes: el adaptador sirve como referencia reproducible de cómo inyectar actualizaciones de rango 16 en las proyecciones de atención y en el experto compartido de un MoE.
- Servicio local con residencia de expertos en host: con `--expert-residency host` los expertos enrutados viven en memoria de host con caché en GPU, lo que permite servir el modelo en equipos con VRAM moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,13 GiB en FP32 y el modelo base se distribuye en IQ1_M e IQ2_XXS, por lo que el consumo dominante depende del artefacto base elegido.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; la opción `--expert-residency host` sugiere que el diseño contempla equipos con VRAM limitada manteniendo los expertos enrutados en memoria de host.
- Opciones de despliegue: NInfer-all (fork de NInfer, versión `2026-12-03.1` o superior), binario `ninfer-serve` desde releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar y versiones anteriores no leen los overlays.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 | 35,4 M (adaptador) | No disponible | MIT | Hugging Face, solo NInfer-all |
| Looped-DeepSeek-V4.1-Flash (sliderforthewin) | No disponible | No disponible | No disponible | Hugging Face, base del adaptador |
| DeepSeek-V4.1-Flash-1017 (deepseek-ai) | No disponible | No disponible | No disponible | Hugging Face, modelo base |
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all (WaveCut) | No disponible | No disponible | No disponible | Hugging Face, artefacto base cuantizado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el artefacto solo funciona con el fork `iamwavecut/ninfer-all` en versión `2026-12-03.1` o superior; NInfer estándar y releases anteriores no leen los overlays.
- No es un modelo autónomo: no contiene pesos base ni tokenizador; requiere descargar un artefacto base (IQ1_M o IQ2_XXS) y la tabla Engram IQ4_NL.
- Solo lee filas IQ4_NL para la tabla Engram; otros formatos de fila no son compatibles con NInfer-all para este modelo.
- El adaptador no modifica los expertos enrutados, por lo que las mejoras de razonamiento dependen del modelo base y de la configuración de dos pasadas.
- Sesgos conocidos: no disponibles en la información proporcionada (heredados del modelo base).
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: MIT para el adaptador; las condiciones del modelo base DeepSeek-V4.1-Flash deben verificarse por separado.
- Caveat de producción: el autor indica que paga las GPU de NInfer-all de su bolsillo y busca patrocinadores, lo que puede afectar a la sostenibilidad del proyecto.
- Los checkpoints `r5a-000250` y `r5a-000300` tienen configuraciones distintas (LoopCD 0,3 frente a sin LoopCD); elegir el incorrecto para la receta de cuantización puede degradar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3
- Modelo base (looped): https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Modelo base (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación de Looped DeepSeek-V4.1: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-deepseek-v41
- Artefacto base IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Artefacto base Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Contacto del autor: https://selit.ski/#contact
