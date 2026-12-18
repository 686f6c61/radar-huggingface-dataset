# YayaMe13/med-parakeet-627m-de-onnx

## Resumen

Med-Parakeet 627M DE (ONNX INT8) es un modelo de reconocimiento automático del habla (ASR) en alemán especializado en dictado clínico y médico, desarrollado por el usuario YayaMe13 como fine-tuning de `primeline/parakeet-primeline`. El modelo emplea una arquitectura FastConformer-TDT con 627 millones de parámetros y un vocabulario de 8.192 tokens SentencePiece que incluye dígitos nativos (0-9), lo que facilita la transcripción de dosis y nombres de fármacos.

Su principal singularidad es la exportación a ONNX con cuantización INT8 restringida a operaciones `MatMul`, lo que permite inferencia 100 % local en CPU y en navegador mediante `onnxruntime-web` con WASM SIMD. El paquete completo ocupa 707 MB (encoder de 653 MB, decoder-joint de 53,6 MB, preprocesador Mel de 128 bins y vocabulario), con una velocidad aproximada de 20 veces tiempo real en CPU de escritorio (RTF 0,045). El enfoque responde a la necesidad de procesar dictado clínico sin transferir datos a la nube, cumpliendo con requisitos de privacidad como el RGPD y el § 203 StGB alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Transducer) |
| Parametros totales | 627M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`MatMul`-only) |
| Idiomas soportados | alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.int8.onnx, decoder_joint-model.int8.onnx, nemo128.onnx, vocab.txt) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer), una variante de NeMo/Parakeet diseñada para ASR eficiente. El vocabulario consta de 8.192 tokens SentencePiece con dígitos nativos 0-9, lo que evita fragmentaciones problemáticas en cifras de dosis. La cuantización INT8 se aplica únicamente a operaciones `MatMul`, lo que preserva la compatibilidad con `onnxruntime-web` en WASM SIMD y con ejecución en CPU sin aceleradores.

El entrenamiento se realizó sobre aproximadamente 50 horas de audio balanceado: voz clínica alemana real del split de entrenamiento de `MultiMed-DE`, dictado clínico de `GermSyntMedASR`, cobertura completa de los 651 principios activos farmacéuticos IMPP M2 alemanes pronunciados por 30 perfiles de hablantes sintéticos (Qwen3-TTS, 2.169 clips, 5,33 h) y un anclaje de alemán general (`FLEURS-DE`) para evitar olvido de dominio. No se detalla en la información disponible si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en alemán, con especialización en terminología clínica y farmacéutica.
- Transcripción de dictado médico con preservación de negaciones y precisión en dosis (92,4 % de precisión en dosis en el gold-set de médicos).
- Manejo de nombres de principios activos farmacéuticos (651 principios activos IMPP M2 cubiertos en entrenamiento).
- Detección de confusiones LASA (look-alike/sound-alike): 0 swaps reportados en las evaluaciones.
- Baja tasa de alucinación en silencios (0,0 % en el gold-set).
- Inferencia 100 % local en CPU y en navegador (WASM SIMD) sin transferencia a la nube.
- No se menciona soporte de tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- Dictado clínico en consulta: el modelo transcribe dictados médicos en alemán directamente en el navegador del facultativo, sin enviar audio a servidores externos, cumpliendo con el RGPD y el § 203 StGB. La ventana de contexto no está especificada, pero el pipeline ASR procesa audio en streaming por segmentos.
- Documentación hospitalaria con revisión posterior: integrado en un flujo donde el médico dicta y el transcript se presenta para revisión antes de incorporarse a la historia clínica, aprovechando la precisión del 92,4 % en dosis y la preservación del 96,6 % de negaciones.
- Verificación de prescripciones: la cobertura de los 651 principios activos IMPP M2 y la ausencia de swaps LASA lo hacen adecuado para asistir en la captura de nombres de fármacos, siempre con validación facultativa.
- Telemedicina y aplicaciones web sanitarias: al ejecutarse en `onnxruntime-web` con WASM SIMD, puede embeberse en aplicaciones web sin backend de inferencia, reduciendo costes de infraestructura y superficie de exposición de datos.
- Investigación clínica y anonimización: transcripción local de entrevistas o notas clínicas en estudios que exigen que los datos no salgan del entorno del investigador.
- Sistemas de dictado en entornos con hardware limitado: con 707 MB y RTF 0,045 en CPU de escritorio, es viable en equipos sin GPU dedicada, como portátiles de consulta o estaciones de trabajo hospitalarias.

## Benchmarks y rendimiento

Evaluación sobre `MedASR-Bench-DE` (139 grabaciones humanas reales):

| Benchmark | WER | CER | Med-Recall | Dosage Acc. | Negation Pres. | LASA Swaps | Silence Halluc. |
|---|---:|---:|---:|---:|---:|---:|---:|
| `MultiMed-DE` (60 clips clínicos no vistos) | 7,2 % | 4,3 % | 93,5 % | — | 100,0 % | 0 | — |
| `FLEURS-DE` (37 hablantes generales) | 6,6 % | 2,0 % | — | — | — | — | — |
| Physician Gold-Set (42 dictados clínicos, Greedy + ITN/OOV) | 19,8 % | 7,8 % | 64,8 % | 92,4 % | 96,6 % | 0 | 0,0 % |

No se han publicado resultados comparativos frente a otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo principal; el modelo está pensado para CPU (INT8, 707 MB en disco, huella en memoria del orden de 0,7-1 GB).
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y navegador, no para GPU.
- Cabe en cualquier equipo consumer: sí, en CPU de escritorio estándar con RTF 0,045 (aproximadamente 20 veces tiempo real).
- Opciones de despliegue: ONNX Runtime (CPU), `onnxruntime-web` con WASM SIMD en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput estimados: RTF 0,045 en CPU de escritorio estándar según la model card; no se detallan cifras absolutas de latencia.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos alternativos comparables (por ejemplo, otros ASR médicos en alemán o variantes de Parakeet). Por tanto, la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo es una herramienta de asistencia al dictado y no un dispositivo médico certificado (MDR); todas las transcripciones, dosis y nombres de medicamentos requieren revisión facultativa antes de su documentación.
- El WER en el gold-set de médicos (19,8 %) es notablemente superior al de los conjuntos sintéticos o de dominio controlado, lo que indica que el rendimiento en dictado real puede degradarse.
- Solo soporta alemán; no hay capacidades multilingües.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no exime de las responsabilidades regulatorias sanitarias.
- El modelo base es `primeline/parakeet-primeline`; posibles sesgos heredados del modelo original y de los datos de entrenamiento no están documentados.
- La cuantización INT8 puede introducir pequeñas pérdidas de precisión frente al modelo en punto flotante, aunque no se reportan métricas comparativas.
- No se documentan limitaciones específicas de contexto (longitud máxima de audio procesable por segmento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YayaMe13/med-parakeet-627m-de-onnx
- Modelo base: https://huggingface.co/primeline/parakeet-primeline
