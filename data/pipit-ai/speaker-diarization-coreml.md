# pipit-ai/speaker-diarization-coreml

## Resumen

Speaker Diarization Core ML es un conjunto de artefactos convertidos a Core ML a partir del modelo pyannote/speaker-diarization-community-1, publicado por pipit-ai (con documentación y procedencia que remiten a FluidInference). No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos PyTorch originales al formato Core ML para permitir la diarización de hablantes en local, directamente sobre dispositivos Apple (iOS 17 / macOS 14 o superior), sin depender de servicios en la nube.

El paquete incluye los componentes clásicos de un pipeline de diarización: segmentación (Segmentation), extracción de características FBank, embeddings de hablante (Embedding) y agrupamiento mediante PLDA (PLDA y PldaRho), además de ficheros JSON con los parámetros serializados. El repositorio ocupa aproximadamente 0,1 GB y está pensado para integrarse con FluidAudio, la librería de FluidInference para procesamiento de audio en el ecosistema Apple.

Es relevante porque traslada un pipeline de diarización de referencia (pyannote Community-1) a inferencia on-device en plataformas Apple, un escenario donde la privacidad del audio y la latencia son críticos. La licencia es acotada (scoped-cc-by-4.0): los artefactos Community-1 se distribuyen bajo CC-BY-4.0, mientras que otros artefactos heredados del repositorio tienen su propia cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarizacion: segmentacion neuronal (Powerset multi-class), extraccion de embeddings de hablante y agrupamiento PLDA/VBx; convertido a Core ML desde PyTorch (TorchScript) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio de 16 kHz mono; ventana no especificada) |
| Tipos de cuantizacion | no disponible como opcion general; existe un artefacto heredado `wespeaker_int8.mlmodelc` fuera del alcance de la licencia Community-1 |
| Idiomas soportados | no disponible (la diarizacion depende de caracteristicas acusticas, no de idioma) |
| Licencia | scoped-cc-by-4.0 (artefactos Community-1 bajo CC-BY-4.0; artefactos heredados con cobertura propia, ver NOTICE.md) |
| Formato de pesos | Core ML (`.mlmodelc` compilados y `.mlpackage` sin compilar para Segmentation, FBank, Embedding y PldaRho) |

## Arquitectura y entrenamiento

El modelo subyacente es pyannote/speaker-diarization-community-1, un pipeline de diarizacion compuesto por una red de segmentacion entrenada con perdida Powerset multi-class cross entropy (Plaquet y Bredin, INTERSPEECH 2023), un extractor de embeddings de hablante basado en WeSpeaker (Wang et al., ICASSP 2023) y un agrupamiento bayesiano de x-vectors tipo VBx (Landini et al., 2022). Sobre esa base, esta publicacion aporta la conversion a Core ML: grafos de segmentacion, FBank determinista, embedding y PLDA, compilados con coremlc 3500.32.1 y MIL 3500.14.1, a partir de metadatos de PyTorch 2.8.0 y coremltools 9.0b1 en dialecto TorchScript.

No se aportan datos sobre el volumen o la composicion del dataset de entrenamiento original, ni sobre si hubo RLHF o ajuste posterior; esa informacion corresponde al modelo upstream y no se detalla aqui. La model card es explicita en que son conversiones Core ML, no modelos reajustados. La procedencia esta fijada por SHA-256 en provenance.json, pero el autor advierte que no se registro el checkout local exacto ni el commit de Mobius de la conversion original de 2025, por lo que los binarios existentes no se presentan como una build reproducible plenamente atestiguada. La referencia upstream inmutable es pyannote/speaker-diarization-community-1@3533c8cf.

## Capacidades

- Diarizacion de hablantes: identifica quien habla y cuando, devolviendo segmentos con marcas de tiempo e identificadores de hablante.
- Deteccion de cambio de hablante (speaker-change-detection) y segmentacion de hablante (speaker-segmentation).
- Deteccion de actividad de voz (voice-activity-detection), que es la etiqueta de pipeline declarada.
- Extraccion de embeddings de hablante para tareas de reconocimiento o verificacion de locutor.
- Agrupamiento de segmentos mediante PLDA/VBx para consolidar identidades de hablante.
- Inferencia on-device en plataformas Apple (iOS 17 / macOS 14 o superior), sin llamadas a servicios externos.
- Entrada de audio a 16 kHz mono; salida de segmentos con timestamps.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes: es un modelo puramente de audio.

## Casos de uso

- Transcripcion con etiquetado de hablante en apps de notas de reunion para iOS y macOS: el pipeline separa los turnos de cada participante antes o despues de la transcripcion, de modo que el texto quede atribuido a la persona correcta sin enviar el audio a la nube.
- Actas y resumenes de reuniones en local: al ejecutarse on-device, el audio sensible permanece en el dispositivo, lo que facilita el cumplimiento de politicas de privacidad en entornos corporativos.
- Analisis de entrevistas y estudios cualitativos: la diarizacion permite medir tiempos de habla por participante y segmentar el audio para su codificacion posterior.
- Grabaciones de atencion al cliente y centros de llamadas: separar agente y cliente en cada llamada para calcular metricas de interaccion, con la ventaja de que la inferencia puede hacerse en el propio dispositivo de captura.
- Herramientas de accesibilidad: resaltar visualmente quien habla en tiempo real en apps de transcripcion para personas con dificultades auditivas.
- Procesamiento por lotes de archivos de audio en macOS: convertir y diarizar bibliotecas de podcasts o archivos de audio archivados usando el pipeline Core ML dentro de una app de escritorio.
- Integracion en apps de terceros mediante FluidAudio: los desarrolladores pueden incorporar el pipeline a sus productos Apple sin gestionar infraestructura de servidores ni costes por minuto de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de DER (Diarization Error Rate), tasas de error de segmentacion ni comparaciones numericas con el modelo upstream.

## Requisitos de hardware

- Al tratarse de artefactos Core ML para Apple, el requisito no es VRAM sino hardware Apple con Neural Engine o GPU compatible: iPhone, iPad y Mac con iOS 17 / macOS 14 o superior.
- Tamano del repositorio de aproximadamente 0,1 GB, lo que sugiere un consumo de memoria moderado, aunque no se publican cifras exactas de memoria en inferencia.
- No aplica el concepto de GPU NVIDIA (A100, H100, RTX 4090): el despliegue esta orientado a Core ML, no a CUDA.
- Opciones de despliegue: Core ML en apps nativas y la libreria FluidAudio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| pipit-ai/speaker-diarization-coreml | Pipeline de diarizacion convertido | Core ML | scoped-cc-by-4.0 | On-device Apple | Objeto de esta ficha |
| pyannote/speaker-diarization-community-1 | Pipeline de diarizacion original | PyTorch | no disponible en la informacion | Servidor/GPU | Modelo base del que se deriva la conversion |
| pyannote/segmentation-3.0 | Segmentacion de hablante | PyTorch | MIT | Servidor/GPU | Usado en los artefactos heredados del repositorio |
| pyannote/wespeaker-voxceleb-resnet34-LM | Embeddings de hablante | PyTorch | CC-BY-4.0 | Servidor/GPU | Usado en los artefactos heredados del repositorio |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion, no un modelo reajustado: hereda las limitaciones del pipeline pyannote Community-1 subyacente.
- La procedencia no esta plenamente atestiguada: el autor indica que no se registro el checkout upstream exacto ni el commit de la conversion original de 2025, por lo que los binarios no se presentan como build reproducible.
- Licencia acotada: los artefactos Community-1 estan bajo CC-BY-4.0, pero los artefactos heredados (`pyannote_segmentation.mlmodelc`, `wespeaker*.mlmodelc`) quedan fuera de ese alcance y tienen su propia atribucion y condiciones en NOTICE.md; es obligatorio revisarlo antes de uso comercial.
- Dependencia de plataforma: solo funciona en iOS 17 / macOS 14 o superior; no es portable a Linux, Windows ni Android sin otra conversion.
- Entrada restringida a audio de 16 kHz mono; no se documenta el manejo de otras frecuencias de muestreo o canales.
- No se publican metricas de calidad (DER) ni umbrales de rendimiento; el riesgo de confusion entre hablantes con voces similares o solapamientos no esta cuantificado.
- No hay informacion sobre sesgos por acento, edad, genero o idioma; la diarizacion puede degradarse en condiciones acusticas adversas.
- El pipeline declarado es voice-activity-detection, pero el uso previsto es la diarizacion completa; conviene validar el comportamiento real en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pipit-ai/speaker-diarization-coreml
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- Referencia upstream inmutable: https://huggingface.co/pyannote/speaker-diarization-community-1/tree/3533c8cf8e369892e6b79ff1bf80f7b0286a54ee
- Documentacion de diarizacion de FluidAudio: https://github.com/FluidInference/FluidAudio/tree/main/Documentation/Diarization
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Conversion historica (Mobius): https://github.com/FluidInference/mobius/tree/33fd6eab634966ae7db4d73da3376a90379642fb/models/speaker-diarization/pyannote-community-1/coreml
- Pipeline de conversion actual (Mobius): https://github.com/FluidInference/mobius/tree/ffbc3c8cae2d0ac83912a005a25a2874ced98a3a/models/speaker-diarization/pyannote-community-1/coreml
- pyannote/segmentation-3.0: https://huggingface.co/pyannote/segmentation-3.0
- pyannote/wespeaker-voxceleb-resnet34-LM: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
