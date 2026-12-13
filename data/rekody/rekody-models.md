# Rekody/rekody-models

## Resumen

Rekody Models no es un modelo de lenguaje en sentido estricto, sino un repositorio espejo de artefactos de reconocimiento de voz distribuidos por la aplicacion de dictado Rekody. El repositorio, mantenido por Tony Kipkemboi, aloja conversiones GGML de los modelos Whisper de OpenAI junto con los bundles Core ML de sus codificadores, tal y como los descarga la aplicacion durante su instalacion. No contiene pesos entrenados por Rekody ni modificaciones sobre los originales: cada fichero es una copia sin alterar de artefactos publicados en ggerganov/whisper.cpp.

La relevancia de este repositorio es operativa, no cientifica. Al ofrecer una fuente estable y verificable con hashes SHA256 publicados y una politica de solo adicion (los ficheros nunca se renombran ni se eliminan), garantiza que las URLs de descarga sigan funcionando en el tiempo. Para desarrolladores que integran dictado por voz en sus aplicaciones, resulta un punto de distribucion fiable de los modelos Whisper en formato whisper.cpp y Core ML, con licencia MIT tanto en los pesos originales como en las conversiones.

El contenido abarca la familia completa de Whisper en versiones tiny, tiny.en, small, medium, large-v3 y large-v3-turbo (esta ultima en cuantizacion q5_0), ademas de los codificadores Core ML correspondientes para aceleracion en hardware Apple. El tamano total del repositorio es de 8,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), conversiones GGML y Core ML |
| Parametros totales | No disponible por fichero; la familia Whisper va de 39 M (tiny) a 1550 M (large-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos por segmento en Whisper) |
| Tipos de cuantizacion | GGML sin cuantizar (tiny, tiny.en, small, medium, large-v3) y q5_0 (large-v3-turbo) |
| Idiomas soportados | Multilingue en las variantes sin sufijo .en; solo ingles en tiny.en (segun Whisper original) |
| Licencia | MIT |
| Formato de pesos | GGML (.bin) y Core ML (.mlmodelc.zip) |

## Arquitectura y entrenamiento

Los artefactos son conversiones de los modelos Whisper originales de OpenAI, que emplean una arquitectura transformer encoder-decoder entrenada para transcripcion y traduccion de voz. Las conversiones a GGML las realiza el proyecto whisper.cpp de Georgi Gerganov y contribuyentes, y en este repositorio se reflejan sin modificacion desde la revision 5359861c739e955e79d9a303bcbc70fb988958b1. Los bundles Core ML contienen unicamente el codificador, pensado para ejecutarse acelerado en el Neural Engine de los equipos Apple mientras el decodificador corre en CPU o GPU mediante whisper.cpp.

No hay entrenamiento adicional, ajuste fino ni RLHF por parte de Rekody: el repositorio es puramente de distribucion. La innovacion tecnica reside en el formato de empaquetado (GGML para inferencia eficiente en CPU y Core ML para aceleracion en Apple Silicon) y en la verificabilidad mediante hashes SHA256 publicados para cada fichero.

## Capacidades

- Transcripcion de voz a texto multilingue mediante los modelos Whisper (variantes sin sufijo .en).
- Transcripcion en ingles con las variantes tiny.en y el resto de modelos.
- Traduccion de voz a texto en ingles desde otros idiomas (capacidad nativa de Whisper).
- Deteccion de idioma y marcas de tiempo a nivel de segmento (segun whisper.cpp).
- Ejecucion en CPU mediante GGML y aceleracion del codificador en hardware Apple mediante Core ML.
- Cuantizacion q5_0 disponible para large-v3-turbo, reduciendo requisitos de memoria.
- No soporta tool calling, agentes ni generacion de texto general: es exclusivamente un sistema de reconocimiento de voz.

## Casos de uso

- Dictado en aplicaciones de escritorio: integrar whisper.cpp con estos ficheros GGML para transcripcion en tiempo real o por lotes sin dependencia de servicios en la nube, gracias a la licencia MIT y a la fuente estable de descarga.
- Aplicaciones macOS e iOS con aceleracion: usar los bundles Core ML del codificador junto con whisper.cpp para aprovechar el Neural Engine de Apple Silicon en tareas de dictado.
- Subtitulado automatico de audio y video: emplear large-v3 para transcripcion de alta calidad con marcas de tiempo y generar subtitulos en multiples idiomas.
- Asistentes de voz en entornos sin conectividad: desplegar modelos tiny o small en dispositivos con recursos limitados para transcripcion local sin enviar audio a terceros.
- Transcripcion de reuniones y notas de voz: usar medium o large-v3-turbo (q5_0) para equilibrar calidad y consumo de memoria en equipos de sobremesa.
- Verificacion de integridad en pipelines de distribucion: descargar los ficheros y comprobar los hashes SHA256 publicados para garantizar que los artefactos no han sido alterados.
- Prototipado rapido de interfaces de voz: partir de los modelos tiny para pruebas de concepto y escalar a modelos mayores segun la calidad requerida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni throughput para los ficheros alojados.

## Requisitos de hardware

- VRAM/RAM estimada segun modelo Whisper (valores de referencia de la familia, no especificados en el repositorio): tiny en torno a 1 GB, small en torno a 2 GB, medium en torno a 5 GB, large-v3 en torno a 10 GB; large-v3-turbo q5_0 reduce el consumo respecto a large-v3.
- GPU recomendadas: no disponible en la informacion proporcionada. Los bundles Core ML estan orientados a Apple Silicon; las versiones GGML funcionan en CPU y admiten aceleracion por GPU segun el backend de whisper.cpp.
- Cabe en GPU de consumo: los modelos tiny, small y medium si; large-v3 requiere GPUs con mas memoria o el uso de cuantizacion.
- Opciones de despliegue: whisper.cpp (formato nativo GGML), con soporte de Core ML para el codificador en Apple. Otros runners compatibles con GGML no estan documentados en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rekody Models (Whisper GGML/Core ML) | 39 M a 1550 M segun variante | Segmentos de 30 s | Multilingue (excepto tiny.en) | MIT | GGML, Core ML |
| Whisper original (OpenAI) | 39 M a 1550 M | Segmentos de 30 s | Multilingue | MIT | PyTorch |
| whisper.cpp (ggerganov) | Mismas variantes | Segmentos de 30 s | Multilingue | MIT | GGML, Core ML |

La comparativa se limita a la familia Whisper porque el repositorio no incluye otros modelos. Rekody Models es un espejo de whisper.cpp, por lo que sus caracteristicas tecnicas coinciden con las de dicho proyecto.

## Limitaciones y advertencias

- No es un modelo original: cualquier evaluacion de calidad debe remitirse a los modelos Whisper de OpenAI y a las conversiones de whisper.cpp.
- Whisper puede alucinar texto en pasajes de silencio o audio ruidoso, un comportamiento documentado en el modelo original.
- La ventana de audio por segmento es de 30 segundos; audios mas largos requieren segmentacion por parte de la aplicacion.
- Los sesgos de reconocimiento dependen del idioma, acento y calidad del audio; las variantes .en solo transcriben en ingles.
- La licencia MIT permite uso comercial, pero conviene conservar la atribucion a OpenAI y a los contribuyentes de whisper.cpp segun indica la model card.
- El repositorio no documenta requisitos de hardware, latencias ni metricas de calidad; no debe asumirse un rendimiento concreto sin medicion propia.
- La politica de solo adicion implica que el repositorio crecera con nuevas versiones; conviene fijar revisiones concretas en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rekody/rekody-models
- whisper.cpp (origen de las conversiones GGML): https://huggingface.co/ggerganov/whisper.cpp
- Repositorio whisper.cpp en GitHub: https://github.com/ggerganov/whisper.cpp
- Modelos Whisper de OpenAI: https://github.com/openai/whisper
- Contacto de soporte indicado en la model card: hi@rekody.com
