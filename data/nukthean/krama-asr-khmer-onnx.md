# Nukthean/krama-asr-khmer-onnx

## Resumen

Krama Khmer ASR v3 ONNX INT8 (`Nukthean/krama-asr-khmer-onnx`) es la exportacion a ONNX con cuantizacion dinamica INT8 del modelo de reconocimiento automatico del habla en jemer `Nukthean/krama-asr-khmer`, desarrollado por el usuario Nukthean y afinado a partir de `google/embeddinggemma-2` sobre 1.744 horas de audio en jemer. El objetivo es ofrecer transcripcion offline de jemer sin dependencias de PyTorch ni de Transformers, ejecutable en CPU y en navegador mediante ONNX Runtime.

El repositorio ocupa 0,8 GB e incluye dos grafos cuantizados: un encoder de 339,5 MB (Conformer con lector RoPE de 6 capas) y un decoder causal de 3 capas de 26,4 MB, junto con un script de inferencia autonomo de 24 KB y los parametros de log-mel en NumPy puro. La arquitectura encoder-decoder permite tres modos de decodificacion (joint, beam5 y greedy) con distintos compromisos de precision y latencia.

Su relevancia actual radica en que cubre un nicho poco servido, el ASR de jemer, con un modelo abierto bajo licencia Apache 2.0 y un coste de despliegue muy bajo: no requiere GPU y puede correr en WASM en el navegador, lo que facilita su integracion en aplicaciones locales, moviles o de bajo recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Conformer (encoder) + lector RoPE de 6 capas + decoder causal de 3 capas |
| Parametros totales | No disponible (solo se informa del tamano de los ficheros: 366 MB en total en INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el audio de mas de 25 s se trocea automaticamente en valles silenciosos |
| Tipos de cuantizacion | INT8 dinamico (ONNX) |
| Idiomas soportados | Jemer (km) unicamente; el vocabulario es solo en jemer, sin caracteres latinos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder para ASR. El encoder es un Conformer cuantizado a INT8 dinamico de 339,5 MB que incorpora un lector RoPE de 6 capas; el decoder es un modulo causal de 3 capas de 26,4 MB. El preprocesado acustico (ventana y banco de filtros log-mel) se implementa en NumPy puro dentro de `logmel_params.npz`, sin dependencias de audio de PyTorch. El vocabulario contiene 4.096 tokens exclusivamente en jemer.

El modelo base `Nukthean/krama-asr-khmer` (v3) fue afinado a partir de `google/embeddinggemma-2` sobre 1.744 horas de voz en jemer procedentes del corpus `Nukthean/krama-asr-khmer-corpus`. La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal de esta release es la exportacion zero-PyTorch con cuantizacion dinamica INT8 y un pipeline de inferencia autonomo (onnxruntime, numpy, soundfile, soxr, huggingface_hub) con decodificacion configurable.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en jemer, con transcripcion offline.
- Tres modos de decodificacion: `joint` (por defecto, mayor precision), `beam5` (beam search de 5 con rescoring del decoder) y `greedy` (solo encoder, minima latencia).
- Troceado automatico de audio largo (mas de 25 s) en valles silenciosos.
- Inferencia en CPU sin PyTorch ni Transformers, y ejecucion en navegador via WASM/ONNX Runtime.
- Interfaz de linea de comandos incluida en `krama_onnx.py`.
- No soporta tool calling, agentes, vision, audio de salida ni modo de razonamiento extendido.
- Capacidad multilingue limitada: solo jemer, sin caracteres latinos ni ingles.

## Casos de uso

- Transcripcion offline de reuniones y entrevistas en jemer: el modelo procesa audio en local sin GPU y trocea automaticamente grabaciones de mas de 25 s, lo que permite transcribir conversaciones largas en equipos de sobremesa o portatiles.
- Subtitulado de contenido audiovisual en jemer: con el modo `joint` (CER de 5,19% en FLEURS no visto) se pueden generar subtitulos con precision aceptable para videos, podcasts o material educativo.
- Aplicaciones web en navegador: el modo `greedy` con solo el encoder (339,5 MB) permite transcripcion en cliente mediante WASM, util para demos, formularios de voz o herramientas sin backend.
- Atencion al ciudadano y servicios publicos en Camboya: integracion en kioscos o aplicaciones moviles para dictado de formularios y consultas por voz en jemer, con despliegue en CPU de bajo coste.
- Archivado y busqueda de audio historico: transcripcion masiva de archivos de radio o registros institucionales en jemer para indexacion y recuperacion de texto.
- Sistemas de accesibilidad: dictado por voz en jemer para personas con movilidad reducida en entornos sin conexion a internet.
- Pipeline de datos para entrenamiento de otros modelos: generacion de transcripciones pseudo-etiquetadas sobre audio en jemer no anotado, aprovechando la licencia Apache 2.0.

## Benchmarks y rendimiento

La model card solo publica resultados de CER en FLEURS no visto para los tres modos de decodificacion:

| Modo | Ficheros necesarios | CER FLEURS (no visto) | Uso recomendado |
|---|---|---|---|
| `joint` (por defecto) | encoder.int8.onnx + decoder.int8.onnx | 5,19% | Maxima precision offline |
| `beam5` | encoder.int8.onnx + decoder.int8.onnx | 6,18% | CPU rapida con rescoring |
| `greedy` | encoder.int8.onnx | 6,53% | Minima latencia / WASM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU el modelo INT8 ocupa aproximadamente 366 MB de pesos, por lo que cabe en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: no se especifican; el diseno esta orientado a CPU, por lo que no requiere A100, H100 ni RTX 4090. Cualquier GPU consumer con ONNX Runtime CUDA puede ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (incluso integradas) gracias al tamano de 366 MB en INT8.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), navegador via WASM, script `krama_onnx.py` con CLI, y despliegue en Spaces de Hugging Face (existe demo `Nukthean/krama-asr-khmer-demo`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modo `greedy` se presenta como el de menor latencia y el modo `joint` como el de mayor precision.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de ASR en jemer en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, este modelo se posiciona frente a soluciones genericas de ASR multilingue (por ejemplo, modelos tipo Whisper) por su especializacion en jemer, su tamano reducido en INT8 (366 MB) y su ejecucion sin PyTorch, pero no se aportan numeros que permitan compararlos.

## Limitaciones y advertencias

- Vocabulario exclusivamente en jemer: no reconoce caracteres latinos ni palabras en ingles, por lo que el habla code-switching jemer-ingles producira errores.
- Riesgo de alucinacion en audio ruidoso, con musica o con acentos no representados en el corpus de entrenamiento.
- La model card no documenta sesgos especificos, composicion del dataset ni evaluacion por dominios o dialectos.
- El troceado de audio largo se basa en valles silenciosos; audio con ruido continuo o sin pausas claras puede degradar la segmentacion.
- La cuantizacion INT8 dinamica introduce una perdida de precision frente al modelo base en PyTorch; no se publica la comparacion directa entre ambos.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre el corpus de entrenamiento.
- El modelo no ofrece tool calling, agentes ni capacidades multimodales, por lo que no es adecuado para tareas fuera de la transcripcion de voz en jemer.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nukthean/krama-asr-khmer-onnx
- Modelo base en PyTorch: https://huggingface.co/Nukthean/krama-asr-khmer
- Demo en navegador: https://huggingface.co/spaces/Nukthean/krama-asr-khmer-demo
- Corpus de entrenamiento: https://huggingface.co/datasets/Nukthean/krama-asr-khmer-corpus
- Modelo de partida: https://huggingface.co/google/embeddinggemma-2
