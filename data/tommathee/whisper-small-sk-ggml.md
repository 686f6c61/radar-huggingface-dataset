# TomMathee/whisper-small-sk-ggml

## Resumen

`whisper-small-sk-ggml` es una conversión al formato GGML del modelo de reconocimiento automático del habla `kinit/whisper-small-sk`, desarrollado por KInIT (Kempelen Institute of Intelligent Technologies) para transcribir voz en eslovaco. El repositorio, publicado por TomMathee, no modifica los pesos originales: únicamente los transforma para que puedan ejecutarse con whisper.cpp, lo que permite la transcripción offline en dispositivos como teléfonos móviles.

El modelo deriva de Whisper small, el modelo de reconocimiento de voz de OpenAI de aproximadamente 244 millones de parámetros, adaptado al eslovaco mediante fine-tuning por KInIT. Se distribuye en dos versiones (v1.0 y v2.0) en precisión float16, cada una con un tamaño de 487.601.984 bytes. La versión v2.0 es la recomendada por su mayor precisión en eslovaco y por preservar mejor el rendimiento del modelo base en checo, inglés, polaco, ucraniano, húngaro y alemán.

Su relevancia radica en que facilita el despliegue local y sin conexión de transcripción en eslovaco, un idioma con menos cobertura en modelos de voz de código abierto, mediante un formato estándar compatible con la infraestructura de whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | aproximadamente 244 millones (heredados de Whisper small; no se indica explícitamente en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (Whisper small usa ventanas de 30 segundos de audio) |
| Tipos de cuantizacion | float16 (f16) |
| Idiomas soportados | eslovaco (sk); la v2.0 menciona mantener el rendimiento del modelo base en checo, inglés, polaco, ucraniano, húngaro y alemán |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (archivo `.bin` para whisper.cpp) |

Detalles adicionales de los archivos:

| Version | Archivo | Tamano (bytes) | SHA-256 |
|---|---|---|---|
| v2.0 (actual) | `ggml-kinit-whisper-small-sk-v2.0-f16.bin` | 487.601.984 | `b488282c97d84adfd519e2741bb6d671c1fe6843ae381fb84c121eaa563d83b5` |
| v1.0 | `ggml-kinit-whisper-small-sk-f16.bin` | 487.601.984 | `a40300333c5d5460d92fc093e61877752132a2adb2d920a572a5b4c5f11e2cf3` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper small, un transformer encoder-decoder diseñado para reconocimiento automático del habla, heredado del modelo base de OpenAI. El fine-tuning para eslovaco fue realizado por KInIT sobre `kinit/whisper-small-sk`; la conversión a GGML se llevó a cabo con el script `models/convert-h5-to-ggml.py` de whisper.cpp a partir del checkpoint de Hugging Face Transformers y los filtros mel de `openai/whisper`.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La única innovación relevante documentada es el cambio de formato para permitir inferencia offline con whisper.cpp, sin modificación de los pesos aparte de la conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) en eslovaco.
- Transcripción offline mediante whisper.cpp, ejecutable en dispositivos locales como teléfonos.
- Compatible con la interfaz de línea de comandos de whisper.cpp (`whisper-cli`) con selección de idioma (`-l sk`).
- Capacidad multilingüe residual del modelo base: la versión v2.0 mantiene el rendimiento cercano al modelo base en checo, inglés, polaco, ucraniano, húngaro y alemán.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción offline en móviles: el modelo en formato GGML puede ejecutarse en un teléfono para transcribir grabaciones eslovacas sin conexión a internet, gracias a su tamaño de 487 MB en float16.
- Subtitulado de vídeo en eslovaco: integración con whisper.cpp para generar subtítulos automáticos de contenido audiovisual local.
- Dictado por voz en aplicaciones de escritorio: uso como backend ASR en herramientas de productividad que requieren privacidad y funcionamiento local.
- Archivado de reuniones y entrevistas: transcripción por lotes de grabaciones en eslovaco en entornos sin acceso a la nube.
- Investigación en PLN para eslovaco: evaluación y experimentación con modelos ASR de código abierto ajustados a un idioma de bajos recursos.
- Sistemas de atención al cliente con transcripción previa: conversión de llamadas grabadas a texto para su posterior procesamiento y análisis.
- Integración en pipelines de accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en eslovaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo float16 ocupa 487.601.984 bytes (aproximadamente 465 MiB), por lo que la memoria necesaria para inferencia es del orden de 0,5 GB más las sobrecargas de ejecución.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño, cualquier GPU con al menos 1 GB de memoria libre es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas consumer de gama baja y media (por ejemplo, cualquier GPU con 4 GB o más), así como en CPU y dispositivos móviles.
- Opciones de despliegue: whisper.cpp (formato nativo GGML). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-sk-ggml (este) | ~244 M | no disponible | no disponible | Apache 2.0 | GGML para whisper.cpp |
| kinit/whisper-small-sk (base) | ~244 M | no disponible | no disponible | Apache 2.0 | Hugging Face Transformers |
| Whisper small (OpenAI) | ~244 M | no disponible | no disponible | MIT | Hugging Face y whisper.cpp |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal radica en el formato: este repositorio ofrece GGML para inferencia offline, mientras que el original de KInIT se distribuye para Transformers.

## Limitaciones y advertencias

- La información sobre sesgos no está disponible; al ser un fine-tuning de Whisper small, hereda las limitaciones y sesgos del modelo base.
- Riesgo de alucinación inherente a los modelos de reconocimiento del habla, especialmente en audio de baja calidad o ruidoso.
- El ajuste está orientado al eslovaco; aunque la v2.0 preserva el rendimiento del modelo base en varios idiomas europeos, no se garantiza su uso fuera de eslovaco.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribuir a KInIT como autor original.
- La información disponible no detalla el dataset de entrenamiento ni los métricos de evaluación, lo que dificulta validar su rendimiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/TomMathee/whisper-small-sk-ggml
- Modelo base: https://huggingface.co/kinit/whisper-small-sk
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- OpenAI Whisper: https://github.com/openai/whisper
- KInIT: https://kinit.sk
