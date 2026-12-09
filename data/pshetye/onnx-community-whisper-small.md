# pshetye/onnx-community-whisper-small

## Resumen

`pshetye/onnx-community-whisper-small` es un espejo (mirror) sin modificaciones del repositorio `onnx-community/whisper-small`, publicado por el usuario pshetye para que la plataforma TinyBench.Tools pueda descargar los ficheros de forma fiable. No se trata de un modelo entrenado por el autor del repositorio: es una copia byte a byte de la revision `36050c46d777d46dc4b5f43f6d90574fc38f8732` del repositorio original de ONNX Community, con verificacion SHA-256 de cada fichero.

El modelo subyacente es Whisper Small de OpenAI, un modelo de reconocimiento automatico del habla (ASR) transformer encoder-decoder de aproximadamente 244 millones de parametros, exportado a formato ONNX y cuantizado para inferencia eficiente en CPU y entornos de borde. El repositorio incluye unicamente los grafos ONNX cuantizados del encoder y del decoder fusionado, el tokenizer y los ficheros de configuracion.

Su relevancia practica es la de servir como artefacto de despliegue reproducible para transcripcion de audio: al estar en ONNX cuantizado, se puede ejecutar con ONNX Runtime sin necesidad de GPU dedicada, lo que lo hace util para pipelines de transcripcion en produccion, aplicaciones de escritorio y validacion en benchmarks. El repositorio no incluye model card tecnica propia mas alla de la nota de espejo; toda la informacion tecnica del modelo original debe consultarse en `onnx-community/whisper-small` y en la documentacion de OpenAI Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX |
| Parametros totales | aproximadamente 244 millones (Whisper Small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s en Whisper Small) |
| Tipos de cuantizacion | INT8 (ficheros `_quantized.onnx`); el repositorio original ofrece otras variantes no incluidas aqui |
| Idiomas soportados | no disponible en la informacion proporcionada (Whisper Small original soporta multilingue, ~99 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para deteccion de idioma, marcas de tiempo y transcripcion multilingue. El repositorio incluye el decoder con atencion KV fusionada (`decoder_model_merged`), optimizado para generacion iterativa en ONNX Runtime.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Whisper Small fue entrenado por OpenAI sobre 680.000 horas de audio etiquetado o pseudo-etiquetado segun la documentacion publica del modelo original, pero ese dato no aparece en la model card de este repositorio. La innovacion tecnica de esta publicacion es exclusivamente la exportacion a ONNX y la cuantizacion INT8, que reduce el peso del encoder a unos 92 MB y del decoder a unos 157 MB, permitiendo inferencia en CPU.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Deteccion de idioma y transcripcion multilingue (heredadas de Whisper Small).
- Generacion de marcas de tiempo a nivel de segmento.
- Traduccion de audio a texto en ingles desde otros idiomas (tarea `translate` de Whisper).
- Inferencia en CPU mediante ONNX Runtime, sin requerir GPU.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla de la entrada de audio propia del ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio de hasta 30 segundos por ventana en texto, adecuado para integrarse en herramientas de productividad que necesitan ejecucion local sin GPU.
- Subtitulado automatico de video: la generacion de marcas de tiempo permite producir subtitulos sincronizados en pipelines de postproduccion o plataformas de contenido.
- Atencion al cliente con analisis de llamadas: transcripcion de grabaciones para extraer texto indexable y alimentar busquedas o resumentes posteriores.
- Aplicaciones de escritorio y moviles con ONNX Runtime: al estar cuantizado en INT8 y ocupar unos 250 MB en total, puede empaquetarse en clientes de escritorio o entornos de borde con recursos limitados.
- Validacion y benchmarking reproducible: su condicion de espejo con hashes SHA-256 lo hace adecuado para suites de evaluacion (TinyBench) que necesitan artefactos estables e inmutables.
- Investigacion en ASR: sirve como linea base cuantizada para comparar tecnicas de post-procesado, diarizacion o adaptacion de dominio sin depender de pesos de gran tamano.
- Preprocesado de datasets de audio: transcripcion masiva en CPU de corpus de audio para generar etiquetas o metadatos de forma economica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la variante cuantizada INT8 incluida; ejecutable en CPU. En GPU, el consumo seria inferior a 1 GB para los grafos cuantizados.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior); no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), Transformers.js, y servidores compatibles con ONNX. No se incluyen pesos en formato GGUF ni safetensors en este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pshetye/onnx-community-whisper-small (este) | ~244 M | ventanas de 30 s | ONNX INT8 | Apache-2.0 | Espejo cuantizado para CPU |
| onnx-community/whisper-small | ~244 M | ventanas de 30 s | ONNX (varias variantes) | Apache-2.0 | Repositorio original del que deriva este |
| openai/whisper-small | ~244 M | ventanas de 30 s | PyTorch (safetensors/bin) | Apache-2.0 | Pesos originales de OpenAI |
| openai/whisper-base | ~74 M | ventanas de 30 s | PyTorch | Apache-2.0 | Menor precision, menor coste |

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no se debe citar como modelo propio de pshetye; el credito corresponde a OpenAI y a ONNX Community.
- La model card no documenta sesgos, tasas de error ni evaluaciones; hay que remitirse a la documentacion de Whisper Small.
- Whisper puede alucinar texto en segmentos con silencio o ruido, especialmente en grabaciones de baja calidad.
- La ventana de audio es de 30 segundos por inferencia; audios mas largos requieren segmentacion y pueden perder coherencia entre fragmentos.
- La calidad en idiomas de bajos recursos es inferior a la de ingles; no hay datos de idiomas especificos en este repositorio.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y el README original incluidos en la carpeta `original/`.
- Solo se incluyen grafos cuantizados INT8; si se necesita mayor precision, hay que acudir al repositorio original.
- No hay garantia de mantenimiento por parte del autor del espejo; la revision esta fijada y verificada por SHA-256.

## Enlaces

- Repositorio: https://huggingface.co/pshetye/onnx-community-whisper-small
- Repositorio original: https://huggingface.co/onnx-community/whisper-small/tree/36050c46d777d46dc4b5f43f6d90574fc38f8732
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Plataforma TinyBench: https://tinybench.tools
