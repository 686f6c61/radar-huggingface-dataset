# ttsfree/mirror-suarify-kucing-tts-arif-0.2

## Resumen

`ttsfree/mirror-suarify-kucing-tts-arif-0.2` es un espejo sin modificaciones de los archivos de inferencia del repositorio original `Suarify/kucing-tts-arif-0.2`, mantenido por TTSFree4U para garantizar que las voces sigan funcionando si el repositorio de origen se mueve o desaparece. No se trata de un modelo nuevo: el espejo no añade licencia ni cambios sobre los pesos originales.

El contenido del repositorio se reduce a un único archivo ONNX cuantizado (`onnx/model_quantized.onnx`, 8.461.859 bytes, verificado por SHA-256 contra la revisión fijada `c46fb4e684f36a14b84e2497d9c5d0d64ae274ec` del origen). Por el nombre del modelo y las notas de atribución, se trata de un modelo de síntesis de voz (TTS) para malayo, con un frontend G2P para malayo incrustado en la aplicación que lo consume.

Su relevancia es operativa más que técnica: sirve como referencia reproducible de un peso TTS pequeño (menos de 9 MB en cuantización) bajo licencia Apache 2.0, útil para desarrolladores que quieran desplegar TTS en local o en el navegador con un footprint mínimo y trazabilidad de integridad de los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | no disponible (peso cuantizado de 8.461.859 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de sintesis de voz) |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`); no se detalla el esquema exacto |
| Idiomas soportados | malayo (segun las notas de atribucion sobre G2P malayo); lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de red, capas, dimensión de embeddings ni vocoder). El unico artefacto publicado es un grafo ONNX cuantizado de 8,46 MB, lo que indica un modelo muy compacto orientado a inferencia ligera.

Segun las notas de licencia y atribucion de TTSFree4U recogidas en la model card, los pesos de Kucing TTS y el G2P de malayo son Apache 2.0 (Suarify), con audio sintetico de profesor procedente de Chatterbox Multilingual (MIT), linaje Paradee/Kokoro (Apache 2.0) y audio de referencia de Kitten TTS solo como referencia. El lexico G2P malayo incrustado es CC BY-SA 4.0 (WikiPron/Wiktionary). No se documentan numero de tokens, composicion del dataset de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Sintesis de voz (text-to-speech) para malayo, segun el nombre del modelo y las notas de atribucion.
- Frontend G2P de malayo incluido en la aplicacion TTSFree4U (no en este repositorio) para convertir texto a fonemas.
- Inferencia mediante ONNX Runtime, lo que permite ejecucion en CPU, navegador (ONNX Runtime Web) o entornos embebidos.
- Integridad verificable: cada archivo incluye hash SHA-256 comprobado contra la revision fijada del origen.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada, modo thinking o capacidades multilingues adicionales.

## Casos de uso

- Lectura en voz alta en el navegador: el peso ONNX de 8,5 MB puede cargarse en una aplicacion web con ONNX Runtime Web para sintetizar frases en malayo sin servidor, con latencia baja al no requerir GPU.
- Integracion en aplicaciones TTSFree4U: este espejo asegura que los clientes de TTSFree4U sigan descargando los mismos ficheros aunque el repositorio de origen cambie de ubicacion o se elimine.
- Sistemas embebidos y dispositivos de bajo consumo: el tamano reducido permite ejecutar TTS en Raspberry Pi o moviles sin acelerador dedicado.
- Avisos y locuciones en aplicaciones para el mercado malayo: anuncios de transporte, notificaciones de accesibilidad o guias de voz con una sola voz (la voz `arif` de la version 0.2).
- Prototipado de pipelines TTS locales: base para experimentar con el frontend G2P malayo y la cuantizacion ONNX antes de escalar a modelos mas grandes.
- Auditing y reproducibilidad de la cadena de suministro: los hashes SHA-256 publicados permiten verificar que los pesos desplegados coinciden con la revision fijada del origen.
- Generacion de audio para contenido educativo en malayo: sintesis de textos largos divididos en frases, aunque la calidad y prosodia no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el peso cuantizado ocupa 8,46 MB en disco, por lo que cabe en memoria de cualquier dispositivo con ONNX Runtime.
- GPU recomendadas: no se requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior, o incluso integradas) es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU y navegador.
- Opciones de despliegue: ONNX Runtime (Python, C, C#, Web), servidores con ONNX Runtime Server, integracion via TTSFree4U. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ttsfree/mirror-suarify-kucing-tts-arif-0.2 | 8,46 MB ONNX cuantizado | no aplica | Apache 2.0 | Hugging Face, ONNX |
| Suarify/kucing-tts-arif-0.2 (origen) | no disponible | no aplica | Apache 2.0 | Hugging Face (origen del espejo) |
| Kitten TTS | no disponible | no aplica | Apache 2.0 (linea citada) | no disponible |
| Kokoro / Paradee | no disponible | no aplica | Apache 2.0 (linea citada) | no disponible |
| Chatterbox Multilingual | no disponible | no aplica | MIT (audio sintetico citado) | no disponible |

Los modelos de la comparativa aparecen unicamente como linajes citados en las notas de licencia; no se dispone de parámetros, contexto ni benchmarks comparables.

## Limitaciones y advertencias

- Repositorio sin model card técnica: no se documentan arquitectura, datos de entrenamiento, calidad de la voz ni prosodia.
- Es un espejo, no un modelo nuevo: cualquier problema del origen se hereda sin cambios.
- Idioma limitado al malayo segun las notas de atribucion; el comportamiento con otros idiomas no esta garantizado.
- No se indican evaluaciones de sesgo, MOS (Mean Opinion Score) ni pruebas subjetivas de calidad.
- Licencia Apache 2.0 en los pesos, pero el lexico G2P incrustado en la aplicacion es CC BY-SA 4.0, lo que impone obligaciones de atribucion y comparticion si se redistribuye el frontend.
- Los enlaces a ttsfree4u.vercel.app y a la nota `NOTICE` del frontend no se han podido verificar con el contenido proporcionado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso en produccion.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-suarify-kucing-tts-arif-0.2
- Repositorio de origen: https://huggingface.co/Suarify/kucing-tts-arif-0.2
- Aplicacion TTSFree4U: https://ttsfree4u.vercel.app
- Revision fijada del origen: `c46fb4e684f36a14b84e2497d9c5d0d64ae274ec`
- Nota de licencias del frontend: `src/lib/tts/ms-frontend/NOTICE` (no disponible como enlace publico en la informacion proporcionada)
