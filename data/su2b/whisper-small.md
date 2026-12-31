# su2b/whisper-small

## Resumen

`su2b/whisper-small` es una copia sin modificar de los ficheros que el proyecto Su2b utiliza de la build para navegador `onnx-community/whisper-small`, que a su vez deriva del modelo original `openai/whisper-small` de OpenAI. Se trata, por tanto, de un modelo de reconocimiento automático del habla (ASR) empaquetado en formato ONNX y preparado para ejecutarse con la librería `transformers.js` directamente en el navegador, sin backend de servidor.

El modelo subyacente es Whisper Small, un transformer encoder-decoder de tipo seq2seq especializado en transcripción y traducción de audio. La build de `onnx-community` cuantiza los pesos a ONNX para reducir el tamaño y permitir inferencia en cliente; el repositorio ocupa aproximadamente 0,7 GB.

Su relevancia radica en que permite transcripción de voz local en aplicaciones web, con privacidad por diseño (el audio no sale del dispositivo) y sin costes de inferencia en servidor. Al ser una copia exacta de una versión concreta (commit `36050c46d777d46dc4b5f43f6d90574fc38f8732`), el autor la mantiene como referencia reproducible de la build que ha probado en producción. No aporta pesos nuevos ni entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) de Whisper, exportado a ONNX |
| Parametros totales | Aproximadamente 244 M (corresponden a Whisper Small; no consta cifra propia en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de Whisper Small: 30 s por segmento en el modelo original) |
| Tipos de cuantizacion | Pesos ONNX cuantizados; el detalle exacto de variantes (q8, fp16, etc.) no esta disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles en la informacion del repo (Whisper Small original soporta multitud de idiomas, pero no se lista aqui) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (build para `transformers.js`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de `openai/whisper-small`, un transformer encoder-decoder con atención completa entrenado por OpenAI para tareas de reconocimiento y traducción de voz. La build de `onnx-community` adapta los pesos para su ejecución en navegador mediante `transformers.js` (runtime ONNX en WebAssembly/WebGPU).

No se ha realizado ningún entrenamiento ni ajuste adicional por parte de Su2b: la model card indica explícitamente que es una copia sin cambios de los ficheros usados por Su2b, con el commit de referencia documentado para garantizar reproducibilidad. No hay en la información disponible números de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO, ya que corresponden al modelo original de OpenAI y no se reproducen en este repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en formato compatible con la pipeline `automatic-speech-recognition`.
- Transcripción de segmentos de audio de hasta 30 s por ventana en el modelo Whisper original (el límite efectivo depende de la integración con `transformers.js`).
- Traducción de audio a texto en inglés (capacidad heredada de Whisper; no consta confirmación explícita de los idiomas en la información del repo).
- Ejecución en cliente en el navegador con `transformers.js`, sin servidor.
- Compatible con la pipeline estándar de Hugging Face (`automatic-speech-recognition`) y con el runtime ONNX.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento porque no aplican a un modelo ASR.

## Casos de uso

- Subtitulado en tiempo real en aplicaciones web: integrado con `transformers.js` y Web Audio API, el modelo transcribe el audio del micrófono localmente sin enviar datos a un servidor, lo que resulta adecuado para herramientas de accesibilidad y videollamadas con transcripción.
- Dictado por voz en editores en línea: la transcripción se ejecuta en el propio navegador, evitando el coste y la latencia de red de un endpoint ASR y manteniendo la privacidad del usuario.
- Búsqueda de contenido en archivos de audio grabados: procesar grabaciones de reuniones o notas de voz en cliente para generar texto indexable sin exportar el audio.
- Aplicaciones educativas de idiomas: el alumno graba su pronunciación y el modelo devuelve la transcripción para compararla con el texto objetivo, todo ello sin servidor.
- Prototipado y pruebas con Whisper en navegador: al ser una copia fijada a un commit concreto, sirve como referencia reproducible en tests de integración de frontends que dependan de `onnx-community/whisper-small`.
- Transcripción de audio en entornos con conectividad limitada o requisitos de cumplimiento: al ejecutarse localmente, se emplea en contextos donde no se permite exportar audio a servicios externos.
- Procesamiento por lotes de clips cortos en una demo web: la build ONNX está optimizada para inferencia por porciones de audio y permite construir demos interactivas sin infraestructura backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER ni comparativas con otros modelos, ya que se limita a documentar la procedencia de los ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica. Como referencia, Whisper Small en ONNX cuantizado ronda los cientos de MB de pesos, pero no consta la cifra exacta para esta build.
- GPU recomendadas: el modelo está pensado para ejecutarse en el navegador del cliente (WebAssembly o WebGPU), por lo que no requiere GPU de servidor. Para inferencia en backend, GPU consumer o de datacenter son opcionales.
- Cabe en GPU consumer: sí, en modelos como RTX 3060 o superiores si se usa para servir la pipeline, aunque el caso de uso principal es cliente.
- Opciones de despliegue: `transformers.js` en navegador (principal), así como runtimes ONNX (ONNX Runtime) y, opcionalmente, conversión a otros formatos si se requiere, aunque no se documentan en la información del repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `su2b/whisper-small` | ~244 M (Whisper Small) | No disponible (30 s por segmento en Whisper original) | apache-2.0 | ONNX | Hugging Face (copia fijada a commit) |
| `openai/whisper-small` | ~244 M | 30 s por segmento | apache-2.0 | PyTorch safetensors/bin | Hugging Face |
| `onnx-community/whisper-small` | ~244 M | 30 s por segmento | apache-2.0 | ONNX | Hugging Face (origen de la build de Su2b) |

La diferencia clave entre ellos es el formato y el propósito: `openai/whisper-small` es el modelo original en PyTorch, `onnx-community/whisper-small` es la build ONNX para `transformers.js`, y `su2b/whisper-small` es una copia inmutable de esa build en un commit concreto para garantizar reproducibilidad. No hay datos de rendimiento comparado disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: heredados de Whisper Small de OpenAI; la información disponible no detalla sesgos específicos.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas, especialmente en audio con ruido, música o segmentos ambiguos.
- Límites de contexto y de idioma: no se listan idiomas concretos en el repositorio; la ventana efectiva de audio por segmento en Whisper Small es de 30 s, por lo que audios más largos deben trocearse.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial con las obligaciones habituales de atribución y conservación de avisos.
- Caveats para producción: es una copia sin mantenimiento activo ni mejoras propias; si `onnx-community/whisper-small` publica actualizaciones, esta copia no las recogerá salvo que el autor la actualice. Conviene fijar la versión en el frontend para evitar cambios inesperados.
- No incluye modelo propio ni documentación ampliada; la model card remite al README original de la build de `onnx-community` para detalles adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/su2b/whisper-small
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Build ONNX de referencia: https://huggingface.co/onnx-community/whisper-small/tree/36050c46d777d46dc4b5f43f6d90574fc38f8732
- Sitio del autor: https://su2b.com
