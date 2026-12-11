# Snapkitty/bert-agent

## Resumen

Snapkitty/bert-agent es un agente de verificacion de entailment (NLI) orientado a produccion, publicado por SNAPKITTYWEST (Ahmad Ali Parr y Jessica L. Williams). No es un modelo generativo: es una capa de verificacion que recibe un fragmento de fuente recuperado por un pipeline RAG y una afirmacion generada por un LLM, y determina si la afirmacion queda implicada por la fuente. El objetivo es detectar alucinaciones antes de que se propaguen aguas abajo.

La base es un cross-encoder DeBERTa-v3-base con una cabeza de clasificacion de tres etiquetas (contradiccion, neutral, entailment), exportado a ONNX y compilado a un motor TensorRT en FP16. La inferencia la sirve un daemon escrito en Rust sobre Tokio, con batching continuo de doble disparador (tamano maximo de lote o temporizador de 5 ms). Cada inferencia se sella con un hash BLAKE3 y se anexa a un ledger WORM de solo adicion, y la respuesta pasa por un protocolo de cinco puertas denominado ERE P1-P5.

Su relevancia actual reside en el enfoque de verificacion criptograficamente auditable para RAG: frente a un BERT bi-encoder clasico, que embebe premisa e hipotesis por separado, el cross-encoder concatena ambas y aplica self-attention conjunta, lo que permite detectar contradicciones finas como fechas invertidas o negaciones. La informacion disponible no incluye datos de contexto, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (DeBERTa-v3-base) con cabeza de 3 etiquetas |
| Parametros totales | no disponible (modelo base DeBERTa-v3-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (TensorRT); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (AGPL / BSL 1.1 / MIT) |
| Formato de pesos | ONNX optimizado y motor TensorRT (.plan); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base y se entrena como cross-encoder con la entrada `[CLS] retrieved_chunk [SEP] generated_claim [SEP]`. La cabeza de clasificacion produce tres etiquetas con una CrossEntropyLoss ponderada: contradiccion con peso 2.0, neutral con 1.5 y entailment con 1.0, lo que prioriza la deteccion de contradicciones sobre la confirmacion. El entrenamiento combina tres fuentes de datos NLI: ANLI, TrueTeacher y MNLI.

Tras el entrenamiento, el modelo se exporta a ONNX con ejes dinamicos, se somete a optimizacion de grafo con ORT y conversion a FP16, y se compila a un motor TensorRT cacheado en disco. El daemon de inferencia en Rust implementa batching continuo con doble disparador (lote maximo o temporizador de 5 ms), padding dinamico y paso forward en GPU. Cada resultado se sella con BLAKE3 y se registra en una cadena WORM; la respuesta final atraviesa las cinco puertas ERE. El repositorio incluye invariantes formalizadas en Lean 4, segun la model card.

## Capacidades

- Clasificacion de entailment en tres clases (entailment, neutral, contradiccion) sobre pares fuente-afirmacion.
- Deteccion de alucinaciones en pipelines RAG como objetivo principal.
- Deteccion de negaciones, sujetos intercambiados y fechas o numeros invertidos gracias a la self-attention conjunta del cross-encoder.
- Servicio HTTP `POST /verify` que devuelve `score`, `verdict` y `hash`.
- Attestacion criptografica por inferencia mediante BLAKE3 y ledger WORM de solo adicion.
- Aplicacion de un protocolo de cinco puertas (ERE P1-P5) antes de emitir la respuesta; puede devolver `ere_halt: true`.
- Batching continuo de alto rendimiento sobre TensorRT FP16.
- No es un chatbot ni un sistema NLI de proposito general; no se documentan capacidades generativas, de codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Verificacion de respuestas en RAG: colocar el agente al final del pipeline para validar cada afirmacion generada contra el fragmento recuperado antes de mostrarla al usuario, con latencia inferior a 5 ms por lote.
- Moderacion de contenido factual en atencion al cliente: comprobar que las respuestas automaticas sobre productos, fechas o condiciones no contradicen la documentacion interna.
- Auditoria de resumenes automaticos: verificar que cada frase de un resumen queda implicada por el documento original y registrar el hash BLAKE3 como prueba de la comprobacion.
- Cumplimiento normativo en sectores regulados: el ledger WORM aporta un rastro inmutable de cada verificacion, util para auditorias internas y externas.
- Control de calidad en generacion de informes financieros o medicos: bloquear afirmaciones con contradicciones detectadas (cifras, fechas, negaciones) antes de su publicacion.
- Filtrado previo en pipelines de agentes: actuar como puerta de validacion entre la recuperacion de contexto y la respuesta final, interrumpiendo la cadena cuando una puerta ERE falla.
- Evaluacion offline de modelos generativos: medir la tasa de contradiccion de un LLM contra un corpus de referencia usando el cross-encoder como juez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara una latencia inferior a 5 ms en modo batched con TensorRT y un estado de tests de 11/11 superados, sin cifras de MMLU, HumanEval, GSM8K ni de tareas NLI como MNLI o ANLI.

## Requisitos de hardware

- GPU con soporte TensorRT y FP16; el motor se compila para el hardware destino y se cachea como `.plan`.
- VRAM estimada: no disponible. Un DeBERTa-v3-base en FP16 ocupa del orden de cientos de MB, pero la cifra exacta no se documenta.
- GPU recomendadas: no especificadas en la informacion disponible; por el backend TensorRT se orienta a GPUs NVIDIA (familia A100, H100 o RTX).
- Compatibilidad con GPU de consumo: probable en GPUs NVIDIA con TensorRT, pero no confirmada en la documentacion.
- Despliegue: daemon Rust/Tokio con endpoint HTTP; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un cross-encoder de clasificacion.
- Latencia declarada: inferior a 5 ms en modo batched con TensorRT FP16. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|---|
| Snapkitty/bert-agent | Cross-encoder DeBERTa-v3-base | no disponible | no disponible | Entailment y deteccion de alucinaciones | Tri-licencia (AGPL / BSL 1.1 / MIT) |
| google-bert/bert-base-uncased | Bi-encoder BERT | 110 M | 512 tokens | NLI generico (fine-tune MNLI) | Apache 2.0 |
| microsoft/deberta-v3-base | Encoder base | no disponible | no disponible | Base para fine-tuning NLI | MIT |
| NLI cross-encoders genericos (p. ej. MoritzLaurer) | Cross-encoder | variable | 512 tokens | Entailment de proposito general | MIT |

La diferencia principal frente a BERT es arquitectonica: el bi-encoder compara embeddings separados con similitud coseno y falla ante fechas invertidas o negaciones, mientras que el cross-encoder compara ambos textos en una sola pasada. Frente a los cross-encoders NLI genericos, este agente anade el daemon Rust, TensorRT FP16, la attestacion BLAKE3, el ledger WORM y las puertas ERE, a costa de una licencia mas restrictiva.

## Limitaciones y advertencias

- La licencia tri-licencia (AGPL / BSL 1.1 / MIT) impone condiciones que deben revisarse antes de uso comercial; la opcion BSL 1.1 puede restringir el uso en produccion hasta una fecha de cambio.
- Es un verificador de entailment, no un modelo generativo: no responde preguntas ni mantiene conversaciones.
- La deteccion de alucinaciones depende de la calidad del fragmento recuperado; si la fuente es irrelevante o incompleta, la verificacion no es fiable.
- No se documentan sesgos conocidos, pero al entrenarse con ANLI, TrueTeacher y MNLI hereda los sesgos de esos corpus.
- Riesgo de falsos positivos y negativos en dominios alejados de los datos de entrenamiento; no hay benchmarks publicados que lo cuantifiquen.
- Idiomas soportados no disponibles; el rendimiento fuera del ingles no esta garantizado.
- Longitud de contexto no documentada; fragmentos largos pueden requerir truncado.
- La latencia inferior a 5 ms depende de TensorRT, de la GPU y del batching; en despliegues sin GPU NVIDIA no esta garantizada.
- La attestacion BLAKE3 y el ledger WORM aportan integridad, no veracidad: certifican que la verificacion se ejecuto, no que el veredicto sea correcto.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/bert-agent
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/bert-agent
- Licencia: https://huggingface.co/Snapkitty/bert-agent/blob/main/LICENSE
- Modelo base DeBERTa-v3: https://huggingface.co/microsoft/deberta-v3-base
- TensorRT: https://developer.nvidia.com/tensorrt
