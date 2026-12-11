# tawankri/pruksa-stream-coreml

## Resumen

Pruksa-Stream Core ML es una conversión no oficial a Core ML del modelo de reconocimiento automático del habla (ASR) geniustree/pruksa-stream, desarrollado por Genius-Tree Co., Ltd. El modelo original es un FastConformer-RNNT de 0,6 mil millones de parámetros, ajustado a partir de Pathumma ASR Streaming 0.6B de NECTEC sobre NVIDIA NeMo, especializado en tailandés y tailandés-inglés con decodificación en streaming y una ventana de anticipación de 560 ms.

La conversión, publicada por el usuario tawankri, empaqueta el modelo en formato ML Program de Core ML (coremltools 9.0) con destino mínimo macOS 15, ofreciendo dos variantes: pesos INT8 (612 MB) y FP16 (1199 MB). El encoder se expone como un paquete multifunción con formas de chunk estáticas y el paso de decodificación codiciosa (prediction network + joint) se separa en un grafo independiente.

Su relevancia radica en que permite ejecutar ASR en streaming en hardware Apple (GPU o Neural Engine) sin depender de PyTorch o NeMo, con latencias de encoder de 37-80 ms por chunk de 560 ms y un factor de tiempo real de 0,18 en un M1 de 8 GB. Es una pieza útil para aplicaciones de dictado, subtitulado o asistentes de voz en el ecosistema Apple, aunque su alcance idiomático se limita a tailandés e inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT cache-aware (encoder Conformer + prediction network + joint), convertido a Core ML ML Program |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks de 560 ms con anticipación de 560 ms, att_context [70, 6]) |
| Tipos de cuantizacion | INT8 (linear_symmetric por canal de salida, cómputo FP16) y FP16 |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Core ML `.mlpackage` (ML Program), con `model.json`, tokenizer y assets de front-end |
| Tamano | 612 MB (INT8), 1199 MB (FP16) |
| Libreria | coreml |
| Modelo base | geniustree/pruksa-stream (revision c696e871) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo subyacente es un FastConformer-RNNT cache-aware de NVIDIA NeMo, con 0,6 mil millones de parámetros, ajustado por Genius-Tree sobre Pathumma ASR Streaming 0.6B de NECTEC. La arquitectura combina un encoder Conformer con atención cache-aware que procesa la señal en chunks de 560 ms con una anticipación de 560 ms (configuración `att_context` [70, 6]), una prediction network recurrente y una red joint que produce la distribución de tokens para decodificación RNNT.

La conversión a Core ML no altera los pesos originales ni aplica fine-tuning. El encoder se empaqueta como un paquete multifunción con dos formas estáticas (`first` y `next`) para gestionar el estado de caché entre chunks. La prediction network y la joint se fusionan en un grafo de paso codicioso (`step.mlpackage`), lo que sustituye la búsqueda por haz de 6 del modelo original por decodificación greedy, de modo que las cifras de CER no son directamente comparables con las de la model card original. El front-end log-mel queda fuera de los grafos, en `Assets/frontend.bin`. Al final del habla se añaden 640 ms de silencio (al menos 0,8 s en total) para forzar el vaciado de la cola y decodificar las últimas palabras, replicando el `tail_flush_ms` del script original. La variante INT8 se genera con `optimize.coreml` de coremltools y solo se conserva si su CER se mantiene dentro de 0,3 puntos del FP16.

## Capacidades

- Reconocimiento de voz en streaming con decodificación chunk a chunk y latencia controlada.
- Transcripción de tailandés y de habla mixta tailandés-inglés.
- Decodificación codiciosa (greedy) sobre RNNT, sin búsqueda por haz.
- Ejecución en GPU o Neural Engine de Apple mediante Core ML.
- Gestión de estado de caché entre chunks para contexto acústico continuo.
- Vaciado de cola al final del habla para recuperar las últimas palabras.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Dictado en aplicaciones macOS: el modelo procesa audio en chunks de 560 ms con el encoder a 37 ms por chunk en GPU, lo que permite transcripción casi en tiempo real dentro de una app nativa.
- Subtitulado en directo de reuniones o clases en tailandés: la decodificación streaming con anticipación de 560 ms encaja con la generación incremental de subtítulos.
- Asistentes de voz para el mercado tailandés en dispositivos Apple: el bajo consumo de memoria (157-197 MB de pico) permite integrarlo en apps de escritorio sin servidor.
- Transcripción de llamadas de atención al cliente bilingües tailandés-inglés: el soporte de ambos idiomas cubre conversaciones mixtas habituales en entornos corporativos tailandeses.
- Indexación y búsqueda de archivos de audio: la transcripción offline por lotes con la variante FP16 en Neural Engine reduce el coste energético frente a ejecución en CPU.
- Prototipado de pipelines ASR en el ecosistema Apple: sirve como referencia para validar latencia y precisión antes de desplegar el modelo original en NeMo sobre servidores Linux.
- Aplicaciones de accesibilidad: transcripción local sin conexión para usuarios con dificultades auditivas, con la ventaja de que los datos no salen del dispositivo.

## Benchmarks y rendimiento

Evaluación sobre 100 clips del split de test de FLEURS tailandés (th_th, CC BY 4.0), con CER calculado tras el normalizador de texto VISAI. La columna "original" corresponde al modelo en PyTorch/NeMo sobre CPU Linux con los mismos clips y evaluador.

| Variante | Unidad de cómputo | CER original | CER Core ML | Encoder ms p50 | Memoria pico MB |
|---|---|---|---|---|---|
| w8 (INT8) | GPU | 7,86 | 7,83 | 80,02 | 194 |
| fp16 | Neural Engine | 7,86 | 7,68 | 73,7 | 157 |
| fp16 | GPU | 7,86 | 7,68 | 36,95 | 197 |

Datos adicionales de rendimiento en Apple M1 de 8 GB: la variante INT8 en `.cpuAndGPU` presenta 80 ms p50 y 83 ms p95 por chunk de 560 ms, 174 ms p50 en el fin de habla, carga inicial de 9 s y factor de tiempo real de 0,18. La variante FP16 en `.cpuAndNeuralEngine` tarda 74 ms por chunk con carga inicial de 13 s. En `.cpuAndNeuralEngine` Core ML no puede cargar el encoder multifunción INT8 y lo ejecuta en CPU. En la máquina de prueba de 8 GB, la primera ejecución FP16 en GPU falló una vez con un error de GPU de Core ML; la siguiente fue limpia.

## Requisitos de hardware

- VRAM/memoria: pico de 157 MB (FP16 en Neural Engine) a 197 MB (FP16 en GPU); 194 MB para INT8 en GPU. El repo ocupa 1,8 GB en disco.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con GPU o Neural Engine; el modelo está pensado para hardware Apple, no para GPU NVIDIA.
- Cabe en cualquier Mac con Apple Silicon y 8 GB de RAM; no requiere GPU dedicada.
- Despliegue: Core ML (ML Program) con destino mínimo macOS 15; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia: 37-80 ms por chunk de 560 ms según variante y unidad de cómputo; 174 ms en el fin de habla (INT8 en GPU); factor de tiempo real 0,18.
- Carga inicial: 9 s (INT8) y 13 s (FP16).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tawankri/pruksa-stream-coreml (esta ficha) | 0,6 B | th, en | Core ML | CC BY-SA 4.0 | Conversión no oficial, greedy, solo Apple |
| geniustree/pruksa-stream | 0,6 B | th, en | NeMo/PyTorch | CC BY-SA 4.0 | Original, decodificación beam 6, multiplataforma |
| nectec/Pathumma-asr-streaming-th-0.6b | 0,6 B | th | NeMo/PyTorch | no disponible | Modelo base del que se fine-tuneó el original |
| whisper-large-v3 | 1,55 B | multilingüe | safetensors/GGUF | MIT | No streaming nativo, cobertura multilingüe amplia |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Genius-Tree, NECTEC ni NVIDIA.
- Decodificación greedy en lugar de beam 6, por lo que el CER no es directamente comparable con las cifras de la model card original.
- Solo tailandés e inglés; no cubre otras lenguas.
- Dependencia exclusiva del ecosistema Apple: requiere macOS 15 o superior y Core ML; no se puede desplegar en Linux, Windows ni GPU NVIDIA.
- La variante INT8 no se puede cargar en Neural Engine y cae a CPU en esa unidad de cómputo.
- Se observó un fallo puntual de GPU de Core ML en la primera ejecución FP16 en un M1 de 8 GB.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no vistos en entrenamiento.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia.
- El front-end log-mel queda fuera de los grafos, por lo que la integración debe gestionar el preprocesado de audio por separado.
- No se han publicado datos de sesgo específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tawankri/pruksa-stream-coreml
- Modelo original: https://huggingface.co/geniustree/pruksa-stream
- Modelo base de NECTEC: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Genius-Tree: https://huggingface.co/geniustree
