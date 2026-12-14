# Ziyeeee/NativeMEM

## Resumen

NativeMEM es una política vision-language-action (VLA) para robótica que incorpora memoria visual a largo plazo actualizada en tiempo real. Lo desarrolla el equipo de OpenDriveLab (publicado bajo el identificador Ziyeeee en Hugging Face) y se construye sobre la arquitectura pi0.5, un modelo VLA preentrenado. El problema que resuelve es la ausencia de memoria persistente en las políticas VLA convencionales: NativeMEM comprime cada observación histórica de una vista en un único token nativo de memoria mediante su esquema Native Memory Compression, reutilizando el propio codificador visual del VLA, y añade esos tokens a la secuencia de entrada original.

El modelo se distribuye en dos etapas: un tokenizador de memoria preentrenado (etapa 1) y políticas NativeMEM específicas por tarea (etapa 2). El repositorio ocupa 226,1 GB, lo que refleja el tamaño de los pesos de una política VLA de gran escala más los checkpoints por tarea. Es relevante para investigación en manipulación robótica con dependencia de contexto temporal largo, donde el agente necesita recordar observaciones pasadas para completar tareas de varios pasos.

La ficha se basa únicamente en la model card y los metadatos disponibles; no se han publicado detalles de arquitectura interna, número de parámetros ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 con compresión de memoria nativa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (checkpoints con directorios `params` y `assets`; extensión concreta no indicada) |

## Arquitectura y entrenamiento

NativeMEM parte de una política VLA preentrenada (pi0.5) y le añade un mecanismo de memoria visual a largo plazo. La innovación principal es el esquema Native Memory Compression: en lugar de introducir un módulo de memoria externo, reutiliza el codificador visual del propio VLA para comprimir cada observación histórica de una vista en un solo token de memoria nativo. Estos tokens se concatenan a la secuencia de entrada original del VLA, de modo que el modelo atiende conjuntamente a la observación actual y al historial comprimido.

El entrenamiento se organiza en dos etapas. La etapa 1 entrena un tokenizador de memoria (checkpoint `checkpoints/mem_tokenizer_pretrain/pretrain/49999/params`). La etapa 2 entrena políticas NativeMEM específicas por tarea sobre el VLA preentrenado (checkpoints `checkpoints/nativemem_pi05/<task>/19999`), cada una con sus estadísticas de normalización en `assets`, que se recargan en evaluación. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control robótico mediante políticas vision-language-action: genera acciones a partir de observaciones visuales e instrucciones.
- Memoria visual a largo plazo actualizada en tiempo real, con compresión de cada frame-vista histórica en un token nativo.
- Razonamiento multi-paso dependiente de contexto temporal: la memoria permite condicionar la acción en observaciones pasadas.
- Procesamiento de entradas multimodales (visión y lenguaje) heredado de la base pi0.5.
- Checkpoints específicos por tarea para despliegue en escenarios concretos de manipulación.
- Soporte de tool calling, agentes de texto, audio o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Manipulación robótica de varios pasos: el modelo mantiene tokens de memoria de observaciones previas, lo que permite recordar la posición de objetos ya movidos y evitar repetir acciones en secuencias largas.
- Tareas con oclusión temporal: cuando un objeto desaparece de la vista actual, la memoria comprimida permite al agente inferir su ubicación a partir de frames anteriores.
- Ensamblaje y apilado: la política puede condicionar cada acción en el historial de la escena para mantener la coherencia geométrica durante el apilado de piezas.
- Investigación en VLA con memoria: el tokenizador de memoria preentrenado (etapa 1) sirve como componente reutilizable para experimentos que requieran compresión de historial visual en políticas VLA.
- Evaluación comparativa de políticas con y sin memoria: los checkpoints por tarea permiten medir el efecto de la memoria nativa frente a la base pi0.5 en el mismo entorno.
- Despliegue en entornos de laboratorio con cámaras fijas: el esquema de un token por frame-vista reduce el coste de secuencia frente a almacenar observaciones completas, lo que facilita el uso en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de 226,1 GB sugiere pesos de gran tamaño, pero no se indican requisitos de memoria.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del repositorio, es previsible que requiera GPUs de centro de datos (A100, H100), aunque no se confirma.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica descarga mediante `hf download` y uso con el repositorio de código OpenDriveLab/NativeMEM; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NativeMEM | no disponible | no disponible | Sí (compresión nativa por frame-vista) | Apache 2.0 | Hugging Face + GitHub |
| pi0.5 (base) | no disponible | no disponible | No indicada | no disponible | no disponible |
| Políticas VLA genéricas (p. ej. RT-2, OpenVLA) | no disponible | no disponible | No indicada | no disponible | no disponible |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de robustez.
- Riesgo de alucinación: no evaluado en la información disponible; en políticas VLA, errores de percepción pueden traducirse en acciones incorrectas.
- Idiomas soportados: no disponibles; la interfaz de lenguaje depende de la base pi0.5, no documentada aquí.
- Longitud de contexto y límites de memoria: no disponibles; el número máximo de tokens de memoria que admite el modelo no se especifica.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni documentación de seguridad para despliegue físico.
- Los checkpoints son específicos por tarea; no se indica un checkpoint generalista listo para producción.
- El repositorio de 226,1 GB implica costes de almacenamiento y descarga considerables.
- No se han publicado resultados de benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Ziyeeee/NativeMEM
- Paper: https://arxiv.org/abs/2607.06678
- Código: https://github.com/OpenDriveLab/NativeMEM
- Página del proyecto: https://opendrivelab.com/NativeMEM
