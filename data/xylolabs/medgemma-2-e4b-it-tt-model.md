# Xylolabs/medgemma-2-E4B-it-tt-model

## Resumen

`medgemma-2-E4B-it-tt-model` es un bundle de despliegue publicado por Xylolabs que empaqueta el modelo `google/medgemma-2-E4B-it` en formato `bfp8-packed` para ejecutarse en aceleradores Tenstorrent Blackhole (tarjeta P150, plataforma QuietBox 2). No es un modelo nuevo: es un artefacto de inferencia que permite servir chat de texto del modelo médico de Google sobre un único chip Blackhole mediante el gestor `tt-model-manager`.

El interés del paquete reside en la portabilidad: traslada un modelo de la familia Gemma 4 orientado a dominio sanitario (el sufijo E4B indica una variante eficiente de 4B) a un stack de hardware alternativo a GPU, con cuantización en bloque `bfp8` gestionada mediante GPTQ propio de Xylolabs. El bundle apunta a los pesos reales alojados en el repositorio `Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix`, en la ruta `bfp8-packed/`.

La relevancia es acotada pero clara: sirve como ejemplo de cómo llevar un modelo médico con licencia restringida a hardware de inferencia de bajo consumo, y como referencia para quien necesite desplegar modelos sobre Blackhole sin depender de CUDA. La información pública disponible sobre arquitectura interna, contexto y benchmarks es escasa, ya que el repositorio es un bundle de ejecución y no la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4 / medgemma-2; el bundle no detalla la arquitectura interna) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere ~4B, sin confirmacion en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (formato de bloque de 8 bits para Tenstorrent); sin datos sobre GGUF, AWQ o GPTQ estándar |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (pesos); Apache-2.0 (codigo del bundle) |
| Formato de pesos | bfp8-packed (formato propietario para Tenstorrent); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base. Por la nomenclatura (`medgemma-2-E4B-it`, base `google/medgemma-2-E4B-it`) y la etiqueta `gemma4`, se trata de un modelo de la familia Gemma 4 adaptado al dominio médico y en variante instruct. Los detalles de arquitectura (transformer denso, número de capas, mecanismo de atención) no están disponibles en la información proporcionada.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO. Lo que sí describe la model card es el proceso de empaquetado: cuantización en bloques `bfp8` mediante GPTQ sobre el checkpoint base, empaquetado en la ruta `bfp8-packed/` y empaquetado como bundle `tt-model` con kernels `tensix-kernels` y runner `tensix-runner`. El stack requiere TT-NN 0.83.0 y SFPI 7.96.0 sobre x86-64 Linux.

## Capacidades

- Generacion de texto en chat multi-turno mediante la plantilla de chat de Gemma aplicada por el servidor HTTP.
- Inferencia sobre un unico chip Tenstorrent Blackhole (P150 / QuietBox 2).
- Servicio HTTP en el puerto configurable (por defecto 20000) mediante `tt-model serve`.
- Aplicacion automatica de la plantilla de chat del checkpoint.
- Carga y calentamiento del modelo antes de aceptar peticiones.
- Dominio sanitario (por herencia del modelo base medgemma-2-E4B-it).
- Soporte de tool calling: no disponible en la informacion (el ejemplo `tt-model check --no-tools` sugiere que el modo sin herramientas es una opcion, sin confirmar soporte de function calling).
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- **Despliegue en hardware Tenstorrent**: ejecutar un modelo médico de ~4B sobre una P150 o QuietBox 2 sin GPU NVIDIA, usando `tt-model pull` y `tt-model serve` como flujo de arranque en un servidor x86-64 Linux.
- **Prototipado de asistentes clínicos internos**: usar el endpoint HTTP local para pruebas de chat médico en entornos de laboratorio, aplicando la plantilla de chat de Gemma de forma automática.
- **Validación de cuantización bfp8**: medir la calidad de la cuantización en bloque GPTQ frente al checkpoint original `google/medgemma-2-E4B-it` en tareas de razonamiento médico.
- **Integración en pipelines de evaluación**: el endpoint HTTP permite conectar scripts de evaluación automatizada (`tt-model check`) para comparar respuestas frente a referencias.
- **Demostraciones de portabilidad de modelos**: servir como ejemplo reproducible de cómo empaquetar un modelo de Hugging Face en un bundle `tt-model-cache`/`tt-model-catalog`.
- **Entornos con requisitos de soberanía de hardware**: despliegues donde no se permite aceleración CUDA y se opta por aceleradores Tenstorrent con cuantización de 8 bits en bloque.
- **Investigación en eficiencia energética**: comparar latencia y consumo de un modelo de 4B en Blackhole frente a GPU consumer en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Acelerador**: un chip Tenstorrent Blackhole (P150 o QuietBox 2). No se indica soporte para Wormhole ni para GPU.
- **VRAM**: no disponible; el despliegue es sobre memoria del chip Blackhole, no sobre VRAM de GPU.
- **GPU recomendadas**: no aplica; el bundle está orientado exclusivamente a Tenstorrent Blackhole.
- **Cabe en consumer GPU**: no disponible (el artefacto no está pensado para GPU; para GPU habría que usar el checkpoint original `google/medgemma-2-E4B-it`).
- **Sistema operativo y stack**: x86-64 Linux, TT-NN 0.83.0, SFPI 7.96.0, instalados por `install.sh`.
- **Opciones de despliegue**: `tt-model-manager` (`tt-model pull`, `tt-model serve`), con `tensix-runner` y `tensix-kernels`. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-tt-model | no disponible (~4B por nomenclatura) | no disponible | health-ai-developer-foundations | Tenstorrent Blackhole | Bundle en HF |
| google/medgemma-2-E4B-it | no disponible (~4B) | no disponible | health-ai-developer-foundations | GPU / CPU (formato estándar) | Checkpoint base en HF |
| Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix | no disponible | no disponible | health-ai-developer-foundations | Tenstorrent Blackhole | Pesos bfp8-packed en HF |

La comparativa se limita al ecosistema del propio modelo, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas para contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- **Licencia restringida**: los pesos están sujetos a los términos Health AI Developer Foundations de Google; el uso comercial requiere revisar dichos términos. El código del bundle es Apache-2.0.
- **Hardware muy específico**: solo funciona en Blackhole con TT-NN 0.83.0 y SFPI 7.96.0 sobre x86-64 Linux; no es portable a GPU ni a CPU sin usar el checkpoint base.
- **Proyecto comunitario**: la model card declara explícitamente que no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- **Sin datos de calidad**: no hay benchmarks publicados que permitan evaluar el impacto de la cuantización bfp8 frente al modelo original.
- **Sin información de sesgos ni alucinación**: no disponible en la información proporcionada; al tratarse de un modelo de dominio médico, debe validarse clínicamente antes de cualquier uso real.
- **Idiomas no documentados**: no se especifica qué idiomas soporta el bundle.
- **Repositorio con 0 descargas y 0 likes**: no hay evidencia de uso en producción ni de mantenimiento activo.
- **Dependencia de pesos externos**: el bundle apunta a una revisión concreta (`a8eaed2bebcc`) del repositorio de pesos; si esa ruta cambia, el bundle puede dejar de funcionar.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-tt-model
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix/tree/a8eaed2bebcc9a6db2098945152b852871e85174/bfp8-packed
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
