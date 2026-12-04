# xilanhua12138/MoMo-Agent-Mac-Speech-CoreML

## Resumen

MoMo-Agent-Mac-Speech-CoreML es un paquete de modelos precompilados en formato Core ML para Apple Silicon (uso de la Neural Engine y la GPU) que agrupa cuatro componentes de procesamiento de voz y audio ambiente para la aplicación MoMo Agent en macOS 15 o superior. Lo publica el usuario xilanhua12138 y está pensado como dependencia de despliegue del proyecto Miri-Labs/MoMo-Agent, no como un modelo único entrenado desde cero.

El bundle reúne un modelo de reconocimiento automático del habla con diarización de hablantes y marcas temporales (MOSS-Transcribe-Diarize, 0.9B), un extractor de embeddings de voz para identificación de hablantes (ReDimNet2-Plus, B6 LMFT, 192 dimensiones), un detector de actividad de voz (Silero VAD v6 a 16 kHz) y un clasificador acústico de escenas basado en AudioSet (AST, 527 clases, cuantizado a INT8). Cada componente conserva su licencia original.

Su relevancia es práctica: empaqueta en un único repositorio de 1,5 GB (39 ficheros, ~1,41 GiB) los pesos ya convertidos a Core ML, con verificación SHA-256, para que la app los descargue y ejecute localmente en el dispositivo sin depender de servicios en la nube. No es un modelo de lenguaje generativo ni un transformer de texto, sino un conjunto de modelos de audio listos para inferencia en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bundle de cuatro modelos Core ML: MOSS-Transcribe-Diarize (0.9B, ASR + diarizacion), ReDimNet2-Plus (embeddings de voz), Silero VAD v6, AST AudioSet (clasificador) |
| Parametros totales | No disponible de forma agregada; el componente principal (MOSS-Transcribe-Diarize) es de 0,9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AST AudioSet en INT8; el resto segun exportacion Core ML (no se detalla) |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache-2.0 en el bundle; componentes con licencias propias: MOSS Apache-2.0, ReDimNet2-Plus MIT, Silero VAD MIT, AST AudioSet BSD-3-Clause |
| Formato de pesos | Core ML (.mlpackage/.mlmodelc), precompilado para ANE + GPU |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: distribuye artefactos exportados a Core ML desde modelos de origen. El componente de reconocimiento combina ASR, diarización de hablantes, marcas temporales y soporte de hotwords sobre una base de 0,9B parámetros. El módulo de voz emplea ReDimNet2-Plus (variante B6 LMFT) para producir embeddings de voiceprint de 192 dimensiones. El detector de actividad de voz es Silero VAD v6 muestreado a 16 kHz. El clasificador acústico es un Audio Spectrogram Transformer afinado sobre AudioSet con 527 clases, cuantizado a INT8 y pensado para combinarse con Apple SoundAnalysis.

Cada componente se genera mediante scripts de exportación incluidos en el proyecto (por ejemplo, `export_moss_coreml.py`, `export_redimnet2_coreml.py`, `export_silero_vad_coreml.py` y `export_ast_audioset_coreml.py`). No se detallan en la información disponible los volúmenes de datos de entrenamiento, la composición de los datasets ni si hubo etapas de RLHF o DPO, ya que corresponden a los modelos de origen y no se documentan aquí.

## Capacidades

- Reconocimiento automático del habla (ASR) con transcripción de audio.
- Diarización de hablantes: identificación de quién habla en cada segmento.
- Marcas temporales por segmento de transcripción.
- Soporte de hotwords para sesgar el reconocimiento hacia términos concretos.
- Extracción de embeddings de voiceprint (192 dimensiones) para verificación e identificación de hablantes.
- Detección de actividad de voz (VAD) para endpointing y extracción de habla limpia.
- Etiquetado de escenas acústicas y contexto de vida con 527 clases de AudioSet, combinable con Apple SoundAnalysis.
- Ejecución local en Apple Silicon aprovechando Neural Engine y GPU.
- No incluye generación de texto, razonamiento, código ni visión.

## Casos de uso

- Transcripción de reuniones en macOS: el componente MOSS genera texto con marcas temporales y diarización, permitiendo separar intervenciones de cada participante en una sola pasada.
- Identificación de hablantes en aplicaciones de notas de voz: los embeddings de ReDimNet2-Plus permiten comparar voiceprints y reconocer interlocutores recurrentes.
- Segmentación de audio para asistentes de voz: Silero VAD detecta inicio y fin de habla para recortar silencios y alimentar solo audio útil al ASR.
- Etiquetado de contexto ambiental: el clasificador AST sobre AudioSet permite inferir escenas (por ejemplo, entorno doméstico u oficina) y ajustar el comportamiento del agente.
- Subtitulado local de contenido audiovisual en el Mac: la combinación de ASR, marcas temporales y VAD permite generar subtítulos sin enviar audio a la nube.
- Dictado con vocabulario específico: el soporte de hotwords sesga el reconocimiento hacia nombres propios, términos técnicos o jerga de dominio.
- Procesamiento de audio con privacidad: al ejecutarse en Core ML sobre el dispositivo, el audio no sale del equipo, lo que encaja en flujos sensibles o regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (uso de Neural Engine y GPU) con macOS 15 o superior.
- Tamaño del bundle: ~1,41 GiB repartidos en 39 ficheros; el repositorio ocupa 1,5 GB.
- No se especifican requisitos de VRAM ni de memoria unificada mínima.
- No se indican GPU concretas (A100, H100, RTX 4090); el paquete está orientado exclusivamente a chips Apple.
- Despliegue: descarga automática por la app MoMo Agent o mediante el CLI `hf` de Hugging Face; también con el script `prepare-mac-speech-models.py`, con soporte de `hf-mirror.com`.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoMo-Agent-Mac-Speech-CoreML | Bundle Core ML (ASR + diarizacion + VAD + clasificacion acustica) | 0,9B en el componente ASR; agregado no disponible | No disponible | Apache-2.0 (bundle) | Hugging Face, Core ML |
| OpenMOSS MOSS-Transcribe-Diarize | ASR + diarizacion | 0,9B | No disponible | Apache-2.0 | Hugging Face |
| Silero VAD | Detector de actividad de voz | No disponible | No disponible | MIT | Repositorio y Hugging Face |
| MIT AST AudioSet | Clasificador acustico | No disponible | No disponible | BSD-3-Clause | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El bundle no es un modelo único: su calidad depende de los cuatro modelos de origen y de su exportación a Core ML.
- Solo funciona en Apple Silicon con macOS 15 o superior; no es portable a otras plataformas.
- No se documentan sesgos conocidos, pero los modelos de ASR y clasificación acústica pueden presentar sesgos de acento, idioma y dominio.
- Riesgo de alucinación en la transcripción: como todo ASR, puede generar texto incorrecto en audio ruidoso o con solapamiento de hablantes.
- La diarización puede fallar con voces similares o con solapamiento de turnos.
- La model card no especifica idiomas soportados, por lo que la cobertura lingüística no está garantizada.
- Las licencias de los componentes difieren (Apache-2.0, MIT, BSD-3-Clause); conviene revisar cada una antes de uso comercial, aunque todas son permisivas.
- El clasificador AST está cuantizado a INT8, lo que puede reducir ligeramente la precisión frente al modelo original en coma flotante.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/xilanhua12138/MoMo-Agent-Mac-Speech-CoreML
- Proyecto MoMo-Agent: https://github.com/Miri-Labs/MoMo-Agent
- MOSS-Transcribe-Diarize: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- ReDimNet (IDRnD): https://github.com/IDRnD/ReDimNet
- Silero VAD: https://github.com/snakers4/silero-vad
- AST AudioSet: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
