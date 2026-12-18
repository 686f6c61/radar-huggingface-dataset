# Xylolabs/whisper-large-v3-turbo-QC

## Resumen

whisper-large-v3-turbo-QC es una version cuantizada del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por Xylolabs. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) empaquetados en formato ONNX para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend onnxruntime-qnn. Tanto el codificador de 32 capas como el decodificador de 4 capas estan cuantizados en W8A16 (pesos de 8 bits, activaciones de 16 bits).

El modelo resuelve la necesidad de ejecutar transcripcion multilingue de alta calidad en hardware Qualcomm de bajo consumo (por ejemplo, placas basadas en QCS6490 DragonWing) sin depender de GPU. Es relevante porque permite desplegar un modelo de la familia Whisper large en dispositivos edge con NPU dedicada, manteniendo un tamano de repositorio de 1,3 GB y un consumo de memoria RSS de unos 204 MB en el hardware de referencia.

La ficha se centra en los datos disponibles en la model card y en los metadatos de Hugging Face; cualquier dato no publicado se indica explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder: 32 capas de codificador, 4 capas de decodificador) |
| Parametros totales | no disponible (modelo base whisper-large-v3-turbo; el repo ocupa 1,3 GB en W8A16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s log-mel en los benchmarks) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en codificador y decodificador |
| Idiomas soportados | multilingue; etiquetas explicitas en y ko |
| Licencia | MIT |
| Formato de pesos | ONNX / binarios de contexto QNN (qualcomm, hexagon, qnn, onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-large-v3-turbo, un transformer encoder-decoder para reconocimiento automatico del habla. La version publicada por Xylolabs mantiene el codificador de 32 capas y el decodificador de 4 capas, pero los compila y cuantiza a W8A16 para ejecutarse como binarios de contexto QNN sobre la NPU Hexagon (HTP v68 en el hardware de referencia). El repositorio incluye un script de ejecucion (`run_whisper_qc.py`) y depende de onnxruntime, onnxruntime-qnn, numpy, tokenizers y huggingface-hub.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). El modelo es una cuantizacion del checkpoint `41f01f3fe87f` de openai/whisper-large-v3-turbo; no se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue, con etiquetas explicitas para ingles y coreano.
- Transcripcion de audio en ventanas de 30 s (log-mel), segun los benchmarks publicados.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn, sin GPU.
- Decodificacion autoregresiva del decodificador (medida con AR=1 en los benchmarks).
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion en dispositivos edge con NPU Qualcomm: el modelo se ejecuta sobre Hexagon HTP v68 con un RSS de 204 MB y una temperatura de 48,1 °C en QCS6490 DragonWing, lo que lo hace adecuado para equipos embebidos con restricciones termicas y de memoria.
- Procesamiento de audio en tiempo casi real: con un RTF de 0,246 para ventanas de 30 s, el modelo transcribe aproximadamente 4 veces mas rapido que el tiempo real en el hardware de referencia, permitiendo aplicaciones de subtitulado o dictado.
- Integracion en pipelines ONNX Runtime: al distribuirse como binarios QNN y script de ejecucion, puede incorporarse a aplicaciones Python existentes que ya usan onnxruntime-qnn sin reentrenamiento.
- Transcripcion multilingue en ingles y coreano: las etiquetas de idioma explicitas permiten cubrir escenarios de atencion al cliente o documentacion en esos idiomas.
- Prototipado en placas QCS6490 DragonWing: util para validar flujos de ASR en hardware Qualcomm antes de pasar a produccion.
- Evaluacion de cuantizacion W8A16 en ASR: sirve como referencia para comparar precision y latencia frente al modelo base en FP16/FP32 en el mismo hardware.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 1.188,1 MB | 5.421 ms | 18,22 | 0,246 | 204 MB / 48,1 °C |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, WER) en la informacion disponible. La model card remite a un archivo BENCHMARKS.md para el desglose completo de precision, que no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para NPU Qualcomm Hexagon, no para GPU. El binario ocupa 1.188,1 MB y el RSS medido es de 204 MB.
- GPU recomendadas: no disponibles; el modelo no esta pensado para ejecucion en GPU.
- NPU compatible: Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing). No se documentan otros SoC compatibles.
- Cabe en hardware consumer: si, en placas con NPU Qualcomm compatibles; no se indica compatibilidad con GPU de consumo.
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn; script `run_whisper_qc.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: encoder de 5.421 ms para 30 s de audio; decodificador a 18,22 tokens/s con AR=1; RTF de 0,246 en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-QC | no disponible (repo 1,3 GB, W8A16) | ventana de 30 s (benchmarks) | RTF 0,246 en QCS6490; sin WER publicado | MIT | Hugging Face (Xylolabs) |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | no disponible en la informacion | MIT | Hugging Face (OpenAI) |
| Otras cuantizaciones de Whisper large-v3-turbo | no disponible | no disponible | no disponible | MIT (heredada) | no disponible en la informacion |

La comparativa se limita al modelo base y a la version cuantizada; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se documentan etiquetas de idioma para multilingue, ingles y coreano; el soporte real para otros idiomas no esta verificado en la informacion disponible.
- El modelo esta restringido a NPU Qualcomm Hexagon (QNN); no es ejecutable directamente en GPU o CPU sin conversiones adicionales no documentadas.
- No se publican metricas de calidad (WER) de la version cuantizada frente al modelo base, por lo que el impacto de la cuantizacion W8A16 en la precision no esta cuantificado en la informacion disponible.
- El modelo es una cuantizacion de terceros (Xylolabs); no esta afiliado ni respaldado por Qualcomm, segun la propia model card.
- Riesgo de alucinacion en transcripcion: no se documentan evaluaciones especificas; aplican los riesgos habituales de Whisper en audio ruidoso o silencios.
- La licencia MIT se hereda de openai/whisper-large-v3-turbo; se recomienda revisar el archivo NOTICE del repositorio.
- El repositorio tiene 67 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultado de busqueda web no relacionado con el modelo (crowdfunding y blockchain): https://www.turbocrowd.it/en/crowdfunding-blockchain/
