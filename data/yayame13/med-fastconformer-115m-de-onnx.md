# YayaMe13/med-fastconformer-115m-de-onnx

## Resumen

Med-FastConformer 115M DE (ONNX INT8) es un modelo de reconocimiento automático del habla (ASR) en alemán especializado en dictado clínico, publicado por el usuario YayaMe13 en Hugging Face. Se trata de un ajuste fino de `nvidia/stt_de_fastconformer_hybrid_large_pc` reducido a 115 millones de parámetros y exportado a ONNX con cuantización INT8, con un tamaño total de 149 MB repartidos entre encoder (131,7 MB) y decoder-joint (17,2 MB).

El objetivo declarado es ejecutar transcripción médica en alemán sobre equipos clínicos antiguos con 4 GB de RAM y en navegador mediante WebAssembly, un escenario donde los modelos ASR convencionales de varios cientos de megabytes resultan inviables. Incluye una innovación concreta: normalización de números mediante palabras habladas en alemán sin dígitos, emparejadas con un módulo ITN clínico en cliente, lo que elimina la aparición de tokens `<unk>` en cifras.

Su relevancia actual reside en la combinación de tamaño reducido, soporte de inferencia en CPU y navegador, y una evaluación publicada específicamente sobre vocabulario clínico alemán (fármacos, dosis, negaciones y siglas LASA), un nicho poco cubierto por los modelos ASR multilingües genéricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT híbrido (encoder FastConformer + decoder-joint RNNT) |
| Parámetros totales | 115 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de longitud variable sin padding a 30 s) |
| Tipos de cuantización | INT8 (solo operadores MatMul) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder_joint.int8.onnx) + tokens.txt |
| Vocabulario | 1.024 tokens SentencePiece + `<blk>` |
| Tamaño del repositorio | 0,1 GB (149 MB en total) |
| Modelo base | nvidia/stt_de_fastconformer_hybrid_large_pc |
| Librería | onnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-RNNT de NVIDIA, un encoder convolucional-auto-regresivo con atención de longitud variable que evita el padding fijo a 30 segundos típico de otros modelos ASR. Sobre el encoder se acopla un decoder-joint de red neuronal recurrente-transducer (RNNT), exportado todo a ONNX con cuantización INT8 restringida a operadores `MatMul` para maximizar la compatibilidad con runtimes de navegador y CPUs sin instrucciones avanzadas.

El ajuste fino parte de `nvidia/stt_de_fastconformer_hybrid_large_pc` y se orienta a vocabulario clínico alemán. Una decisión técnica destacable es el entrenamiento con palabras numéricas habladas sin dígitos, de modo que el modelo no genera tokens `<unk>` ante cifras y la normalización a dígitos se delega a un módulo ITN (inverse text normalization) ejecutado en el cliente. No se ha publicado información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en alemán con vocabulario clínico y médico.
- Reconocimiento de fármacos, dosis, negaciones y siglas médicas potencialmente confundibles (LASA).
- Funcionamiento con audio de longitud variable sin padding a 30 s.
- Inferencia en CPU de escritorio con velocidad de 30 a 60 veces tiempo real (RTF 0,017-0,036).
- Ejecución en navegador mediante WebAssembly y en equipos con 4 GB de RAM.
- Normalización numérica delegada a ITN en cliente, sin tokens `<unk>` en cifras.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado clínico en consulta: transcripción en tiempo real de notas médicas en alemán sobre PC de consulta con 4 GB de RAM, aprovechando el tamaño de 149 MB y la velocidad de 30-60x tiempo real.
- Integración en aplicaciones web sanitarias: despliegue en navegador vía WebAssembly sin enviar audio a servidores externos, útil para requisitos de privacidad en datos de pacientes.
- Documentación de enfermería en hospitales con infraestructura antigua: sustitución de dictado manual en equipos sin GPU ni aceleradores.
- Investigación académica en ASR clínico alemán: punto de partida ligero para experimentos de ajuste fino o evaluación comparativa en entornos de pocos recursos.
- Evaluación de seguridad clínica en ASR: el modelo reporta métricas específicas de preservación de negaciones (89,3 % en MultiMed-DE, 100 % en Gold-Set) y swaps LASA (0), útiles para estudiar fallos críticos en transcripción médica.
- Prototipado de asistentes de voz para farmacia o triaje: reconocimiento de nombres de fármacos y dosis con normalización numérica en cliente.
- Benchmarking de cuantización INT8 para ASR: comparación de precisión frente al modelo base NVIDIA en condiciones de cuantización MatMul-only.

## Benchmarks y rendimiento

Evaluación publicada en `MedASR-Bench-DE` (139 grabaciones humanas reales, pipeline completo de navegador: HPF a 80 Hz + Peak-Norm + ITN/OOV/LASA):

| Benchmark | WER | CER | Med-Recall | Dosage Acc. | Negation Pres. | LASA Swaps | Silence Halluc. |
|---|---:|---:|---:|---:|---:|---:|---:|
| MultiMed-DE (60 clips clínicos no vistos) | 14,5 % | 9,1 % | 82,2 % | — | 89,3 % | 0 | — |
| FLEURS-DE (37 hablantes generales) | 10,4 % | 7,5 % | — | — | — | — | — |
| Physician Gold-Set (42 dictados clínicos) | 65,4 % | 46,7 % | 36,9 % | 31,8 % | 100,0 % | 0 | 0,0 % |

El autor recomienda usar `med-parakeet-627m-de-onnx` para dictado clínico de alta densidad con siglas latinas y LASA en sistemas con 8 GB o más de RAM, dado el WER de 65,4 % en el Gold-Set. No se han publicado comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; 149 MB de pesos en INT8 permiten inferencia en CPU con 4 GB de RAM.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU y WebAssembly. Cualquier GPU moderna puede ejecutarlo, pero no es el caso de uso previsto.
- Compatibilidad con GPU de consumo: sí, aunque innecesaria; funciona en cualquier equipo con CPU x86 moderna.
- Opciones de despliegue: ONNX Runtime (CPU y WebAssembly), navegador con WASM, integración en aplicaciones de escritorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR ONNX).
- Latencia y throughput: RTF de 0,017 a 0,036 en CPUs de escritorio estándar (30-60x tiempo real).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Med-FastConformer 115M DE (este) | 115 M | variable, sin padding 30 s | CC-BY-NC-4.0 | ONNX INT8 | Hugging Face |
| nvidia/stt_de_fastconformer_hybrid_large_pc | no disponible | no disponible | no disponible en la información | NeMo / ONNX | Hugging Face (NVIDIA) |
| med-parakeet-627m-de-onnx | 627 M | no disponible | no disponible en la información | ONNX | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial, integración en clínicas o SaaS comercial y reventa sin permiso escrito del autor y licencia comercial separada.
- No es un dispositivo médico certificado (MDR); todas las transcripciones requieren revisión por un facultativo.
- Rendimiento bajo en dictado clínico de alta densidad: WER de 65,4 % y precisión de dosis de 31,8 % en el Physician Gold-Set.
- Solo soporta alemán; no hay capacidades multilingües.
- Riesgo de alucinación en silencio: aunque el Gold-Set reporta 0,0 %, no se publica la métrica para MultiMed-DE.
- El modelo base NVIDIA tiene su propia licencia que debe respetarse adicionalmente.
- La cuantización INT8 MatMul-only puede introducir pérdida de precisión frente al modelo original no cuantizado (no se reporta la comparación).
- El modelo se publicó el 18 de diciembre de 2026 y no tiene descargas ni likes registrados; no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/YayaMe13/med-fastconformer-115m-de-onnx
- Modelo base: https://huggingface.co/nvidia/stt_de_fastconformer_hybrid_large_pc
- Modelo alternativo del autor: `med-parakeet-627m-de-onnx` (referenciado en la model card, sin URL directa proporcionada)
- Descarga: `hf download YayaMe13/med-fastconformer-115m-de-onnx`
