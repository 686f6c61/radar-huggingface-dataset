# yzk9/whisper-ja-51M-ggml

## Resumen

whisper-ja-51M-ggml es una cuantizacion en formato GGML del modelo whisper-ja-51M, un fine-tuning de Whisper de 51 millones de parametros especializado en reconocimiento automatico del habla (ASR) en japones. El modelo original fue ajustado por el usuario efwkjn y esta version cuantizada la publica yzk9 para su uso con whisper.cpp, lo que permite transcripcion de voz a texto completamente en local y sin conexion.

El modelo esta pensado para generar subtitulos en japones en dispositivos, concretamente dentro de la aplicacion Android Yogurt, un reproductor de audio doujin que muestra subtitulos sincronizados y permite repetir lineas pulsandolas. Su relevancia practica reside en el reducido tamano de los ficheros cuantizados (44,8 MiB en Q4_0 y 62,2 MiB en Q6_K), que lo hacen viable en moviles y equipos sin GPU dedicada, a cambio de una especializacion estricta en un unico idioma.

No se dispone de informacion sobre la arquitectura interna del fine-tuning original ni sobre el proceso de entrenamiento; los datos publicados se limitan al formato de distribucion, las cuantizaciones disponibles y el contexto de uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), segun el modelo base efwkjn/whisper-ja-51M; no se detallan capas ni dimensiones |
| Parametros totales | 51M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (62,2 MiB) y Q4_0 (44,8 MiB), ambas generadas desde los mismos pesos F16 |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible de forma explicita; el autor indica que se comparte para transcripcion no comercial en dispositivo con Yogurt y enlaza la licencia MIT de OpenAI Whisper |
| Formato de pesos | GGML (.bin) para whisper.cpp; el repo ocupa 1,5 GB en total |

## Arquitectura y entrenamiento

El modelo deriva de la familia Whisper de OpenAI, una arquitectura encoder-decoder basada en transformer disenada para reconocimiento automatico del habla. La variante concreta corresponde a un modelo de 51 millones de parametros, el tramo mas pequeno de la familia, ajustado al japones por efwkjn. No se han publicado detalles sobre el dataset de fine-tuning, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La aportacion de esta publicacion es la conversion a GGML y la cuantizacion para whisper.cpp. Segun la model card, la conversion restaura las posiciones originales de los tokens mediante el fichero `mapping.txt` de upstream, y la aplicacion Yogurt enmascara los tokens podados durante la decodificacion. Ambas cuantizaciones (Q6_K y Q4_0) se generaron a partir de los mismos pesos F16. El autor proporciona checksums SHA-256 para verificar la integridad de las descargas.

## Capacidades

- Transcripcion de voz a texto en japones, con generacion de subtitulos.
- Ejecucion completamente offline mediante whisper.cpp, sin dependencia de servicios en la nube.
- Funcionamiento en dispositivos con recursos limitados gracias al tamano reducido de los ficheros cuantizados.
- Integracion con la aplicacion Android Yogurt, que permite descargar el modelo o importarlo manualmente y verificar su tamano y checksum SHA-256.
- No se documentan capacidades de traduccion, vision, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Subtitulado de audio doujin en Android: Yogurt utiliza el modelo (Q6_K por defecto) para generar subtitulos en japones en local y permite al usuario pulsar una linea para repetir el fragmento de audio correspondiente.
- Transcripcion de reuniones o notas de voz en japones en equipos sin GPU: con 44,8 MiB en Q4_0, el modelo cabe en cualquier movil o portatil modesto y procesa audio sin conexion.
- Archivado y busqueda de contenido hablado: transcripcion offline de grabaciones en japones para indexarlas y hacerlas consultables por texto.
- Aplicaciones de accesibilidad: generacion de subtitulos en tiempo real o diferido para contenido de audio en japones en dispositivos de gama baja.
- Prototipado de pipelines ASR con whisper.cpp: el modelo sirve como punto de partida ligero para integrar reconocimiento de voz japones en herramientas CLI o scripts.
- Procesamiento por lotes en entornos con privacidad estricta: al no requerir red, es adecuado cuando el audio no puede salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; los pesos cuantizados ocupan 44,8 MiB (Q4_0) y 62,2 MiB (Q6_K), por lo que el consumo dominante es el buffer de audio y las estructuras de whisper.cpp.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y a ejecucion en dispositivo (Android).
- Cabe en cualquier GPU consumer y en moviles, dado su tamano reducido.
- Opciones de despliegue: whisper.cpp (formato nativo GGML); la aplicacion Yogurt en Android; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-ja-51M-ggml | 51M | no disponible | ja | no disponible (enlace a MIT de OpenAI Whisper) | GGML |
| whisper-ja-760M-ggml (yzk9) | 760M | no disponible | ja | no disponible | GGML |
| whisper-large-v2-translate-zh-v0.2-st-ggml (yzk9) | no disponible | no disponible | zh (traduccion) | no disponible | GGML |

Los dos modelos alternativos citados por el autor en la misma cuenta siguen el mismo enfoque de cuantizacion GGML para whisper.cpp: whisper-ja-760M ofrece presumiblemente mayor precision a costa de un tamano mucho mayor, y whisper-large-v2-translate-zh-v0.2-st-ggml cubre otro caso de uso (traduccion al chino). No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Especializacion estricta en japones: no se documenta soporte para otros idiomas.
- El modelo base de 51M es el tramo mas pequeno de Whisper, por lo que la precision en audio ruidoso o con acentos marcados sera inferior a la de variantes mayores; no hay benchmarks que lo cuantifiquen.
- Licencia ambigua: el autor indica que los pesos se comparten para transcripcion no comercial en dispositivo con Yogurt, y que la model card del modelo original no especifica una licencia separada para los pesos fine-tuned. Antes de un uso comercial conviene revisar la licencia del modelo base efwkjn/whisper-ja-51M y la de OpenAI Whisper (MIT).
- La conversion depende de `mapping.txt` para restaurar posiciones de tokens y del enmascarado de tokens podados durante la decodificacion; un uso fuera de Yogurt o de whisper.cpp puede requerir implementar ese enmascarado.
- Riesgo de alucinacion propio de los modelos ASR de Whisper en silencios o audio de baja calidad.
- Sin datos de benchmarks, latencia ni throughput publicados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yzk9/whisper-ja-51M-ggml
- Modelo base: https://huggingface.co/efwkjn/whisper-ja-51M
- Revision concreta del modelo base: https://huggingface.co/efwkjn/whisper-ja-51M/tree/5b78f64cae04aa14d2be83e8ef5acc64e084657d
- Aplicacion Yogurt: https://github.com/ribeye0/yogurt-player
- Descarga Q6_K: https://huggingface.co/yzk9/whisper-ja-51M-ggml/resolve/main/whisper-ja-51M-q6_k.bin
- Descarga Q4_0: https://huggingface.co/yzk9/whisper-ja-51M-ggml/resolve/main/whisper-ja-51M-q4_0.bin
- Checksums: https://huggingface.co/yzk9/whisper-ja-51M-ggml/blob/main/SHA256SUMS
- Licencia OpenAI Whisper: https://huggingface.co/yzk9/whisper-ja-51M-ggml/blob/main/licenses/OpenAI-Whisper-MIT.txt
- Modelo hermano: https://huggingface.co/yzk9/whisper-ja-760M-ggml
- Modelo hermano: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml
