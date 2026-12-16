# Xylolabs/paraphrase-MiniLM-L6-v2-QC

## Resumen

`Xylolabs/paraphrase-MiniLM-L6-v2-QC` es una version cuantizada del encoder de frases `sentence-transformers/paraphrase-MiniLM-L6-v2`, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un transformer MiniLM de 6 capas con dimension oculta de 384 y una longitud de secuencia de 256 tokens, disenado para generar embeddings de frases mediante mean pooling. Esta variante aplica cuantizacion W8A16 (pesos en 8 bits, activaciones en 16 bits) y se distribuye en formato ONNX para ejecutarse con el proveedor de ejecucion `onnxruntime-qnn`.

El problema que resuelve es la ejecucion de inferencia de embeddings en hardware movil y de borde con aceleracion NPU de Qualcomm, en lugar de depender exclusivamente de CPU o GPU. Segun la model card, el encoder cuantizado ocupa 20,4 MB y alcanza 19,2 ms por inferencia (52,07 embeddings por segundo) en un QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`, manteniendo una similitud coseno de 0,9588 frente al modelo FP32.

Es relevante para desarrolladores que despliegan busqueda semantica, deduplicacion o recuperacion de informacion en dispositivos con SoC Qualcomm, donde el consumo energetico y la latencia importan. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM de 6 capas (encoder de frases), hidden=384, seq_len=256, mean pooling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de secuencia de entrada) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN para Hexagon NPU |
| Libreria | onnxruntime (proveedor onnxruntime-qnn) |
| Modelo base | sentence-transformers/paraphrase-MiniLM-L6-v2 (commit c9a2bfebc254) |
| Tamano del binario | 20,4 MB (encoder, seq=256) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer MiniLM de 6 capas con dimension oculta de 384, derivado de `sentence-transformers/paraphrase-MiniLM-L6-v2`. Produce embeddings de frases aplicando mean pooling sobre las representaciones de los tokens de salida, con una longitud maxima de secuencia de 256 tokens. No es un modelo generativo: su salida es un vector de embedding, no texto.

La variante QC no reentrena el modelo; cuantiza los pesos del checkpoint base a W8A16 y los compila a binarios de contexto QNN para la NPU Hexagon de Qualcomm (HTP v68 en el hardware de referencia). La model card no detalla el dataset de entrenamiento original, el numero de tokens ni si hubo tecnicas de ajuste como RLHF o DPO; esa informacion corresponde al modelo base y no se incluye en la documentacion proporcionada. La innovacion tecnica destacable es el despliegue en NPU con `onnxruntime-qnn`, que permite ejecutar el encoder en modo `burst` con una perdida de fidelidad medida de 0,9588 de similitud coseno respecto a FP32.

## Capacidades

- Generacion de embeddings de frases para similitud semantica, busqueda y agrupamiento.
- Extraccion de caracteristicas (`feature-extraction`) mediante mean pooling sobre la salida del encoder.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Soporte de inferencia por lotes a traves del script incluido (`run_minilm_qc.py --bench`).
- Capacidad multilingue limitada: solo ingles (`en`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en dispositivos moviles: el encoder genera embeddings de consultas y documentos en la NPU Hexagon con 19,2 ms por inferencia, lo que permite recuperacion local sin enviar datos a la nube.
- Deduplicacion de contenido en el borde: comparar embeddings de titulos o parrafos para detectar duplicados en aplicaciones de notas o correo en dispositivos con SoC Qualcomm.
- Clasificacion de texto por similitud: usar los embeddings como entrada de un clasificador ligero (kNN o regresion logistica) para enrutar tickets o mensajes en ingles.
- Agrupamiento de documentos: generar embeddings por lotes (52,07 emb/s en el hardware de referencia) y aplicar clustering para organizar articulos o comentarios.
- Recomendacion de contenido: calcular similitud coseno entre embeddings de items y preferencias del usuario en tiempo real en el dispositivo.
- Filtrado de spam o toxicidad por proximidad: comparar la representacion de un mensaje con prototipos de referencia para una primera criba de bajo coste.
- Cache semantica para asistentes: detectar si una nueva consulta en ingles es equivalente a una ya respondida y reutilizar la respuesta.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 20,4 MB | 19,2 ms (52,07 emb/s) | 0,9588 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo se ejecuta en NPU Hexagon con un binario de 20,4 MB.
- GPU recomendadas: no aplica; el objetivo es la NPU Qualcomm Hexagon (HTP v68 en el hardware de referencia QCS6490 DragonWing).
- Cabe en hardware de borde: si, en SoC Qualcomm con NPU Hexagon compatible con QNN; no esta pensado para GPU de consumo.
- Opciones de despliegue: `onnxruntime` con el proveedor `onnxruntime-qnn`; el repositorio incluye `run_minilm_qc.py` para ejecucion y benchmark. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 19,2 ms y 52,07 embeddings por segundo en QCS6490 DragonWing en modo `burst` (seq=256, W8A16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/paraphrase-MiniLM-L6-v2-QC | no disponible (base MiniLM-L6, 6 capas, hidden=384) | 256 tokens | 19,2 ms / 52,07 emb/s en QCS6490; 0,9588 cos vs FP32 | apache-2.0 | Hugging Face, ONNX/QNN |
| sentence-transformers/paraphrase-MiniLM-L6-v2 (base) | no disponible | 256 tokens | no disponible en esta ficha | apache-2.0 | Hugging Face, PyTorch/safetensors |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible | 256 tokens | no disponible en esta ficha | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a un encoder MiniLM de la misma familia; no se dispone de datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto limitada a 256 tokens; textos mas largos requieren truncado o fragmentacion.
- Perdida de fidelidad por cuantizacion: 0,9588 de similitud coseno frente a FP32, lo que puede afectar tareas sensibles a pequenas diferencias de similitud.
- Dependencia de hardware Qualcomm Hexagon y del proveedor `onnxruntime-qnn`; no es portable a GPU o CPU sin conversiones adicionales.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de sesgos heredados del modelo base y de su dataset de entrenamiento, no documentado en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/paraphrase-MiniLM-L6-v2-QC
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L6-v2
- Commit del modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L6-v2/tree/c9a2bfebc254878aee8c3aca9e6844d5bbb102d1
- Repositorio del proyecto (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio de Hugging Face)
