# nilsbc/omnilingual-asr-300M-ctc-v2-int8

## Resumen

Omnilingual ASR CTC 300M v2 en formato ONNX int8 es una copia sin modificaciones de un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Meta, exportado a ONNX por sherpa-onnx y cuantizado dinámicamente a int8 por el usuario clairemcw. El repositorio, publicado por nilsbc, mantiene el archivo disponible para que PansEcho lo utilice en la alineación forzada de letras de canciones con la interpretación vocal.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) con unos 300 millones de parámetros y cubre más de 1.600 idiomas según la documentación del proyecto original Omnilingual ASR de Meta. Su relevancia radica en combinar una cobertura lingüística amplia con un formato ONNX cuantizado de apenas 328 MB, lo que facilita el despliegue en entornos con recursos limitados mediante sherpa-onnx y onnxruntime.

La ficha describe un artefacto derivado: no se trata de un entrenamiento nuevo, sino de una cadena de conversiones (exportación ONNX y cuantización dinámica) sobre el modelo base de Meta, publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre encoder transformer, segun el proyecto Omnilingual ASR de Meta |
| Parametros totales | Aproximadamente 300M (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; procesa audio en ventanas con frames de 20 ms) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de pesos con onnxruntime, `QuantType.QUInt8`) |
| Idiomas soportados | Mas de 1.600 idiomas segun la documentacion del proyecto original |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, 328.094.351 bytes) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR con cabecera CTC, parte de la familia Omnilingual ASR de Meta. La arquitectura concreta del encoder no se detalla en la informacion disponible; el proyecto original se distribuye como modelo CTC de 300M de parametros orientado a transcripcion multilingue. La salida del modelo son logits con forma (N, frames, 10288), con un frame cada 20 ms, y un vocabulario de 10.288 tokens donde `<s>` (indice 0) actua como blank de CTC y el indice 4 corresponde al espacio.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las unicas transformaciones documentadas son la exportacion a ONNX realizada por sherpa-onnx (repositorio csukuangfj2/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-v2-2026-02-05) y la cuantizacion dinamica a int8 aplicada por clairemcw con onnxruntime. La entrada esperada es audio mono a 16 kHz normalizado a media cero y varianza unitaria.

## Capacidades

- Reconocimiento automatico del habla multilingue con cobertura declarada de mas de 1.600 idiomas.
- Transcripcion con alineacion temporal implicita mediante CTC, con resolucion de 20 ms por frame.
- Alineacion forzada (forced alignment) de texto sobre audio, caso de uso principal declarado por el publicador de la copia (sincronizacion de letras de canciones en PansEcho).
- Ejecucion en ONNX Runtime y sherpa-onnx, sin dependencia de frameworks de deep learning completos.
- Inferencia en CPU viable gracias a la cuantizacion int8.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Alineacion forzada de letras de canciones: el modelo genera logits por frame cada 20 ms que permiten alinear cada linea o palabra de la letra con el instante correspondiente de la interpretacion vocal, que es exactamente el uso que PansEcho hace de esta copia.
- Transcripcion multilingue en servidores sin GPU: el archivo int8 de 328 MB se ejecuta con onnxruntime en CPU, adecuado para servicios de transcripcion de bajo coste con muchos idiomas.
- Subtitulado automatico con marcas de tiempo: la salida CTC por frames permite derivar timestamps aproximados para cada segmento transcrito en pipelines de video.
- Procesamiento por lotes de archivos de audio en entornos embebidos: el formato ONNX y el tamano reducido facilitan el despliegue en dispositivos con memoria limitada o contenedores ligeros.
- Integracion en sherpa-onnx: el modelo encaja directamente en los ejemplos y runtimes de sherpa-onnx para ASR en tiempo real o diferido, sin conversiones adicionales.
- Transcripcion de contenido en idiomas de bajos recursos: la cobertura de mas de 1.600 idiomas permite transcribir audios en lenguas poco representadas en otros modelos ASR.
- Evaluacion comparativa de cuantizacion: al ser un derivado int8 documentado con hash sha256, sirve como referencia para medir la perdida de precision frente al modelo original en float.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, CER ni comparativas con otros modelos, ni tampoco datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo int8 ocupa 328 MB, por lo que la memoria necesaria en CPU o GPU es del orden de unos cientos de MB mas las activaciones.
- GPU recomendadas: no disponibles en la documentacion; al ser un modelo ONNX int8 orientado a sherpa-onnx, el despliegue tipico es en CPU.
- Cabe en cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) y tambien en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime, sherpa-onnx (runtime nativo del export), y cualquier entorno que cargue el grafo ONNX; no se documentan despliegues con vLLM, TGI o llama.cpp, que no son aplicables a un modelo ASR CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / cobertura | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omnilingual ASR CTC 300M v2 int8 (este) | ~300M | Mas de 1.600 idiomas | Apache 2.0 | ONNX int8 | Copia de Meta via sherpa-onnx y cuantizacion |
| clairemcw/omnilingual-asr-300M-ctc-v2-int8 | ~300M | Mas de 1.600 idiomas | Apache 2.0 | ONNX int8 | Repositorio original de la cuantizacion |
| csukuangfj2/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-v2-2026-02-05 | ~300M | Mas de 1.600 idiomas | Apache 2.0 | ONNX (float) | Exportacion ONNX sin cuantizar |
| Whisper large-v3 (OpenAI) | ~1.550M | ~99 idiomas | MIT | safetensors, ONNX | Referencia ASR multilingue; no disponible en la informacion proporcionada para comparar metricas |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Es una copia sin cambios de otro repositorio; el autor no es el desarrollador original (Meta) ni el autor de la exportacion o cuantizacion.
- La cuantizacion dinamica int8 puede degradar la precision de transcripcion respecto al modelo en float; no se documenta la magnitud de la perdida.
- No se publican metricas de WER/CER por idioma, por lo que el rendimiento real en los mas de 1.600 idiomas declarados no esta verificado en esta ficha.
- La salida es CTC pura: no incluye puntuacion ni normalizacion de texto salvo lo que el vocabulario permita; el indice 0 es blank y el 4 es espacio.
- La entrada debe estar exactamente a 16 kHz, mono y normalizada a media cero y varianza unitaria; audio fuera de esas condiciones requiere preprocesado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo ASR, los errores tipicos son sustituciones, omisiones e inserciones en la transcripcion.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia; se debe conservar el archivo `LICENSE` y la atribucion a Meta Platforms.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su proposito declarado es servir de espejo para PansEcho, no de distribucion general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nilsbc/omnilingual-asr-300M-ctc-v2-int8
- Repositorio original de la cuantizacion: https://huggingface.co/clairemcw/omnilingual-asr-300M-ctc-v2-int8
- Exportacion ONNX de sherpa-onnx: https://huggingface.co/csukuangfj2/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-v2-2026-02-05
- Proyecto Omnilingual ASR de Meta: https://github.com/facebookresearch/omnilingual-asr
- PansEcho: https://pansecho.com
