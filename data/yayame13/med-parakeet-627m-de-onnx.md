# YayaMe13/med-parakeet-627m-de-onnx

## Resumen

Med-Parakeet 627M DE (ONNX INT8) es un modelo de reconocimiento automático del habla (ASR) especializado en dictado clínico en alemán, publicado por el usuario YayaMe13 y afinado a partir del modelo base `primeline/parakeet-primeline`. Resuelve un problema muy concreto: transcribir con precisión vocabulario médico alemán (principios activos, posologías, negaciones) en entornos donde no se puede enviar audio a la nube, ya que el modelo está exportado a ONNX INT8 y se ejecuta íntegramente en CPU local o en el navegador mediante `onnxruntime-web` con WASM SIMD.

La arquitectura es FastConformer-TDT (Transducer) con 627 millones de parámetros y un vocabulario de 8.192 tokens SentencePiece que incluye dígitos nativos del 0 al 9. El repositorio ocupa 0,7 GB y se distribuye en cuatro ficheros: encoder cuantizado (653 MB), decoder-joint cuantizado (53,6 MB), preprocesador Mel de 128 bins (`nemo128.onnx`) y `vocab.txt`. Su relevancia actual radica en la combinación de privacidad (procesamiento 100 % cliente, compatible con GDPR y § 203 StGB alemán) y velocidad (RTF de 0,045, aproximadamente 20 veces más rápido que tiempo real en CPU de escritorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio a 16 kHz mono) |
| Tipos de cuantizacion | INT8 (solo operadores `MatMul`) |
| Idiomas soportados | Alemán (`de`) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | ONNX (`encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`, `nemo128.onnx`) |
| Vocabulario | 8.192 tokens SentencePiece con dígitos nativos 0-9 |
| Tamano del repositorio | 0,7 GB |
| Modelo base | `primeline/parakeet-primeline` |
| Entrada de audio | 16 kHz mono, 128-bin Mel |

## Arquitectura y entrenamiento

El modelo emplea FastConformer, una variante eficiente del Conformer con downsampling de secuencia, combinada con un decodificador Transducer TDT (Token-and-Duration Transducer). Esta combinación permite transcribir audio de forma no autorregresiva por bloques, lo que reduce la latencia y facilita la ejecución en CPU. La exportación a ONNX se ha restringido a operadores `MatMul` en INT8 para maximizar la compatibilidad con `onnxruntime-web` y WASM SIMD en navegadores, sin necesidad de kernels personalizados.

El ajuste fino se realizó sobre aproximadamente 50 horas de audio alemán con una mezcla equilibrada: voz clínica real alemana del split de entrenamiento de `MultiMed-DE`, dictado clínico de `GermSyntMedASR`, cobertura completa de los 651 principios activos farmacéuticos del catálogo IMPP M2 alemán sintetizados con Qwen3-TTS sobre 30 perfiles de hablante reales (2.169 clips, 5,33 h) y un ancla de alemán general (`FLEURS-DE`) para evitar el olvido de dominio. No se documenta el uso de RLHF ni DPO; el entrenamiento es supervisado sobre transcripciones.

## Capacidades

- Reconocimiento automático del habla en alemán con especialización en vocabulario clínico y farmacéutico.
- Transcripción de dictado médico con preservación de negaciones (100 % en `MultiMed-DE`, 96,6 % en el Gold-Set de médicos).
- Reconocimiento de nombres de principios activos y posologías (Med-Recall del 94,4 % en `MultiMed-DE`).
- Manejo de dígitos nativos en el vocabulario, lo que favorece la precisión en dosis y cifras.
- Inferencia 100 % local en CPU y en navegador mediante `onnxruntime-web` (WASM SIMD), sin transferencia de audio a la nube.
- Pipeline de post-procesado documentado: filtro paso alto a 80 Hz, normalización de picos e ITN/OOV/LASA.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Dictado clínico en consulta: el médico dicta notas de paciente y el modelo transcribe en local con un WER del 19,4 % en el Gold-Set de 42 dictados reales, sin enviar audio fuera del equipo, lo que encaja con requisitos de GDPR y § 203 StGB.
- Integración en aplicaciones web sanitarias: al ejecutarse en el navegador con `onnxruntime-web`, permite ofrecer transcripción sin backend de ASR ni costes de inferencia en servidor.
- Documentación de medicación: la cobertura de los 651 principios activos IMPP M2 y la precisión de dosis del 90,9 % lo hacen adecuado para asistir en la redacción de prescripciones, siempre con revisión médica posterior.
- Sistemas de historia clínica electrónica en entornos con conectividad limitada: al correr en CPU de escritorio a RTF 0,045, funciona en equipos sin GPU y sin conexión.
- Evaluación académica de ASR clínico en alemán: el modelo y el conjunto `MedASR-Bench-DE` sirven como referencia para investigar transcripción médica y medir WER, CER y Med-Recall.
- Prototipado de asistentes de voz para triaje o anamnesis: la preservación de negaciones (96,6-100 %) es crítica para no invertir el significado de síntomas descritos.
- Transcripción de audio general en alemán: con un WER del 6,4 % en `FLEURS-DE`, es utilizable fuera del dominio clínico como ASR alemán ligero.

## Benchmarks y rendimiento

Evaluación sobre `MedASR-Bench-DE` (139 grabaciones humanas reales, pipeline completo de navegador: HPF 80 Hz + Peak-Norm + ITN/OOV/LASA):

| Benchmark | WER | CER | Med-Recall | Dosage Acc. | Negation Pres. | LASA Swaps | Silence Halluc. |
|---|---:|---:|---:|---:|---:|---:|---:|
| `MultiMed-DE` (60 clips clínicos no vistos) | 7,5 % | 4,4 % | 94,4 % | — | 100,0 % | 0 | — |
| `FLEURS-DE` (37 hablantes generales) | 6,4 % | 2,0 % | — | — | — | — | — |
| Physician Gold-Set (42 dictados clínicos) | 19,4 % | 8,0 % | 66,4 % | 90,9 % | 96,6 % | 0 | 0,0 % |

Sin post-procesado (modelo crudo): `MultiMed-DE` WER 7,1 %, `FLEURS-DE` WER 6,5 %, Gold-Set WER 27,1 % y Med-Recall 48,4 %.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo previsto; el modelo está pensado para CPU. En GPU, los 707 MB de pesos INT8 caben en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no se especifican; el diseño es CPU-first y navegador.
- Cabe en GPU de consumo: sí, cualquier GPU moderna (RTX 3060 o superior) con holgura; también en CPU de escritorio estándar.
- Opciones de despliegue: ONNX Runtime (CPU), `onnxruntime-web` con WASM SIMD en navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: RTF de 0,045 en CPU de escritorio estándar, aproximadamente 20 veces más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Med-Parakeet 627M DE (ONNX INT8) | 627 M | no disponible (ASR) | WER 6,4-19,4 % segun conjunto | CC-BY-NC-4.0 | Hugging Face (ONNX) |
| `primeline/parakeet-primeline` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Whisper large-v3 (referencia ASR multilingue) | 1.550 M | 30 s de audio | no disponible en esta ficha | MIT | Open-source |
| Otros ASR alemanes especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con Whisper se incluye como referencia de categoría; no se han publicado en la información disponible resultados comparativos directos entre ambos modelos.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial, la integración en clínicas o SaaS comerciales y la reventa sin permiso escrito del autor y licencia comercial separada.
- No es un dispositivo médico certificado (MDR): es una herramienta de asistencia al dictado; toda transcripción, dosis y nombre de medicamento requiere revisión médica antes de documentarse.
- El WER en dictado clínico real (Gold-Set) sube al 19,4 % (27,1 % sin post-procesado), muy por encima del 6,4 % en alemán general, por lo que la precisión depende del dominio y del post-procesado.
- Med-Recall del 66,4 % en el Gold-Set: puede omitir principios activos en dictados complejos.
- Solo soporta alemán; no hay capacidades multilingües.
- Riesgo de alucinación en silencio documentado como 0,0 % en el Gold-Set, pero no se reporta en el resto de conjuntos.
- Sesgos por composición del entrenamiento: 5,33 h de datos sintéticos con Qwen3-TTS sobre 30 perfiles, lo que puede no cubrir acentos o condiciones acústicas reales diversas.
- No se documentan resultados de benchmarks fuera de `MedASR-Bench-DE`.

## Enlaces

- Hugging Face: https://huggingface.co/YayaMe13/med-parakeet-627m-de-onnx
- Modelo base: https://huggingface.co/primeline/parakeet-primeline
- Descarga: `hf download YayaMe13/med-parakeet-627m-de-onnx`
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
