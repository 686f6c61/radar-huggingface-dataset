# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 es un adaptador en formato propietario `ninfer` desarrollado por WaveCut que convierte el modelo base DeepSeek-V4.1-Flash-1017 en una variante de "loop transformer" con profundidad recurrente. El adaptador se aplica como overlay en tiempo de arranque mediante la opción `--loop-adapter` del motor NInfer-all, y provoca que los bloques 24 a 35 del modelo base se ejecuten dos veces por token, reinyectando información de la primera pasada.

El adaptador contiene 31,5 millones de parámetros en FP32 (126.009.344 bytes, 0,12 GiB) distribuidos en 428 tensores: una entrada sobre cada uno de los cuatro streams de hiperconexión, actualizaciones de rango 16 para las proyecciones query, key/value y output de la atención, y para el experto compartido, en el núcleo y en los bloques 36 y 37. No modifica ningún experto enrutado del modelo MoE base, lo que permite reutilizarlo sobre builds con expertos podados.

Es relevante ahora porque demuestra una aproximación de bajo coste (0,12 GiB adicionales) para mejorar el razonamiento y reducir la longitud de las cadenas de razonamiento sobre un modelo MoE de gran escala, sin reentrenar pesos completos. No obstante, el adaptador depende estrictamente de NInfer-all (versión 2026-12-17.1 o superior) y de los artefactos cuantizados GSQ-RCO para DeepSeek-V4.1-Flash-1017.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter sobre modelo base MoE (DeepSeek-V4.1-Flash-1017) con loop transformer de profundidad recurrente |
| Parametros totales | 31,5 M en el adaptador (FP32); el modelo base no disponible en la informacion proporcionada |
| Parametros activos | No disponible (el adaptador no introduce expertos enrutados) |
| Longitud de contexto | No disponible (heredada del modelo base; los benchmarks mencionan evaluaciones hasta 64K tokens) |
| Tipos de cuantizacion | Adaptador almacenado en FP32; los artefactos base compatibles son GSQ-RCO IQ1_M e IQ2_XXS, y tabla Engram en IQ4_NL |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Formato propietario `.ninfer` (126.009.344 bytes; SHA-256 5a87fcb15b41869b28ad7fb54774c2c84c2b4b8ac7ecdc8122eb82b86fa37d50) |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre la arquitectura MoE del modelo base. En concreto, al activarse con `--loop-adapter`, los bloques 24 a 35 se ejecutan dos veces por token: la segunda pasada reentra en el núcleo desde el estado que dejó la primera, mediante una entrada sobre cada uno de los cuatro streams de hiperconexión del modelo. El adaptador añade actualizaciones de bajo rango (rank 16) a las proyecciones query, key/value y output de la atención, así como al experto compartido, tanto en el núcleo (bloques 24-35) como en los bloques 36 y 37. Los bloques 38 y 39 permanecen inalterados respecto al modelo base.

El adaptador proviene del checkpoint `v41-000060` del proyecto Looped DeepSeek-V4.1-Flash de Jason Titus, convertido a formato NInfer-all con 428 tensores en FP32 tal como se publicaron. El repositorio no contiene pesos base ni tokenizador. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO. La innovación principal es el mecanismo LoopCD (loop curriculum/decay con parámetro omega), que permite configurar el número de pasadas: en configuración por defecto se usan dos pasadas sin LoopCD para velocidad, chat, agentes y borradores DSpark; con `--loop-passes 3 --loop-cd-omega 0.3` se recomienda para problemas de código con razonamiento largo.

## Capacidades

- Razonamiento multi-paso con profundidad recurrente configurable (dos pasadas por defecto, tres con LoopCD 0,3).
- Generación de código, orientada explícitamente a problemas de programación competitiva y razonamiento largo (evaluado en LiveCodeBench v6).
- Compatible con el modo chat y agentes del motor NInfer-all.
- Integración con borradores DSpark (decodificación especulativa del stack del autor).
- Hereda las capacidades del modelo base DeepSeek-V4.1-Flash-1017, incluyendo la torre de visión presente en los artefactos base (GSQ-RCO IQ1_M y Coder IQ2_XXS).
- Soporte multilingüe no disponible en la información proporcionada.
- Compatible con artefactos cuantizados a muy baja precisión (IQ1_M, IQ2_XXS) y con builds con expertos podados para código (Coder IQ2_XXS).

## Casos de uso

- Resolución de problemas de programación competitiva con razonamiento extenso: usando `--loop-passes 3 --loop-cd-omega 0.3` el adaptador reduce la longitud media de la respuesta con razonamiento de 18.121 a 14.014 tokens mientras mantiene o mejora la tasa de acierto (según datos del autor en LiveCodeBench v6, 48 vs. 47 problemas resueltos sobre 53).
- Chat y agentes en producción: con la configuración por defecto de dos pasadas el adaptador está pensado para velocidad y tareas interactivas, reduciendo la longitud de las cadenas de razonamiento (de 18.121 a 14.350 tokens de media en las mediciones del autor).
- Despliegue en entornos con presupuesto de memoria ajustado: el adaptador añade solo 0,12 GiB sobre artefactos cuantizados IQ1_M e IQ2_XXS, permitiendo ejecutar modelos MoE grandes en hardware limitado.
- Generación asistida con decodificación especulativa: combinado con los borradores DSpark del stack NInfer-all para acelerar la inferencia en cargas donde la latencia importa.
- Pipeline de asistencia a código con expertos podados: el adaptador modifica únicamente el experto compartido y las proyecciones de atención, por lo que es compatible con el build Coder IQ2_XXS con expertos enrutados podados.
- Investigación en arquitecturas recurrentes y loop transformers: permite experimentar con profundidad recurrente sobre un MoE de gran escala sin reentrenar los pesos base, variando número de pasadas y parámetro omega.
- Evaluaciones de razonamiento en ventanas largas: los benchmarks del release del autor cubren problemas de hasta 64K tokens, lo que lo hace adecuado para tareas de razonamiento con contexto extenso.
- Razonamiento multimodal heredado: los artefactos base incluyen la torre de visión, por lo que el modelo combinado puede ejecutar tareas de visión si el motor y el artefacto base lo habilitan.

## Benchmarks y rendimiento

Datos del autor sobre 53 problemas de LiveCodeBench v6 (cada uno de hasta 64K tokens, pesos de precisión completa del release en vLLM, no sobre artefactos cuantizados de NInfer):

| Configuracion | Problemas resueltos (de 53) | Longitud media de respuesta con razonamiento (tokens) |
|---|---|---|
| Modelo base (1 pasada) | 47 | 18.121 |
| 2 pasadas, sin LoopCD | 46 | 14.350 |
| 3 pasadas con LoopCD omega 0,3 | 48 | 14.014 |

No se midió la calidad de respuesta sobre los artefactos cuantizados de NInfer.

## Requisitos de hardware

- VRAM del adaptador: 126.009.344 bytes (0,12 GiB) en FP32; se suma a la memoria del artefacto base (no disponible).
- El modelo base es un MoE DeepSeek-V4.1-Flash cuantizado a IQ1_M o IQ2_XXS, pensado para ejecutarse en memoria limitada; no se especifica VRAM total en la información proporcionada.
- GPU recomendadas: no disponibles.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-17.1 o superior, con builds para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No hay soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El motor soporta además borradores DSpark para decodificación especulativa.
- No se indica compatibilidad con GPU de consumo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LCB v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 | 31,5 M (adaptador) | No disponible (hasta 64K en evaluaciones) | 46-48/53 (según pasadas) | MIT | NInfer-all únicamente |
| Looped-DeepSeek-V4.1-Flash (release del autor) | No disponible | No disponible | 46-48/53 | No disponible | Release completo en HF, pesos de precisión completa |
| Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all | No disponible | No disponible | No disponible | No disponible | NInfer-all, para base 1214 |
| Overlays obsoletos r5a-000300 y r5a-000250 | No disponible | No disponible | No disponible | MIT | Presentes en el mismo repositorio, desaconsejados por el autor |

No hay comparación directa con otros modelos de código en igualdad de condiciones en la información disponible.

## Limitaciones y advertencias

- El adaptador solo funciona con NInfer-all 2026-12-17.1 o posterior; no es portable a otros motores.
- No contiene pesos base ni tokenizador: debe combinarse con un artefacto DeepSeek-V4.1-Flash-1017 compatible (GSQ-RCO IQ1_M o Coder IQ2_XXS) y la tabla Engram en IQ4_NL.
- Los benchmarks publicados (47/46/48 sobre 53 en LCB v6) se obtuvieron con pesos de precisión completa en vLLM, no sobre los artefactos cuantizados de NInfer; la calidad sobre cuantización no está medida.
- Aunque la licencia del adaptador es MIT, los pesos del modelo base (DeepSeek-V4.1-Flash) y los artefactos cuantizados de terceros (ISTA-DASLab) tienen sus propias condiciones que deben verificarse para uso comercial.
- Los overlays obsoletos `r5a-000300` y `r5a-000250` permanecen en el repositorio por compatibilidad con comandos antiguos, pero el autor desaconseja su uso porque en pesos de baja precisión el razonamiento a veces no termina.
- Debe indicarse explícitamente el nombre del fichero en `--loop-adapter` cuando hay varios overlays en el directorio.
- Riesgo de alucinación y sesgos no disponibles en la información proporcionada.
- La configuración de tres pasadas reduce el acierto respecto a dos pasadas sin LoopCD (46 vs. 48 problemas resueltos según la configuración), por lo que el número de pasadas debe ajustarse por caso de uso.
- El proyecto depende de financiación privada según el autor (sponsorship), lo que supone un riesgo de mantenimiento a largo plazo del motor NInfer-all.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3
- Repositorio de NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación de Looped DeepSeek-V4.1: https://iamwavecut.github.io/ninfer-all/docs/looped-deepseek.html
- Release original de Looped DeepSeek-V4.1-Flash (Jason Titus): https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Adaptadores para DeepSeek-V4.1-Flash-1214: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all
- Artefacto base GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Artefacto base GSQ-RCO Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Contacto para patrocinio: https://selit.ski/#contact
