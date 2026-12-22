# OpenVINO/BEATs-iter3-plus-AS2M-cpt2-fp16-ov

## Resumen

BEATs-iter3-plus-AS2M-cpt2-fp16-ov es la conversion a formato OpenVINO IR (Intermediate Representation) del modelo BEATs_iter3_plus_AS2M_finetuned_on_AS2M_cpt2, un transformer de audio desarrollado originalmente por Microsoft Research dentro del proyecto unilm. El modelo realiza clasificacion de audio (audio tagging) sobre las 527 clases del conjunto AudioSet-2M, devolviendo probabilidades independientes por clase en lugar de una unica etiqueta.

La version publicada por OpenVINO mantiene la arquitectura y los pesos del checkpoint original de Microsoft, pero los convierte a IR con pesos comprimidos en FP16, lo que reduce el tamano del repositorio a 0,2 GB y permite ejecucion optimizada sobre CPU, GPU y NPU de Intel mediante OpenVINO Runtime 2026.5.0 o superior. El grafo recibe directamente caracteristicas fbank normalizadas de forma fija (998 frames, equivalentes a 10 segundos de audio a 16 kHz) y no incluye el preprocesado de waveform a filterbank.

Es relevante para desarrolladores que necesitan un etiquetador de audio ligero y desplegable en entornos de borde o AI PCs con hardware Intel, sin depender de PyTorch en tiempo de inferencia y con licencia MIT permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de audio BEATs (iter3-plus), convertido a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 998 frames fbank (10 s a 16 kHz) |
| Tipos de cuantizacion | FP16 (pesos comprimidos en el IR) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `openvino_model.bin`) |

## Arquitectura y entrenamiento

BEATs (Bidirectional Encoder representation from Audio Transformers) es un modelo basado en transformer entrenado de forma auto-supervisada sobre audio, con un objetivo de prediccion de tokens acusticos discretos. La variante iter3-plus corresponde a la tercera iteracion del procedimiento de entrenamiento iterativo de BEATs, y el checkpoint AS2M-cpt2 ha sido ajustado finamente (fine-tuning) sobre AudioSet-2M para la tarea de audio tagging con 527 clases.

La conversion a OpenVINO IR se realizo con `ov.convert_model` a partir del checkpoint de PyTorch original. El grafo resultante espera una entrada `fbank` de forma `[1, 998, 128]` (128 bancos de filtros mel de Kaldi, ventana de 25 ms, desplazamiento de 10 ms, normalizados con media 15,41663 y desviacion 6,55582) y produce una salida `probs` de forma `[1, 527]` con probabilidades independientes por clase. El preprocesado de la forma de onda a filterbank no forma parte del grafo y debe realizarse externamente (por ejemplo con `torchaudio.compliance.kaldi.fbank`). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el modelo es de clasificacion y no generativo.

## Capacidades

- Clasificacion de audio multi-etiqueta sobre las 527 clases de AudioSet (audio tagging), con probabilidades independientes por clase.
- Procesamiento de clips de audio de exactamente 10 segundos a 16 kHz (los clips mas largos deben recortarse y los mas cortos rellenarse con silencio).
- Inferencia optimizada sobre CPU, GPU y NPU de Intel mediante OpenVINO Runtime 2026.5.0 o superior.
- Ejecucion sin dependencia de PyTorch en tiempo de inferencia (solo se necesita OpenVINO Runtime y el preprocesado de caracteristicas).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo exclusivamente de clasificacion de audio.

## Casos de uso

- Monitorizacion acustica en entornos industriales: el modelo puede clasificar sonidos de maquinaria en clips de 10 segundos y detectar eventos anormales (alarmas, impactos, fugas) ejecutandose en un AI PC o dispositivo de borde con NPU Intel, sin necesidad de GPU dedicada.
- Etiquetado automatico de archivos de audio: para bibliotecas de efectos de sonido o archivos de podcast, el modelo asigna las 527 etiquetas de AudioSet a cada clip de 10 segundos, facilitando la indexacion y busqueda posterior.
- Deteccion de eventos en ciudades inteligentes: clasificacion de sonidos ambientales (sirenas, trafico, voces, obras) en nodos de borde con CPU Intel, aprovechando el bajo tamano del IR (0,2 GB) y la licencia MIT para uso comercial.
- Moderacion de contenido en plataformas de audio: identificacion de categorias sensibles presentes en el catalogo de AudioSet para priorizar revision humana, con inferencia en FP16 sobre CPU.
- Sistemas de accesibilidad: reconocimiento de sonidos del hogar (timbre, llanto de bebe, cristales rotos) en dispositivos asistenciales con hardware Intel, donde el modelo actua como clasificador multi-etiqueta sobre ventanas de 10 segundos.
- Analisis de grabaciones de fauna y naturaleza: clasificacion de sonidos de animales y ambientes naturales en proyectos de bioacustica, ejecutando el modelo en portatiles o mini-PCs con OpenVINO.
- Pipeline de pre-etiquetado para entrenamiento: generacion automatica de etiquetas debiles sobre grandes volumenes de audio para acelerar la anotacion de datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (mAP, precision, recall) del checkpoint original ni de la version convertida a OpenVINO IR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,2 GB en FP16, por lo que la huella de memoria del modelo es inferior a 1 GB; el buffer de entrada fbank (998 x 128 en FP32) es despreciable.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU, GPU integrada o NPU de Intel mediante OpenVINO Runtime.
- Cabe en cualquier GPU consumer y en CPU de escritorio o portatil; no requiere GPU dedicada.
- Opciones de despliegue: OpenVINO Runtime (dispositivos CPU, GPU y NPU), con compilacion via `ov.Core().compile_model` sobre el archivo `openvino_model.xml`. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| BEATs-iter3-plus-AS2M-cpt2-fp16-ov (este) | no disponible | 998 frames fbank (10 s) | Audio tagging 527 clases | MIT | OpenVINO IR FP16 |
| BEATs_iter3_plus_AS2M_finetuned_on_AS2M_cpt2 (original Microsoft) | no disponible | 10 s a 16 kHz | Audio tagging 527 clases | MIT | PyTorch checkpoint |
| AST (Audio Spectrogram Transformer) | no disponible | espectrograma variable | Audio tagging / clasificacion | no disponible | PyTorch / ONNX |
| PANNs (CNN14) | no disponible | audio variable | Audio tagging 527 clases | no disponible | PyTorch |

La comparativa detallada con AST y PANNs no esta respaldada por datos en la informacion proporcionada; se incluyen como alternativas de la misma categoria (audio tagging sobre AudioSet) pero sus cifras de parametros, contexto y rendimiento no estan disponibles en este material.

## Limitaciones y advertencias

- La entrada esta fija a 998 frames (10 segundos a 16 kHz); clips mas largos deben recortarse y los mas cortos rellenarse con silencio, lo que puede degradar la clasificacion si el evento de interes queda fuera de la ventana.
- El preprocesado de waveform a fbank no forma parte del grafo; una implementacion incorrecta de las caracteristicas (ventana, desplazamiento, normalizacion) produce salidas erroneas.
- Riesgo de confusion entre clases acusticamente similares y de falsos positivos en clases poco representadas de AudioSet; el modelo devuelve probabilidades independientes, no una distribucion normalizada, por lo que requiere umbrales calibrados por caso de uso.
- Sesgos heredados del dataset AudioSet-2M (procedente de YouTube), con posible infrarrepresentacion de determinados idiomas, entornos y tipos de sonido.
- La model card remite a la documentacion del modelo original de Microsoft para las limitaciones completas; no se detallan en esta ficha.
- Licencia MIT permisiva para uso comercial, pero la model card incluye un disclaimer de Intel sobre derechos humanos que recomienda no usar el modelo en aplicaciones que causen o contribuyan a impactos adversos.
- Compatibilidad limitada a OpenVINO 2026.5.0 o superior; versiones anteriores pueden no cargar el IR.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/BEATs-iter3-plus-AS2M-cpt2-fp16-ov
- Repositorio BEATs de Microsoft (unilm): https://github.com/microsoft/unilm/tree/master/beats
- Checkpoint original espejado: https://huggingface.co/camenduru/beats
- Documentacion de OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- OpenVINO Runtime: https://docs.openvino.ai/2026/index.html
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- Indice de clases de AudioSet: https://research.google.com/audioset/download.html
- Dataset ESC-50 (clip de demo): https://github.com/karolpiczak/ESC-50#license
