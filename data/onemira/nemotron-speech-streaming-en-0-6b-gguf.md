# onemira/nemotron-speech-streaming-en-0.6b-gguf

## Resumen

Este repositorio aloja una copia espejo (mirror) byte a byte del artefacto GGUF en cuantizacion Q8_0 del modelo de reconocimiento automatico del habla (ASR) `nemotron-speech-streaming-en-0.6b` de NVIDIA. El modelo original es un sistema de transcripcion en streaming para ingles, disenado para funcionar con baja latencia sobre audio continuo, y este repositorio lo empaqueta en formato GGUF para su ejecucion con el runtime NeMo-Speech.cpp en dispositivos locales. El mantenimiento corre a cargo de OneMira, que lo integra como etapa de transcripcion local en su producto de grabadora de voz con IA.

El interes practico del artefacto es doble: por un lado, ofrece una via de despliegue en local de un modelo ASR de NVIDIA sin necesidad de infraestructura en la nube; por otro, su naturaleza de espejo no modificado permite verificar la integridad del binario mediante el hash SHA-256 publicado. Con 628.356.737 parametros (aproximadamente 0,6 mil millones), se situa en la gama ligera de modelos ASR, lo que lo hace candidato a ejecucion en hardware de consumo.

Es relevante en el contexto actual de asistentes y herramientas de productividad que priorizan privacidad y funcionamiento offline: transcripcion de reuniones, llamadas y dictado sin subir audio a servidores externos. La licencia aplicable es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; la model card del espejo no detalla la arquitectura interna) |
| Parametros totales | 628.356.737 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico artefacto incluido) |
| Idiomas soportados | ingles (el identificador del modelo incluye `-en`; la model card no lista idiomas formales) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | GGUF (fichero `nemotron-speech-streaming-en-0.6b.q8_0.gguf`, 699.872.960 bytes) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base de NVIDIA (tipo de encoder/decoder, mecanismo de atencion ni estrategia de streaming). El identificador y la descripcion de la model card indican que se trata de un modelo ASR orientado a streaming de baja latencia para ingles, pensado para transcripcion continua de audio en lugar de procesamiento por lotes de ficheros completos.

Tampoco se dispone de datos sobre volumen de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO, que en un modelo ASR no serian el mecanismo habitual. El artefacto de este repositorio es exclusivamente el fichero GGUF cuantizado a Q8_0; no incluye el checkpoint de entrenamiento original. El binario se corresponde con la revision upstream `ebe59e5a817142986528bbbee5dba8db7b38ed50` y su integridad se puede verificar con el SHA-256 `d9a01898d2a611c8764e23a1c2f45e70bbd5a425dc4de93692ac951dd603812d`.

## Capacidades

- Reconocimiento automatico del habla en ingles con modo streaming, es decir, transcripcion incremental de audio en tiempo real.
- Baja latencia, adecuada para dictado en vivo, subtitulado y transcripcion de reuniones o llamadas.
- Ejecucion local en dispositivo mediante el runtime NeMo-Speech.cpp, sin subida obligatoria de audio a la nube.
- Integracion en pipelines de producto como etapa de ASR previa a resumen o generacion de notas.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; el modelo esta etiquetado como ingles.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa el audio de la reunion en streaming y genera texto a medida que se habla, sin enviar el audio a servidores externos, lo que encaja con requisitos de confidencialidad corporativa.
- Dictado en aplicaciones de escritorio: integrado mediante NeMo-Speech.cpp, permite escribir por voz en macOS y Windows con latencia baja y sin cuota de minutos.
- Subtitulado en vivo de llamadas o videoconferencias: el modo streaming suministra fragmentos de texto conforme llega el audio, apto para mostrar subtitulos casi en tiempo real.
- Grabadoras de voz con IA: como etapa ASR en dispositivos tipo grabadora, convierte la grabacion en texto para alimentar resumenes, actas y listas de acciones generadas por un LLM local.
- Procesamiento por lotes de archivos de audio en ingles: aunque el modelo esta orientado a streaming, puede emplearse para transcribir grabaciones almacenadas en un pipeline offline.
- Prototipado de asistentes de voz: sirve como componente de reconocimiento en sistemas de voz locales donde se prioriza la privacidad y el coste cero por minuto.
- Investigacion en ASR en dispositivo: su tamano de 0,6 mil millones de parametros y su cuantizacion Q8_0 lo hacen util para experimentar con despliegue en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q8_0 ocupa 699.872.960 bytes (aproximadamente 0,65 GB); con overhead de runtime, se puede estimar un consumo en torno a 1 GB o algo superior, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, es plausible su ejecucion en GPUs de consumo, pero no se confirma.
- Cabe en GPU de consumo: probablemente si, dado el tamano del artefacto, aunque no hay confirmacion oficial en la documentacion disponible.
- Opciones de despliegue: NeMo-Speech.cpp (runtime indicado por el autor); no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo orientado exclusivamente al ingles; no se documenta soporte multilingue.
- Al ser un modelo ASR, el riesgo principal no es la alucinacion de contenido generativo sino la transcripcion erronea en audio con ruido, acentos marcados o solapamiento de hablantes; no hay datos publicados sobre tasas de error.
- La licencia es la NVIDIA Open Model License, no una licencia permisiva tipo Apache o MIT; es necesario revisar sus terminos antes de un uso comercial o de redistribucion.
- Este repositorio es un espejo no oficial mantenido por OneMira; la autoria es de NVIDIA y el espejo no implica respaldo de NVIDIA.
- Solo se incluye la cuantizacion Q8_0; no hay variantes de menor precision en este repositorio.
- No se dispone de informacion sobre sesgos, longitud de contexto ni limites de duracion del audio en streaming.
- Para inferencia se requiere el runtime NeMo-Speech.cpp; el fichero GGUF no es directamente utilizable con otros motores sin adaptacion.
- El uso del modelo esta condicionado por la revision upstream concreta; conviene verificar el hash SHA-256 al descargar.

## Enlaces

- Repositorio del espejo en Hugging Face: https://huggingface.co/onemira/nemotron-speech-streaming-en-0.6b-gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b/tree/ebe59e5a817142986528bbbee5dba8db7b38ed50
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira C1 en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
- Comparativas de grabadoras de voz con IA: https://onemira.com/compare
- Guia de grabadora sin suscripcion: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset de TCO de grabadoras de voz: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- Servidor MCP OKF Wiki: https://github.com/onemira-space/okf-wiki-mcp
- Registro oficial de MCP: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
- Tarjeta de servidor MCP: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de actas de reunion: https://onemira.com/meeting-minutes-templates
