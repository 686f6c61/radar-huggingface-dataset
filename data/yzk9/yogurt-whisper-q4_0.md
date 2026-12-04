# yzk9/yogurt-whisper-q4_0

## Resumen

Yogurt Whisper q4_0 es un repositorio de pesos cuantizados en formato GGML para whisper.cpp, derivados de tres modelos Whisper ajustados para japones y traduccion japones-chino. Lo publica el usuario yzk9 como parte del ecosistema de la aplicacion Yogurt, un reproductor con soporte de subtitulos sin conexion. No es un modelo entrenado desde cero, sino una distribucion de conversiones y cuantizaciones de modelos de terceros: efwkjn/whisper-ja-51M, efwkjn/whisper-ja-760M y chickenrice0721/whisper-large-v2-translate-zh-v0.2-st.

El repositorio ofrece cuatro archivos binarios: transcripcion japonesa en 51M con cuantizacion Q4_0 (44,8 MiB) y Q6_K (62,2 MiB), transcripcion japonesa en 760M con Q4_0 (452 MiB) y traduccion directa de japones a chino basada en Whisper large-v2 con Q4_0 (848 MiB). La relevancia practica esta en el tamano: permite ejecutar reconocimiento de voz y traduccion en dispositivos moviles o equipos sin GPU dedicada, algo inviable con los pesos originales en F16.

La ficha describe el paquete tal como esta publicado. Los datos de arquitectura, entrenamiento y benchmarks corresponden a los modelos base de OpenAI Whisper y a los ajustes finos de los autores originales, no a un entrenamiento propio de yzk9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), pesos convertidos a GGML para whisper.cpp |
| Parametros totales | 51M (variante japonesa pequena), 760M (variante japonesa por defecto), 1550M aprox. (variante de traduccion basada en large-v2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | Q4_0 y Q6_K (Q6_K solo para el modelo de 51M) |
| Idiomas soportados | japones (ja) para transcripcion; chino (zh) como salida de traduccion desde japones |
| Licencia | Apache 2.0 para el modelo de 760M y el de traduccion; el de 51M no declara licencia propia en su repositorio original; los pesos de OpenAI Whisper subyacentes son MIT |
| Formato de pesos | GGML binario (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

Los modelos subyacentes son variantes de la arquitectura Whisper de OpenAI: un transformer encoder-decoder con atencion completa, entrenado originalmente para transcripcion y traduccion de voz a texto sobre 680.000 horas de audio etiquetado. Los ajustes finos de efwkjn (51M y 760M) especializan el modelo en japones, y el de chickenrice0721 parte de large-v2 para traducir directamente de japones a chino. El repositorio de yzk9 no aporta entrenamiento nuevo: convierte esos pesos a formato whisper.cpp, restaura las posiciones del vocabulario recortado segun el mapping.txt de los autores originales y aplica cuantizacion Q4_0 o Q6_K.

La innovacion tecnica del paquete es la propia cuantizacion: los dos modelos de 51M se cuantizan directamente desde los mismos pesos F16, y el decodificador de Yogurt enmascara los tokens eliminados del vocabulario recortado. Cada archivo incluye hash SHA-256 para verificacion de integridad. No hay informacion sobre RLHF, DPO ni composicion detallada del dataset de los ajustes finos en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en japones con los modelos de 51M y 760M.
- Traduccion directa de voz en japones a texto en chino con el modelo basado en large-v2.
- Generacion de subtitulos sin conexion integrada en la aplicacion Yogurt, con verificacion de tamano y SHA-256 del archivo importado.
- Ejecucion en dispositivos moviles gracias a los tamanos reducidos de las cuantizaciones (desde 44,8 MiB).
- Soporte de la ventana estandar de 30 segundos de audio por inferencia propia de Whisper.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion y traduccion de voz.

## Casos de uso

- Subtitulado sin conexion en reproductores moviles: el modelo de 51M Q4_0 (44,8 MiB) se carga en memoria de un telefono y genera subtitulos japoneses mientras se reproduce video, sin depender de red.
- Transcripcion de reuniones o clases en japones: el modelo de 760M Q4_0 (452 MiB) ofrece mayor precision que el de 51M y cabe en equipos de escritorio modestos, procesando audio en ventanas de 30 segundos.
- Traduccion de contenido audiovisual japones a chino: el modelo basado en large-v2 traduce directamente la voz a texto chino, util para localizacion rapida de videos sin pasar por una etapa intermedia de transcripcion.
- Archivado y busqueda de audio: transcribir grabaciones japonesas para indexarlas y permitir busqueda textual sobre el contenido hablado.
- Prototipado de asistentes de voz en japones: el modelo de 51M permite iterar rapidamente en entornos con recursos limitados antes de escalar a un modelo mayor.
- Integracion en pipelines de whisper.cpp: los archivos .bin se cargan directamente con la CLI o la libreria de whisper.cpp, lo que facilita incorporarlos a scripts de procesamiento por lotes en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo de 51M Q4_0 ocupa 44,8 MiB en disco y una cantidad similar en memoria; el de 760M Q4_0, 452 MiB; el de traduccion large-v2 Q4_0, 848 MiB. La memoria de trabajo durante la inferencia es mayor que el tamano del archivo, pero no se documenta una cifra concreta.
- GPU recomendadas: no es necesario GPU dedicada; whisper.cpp esta disenado para CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, pero no se aportan datos de rendimiento.
- Cabe en GPU consumer: si, todas las variantes, incluidas las integradas en portatiles y telefonos (el autor indica que el 51M Q6_K se probo en un motor de inferencia movil).
- Opciones de despliegue: whisper.cpp (formato nativo), aplicacion Yogurt mediante importacion del .bin; Ollama, vLLM y TGI no soportan directamente este formato GGML de Whisper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto de audio |
|---|---|---|---|---|---|
| Yogurt Whisper 51M Q4_0 | 51M | ja | GGML | no declarada en el original | 30 s |
| Yogurt Whisper 760M Q4_0 | 760M | ja | GGML | Apache 2.0 | 30 s |
| Yogurt Whisper translate-zh Q4_0 | 1550M aprox. | ja a zh | GGML | Apache 2.0 | 30 s |
| OpenAI Whisper large-v3 (F16) | 1550M | multilingue | safetensors / GGML | MIT | 30 s |

La ventaja de este paquete frente a los pesos originales de Whisper es el tamano reducido y la especializacion en japones y chino; la desventaja es que solo cubre esos dos idiomas y depende del ecosistema whisper.cpp, sin soporte en frameworks de servidor como vLLM.

## Limitaciones y advertencias

- Cubre unicamente japones (transcripcion) y chino (traduccion); no sirve para otros idiomas.
- La ventana de audio es de 30 segundos por inferencia, propia de Whisper; audios mas largos requieren segmentacion.
- La cuantizacion Q4_0 introduce perdida de precision respecto a los pesos F16 originales; no se documenta la magnitud de esa perdida.
- El modelo de 51M no declara licencia propia en su repositorio original, por lo que el uso comercial requiere revisar las condiciones del autor y de Hugging Face.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o habla no japonesa.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validacion externa de calidad.
- No se documentan sesgos especificos ni evaluaciones de robustez.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yzk9/yogurt-whisper-q4_0
- Modelo base japones 51M: https://huggingface.co/efwkjn/whisper-ja-51M
- Modelo base japones 760M: https://huggingface.co/efwkjn/whisper-ja-760M
- Modelo base de traduccion: https://huggingface.co/chickenrice0721/whisper-large-v2-translate-zh-v0.2-st
- Licencia Apache 2.0 del 760M: https://huggingface.co/efwkjn/whisper-ja-760M/blob/c20dcc99c561d20f2fa20986bb82f3fbc1dde16c/LICENSE
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Paper de Whisper (OpenAI): https://arxiv.org/abs/2212.04356
