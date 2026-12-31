# Su2b/cohere-transcribe-2.0-nano-ONNX

## Resumen

`Su2b/cohere-transcribe-2.0-nano-ONNX` es una réplica sin modificaciones de los archivos que el usuario Su2b emplea de la conversión a ONNX de `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs. La build sobre la que se basa está publicada por `onnx-community` y preparada para ejecutarse en navegador mediante `transformers.js`, lo que permite transcripción de audio en cliente sin backend.

El modelo resuelve la transcripción de voz a texto en entornos web, con un tamaño de repositorio de 0,9 GB en formato ONNX cuantizado y licencia Apache 2.0. Su relevancia radica en que permite integrar ASR directamente en aplicaciones del navegador mediante `transformers.js`, evitando el envío de audio a servidores externos.

Conviene señalar que este repositorio no es un desarrollo propio de Su2b: es una copia de una versión concreta (commit `772ddbc4c50b683b944afd58dc48e1bbc9040797`) de la build de `onnx-community`, fijada para garantizar reproducibilidad respecto a la versión probada por el autor de la copia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de Cohere Labs; el repositorio no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX; la build de origen es una conversión cuantizada, sin detalle de niveles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (biblioteca `transformers.js`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de parámetros, el volumen de tokens de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros) en la información disponible de este repositorio. El repositorio es una copia de archivos de una build de `onnx-community` para `transformers.js`, no una model card técnica del modelo original.

Lo que sí se conoce es el pipeline declarado (`automatic-speech-recognition`), el modelo base (`CohereLabs/cohere-transcribe-2.0-nano`) y que la build está orientada a inferencia en navegador con ONNX Runtime Web a través de `transformers.js`. Para detalles de arquitectura y entrenamiento habría que consultar la model card del modelo original de Cohere Labs.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Ejecución en navegador mediante `transformers.js` y ONNX Runtime Web.
- Integración en pipelines de la librería `transformers.js` (pipeline `automatic-speech-recognition`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o agentes: no disponible (es un modelo ASR).
- Capacidades de visión o audio más allá de la transcripción: no disponible.

## Casos de uso

- Transcripción en el navegador sin backend: el modelo se ejecuta en cliente con `transformers.js`, de modo que el audio del usuario no sale del dispositivo, lo que reduce requisitos de privacidad y coste de infraestructura.
- Subtitulado de vídeo en aplicaciones web: se puede procesar el audio de un reproductor o de una grabación subida por el usuario y generar subtítulos localmente en la página.
- Dictado en formularios y editores web: integración de un botón de micrófono que transcribe en tiempo casi real sin enviar audio a un servidor.
- Accesibilidad en aplicaciones web: transcripción de contenido hablado para usuarios con discapacidad auditiva, ejecutada en el propio navegador.
- Notas de reuniones en herramientas web colaborativas: captura de audio de una llamada o grabación y generación de transcripción en cliente.
- Búsqueda sobre audio en archivos locales: indexación de grabaciones cortas en aplicaciones PWA o extensiones de navegador que no pueden depender de un servicio remoto.
- Prototipado y demos: al estar en ONNX y con soporte de `transformers.js`, permite montar demos de ASR en páginas estáticas sin servidor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB, por lo que la huella en memoria del modelo en formato ONNX cuantizado será del orden de esa magnitud, aunque no se detalla el desglose.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible; al estar orientado a navegador con `transformers.js`, el despliegue típico es en CPU/WebGPU del cliente, no en GPU de servidor.
- Opciones de despliegue: `transformers.js` en navegador (vía ONNX Runtime Web); también podría ejecutarse en entornos Node.js con `transformers.js`, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Su2b/cohere-transcribe-2.0-nano-ONNX | ASR (copia de build ONNX) | ONNX | Apache 2.0 | Hugging Face |
| onnx-community/cohere-transcribe-2.0-nano-ONNX | ASR (build ONNX para navegador) | ONNX | Apache 2.0 (según origen) | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | ASR (modelo original) | no disponible en esta ficha | Apache 2.0 (según la copia) | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría; la información disponible solo permite comparar origen, formato y licencia.

## Limitaciones y advertencias

- Este repositorio no es un modelo propio de Su2b: es una copia sin cambios de una build de `onnx-community` fijada a un commit concreto; cualquier corrección o actualización debe buscarse en el repositorio de origen.
- No se documentan idiomas soportados, sesgos conocidos, tasas de alucinación ni métricas de precisión en la información disponible.
- El tamaño del repositorio (0,9 GB) implica una descarga considerable para uso en navegador, lo que puede afectar al tiempo de carga inicial en conexiones lentas.
- Al ser una build cuantizada para ONNX, es esperable cierta pérdida de precisión frente al modelo original, aunque no se cuantifica en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no obstante, conviene verificar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano` antes de producción.
- Para producción se recomienda contrastar la versión fijada (commit `772ddbc4c50b683b944afd58dc48e1bbc9040797`) con las versiones posteriores publicadas por `onnx-community`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Su2b/cohere-transcribe-2.0-nano-ONNX
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Build de origen (ONNX para navegador): https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX/tree/772ddbc4c50b683b944afd58dc48e1bbc9040797
- Sitio del autor de la copia: https://su2b.com
