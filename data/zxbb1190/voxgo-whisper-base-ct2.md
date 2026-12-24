# zxbb1190/voxgo-whisper-base-ct2

## Resumen

VoxGo Whisper Base CT2 es una conversión cuantizada a INT8 del modelo de reconocimiento automático del habla `Systran/faster-whisper-base`, publicada por el usuario zxbb1190 el 24 de diciembre de 2026 bajo licencia MIT. El modelo está empaquetado para inferencia en CPU con CTranslate2 y la librería faster-whisper, e incluye los archivos de configuración y vocabulario del snapshot original sin modificaciones.

La cuantización cubre 67 matrices de pesos del `model.bin` en formato INT8, mientras que las dos capas de convolución del codificador conservan su precisión original. No se realizó entrenamiento adicional ni ajuste fino sobre datos propios, por lo que el modelo hereda las capacidades del Whisper Base original (77 millones de parámetros) y añade una reducción del tamaño en disco a aproximadamente 77,7 MB para los cuatro archivos de runtime.

Es relevante porque permite desplegar transcripción multilingüe en hardware sin GPU, con un modelo que funciona completamente offline en CPU mediante `compute_type="int8"`. Está pensado como componente de transcripción local y como punto de partida para pipelines que añadan detección de idioma, diarización o postprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) |
| Parametros totales | ~74 millones (heredados de Whisper Base; no disponible como cifra publicada en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 s de audio por ventana (estandar en Whisper; no disponible en la model card) |
| Tipos de cuantizacion | INT8 (67 matrices de pesos en `model.bin`, convoluciones del codificador en precision original) |
| Idiomas soportados | no disponible (la tag indica "multilingual", sin listado explicito) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`) + `config.json`, `tokenizer.json`, `vocabulary.txt` |

## Arquitectura y entrenamiento

El modelo es un Whisper Base de 74 millones de parámetros en arquitectura transformer encoder-decoder para speech-to-text. Se ha convertido a formato CTranslate2 y se han cuantizado a INT8 67 matrices de pesos del `model.bin`; las dos capas convolucionales iniciales del codificador mantienen su precisión original. El resto de archivos (configuración y vocabulario) coinciden con el snapshot upstream `Systran/faster-whisper-base` del repositorio `ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66`.

No hubo entrenamiento, ajuste fino ni RLHF/DPO en este repositorio: se trata exclusivamente de una conversión y cuantización de pesos. Los cuatro archivos de runtime suman 77 769 645 bytes. El SHA-256 de `general/model.bin` es `7f8d1e54098026fd0449dabb8fa0effd4db50964fb4cc73b0b87abd87dc1c943`. La model card recomienda descargar el repositorio con una revisión fijada y conservar las licencias y avisos (`NOTICE.md`, `LICENSE`, `LICENSE-APACHE-2.0.txt`).

## Capacidades

- Reconocimiento automático del habla en CPU con CTranslate2, pensado para inferencia offline (`local_files_only=True`).
- Transcripción multilingüe, según la tag `multilingual` de la model card (listado de idiomas no disponible).
- Soporte de traducción de speech-to-text heredado del Whisper Base original (no confirmado explícitamente en la ficha).
- Integración directa con faster-whisper mediante `WhisperModel("./general", device="cpu", compute_type="int8")`.
- Deep learning de audio: codificación de audio y decodificación de texto en un único modelo transformer.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modos de razonamiento en la información disponible.

## Casos de uso

- **Transcripción local sin GPU**: usar faster-whisper con `device="cpu"` y `compute_type="int8"` para convertir notas de voz a texto en entornos sin acelerador gráfico, con un paquete de menos de 80 MB.
- **Postprocesado de audio en aplicaciones de escritorio**: integrar el modelo en un cliente que transcriba grabaciones offline, manteniendo todo el procesamiento en el equipo del usuario y sin enviar datos a la nube.
- **Pipeline de subtitulado simple**: procesar vídeos y generar subtítulos en formato SRT/VTT segmento a segmento, encadenando las ventanas de 30 s típicas de Whisper.
- **Búsqueda sobre audio**: transcribir archivos de podcast o grabaciones internas y alimentar un índice de texto para búsqueda semántica posterior.
- **Prototipado de asistentes de voz**: usar este modelo como capa de ASR en prototipos y demos, sustituyéndolo por un Whisper mayor si la precisión no es suficiente.
- **Punto de partida para modelos especializados**: reutilizar la estructura cuantizada como base para ajustes finos propios, dado que la ficha indica que no se ha usado para entrenamiento.
- **Registro de reuniones offline**: transcribir reuniones grabadas localmente en ordenadores sin GPU para generar resúmenes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM**: la model card indica que la inferencia está pensada para CPU; no se documentan requisitos de VRAM con GPU. Los pesos cuantizados ocupen aproximadamente 78 MB en disco.
- **GPU recomendadas**: no disponibles. La cuantización INT8 de CTranslate2 está orientada a CPU y no se menciona optimización para GPU concreta (A100, H100, RTX 4090, etc.).
- **GPU de consumo**: el modelo está optimizado para ejecutarse en CPU, por lo que no requiere GPU de consumo.
- **Opciones de despliegue**: faster-whisper (ejemplo oficial en la model card) y CTranslate2. No se mencionan llama.cpp, Ollama ni TGI (son runtimes para LLMs, no para este formato).
- **Latencia y throughput**: no disponibles; no se publican tiempos en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zxbb1190/voxgo-whisper-base-ct2 | ~74 M (Whisper Base) | 30 s por ventana (Whisper) | MIT | Hugging Face (repo nuevo, 0 descargas, 0 likes) |
| Systran/faster-whisper-base | ~74 M (Whisper Base) | 30 s por ventana | MIT (heredada de Whisper) | Hugging Face (modelo base del que deriva) |
| openai/whisper-base | ~74 M | 30 s por ventana | MIT | Hugging Face y GitHub de OpenAI |
| Whisper Large v3 (faster-whisper) | ~1,55 B | 30 s por ventana | MIT | Hugging Face |

La ventaja de esta variante es el tamaño reducido por la cuantización INT8 y el foco en CPU; su desventaja es que no añade ninguna mejora de precisión sobre los modelos de la misma familia, al no haber entrenamiento adicional.

## Limitaciones y advertencias

- La precisión varía según el idioma, las condiciones de la grabación y la presencia de voces superpuestas; la model card recomienda verificar las transcripciones contra el audio original antes de usarlas.
- Al no haber ajuste fino ni evaluación publicada, su rendimiento en dominios concretos (médico, legal, nombres propios) no está validado.
- Hereda los sesgos y errores del Whisper Base original (sesgo hacia inglés, alucinaciones en silencios o ruido).
- La lista de idiomas no está publicada en la ficha; la tag `multilingual` no especifica cobertura ni calidad por idioma.
- Licencia MIT declarada, pero la model card menciona también `LICENSE-APACHE-2.0.txt` y `NOTICE.md`; conviene revisar las licencias para el uso comercial y la atribución.
- Repositorio recién creado (0 descargas y 0 likes): no existe validación comunitaria ni issue tracker público todavía.
- El tamaño de 77,7 MB incluye solo los archivos de runtime del formato CTranslate2; no es un GGUF y no debe cargarse en runtimes de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/zxbb1190/voxgo-whisper-base-ct2
- Modelo base: https://huggingface.co/Systran/faster-whisper-base
- Snapshot upstream: https://huggingface.co/Systran/faster-whisper-base/tree/ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66
- faster-whisper (repositorio de la librería): no disponible en la información proporcionada.
