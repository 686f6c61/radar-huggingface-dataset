# yzk9/yogurt-whisper-q4_0

## Resumen

yogurt-whisper-q4_0 es una cuantizacion GGML en formato Q4_0 del modelo efwkjn/whisper-ja-51M, un fine-tuning de Whisper de 51 millones de parametros especializado en transcripcion automatica de voz (ASR) en japones. Lo publica el usuario yzk9 en Hugging Face y esta disenado para ejecutarse en el dispositivo mediante whisper.cpp, sin necesidad de conexion a internet ni de GPU dedicada.

El modelo forma parte del ecosistema de la aplicacion Android Yogurt, un reproductor de audio doujin que integra subtitulos offline generados localmente. La cuantizacion Q4_0 reduce el peso del modelo a 44,8 MiB, lo que permite desplegarlo en telefonos moviles con recursos limitados. La relevancia actual radica en su enfoque de ASR privado y local para japones, un caso de uso con poca oferta de modelos pequenos y cuantizados listos para whisper.cpp.

El modelo base es un Whisper de 51M de parametros fine-tuneado para japones por efwkjn. Esta version concreta es una conversion a GGML con cuantizacion Q4_0, orientada a inferencia en CPU y dispositivos moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 51M (modelo base whisper-ja-51M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper, 30 s) |
| Tipos de cuantizacion | Q4_0 (esta version); Q6_K disponible en el repo hermano |
| Idiomas soportados | ja, zh (segun metadatos de Hugging Face) |
| Licencia | no disponible explicitamente; se comparte para uso no comercial en Yogurt; el modelo original OpenAI Whisper es MIT |
| Formato de pesos | GGML (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper de OpenAI, un transformer encoder-decoder disenado para reconocimiento de voz. La variante base tiene 51M de parametros, lo que la situa en la gama mas ligera de la familia Whisper (tiny/base). El fine-tuning para japones fue realizado por efwkjn sobre el checkpoint original.

La conversion a GGML para whisper.cpp restaura las posiciones originales de los tokens usando el archivo `mapping.txt` upstream, y la aplicacion Yogurt enmascara los tokens podados durante la decodificacion. Tanto Q4_0 como Q6_K se generaron a partir de los mismos pesos F16. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion automatica de voz (ASR) en japones a texto en japones.
- Generacion de subtitulos offline en el dispositivo mediante whisper.cpp.
- Ejecucion en CPU sin GPU dedicada gracias a la cuantizacion GGML Q4_0.
- Soporte de idioma japones como idioma principal; los metadatos tambien listan chino (zh).
- Integracion con la aplicacion Android Yogurt para reproduccion de audio con subtitulos sincronizados.
- Verificacion de integridad mediante SHA-256 y comprobacion de tamano de archivo en Yogurt.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking.

## Casos de uso

- Subtitulado offline de audio en japones en Android: la aplicacion Yogurt usa el modelo para generar subtitulos locales de obras de audio doujin, permitiendo al usuario pulsar una linea para repetir el fragmento. El tamano de 44,8 MiB y la ejecucion en CPU lo hacen viable en moviles de gama media.
- Transcripcion privada sin conexion: al ejecutarse integramente en el dispositivo con whisper.cpp, no envia audio a servidores externos, lo que resulta adecuado para contenido sensible o para usuarios sin conectividad.
- Archivado y busqueda de contenido en japones: transcripcion de grabaciones para generar indices de texto buscables en bibliotecas personales de audio.
- Aplicaciones de aprendizaje de idiomas: generacion de transcripciones de material auditivo en japones para practica de comprension, con la ventaja de funcionar sin red.
- Prototipado de pipelines ASR ligeros: desarrolladores que necesitan un modelo Whisper pequeno y cuantizado para probar integraciones con whisper.cpp en entornos con recursos limitados.
- Investigacion sobre ASR de bajo coste en japones: punto de partida para experimentos de fine-tuning o comparativas de cuantizacion en modelos de 51M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (inferencia en CPU); el archivo Q4_0 ocupa 44,8 MiB en disco y en memoria.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Si se usa GPU, cualquier GPU con soporte whisper.cpp es suficiente dado el tamano reducido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque el modelo esta pensado para CPU y dispositivos moviles.
- Opciones de despliegue: whisper.cpp (formato GGML), aplicacion Yogurt en Android. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| yogurt-whisper-q4_0 | 51M | 30 s (Whisper) | ja, zh | no disponible (no comercial en Yogurt) | GGML Q4_0 |
| whisper-ja-51M (base) | 51M | 30 s (Whisper) | ja | no disponible | safetensors (original) |
| whisper-ja-760M (Yogurt) | 760M | 30 s (Whisper) | ja | no disponible | GGML |
| whisper-large-v2-translate-zh-v0.2-st | large-v2 | 30 s (Whisper) | zh | no disponible | GGML |

La comparativa se limita a los modelos del mismo autor y ecosistema encontrados en la informacion disponible. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Licencia: la model card indica que las cuantizaciones se comparten para transcripcion no comercial en el dispositivo con Yogurt; el modelo base no especifica una licencia separada para los pesos fine-tuneados. El modelo original OpenAI Whisper es MIT. Para uso comercial habria que verificar la licencia del modelo base con su autor.
- Tamano reducido (51M): los modelos Whisper de esta gama tienen menor precision que variantes base/small/medium/large, especialmente en audio con ruido, acentos o vocabulario tecnico.
- Ventana de audio estandar de Whisper (30 s): los audios mas largos requieren segmentacion previa.
- Idioma: principal soporte para japones; el soporte de chino aparece en metadatos pero no esta documentado en la model card.
- Riesgo de alucinacion: como todo modelo ASR generativo, puede producir transcripciones plausibles pero incorrectas en segmentos con silencio, musica o ruido.
- Dependencia de whisper.cpp y de la aplicacion Yogurt para el uso previsto; la conversion depende del archivo mapping.txt upstream para restaurar posiciones de tokens.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yzk9/yogurt-whisper-q4_0
- Modelo base: https://huggingface.co/efwkjn/whisper-ja-51M
- Repositorio hermano Q6_K/GGML: https://huggingface.co/yzk9/whisper-ja-51M-ggml
- whisper-ja-760M: https://huggingface.co/yzk9/whisper-ja-760M-ggml
- whisper-large-v2-translate-zh-v0.2-st: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml
- Aplicacion Yogurt: https://github.com/ribeye0/yogurt-player
- Descarga Q4_0: https://huggingface.co/yzk9/whisper-ja-51M-ggml/resolve/main/whisper-ja-51M-q4_0.bin
- Descarga Q6_K: https://huggingface.co/yzk9/whisper-ja-51M-ggml/resolve/main/whisper-ja-51M-q6_k.bin
- Checksums SHA-256: https://huggingface.co/yzk9/yogurt-whisper-q4_0/blob/main/SHA256SUMS
- Licencia original OpenAI Whisper (MIT): https://huggingface.co/yzk9/yogurt-whisper-q4_0/blob/main/licenses/OpenAI-Whisper-MIT.txt
