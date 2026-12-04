# Yalkowni/meetily-npu-models

## Resumen

Meetily NPU models es un repositorio de artefactos de modelo empaquetados para su uso por Meetily NPU, un fork no oficial de Meetily que ejecuta transcripcion y resumen de reuniones sobre las NPU de portatiles. El repositorio no contiene pesos originales ni un modelo entrenado por su autor: redistribuye el build NPU de Qwen3-1.7B publicado por AMD para Ryzen AI Software 1.9, identificado como `amd/Qwen3-1.7B_rai_1.9.0_npu` en la revision `a8f5e614defa9ac7c9a0f732e562ab777c6eaae0`, empaquetado en un unico tar sin comprimir para simplificar la descarga desde la aplicacion.

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros de la familia Qwen3, con licencia Apache-2.0. AMD lo ha recompilado y optimizado para ejecutarse en la NPU XDNA 2 presente en los procesadores Ryzen AI 300 y Ryzen AI Max, mediante el runtime ONNX Runtime GenAI. El paquete ocupa 2.660.290.560 bytes (unos 2,66 GB) y su SHA-256 es `835f06a4959e3e05517aaf5828677544807a1f674ac80bdfa0151f3ba0efb413`.

Su relevancia es acotada y muy especifica: sirve como fuente de descarga reproducible y verificable para una aplicacion de escritorio que necesita un unico fichero por modelo, y como ejemplo de despliegue de un LLM pequeno en silicio NPU de consumo en lugar de GPU. Conviene subrayar que el soporte AMD de Meetily NPU es experimental y, segun su propia documentacion, no ha sido probado en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), compilado para NPU AMD XDNA 2 mediante ONNX Runtime GenAI |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el build NPU de AMD suele emplear precisiones reducidas, pero no se detalla) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | tar sin comprimir con artefactos ONNX Runtime GenAI para Ryzen AI 1.9 |
| Tamano del paquete | 2.660.290.560 bytes (aprox. 2,66 GB) |
| SHA-256 | `835f06a4959e3e05517aaf5828677544807a1f674ac80bdfa0151f3ba0efb413` |
| Hardware requerido | Ryzen AI 300 o Ryzen AI Max (NPU XDNA 2) |
| Runtime | AMD Ryzen AI Software 1.9 + ONNX Runtime GenAI |
| Modelo base | `amd/Qwen3-1.7B_rai_1.9.0_npu` (revision `a8f5e614defa9ac7c9a0f732e562ab777c6eaae0`), a su vez derivado de `Qwen/Qwen3-1.7B` |

## Arquitectura y entrenamiento

El repositorio no aporta informacion sobre el entrenamiento: no describe datos, numero de tokens, composicion del corpus ni si hubo RLHF o DPO. Lo unico cierto es que los pesos proceden de Qwen3-1.7B, un transformer denso decoder-only de la familia Qwen3, y que AMD los ha convertido a un formato ejecutable en NPU con el runtime Ryzen AI 1.9. El autor del repositorio declara explicitamente que los ficheros son los de AMD sin modificar, empaquetados en un tar; solo se han omitido el README de AMD, el `.gitattributes` y un fichero de configuracion de respaldo, y se ha conservado el fichero `LICENSE`.

La innovacion tecnica, por tanto, no esta en el modelo sino en el destino de ejecucion: inferencia sobre la NPU XDNA 2 integrada en APUs Ryzen AI, lo que libera la GPU y reduce el consumo energetico en un portatil. Esto encaja con el caso de uso previsto, transcripcion y resumen de reuniones en local, donde la latencia importa menos que la privacidad y el consumo. No se documentan en la informacion disponible tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto en espanol y otros idiomas, limitada por lo que herede de Qwen3-1.7B; la model card no detalla la lista de idiomas.
- Resumen y sintesis de transcripciones, que es el uso declarado dentro de Meetily NPU.
- Conversacion multi-turno basica, supeditada a la ventana de contexto del modelo base (no documentada aqui).
- Ejecucion local en NPU, sin envio de datos a servicios en la nube.
- No se documenta soporte de tool calling ni function calling en esta ficha.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documentan capacidades de vision, audio o modo thinking.
- La transcripcion de audio propiamente dicha la realiza otro componente de Meetily; este paquete solo contiene el modelo de lenguaje para resumenes.

## Casos de uso

- Resumen de reuniones en local: Meetily NPU transcribe la reunion y utiliza este Qwen3-1.7B compilado para NPU para generar actas y puntos clave sin salir del portatil, lo que resulta adecuado por privacidad y por consumo energetico bajo.
- Notas de voz a texto estructurado en entornos corporativos con politicas estrictas de datos: al ejecutarse en la NPU del equipo, el contenido sensible no abandona el dispositivo.
- Despliegue en portatiles Ryzen AI 300 o Ryzen AI Max sin GPU dedicada: el modelo aprovecha la NPU XDNA 2 y deja la CPU y la iGPU libres para otras tareas.
- Prototipado de asistentes de reunion offline en investigacion: permite comparar latencia y calidad de un LLM de 1,7 B en NPU frente a ejecuciones en CPU o GPU.
- Generacion de resumenes de documentos cortos y correos en aplicaciones de escritorio, siempre que se respete la ventana de contexto del modelo base.
- Distribucion reproducible de artefactos en pipelines internos: el tar con SHA-256 publicado facilita la verificacion de integridad en instalaciones automatizadas.
- Base para experimentos de cuantizacion y empaquetado en ONNX Runtime GenAI sobre hardware AMD, aunque con la advertencia de que el soporte es experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: procesadores Ryzen AI 300 o Ryzen AI Max.
- Runtime AMD Ryzen AI Software 1.9 y ONNX Runtime GenAI.
- El paquete ocupa unos 2,66 GB en disco; no se detalla la VRAM o memoria compartida necesaria para inferencia.
- No es ejecutable en GPU NVIDIA ni en Mac Apple Silicon a traves de este paquete; para esos entornos habria que usar el modelo base Qwen3-1.7B en otros formatos.
- Opciones de despliegue documentadas: unicamente el stack de Ryzen AI 1.9 con ONNX Runtime GenAI. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Advertencia del autor: el soporte AMD de Meetily NPU no ha sido probado en hardware AMD real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meetily NPU models (Qwen3-1.7B para NPU AMD) | 1,7 B | no disponible | NPU XDNA 2 (Ryzen AI 300 / Max) | Apache-2.0 | Hugging Face, empaquetado en tar |
| `amd/Qwen3-1.7B_rai_1.9.0_npu` | 1,7 B | no disponible | NPU XDNA 2 | Apache-2.0 | Hugging Face (origen del paquete) |
| `Qwen/Qwen3-1.7B` | 1,7 B | no disponible en esta ficha | GPU/CPU generico | Apache-2.0 | Hugging Face, safetensors |
| Qwen3-4B (familia Qwen3) | 4 B | no disponible en esta ficha | GPU/CPU generico | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El repositorio no entrena ni modifica el modelo: cualquier limitacion de Qwen3-1.7B (alucinaciones, sesgos, conocimiento desactualizado) se hereda sin cambios.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion propio de un modelo de 1,7 B, especialmente en resumenes largos o dominios especializados.
- Ventana de contexto e idiomas no documentados en esta ficha; conviene consultar la model card de Qwen3-1.7B antes de usarlo en produccion.
- Dependencia estricta de hardware AMD XDNA 2 y de Ryzen AI Software 1.9; no funciona en otros equipos.
- Soporte experimental y no probado en hardware AMD real segun el propio autor, lo que desaconseja su uso en produccion critica.
- La licencia Apache-2.0 permite uso comercial, pero el empaquetado y la distribucion deben conservar el fichero `LICENSE` incluido.
- El tar no incluye el README original de AMD ni un fichero de configuracion de respaldo, lo que puede complicar la depuracion manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yalkowni/meetily-npu-models
- Modelo base de AMD en Hugging Face: https://huggingface.co/amd/Qwen3-1.7B_rai_1.9.0_npu
- Modelo original Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de Meetily NPU: https://github.com/Yalkowni/meetily-npu
- Aviso de soporte AMD experimental: https://github.com/Yalkowni/meetily-npu#amd-ryzen-ai-experimental-untested
- Proyecto Meetily original: https://github.com/Zackriya-Solutions/meetily
