# YayaMe13/med-fastconformer-115m-de-onnx

## Resumen

Med-FastConformer 115M DE (ONNX INT8) es un modelo de reconocimiento automático del habla (ASR) en alemán especializado en dictado clínico, publicado por el usuario YayaMe13. Se trata de un ajuste fino de `nvidia/stt_de_fastconformer_hybrid_large_pc` (un modelo grande de NVIDIA) destilado y reducido a 115 millones de parámetros, y posteriormente exportado a ONNX con cuantización INT8. El objetivo declarado es ofrecer transcripción médica en alemán en equipos clínicos antiguos con 4 GB de RAM y en inferencia dentro del navegador mediante WebAssembly.

La relevancia del modelo radica en su tamaño: 149 MB en total (encoder de 131,7 MB y decoder-joint de 17,2 MB), lo que permite desplegarlo en entornos con recursos muy limitados donde un modelo ASR convencional de mayor tamaño no cabría. Incluye una innovación concreta para el dominio médico alemán: normalización de números en el lado del cliente (ITN clínico en alemán) combinada con un entrenamiento que evita la aparición de tokens `<unk>` en cifras dictadas.

El modelo está etiquetado para alemán (`de`), con licencia CC-BY-4.0, y se distribuye únicamente en formato ONNX. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.), ya que no es un modelo de lenguaje, sino un sistema ASR; la model card sí incluye métricas propias de ASR sobre un conjunto denominado MedASR-Bench-DE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (encoder FastConformer + decoder/joint RNNT) |
| Parametros totales | 115 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de longitud variable sin padding fijo de 30 s) |
| Tipos de cuantizacion | INT8 (solo operaciones MatMul) |
| Idiomas soportados | Alemán (`de`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder_joint.int8.onnx`, `tokens.txt`) |
| Tamano total | 149 MB (131,7 MB encoder + 17,2 MB decoder-joint) |
| Vocabulario | 1.024 tokens SentencePiece + `<blk>` |
| Modelo base | `nvidia/stt_de_fastconformer_hybrid_large_pc` |
| Libreria | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-RNNT: un encoder FastConformer (variante eficiente del Conformer con atención de longitud variable, sin el padding fijo de 30 segundos típico de otros modelos ASR) acoplado a una red RNNT (Recurrent Neural Network Transducer) compuesta por decoder y joint network. El vocabulario es de 1.024 tokens SentencePiece más el token `<blk>`. El modelo parte de `nvidia/stt_de_fastconformer_hybrid_large_pc` y se ha reducido a 115 M de parámetros, presumiblemente mediante destilación o pruning, aunque la model card no detalla el procedimiento exacto de reducción ni los datos de entrenamiento empleados.

La innovación técnica destacable es el tratamiento de números: el modelo se entrenó con palabras numéricas habladas en alemán sin dígitos, de modo que la normalización a formato numérico (ITN) se realiza en el cliente con un módulo específico de ITN clínico alemán. Esto evita la generación de tokens `<unk>` en cifras dictadas. La cuantización es INT8 restringida a operaciones MatMul, lo que facilita la ejecución en CPU y en WebAssembly. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (no aplica a un modelo ASR).

## Capacidades

- Reconocimiento automático del habla en alemán, orientado a dictado clínico y médico.
- Transcripción de audio de longitud variable sin necesidad de segmentar en ventanas fijas de 30 segundos.
- Normalización de números hablados en alemán mediante ITN en el lado del cliente (sin tokens `<unk>` en cifras).
- Inferencia en CPU de escritorio con velocidad estimada de 30 a 60 veces tiempo real (RTF 0,017-0,036).
- Ejecución en navegador mediante WebAssembly (etiqueta `webassembly` y `browser`).
- Ejecución en equipos con 4 GB de RAM (etiqueta `lightweight`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio generativo: es un modelo ASR puro.

## Casos de uso

- Dictado clínico en consulta: el modelo transcribe dictados médicos en alemán en equipos de consulta con 4 GB de RAM, donde no cabría un modelo ASR de mayor tamaño. Su tamaño de 149 MB y su cuantización INT8 permiten ejecutarlo localmente sin GPU.
- Transcripción en navegador para telemedicina: gracias a la exportación ONNX y a la etiqueta `webassembly`, puede integrarse en una aplicación web que transcriba al paciente o al médico en el propio navegador, sin enviar audio a servidores externos, lo que reduce riesgos de privacidad en datos clínicos.
- Documentación de historiales clínicos: el modelo puede convertir notas de voz de médicos en texto para alimentar sistemas de historia clínica electrónica, con la ventaja de que la normalización de números (dosis, constantes, fechas) se resuelve en el cliente mediante ITN clínico alemán.
- Asistencia a la codificación de diagnósticos: la transcripción de dictados con terminología médica alemana puede servir de entrada a pipelines de codificación CIE/ICD, siempre con revisión posterior del facultativo.
- Sistemas de dictado en entornos con hardware restringido: clínicas con PCs antiguos (4 GB de RAM) pueden desplegar el modelo en CPU con una velocidad de 30-60x tiempo real (RTF 0,017-0,036), suficiente para transcripción casi instantánea de dictados cortos.
- Evaluación y prototipado de ASR médico en alemán: investigadores pueden usar el modelo como línea base ligera en experimentos de ASR clínico, comparándolo con modelos mayores como `med-parakeet-627m-de-onnx` en sistemas con 8 GB o más de RAM.
- Integración en aplicaciones de escritorio offline: al ser ONNX con operaciones MatMul en INT8, puede embeberse en aplicaciones de escritorio sin dependencia de frameworks de deep learning pesados.

## Benchmarks y rendimiento

La model card incluye métricas propias sobre el conjunto `MedASR-Bench-DE` (139 grabaciones humanas reales). No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo ASR.

| Benchmark | WER | CER | Med-Recall | Negation Pres. | LASA Swaps | Silence Halluc. |
|---|---:|---:|---:|---:|---:|---:|
| `MultiMed-DE` (60 clips clínicos no vistos) | 13,6 % | 8,9 % | 84,1 % | 89,3 % | 0 | — |
| `FLEURS-DE` (37 hablantes generales) | 9,8 % | — | — | — | — | — |
| Physician Gold-Set (42 dictados clínicos) | 64,9 % | 44,8 % | 36,9 % | 100,0 % | 0 | 0,0 % |

El WER de 64,9 % en el Physician Gold-Set indica un rendimiento pobre en dictados clínicos de alta densidad (latín y términos LASA), y la propia model card recomienda usar `med-parakeet-627m-de-onnx` en sistemas con 8 GB o más de RAM para ese caso de uso. En cambio, el modelo muestra 0 swaps LASA y 0,0 % de alucinación en silencio en ese conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está pensado para CPU (149 MB en INT8, ejecutable en equipos con 4 GB de RAM).
- GPU recomendadas: no aplica; el modelo está optimizado para CPU y WebAssembly.
- Cabe en GPU consumer: sí, pero no es su escenario objetivo; cualquier GPU podría ejecutarlo, aunque el diseño apunta a CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), WebAssembly en navegador, y presumiblemente sherpa-onnx u otros runners ONNX para ASR; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput estimados: RTF de 0,017 a 0,036 en CPU de escritorio estándar, es decir, 30-60 veces tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Med-FastConformer 115M DE (ONNX INT8) | 115 M | Longitud variable (sin padding 30 s) | WER 13,6 % en MultiMed-DE; 9,8 % en FLEURS-DE | CC-BY-4.0 | Hugging Face (ONNX) |
| `nvidia/stt_de_fastconformer_hybrid_large_pc` | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| `med-parakeet-627m-de-onnx` | 627 M (segun el nombre) | No disponible | Recomendado para dictado clínico denso segun la model card | No disponible en la informacion | Hugging Face (mencionado en la model card) |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de benchmarks de los modelos alternativos para una comparación cuantitativa.

## Limitaciones y advertencias

- El Physician Gold-Set muestra un WER de 64,9 % y un CER de 44,8 %, lo que indica un rendimiento insuficiente en dictados clínicos de alta densidad con términos en latín y pares LASA; la model card recomienda usar un modelo mayor (`med-parakeet-627m-de-onnx`) en esos casos.
- El modelo es una herramienta de asistencia al dictado y no un dispositivo médico certificado (MDR); todas las transcripciones requieren revisión por un facultativo.
- Solo soporta alemán (`de`); no hay soporte multilingüe.
- Riesgo de alucinación en silencio: la model card reporta 0,0 % en el Physician Gold-Set, pero no se reporta esa métrica en MultiMed-DE, por lo que no se puede generalizar.
- No se dispone de información sobre sesgos del modelo ni sobre la composición del dataset de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales de la licencia del modelo base de NVIDIA.
- No se especifican los datos de entrenamiento ni el procedimiento de reducción de parámetros, lo que limita la reproducibilidad.
- El modelo se publica en un repositorio con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YayaMe13/med-fastconformer-115m-de-onnx
- Modelo base: https://huggingface.co/nvidia/stt_de_fastconformer_hybrid_large_pc
- Modelo alternativo mencionado: `med-parakeet-627m-de-onnx` (sin URL disponible en la informacion proporcionada)
