# ttsfree/mirror-onnx-community-kokoro-82m-v1.0-onnx

## Resumen

Mirror sin modificaciones del repositorio `onnx-community/Kokoro-82M-v1.0-ONNX`, un modelo de sintesis de voz (text-to-speech) de 82 millones de parametros exportado a formato ONNX. El modelo original es Kokoro-82M, desarrollado por hexgrad, y este repositorio lo replica para garantizar la disponibilidad de los ficheros de runtime que consume la aplicacion TTSFree4U. Los autores originales conservan todos los derechos y el mirror no anade ninguna licencia nueva.

El paquete incluye el grafo ONNX cuantizado (`onnx/model_quantized.onnx`, 92,4 MB), el tokenizador, el `config.json` y un total de 44 ficheros de voces en formato binario (`.bin`, 522.240 bytes cada uno). El pipeline declarado en los metadatos es de text-to-speech, con la etiqueta `style_text_to_speech_2`.

Su relevancia practica radica en el despliegue ligero: al tratarse de un ONNX cuantizado de ~82M de parametros con repo de 0,1 GB, puede ejecutarse en navegador (via `kokoro-js`) o en entornos sin GPU, sirviendo como peldano de entrada para TTS en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de 82M parametros; detalles de arquitectura no se especifican en la informacion disponible) |
| Parametros totales | 82 millones (segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | no disponible (los ficheros de voces cubren varios prefijos linguisticos: `af_`/`am_`/`bf_`/`bm_`/`ef_`/`em_`/`ff_`/`hf_`/`hm_`/`if_`/`im_`/`pf_`/`pm_`/`zf_`/`zm_`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX cuantizado + ficheros de voces binarios (`.bin`) |

## Arquitectura y entrenamiento

No se dispone de detalles especificos sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste (RLHF/DPO, composicion del dataset) en la informacion proporcionada. Lo unico documentado es que se trata de un modelo TTS de 82 millones de parametros distribuido como ONNX cuantizado, con soporte de multiples voces seleccionables mediante ficheros `.bin`.

El mirror documenta la revision exacta del origen (`1939ad2a8e416c0acfeecc08a694d14ef25f2231`) y los hashes SHA-256 de todos los ficheros, verificados contra el repositorio original. Los ficheros de voces (44 en total) pertenecen a los prefijos linguisticos `af_`, `am_`, `bf_`, `bm_`, `ef_`, `em_`, `ff_`, `hf_`, `hm_`, `if_`, `im_`, `pf_`, `pm_`, `zf_` y `zm_`, lo que indica soporte multilingue aunque no se especifica el listado de idiomas.

## Capacidades

- Sintesis de voz (text-to-speech) en estilo expresivo (`style_text_to_speech_2`).
- Seleccion de voz mediante ficheros `.bin` individuales (44 voces incluidas).
- Ejecucion en runtime ONNX, incluyendo entornos sin GPU y navegador (via `kokoro-js`, referenciado en la documentacion de licencias).
- Soporte multilingue implicitamente indicado por los prefijos linguisticos de las voces.
- Capacidades de tool calling, agentes, vision, audio o razonamiento: no aplica (es un modelo TTS).

## Casos de uso

- Narracion para contenido audiovisual: el modelo genera voz sintetica a partir de texto en entornos sin GPU, lo que permite integrarlo en pipelines de produccion de videos o podcasts con bajo coste de infraestructura.
- Sistemas de accesibilidad: lectura en voz alta de articulos o documentos en aplicaciones web, usando el formato ONNX para ejecucion en el navegador sin servidor dedicado.
- Asistentes de voz offline: el tamano contenido (0,1 GB) y la cuantizacion permiten desplegar TTS en dispositivos con recursos limitados.
- Generacion de audiolibros: el abanico de 44 voces permite asignar timbres distintos a personajes o narradores manteniendo coherencia por voz.
- Mensajes de voz automatizados: respuestas de audio en chatbots o sistemas de atencion al cliente donde la latencia y la huella de memoria son criticas.
- Prototipado de productos de audio: al estar bajo licencia Apache-2.0 y ser un mirror verificado, es adecuado para pruebas y validaciones comerciales sin coste de licencia.
- Integracion web ligera: mediante `kokoro-js`, la sintesis puede ejecutarse en el cliente y evitar envios de texto a servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: significativamente por debajo de 1 GB en CPU-only, dado el modelo cuantizado de 92,4 MB y 82M de parametros.
- GPU recomendadas: no es necesaria GPU; funciona en CPU. Para aceleracion, cualquier GPU con soporte ONNX Runtime (CUDA/ROCm) es suficiente.
- Cabe en cualquier GPU consumer, incluso integradas; el cuello de botella sera el runtime ONNX y no la memoria.
- Opciones de despliegue: ONNX Runtime (Python, JS, C++), `kokoro-js` (navegador), transformacion con cualquier runtime que cargue `.onnx`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables. Los unicos modelos mencionados en las notas de licencias son Chotu-TTS v0.3, mesm-tts y kale-tts-1-nano, pero sin especificaciones que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio es un mirror; los derechos corresponden a los autores originales (hexgrad / onnx-community) y `ttsfree` no anade garantia ni soporte alguno.
- No se especifican los idiomas cubiertos oficialmente por cada voz; la asignacion por prefijo linguistico debe validarse por el usuario.
- No hay benchmarks publicados en la ficha, por lo que el rendimiento frente a alternativas no puede evaluarse a partir de esta informacion.
- La licencia Apache-2.0 permite uso comercial, pero las notas del mirror mencionan dependencias con licencias distintas (eSpeak-NG bajo GPL-3.0-or-later para el fonemizador) que deben auditarse si se integra el stack completo.
- Posible riesgo de alucinacion de audio en texto fuera de dominio (palabras raras, siglas, caracteres especiales), no cuantificado en la informacion disponible.
- El modelo no incluye ni pipeline declarado en Hugging Face (`Pipeline: no disponible`), por lo que la integracion se hace via ONNX Runtime directamente.

## Enlaces

- Hugging Face (este mirror): https://huggingface.co/ttsfree/mirror-onnx-community-kokoro-82m-v1.0-onnx
- Repositorio origen: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Modelo original Kokoro-82M (referenciado en notas de licencia): https://huggingface.co/hexgrad/Kokoro-82M
- Aplicacion TTSFree4U: https://ttsfree4u.vercel.app
- Repositorios referenciados en notas de licencia: https://huggingface.co/KingNish/Chotu-TTS-v0.3, https://huggingface.co/mesmertech/mesm-tts, https://huggingface.co/KaleComputer/kale-tts-1-nano
