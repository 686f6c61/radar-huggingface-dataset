# ngpaopao/paopao-clip-sherpa-onnx

## Resumen

`ngpaopao/paopao-clip-sherpa-onnx` es un repositorio de artefactos para reconocimiento automatico del habla (ASR) en local, empaquetados para su uso directo con la libreria sherpa-onnx. Lo publica el usuario ngpaopao como parte del proyecto Bubble Clip (泡泡切片) y contiene tres ficheros: `model.int8.onnx` (SenseVoice cuantizado a int8), `tokens.txt` (vocabulario) y `silero_vad.onnx` (detector de actividad vocal de Silero). El modelo de reconocimiento deriva de FunAudioLLM/SenseVoiceSmall, convertido originalmente por k2-fsa en el release `sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17`.

El interes practico del repositorio es que agrupa en un unico paquete los dos componentes necesarios para una transcripcion offline robusta: el modelo ASR multilingue (chino mandarin, cantonés, ingles, japones y coreano) y el VAD que segmenta el audio antes de transcribir. Todo funciona sin conexion y con un peso total de unos 0,2 GB, lo que permite ejecutarlo en dispositivos con recursos limitados, como moviles, Raspberry Pi o portatiles sin GPU dedicada.

No es un modelo nuevo ni un fine-tuning: es una redistribucion de pesos ya existentes bajo dos licencias distintas (FunASR Model Open Source License Agreement para SenseVoice y la licencia de silero-vad), por lo que el repositorio no se etiqueta como Apache-2.0 ni MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoice (encoder Transformer no autorregresivo con prediccion de eventos y CT-Transformer para puntuacion; detalles exactos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible (SenseVoiceSmall; el fichero int8 ocupa 239.233.841 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR offline; procesa segmentos de audio, no texto) |
| Tipos de cuantizacion | int8 (unico fichero publicado: `model.int8.onnx`) |
| Idiomas soportados | zh (mandarin), yue (cantonés), en, ja, ko |
| Licencia | other (`model-license`): FunASR Model Open Source License Agreement para los pesos SenseVoice; licencia propia de silero-vad para el VAD |
| Formato de pesos | ONNX (int8) + `tokens.txt` + `silero_vad.onnx` |
| Tamano del repositorio | 0,2 GB |
| Entrada de audio | 16 kHz (requisito indicado en la model card) |
| Libreria | onnx / sherpa-onnx |

## Arquitectura y entrenamiento

El componente principal es SenseVoiceSmall, un modelo de reconocimiento de voz no autorregresivo de FunAudioLLM convertido a ONNX y cuantizado a int8 por el proyecto k2-fsa. La model card no detalla la arquitectura interna, el numero de tokens de entrenamiento ni el dataset; solo indica que el modelo soporta cinco idiomas (mandarin, cantonés, ingles, japones y coreano) y que la version publicada aqui es identica a la del release `sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17`.

El segundo componente es Silero VAD v4, exportado por k2-fsa en su rama de 16 kHz (643.854 bytes). Se usa para dividir el audio en segmentos de voz antes de pasarlos al reconocedor, lo que reduce el coste de inferencia en grabaciones con silencios largos y mejora la precision en audio con ruido o multiples hablantes. La cuantizacion int8 reduce el peso del modelo a ~239 MB y permite inferencia en CPU; la model card propone `--num-threads=1` como configuracion de ejemplo.

No se documenta en la informacion disponible si hubo RLHF, DPO ni datos de entrenamiento especificos.

## Capacidades

- Reconocimiento automatico del habla offline en cinco idiomas: chino mandarin, cantonés, ingles, japones y coreano.
- Segmentacion previa por actividad vocal mediante Silero VAD v4 (rama de 16 kHz).
- Soporte de ITN (inverse text normalization) activable con `--sense-voice-use-itn=1` en sherpa-onnx.
- Inferencia en CPU con cuantizacion int8 y un unico hilo configurable.
- Ejecucion sin conexion a red, apta para entornos con privacidad estricta.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el paquete incluye VAD y ASR, de modo que se puede segmentar una grabacion larga con `silero_vad.onnx` y transcribir cada tramo con `model.int8.onnx` sin enviar audio a la nube.
- Subtitulado de videos en chino, ingles, japones o coreano: el modelo cubre los cinco idiomas del repositorio y la cuantizacion int8 permite procesar horas de audio en CPU.
- Aplicaciones moviles o de escritorio con privacidad: el peso total de 0,2 GB y la ausencia de dependencia de red encajan en apps que no pueden subir audio a servidores externos.
- Asistentes de voz para dispositivos embebidos (Raspberry Pi, mini-PC): sherpa-onnx esta pensado para despliegue en dispositivo y el VAD evita transcribir silencios.
- Pipelines de analisis de llamadas o atencion al cliente: la segmentacion por VAD permite separar intervenciones y transcribir cada una con el modelo multilingue.
- Indexacion y busqueda de archivos de audio: transcribir en lote con sherpa-onnx y almacenar el texto para busqueda posterior, sin coste de API.
- Prototipado de investigacion en ASR multilingue: al ser los mismos ficheros que el release oficial de k2-fsa, sirve como punto de partida reproducible para experimentos con cuantizacion int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; el modelo int8 ocupa ~239 MB en disco y una cantidad similar en memoria al cargarse. En GPU, la VRAM necesaria seria del orden de unos pocos cientos de MB, aunque no se documenta soporte GPU en la model card.
- GPU recomendadas: no disponible; el flujo documentado es CPU con sherpa-onnx.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: sherpa-onnx (CLI `sherpa-onnx-offline` y bindings de Python via `pip install sherpa-onnx`); descarga con `huggingface_hub.snapshot_download`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card sugiere `--num-threads=1` como ejemplo, lo que indica que funciona con un solo hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto / audio |
|---|---|---|---|---|---|
| ngpaopao/paopao-clip-sherpa-onnx (SenseVoiceSmall int8) | no disponible (~239 MB int8) | zh, yue, en, ja, ko | ONNX int8 + VAD | FunASR Model License + silero-vad | Audio 16 kHz, offline |
| FunAudioLLM/SenseVoiceSmall (original) | no disponible | zh, yue, en, ja, ko | PyTorch / safetensors | FunASR Model License | Audio, offline |
| sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17 (k2-fsa) | identico al de este repo | zh, yue, en, ja, ko | ONNX int8 | FunASR Model License | Audio 16 kHz, offline |
| Whisper small (OpenAI) | ~244 M | ~99 idiomas | PyTorch, ONNX, GGUF | MIT | Audio 30 s por ventana |

La diferencia clave frente a Whisper small es el conjunto de idiomas (Whisper cubre muchos mas, pero SenseVoice esta optimizado para los cinco idiomas asiaticos y el ingles) y la licencia (MIT en Whisper frente a la licencia FunASR, mas restrictiva). Frente al SenseVoiceSmall original, este repositorio solo anade el empaquetado ONNX int8 y el VAD de Silero; los pesos son identicos al release de k2-fsa.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos SenseVoice estan cubiertos por la FunASR Model Open Source License Agreement, que exige mantener la fuente y el nombre del modelo; no es Apache-2.0 ni MIT. Revisar antes de uso comercial.
- Dos licencias distintas en el mismo repositorio (SenseVoice y silero-vad), lo que complica la redistribucion.
- Solo se publica cuantizacion int8; no hay versiones fp16 o fp32 en este repositorio, lo que puede afectar la precision en audio ruidoso.
- Cobertura linguistica limitada a cinco idiomas; no soporta espanol ni otras lenguas europeas.
- Requiere audio de entrada a 16 kHz; el remuestreo corre a cargo del usuario.
- Riesgo de alucinacion en segmentos de silencio o ruido si no se usa el VAD previo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria ni benchmarks propios.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ngpaopao/paopao-clip-sherpa-onnx
- Modelo base SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia del modelo FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Notas de licencia de FunASR: https://github.com/modelscope/FunASR?tab=readme-ov-file#license
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia de Silero VAD: https://github.com/snakers4/silero-vad/blob/master/LICENSE
- Ficheros directos:
  - https://huggingface.co/ngpaopao/paopao-clip-sherpa-onnx/resolve/main/model.int8.onnx
  - https://huggingface.co/ngpaopao/paopao-clip-sherpa-onnx/resolve/main/tokens.txt
  - https://huggingface.co/ngpaopao/paopao-clip-sherpa-onnx/resolve/main/silero_vad.onnx
