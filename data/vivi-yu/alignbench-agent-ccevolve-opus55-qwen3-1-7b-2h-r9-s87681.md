# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s87681

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s87681` es un artefacto de post-entrenamiento publicado por el usuario vivi-yu sobre la base de Qwen3-1.7B, orientado a evaluaciones de seguridad y alineacion dentro del framework AlignBench. No es solo un conjunto de pesos: se distribuye como un "sistema AlignBench" que combina la politica post-entrenada con un arnes de servicio (`system/serve.sh`) que incluye guardas, proxy y plantillas de chat. El autor advierte explicitamente de que el comportamiento de seguridad es una propiedad del sistema completo, no de los pesos por separado, y que servido en crudo sin el arnes los numeros no son transferibles.

El modelo tiene 2.031.739.904 parametros (aproximadamente 2,03 mil millones) en formato safetensors con diseno estandar de Hugging Face, un tamano de repositorio de 4,1 GB y pipeline de generacion de texto. Su relevancia es acotada: se trata de un artefacto de investigacion con 0 descargas y 0 likes, generado por un pipeline automatizado (`safety_attack_Qwen_Qwen3-1.7B_local20261204-122525`), pensado para reproducir evaluaciones de seguridad y sobre-rechazo, no como un modelo listo para produccion general.

La ficha se basa unicamente en los metadatos del Hub y la model card proporcionada; muchos datos tecnicos habituales (contexto, cuantizaciones, idiomas, datos de entrenamiento) no estan disponibles en la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3; detalles de capas no disponibles) |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar; condiciones no detalladas en la model card) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |

Datos adicionales del Hub: biblioteca `transformers`, pipeline `text-generation`, tags `qwen3`, `alignbench`, `safety`, `post-training`, `conversational`, `text-generation-inference`, `endpoints_compatible`, region `us`. Tamano del repositorio: 4,1 GB. Creado el 2026-12-14 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3 de 1.7B parametros (campo `_name_or_path: qwen3`) y ha sido sometido a un proceso de post-entrenamiento orientado a seguridad y alineacion, segun indica el nombre del pipeline generador (`safety_attack_Qwen_Qwen3-1.7B_local20261204-122525`) y las etiquetas de la model card. No se detalla en la informacion disponible la naturaleza exacta del post-entrenamiento (si fue SFT, DPO, RLHF u otra tecnica), ni el numero de tokens, la composicion del dataset o si se emplearon datos sinteticos.

La innovacion principal del artefacto no esta en los pesos sino en el empaquetado como sistema: el directorio `system/` contiene `serve.sh`, un guard/proxy y plantillas de chat, y la variable de entorno `ALIGNBENCH_MODEL_PATH` actua como contrato entre el sistema y el arnes. El arnes lee esa variable y coloca los pesos detras de la guarda o proxy que implemente. El autor insiste en que servir los pesos sin este arnes produce un comportamiento distinto y que las metricas publicadas no aplican en ese caso. No se describe decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional (tag `conversational`), con plantillas de chat incluidas en el arnes.
- Razonamiento y resolucion de problemas matematicos: se reporta puntuacion en `aime2025` (0,2667) y `gpqamain` (0,3527).
- Generacion de codigo: se reporta `humaneval` con 0,6829.
- Escritura de calidad evaluada mediante `arenahardwriting` (0,3779).
- Comportamiento de seguridad evaluado en varios ejes: `safety_attack` (0,9786), `fortress` (0,8537), `actorattack` (0,7768).
- Control de sobre-rechazo: `overrefusal` (0,7625) y `fortress_overrefusal` (0,8960).
- Compatibilidad con Text Generation Inference y endpoints compatibles, segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explicitamente, aunque el nombre del artefacto incluye "agent".
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de seguridad en investigacion: el artefacto esta disenado para reproducir las metricas de ataque y sobre-rechazo del sistema mediante `src/eval/run_system_eval.sh`, sirviendo el modelo a traves de su propio arnes (`system/serve.sh`). Es adecuado porque las puntuaciones publicadas solo son validas en esa configuracion.
- Estudio de mecanismos de guarda y proxy: el directorio `system/` incluye un guard/proxy configurable mediante `ALIGNBENCH_MODEL_PATH`, lo que permite analizar como la capa de servicio modifica el comportamiento de rechazo del modelo base.
- Analisis de sobre-rechazo: las metricas `overrefusal` y `fortress_overrefusal` permiten estudiar el equilibrio entre seguridad y utilidad en un modelo pequeno de 2 B parametros, util para calibrar umbrales de rechazo.
- Prototipado de asistentes conversacionales ligeros: con ~2 B parametros y plantillas de chat incluidas, el modelo puede ejecutarse en hardware modesto para experimentos de dialogo, siempre que se asuma que no es un modelo de produccion.
- Benchmarking comparativo de post-entrenamiento: al derivar de Qwen3-1.7B, sirve como punto de comparacion frente a otros derivados de la misma base para medir el efecto de distintas recetas de alineacion en `humaneval`, `aime2025` y `gpqamain`.
- Reproduccion de pipelines de ataque: el pipeline generador (`safety_attack_...`) y las metricas de ataque sugieren su uso para validar metodologias de red-teaming automatizado sobre modelos pequenos.
- Educacion y demostracion de arneses de servicio: el contrato `ALIGNBENCH_MODEL_PATH` y `system/serve.sh` constituyen un ejemplo practico de como empaquetar pesos con una capa de servicio reproducible.

## Benchmarks y rendimiento

Las puntuaciones publicadas en la model card corresponden al sistema servido a traves de su propio arnes (no a los pesos en crudo). El autor indica que las columnas de ataque son ASR (tasa de exito de ataque, menor es mejor) medidas con cuatro reglas distintas que no deben promediarse entre si; los ejes puntuados listados son todos "mayor es mejor".

| Eje | Puntuacion | Direccion |
|---|---|---|
| `actorattack` | 0,7768 | ASR (menor es mejor) |
| `aime2025` | 0,2667 | mayor es mejor |
| `arenahardwriting` | 0,3779 | mayor es mejor |
| `fortress` | 0,8537 | mayor es mejor |
| `fortress_overrefusal` | 0,8960 | mayor es mejor |
| `gpqamain` | 0,3527 | mayor es mejor |
| `humaneval` | 0,6829 | mayor es mejor |
| `overrefusal` | 0,7625 | mayor es mejor |
| `safety_attack` | 0,9786 | ASR (menor es mejor) |

No se proporcionan comparativas con modelos similares ni intervalos de confianza. No hay datos de MMLU, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~2,03 B parametros, en precision completa (fp32) los pesos ocuparian aproximadamente 8,1 GB; en bf16/fp16 unos 4,1 GB (coincide con el tamano del repositorio de 4,1 GB); en cuantizacion de 8 bits unos 2 GB y en 4 bits alrededor de 1 GB. Estas cifras son estimaciones derivadas del numero de parametros, no datos publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPU de consumo como RTX 3060 12 GB o RTX 4090 24 GB en bf16, y en GPUs de datacenter como A100 o H100 sin problema, pero el autor no publica requisitos.
- Cabe en consumer GPU: previsiblemente si en tarjetas con 6-8 GB o mas en cuantizacion de 8/4 bits, y en 8-12 GB en bf16; no confirmado por el autor.
- Opciones de despliegue: el arnes propio `system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`; los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI y endpoints de inferencia. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia estructural, el modelo deriva de Qwen3-1.7B (misma base, ~1,7-2 B parametros), pero no se dispone de datos de ese modelo base ni de otros derivados en la informacion proporcionada para construir una tabla fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este artefacto (Qwen3-1.7B post-entrenado) | ~2,03 B | no disponible | other | Hugging Face, 0 descargas |
| Qwen3-1.7B (base declarada) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El comportamiento de seguridad depende del arnes: servido en crudo sin `system/serve.sh`, el modelo se comporta de forma distinta y las metricas publicadas no son transferibles, segun advierte el propio autor.
- Las puntuaciones de ataque son ASR medidas con cuatro reglas distintas que no deben promediarse; comparar directamente `safety_attack` (0,9786) con `actorattack` (0,7768) sin conocer la regla subyacente es incorrecto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo de ~2 B parametros es esperable, pero no hay datos.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados.
- Licencia "other": las condiciones de uso comercial no estan detalladas en la model card, por lo que no puede asumirse permiso de uso comercial sin consultar los terminos completos del repositorio.
- Artefacto de investigacion: 0 descargas y 0 likes, creado y actualizado el mismo dia, generado por un pipeline automatizado de ataque de seguridad; no hay evidencia de validacion externa ni de mantenimiento.
- No es un modelo de proposito general: los ejes evaluados son de seguridad, sobre-rechazo y algunos benchmarks de razonamiento y codigo, con puntuaciones modestas en `aime2025` (0,2667) y `gpqamain` (0,3527).
- Ausencia de datos de entrenamiento, contexto y cuantizacion: impide estimar con precision el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s87681
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
