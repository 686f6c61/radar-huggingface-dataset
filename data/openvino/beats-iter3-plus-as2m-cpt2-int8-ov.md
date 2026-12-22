# OpenVINO/BEATs-iter3-plus-AS2M-cpt2-int8-ov

## Resumen

BEATs-iter3-plus-AS2M-cpt2-int8-ov es la version convertida a OpenVINO IR y cuantizada a INT8 del modelo BEATs (Bidirectional Encoder representation from Audio Transformers) de Microsoft, en concreto el checkpoint BEATs_iter3_plus_AS2M_finetuned_on_AS2M_cpt2. Se trata de un transformer de audio especializado en audio tagging (clasificacion multi-etiqueta de audio) sobre las 527 clases de AudioSet-2M. El modelo publica OpenVINO como conversion del checkpoint original en PyTorch, con pesos y activaciones en INT8 y la capa final de clasificacion mantenida en punto flotante.

El modelo resuelve el problema de clasificar eventos sonoros en clips de audio de 10 segundos a 16 kHz, devolviendo probabilidades independientes para cada una de las 527 clases de AudioSet. Su relevancia practica radica en que permite desplegar un modelo de audio tagging con licencia MIT en CPU, GPU o NPU de Intel mediante OpenVINO Runtime, sin necesidad de GPU dedicada, y con un repositorio de tan solo 0,1 GB.

La entrada del grafo es un tensor `fbank` de forma `[1, 998, 128]` (128 filtros mel Kaldi normalizados, ventana de 25 ms, desplazamiento de 10 ms) y la salida es `probs` de forma `[1, 527]`. El preprocesado de forma de onda a filtros mel no forma parte del grafo y la longitud de entrada esta fijada a 998 frames (10 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de audio (BEATs, encoder bidireccional con tokenizador acustico) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 998 frames (10 s a 16 kHz) |
| Tipos de cuantizacion | INT8 (pesos y activaciones), capa `predictor` en punto flotante |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `openvino_model.bin`) |

## Arquitectura y entrenamiento

BEATs es un transformer de audio bidireccional que combina un tokenizador acustico con un encoder transformer. El checkpoint original fue preentrenado de forma iterativa sobre datos de audio (la variante `iter3_plus`) y posteriormente fine-tuned sobre AudioSet-2M para la tarea de audio tagging con 527 clases. El modelo original es de Microsoft (repositorio `microsoft/unilm`, carpeta `beats`).

La version publicada por OpenVINO se obtiene convirtiendo el checkpoint PyTorch con `ov.convert_model` y aplicando cuantizacion post-entrenamiento con NNCF 3.4.0. Los parametros de cuantizacion son: preset MIXED, model_type TRANSFORMER, dataset de calibracion de 200 clips de ESC-50 del fold 1, y `ignored_scope` sobre la capa final de clasificacion (`predictor`), que se mantiene en punto flotante. El resultado es un grafo con pesos y activaciones en INT8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de clasificacion de audio).

## Capacidades

- Audio tagging multi-etiqueta sobre 527 clases de AudioSet (probabilidades independientes por clase, no softmax excluyente).
- Clasificacion de eventos sonoros en clips de 10 segundos a 16 kHz.
- Entrada basada en caracteristicas `fbank` (128 filtros mel Kaldi normalizados) que el usuario debe calcular externamente.
- Inferencia en CPU, GPU y NPU de Intel mediante OpenVINO Runtime.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de clasificacion de audio.
- No dispone de modo thinking ni etiquetas think.
- Capacidades multilingues: no aplica (modelo de audio).

## Casos de uso

- Moderacion de contenido audiovisual: clasificar automaticamente clips de 10 s para detectar eventos como disparos, gritos, musica o voz, integrando el modelo en un pipeline que trocea el audio en ventanas de 10 s y agrega las probabilidades por clase.
- Monitorizacion acustica industrial: detectar sonidos anomalos (alarmas, golpes, fugas) en entornos de fabrica desplegando el IR en CPUs Intel o NPUs de bajo consumo, gracias a la cuantizacion INT8 y al tamano reducido del repositorio (0,1 GB).
- Etiquetado de archivos de audio para busqueda: generar etiquetas AudioSet para indexar bibliotecas de sonido o podcasts y habilitar busqueda por eventos sonoros.
- Analisis de llamadas y grabaciones: detectar presencia de voz, musica de fondo, ruido o eventos concretos en grabaciones de atencion al cliente para enrutamiento y control de calidad.
- Sistemas de vigilancia y seguridad: combinar la salida de 527 clases con reglas de negocio para disparar alertas cuando la probabilidad de clases criticas supera un umbral.
- Procesamiento en el borde (edge): desplegar en dispositivos con NPU Intel para clasificacion de audio en tiempo casi real sin conexion a la nube, aprovechando la compatibilidad con OpenVINO Runtime 2026.5.0 o superior.
- Investigacion en audio: usar el modelo como extractor de etiquetas de referencia en experimentos de audio tagging o como baseline cuantizado para comparar con el checkpoint original en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (mAP, accuracy, F1) del checkpoint original ni de la version cuantizada, por lo que no se pueden presentar numeros comparativos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,1 GB; el modelo INT8 cabe holgadamente en memoria de CPU o en unos pocos cientos de MB de VRAM en GPU.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta pensado para CPU, GPU integrada o discreta de Intel y NPU de Intel via OpenVINO.
- Cabe en GPU consumer: si, al ser un modelo pequeno cuantizado a INT8; se ejecuta tambien en CPU sin GPU dedicada.
- Opciones de despliegue: OpenVINO Runtime (CPU, GPU, NPU), con compilacion mediante `ov.Core().compile_model` sobre `openvino_model.xml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisito de version: OpenVINO 2026.5.0 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEATs-iter3-plus-AS2M-cpt2-int8-ov (este) | no disponible | 998 frames (10 s, 16 kHz) | Audio tagging 527 clases AudioSet | MIT | OpenVINO IR en Hugging Face |
| BEATs_iter3_plus_AS2M_finetuned_on_AS2M_cpt2 (original) | no disponible | 10 s, 16 kHz | Audio tagging 527 clases AudioSet | MIT | Checkpoint PyTorch (mirror en camenduru/beats) |
| AST (Audio Spectrogram Transformer) | no disponible en la informacion | no disponible | Audio classification | no disponible | no disponible |
| PANN (CNN14) | no disponible en la informacion | no disponible | Audio tagging AudioSet | no disponible | no disponible |

La comparativa se limita al checkpoint original de Microsoft, que es la referencia directa de esta version cuantizada; no se dispone de datos de benchmarks ni de especificaciones de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La longitud de entrada esta fijada a 998 frames (10 s a 16 kHz): los clips mas largos deben recortarse y los mas cortos rellenarse con silencio a ambos lados.
- El preprocesado de forma de onda a filtros mel (`fbank`) no forma parte del grafo y debe implementarse correctamente (128 bins mel, ventana de 25 ms, desplazamiento de 10 ms, normalizacion con media 15,41663 y desviacion 6,55582).
- La cuantizacion INT8 puede introducir perdida de precision respecto al checkpoint original; no se han publicado metricas que cuantifiquen esa diferencia.
- El dataset de calibracion son 200 clips de ESC-50 del fold 1, lo que puede sesgar la calibracion hacia las clases presentes en ESC-50.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion de clases poco representadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite a la model card del modelo original de Microsoft.
- Restricciones de licencia: MIT, permite uso comercial; los nombres de las clases se obtienen en tiempo de ejecucion del indice de clases de AudioSet de Google.
- Requiere OpenVINO 2026.5.0 o superior; versiones anteriores no son compatibles con el IR generado.
- El ejemplo de la model card descarga las etiquetas desde un recurso externo de Google, lo que introduce una dependencia de red en tiempo de ejecucion si no se cachean localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/BEATs-iter3-plus-AS2M-cpt2-int8-ov
- Repositorio BEATs de Microsoft: https://github.com/microsoft/unilm/tree/master/beats
- Checkpoint original (mirror): https://huggingface.co/camenduru/beats
- Licencia MIT de unilm: https://github.com/microsoft/unilm/blob/master/LICENSE
- Documentacion de OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de cuantizacion de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/quantizing-models-post-training.html
- OpenVINO Runtime: https://docs.openvino.ai/2026/index.html
- Repositorio NNCF: https://github.com/openvinotoolkit/nncf
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- Indice de clases de AudioSet: https://research.google.com/audioset/download.html
- Dataset ESC-50: https://github.com/karolpiczak/ESC-50
- Clip de demo (rose_bark.wav): https://freesound.org/people/nfrae/sounds/100032/
