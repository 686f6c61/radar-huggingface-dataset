# rasmusjs/nordlyd-asr-qwen0.6b-litert

## Resumen

Nordlyd Qwen 0.6b LiteRT es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) Nordlyd Qwen 0.6b (preview de diciembre de 2026), desarrollado originalmente por la Biblioteca Nacional de Noruega (NbAiLab). El repositorio, mantenido por el usuario rasmusjs, empaqueta el codificador de audio y el modelo de lenguaje cuantizados en un único bundle `.litertlm` para ejecución en dispositivo mediante LiteRT-LM.

El modelo original está orientado a la transcripción de voz en noruego (bokmål y nynorsk) y a la traducción de voz noruega a texto en inglés. Esta conversión concreta realiza únicamente transcripción y prescinde de funcionalidades del modelo original como palabras clave contextuales, marcas de tiempo por palabra o preservación de idioma mediante etiquetas de no traducción.

Su relevancia radica en que permite desplegar un modelo ASR de 0,6 mil millones de parámetros en dispositivos con recursos limitados sin depender de infraestructura en la nube, si bien se trata de un modelo en fase de vista previa y no apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje basado en Qwen3-ASR con codificador de audio; empaquetado como bundle LiteRT-LM |
| Parametros totales | 0,6 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizado (el bundle `.litertlm` incluye codificador de audio y modelo de lenguaje cuantizados; no se especifica el esquema exacto) |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo original Nordlyd Qwen 0.6b combina un codificador de audio con un modelo de lenguaje de la familia Qwen3-ASR. La versión de diciembre de 2026 (preview) fue entrenada con GRPO (Group Relative Policy Optimization), según se indica en la model card. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

Esta conversión concreta no es un checkpoint de transformers, sino un bundle LiteRT-LM que integra el codificador de audio y el modelo de lenguaje cuantizados en un único archivo. La inferencia se realiza mediante la librería `litert-lm` y requiere audio de entrada en PCM mono a 16 kHz. El script `infer_litert.py` convierte automáticamente otras frecuencias de muestreo y canales. El modelo necesita una indicación de idioma (`--target-lang`) para transcribir, que el script añade automáticamente.

## Capacidades

- Reconocimiento automático del habla en noruego bokmål, noruego nynorsk e inglés.
- Traducción de voz noruega a texto en inglés (opción `--target-lang eng`).
- Selección del estándar escrito de salida mediante `--target-lang`: `nob` (bokmål, por defecto), `nno` (nynorsk) o `eng` (inglés).
- Salida en formato JSON con los campos `text`, `target_lang`, `style` y `duration_seconds`.
- Ejecución en dispositivo mediante LiteRT-LM.
- No soporta palabras clave contextuales, marcas de tiempo por palabra ni preservación de idioma mediante etiquetas de no traducción (funcionalidades presentes en el modelo original).
- No expone el estilo verbatim; solo el estilo optimizado para lectura.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y notas de voz en noruego: el modelo puede convertir grabaciones en texto bokmål o nynorsk directamente en el dispositivo, sin enviar audio a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido audiovisual noruego: con entrada de audio a 16 kHz mono y salida de texto, puede integrarse en pipelines de generación de subtítulos para vídeos en bokmål o nynorsk.
- Traducción de voz noruega a inglés: la opción `--target-lang eng` permite generar transcripciones en inglés a partir de habla noruega, útil para documentación o comunicación internacional.
- Aplicaciones móviles de dictado: al ejecutarse con LiteRT-LM en dispositivo, el bundle puede integrarse en apps de móvil para dictado de texto en noruego sin conexión.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones en noruego en dispositivos locales.
- Procesamiento de archivos de audio en entornos sin conectividad: el script `infer_litert.py` permite transcribir archivos WAV de forma local, adecuado para entornos aislados o de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el bundle `.litertlm` cuantizado ocupa 1,1 GB en el repositorio, lo que sugiere un requisito de memoria del orden de 1-2 GB.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecución en dispositivo mediante LiteRT-LM, no para GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible; el enfoque es on-device (móvil, edge), no se especifican GPU de consumo concretas.
- Opciones de despliegue: LiteRT-LM (librería `litert-lm` y script `infer_litert.py`). Para el modelo original con funcionalidades completas, el autor remite a transformers o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nordlyd Qwen 0.6b LiteRT (este repo) | 0,6 B (aprox.) | no disponible | nb, nn, en | Apache 2.0 | LiteRT-LM |
| Nordlyd Qwen 0.6b (original, NbAiLab) | 0,6 B (aprox.) | no disponible | nb, nn, en | Apache 2.0 | transformers / vLLM |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo en fase de vista previa (preview): puede repetir, omitir o sustituir palabras, incluidos nombres propios. No es apto para uso en producción.
- Solo expone el estilo optimizado para lectura; no ofrece el estilo verbatim.
- Funcionalidades reducidas respecto al modelo original: sin palabras clave contextuales, sin marcas de tiempo por palabra y sin preservación de idioma mediante etiquetas de no traducción.
- Requiere una indicación de idioma (`--target-lang`) para transcribir; no detecta el idioma automáticamente.
- Conversión no oficial y personal: no está afiliada a la Biblioteca Nacional de Noruega ni a NbAiLab; los pesos y el nombre Nordlyd pertenecen a ellos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la atribución y consultar el repositorio original para autores y citación.
- Entrada de audio limitada a PCM mono a 16 kHz (el script convierte automáticamente otras frecuencias y canales).
- Riesgo de alucinación y errores de transcripción en nombres propios y audio ruidoso; se recomienda revisión humana cuando la precisión sea crítica.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rasmusjs/nordlyd-asr-qwen0.6b-litert
- Modelo original (NbAiLab): https://huggingface.co/NbAiLab/nordlyd-asr-qwen0.6b-dec26preview
- LiteRT: https://ai.google.dev/edge/litert
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
