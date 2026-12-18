# Xylolabs/DeepSeek-R1-0528-Qwen3-8B-QC

## Resumen

DeepSeek-R1-0528-Qwen3-8B-QC es una version cuantizada y empaquetada en binarios de contexto QNN del modelo deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, publicada por Xylolabs. El objetivo es ejecutar un modelo de razonamiento de 8B parametros sobre la NPU Hexagon de Qualcomm (plataforma QCS6490 DragonWing), mediante el backend onnxruntime-qnn. El modelo base es un decoder GQA de 36 capas derivado de la familia DeepSeek-R1 y Qwen3, orientado a generacion de texto y razonamiento con etiquetas think.

La relevancia de esta ficha radica en que demuestra la viabilidad de inferencia local de un modelo de razonamiento de 8B en hardware embebido con NPU, con un binario de 4,32 GB en modo AR=1 y 3,71 GB en AR=64, y un consumo de memoria RSS de 555 MB. No obstante, el contexto esta limitado a 1024 tokens y el rendimiento en generacion es bajo (2,56 tokens/s en tg32), lo que restringe su uso a escenarios de borde muy concretos.

La licencia es MIT, heredada del modelo base, y los idiomas declarados son ingles, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GQA de 36 capas (modelo base Qwen3-8B) |
| Parametros totales | 8B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con KV en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU (onnxruntime-qnn) |
| Tamano del repo | 9,3 GB |
| Libreria | onnxruntime |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, QCS6490 DragonWing) |

## Arquitectura y entrenamiento

El modelo base deepseek-ai/DeepSeek-R1-0528-Qwen3-8B es un decoder tipo transformer con atencion GQA de 36 capas, derivado de Qwen3-8B y ajustado con el pipeline de razonamiento de DeepSeek-R1 (edicion 0528). La model card del modelo cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La innovacion de esta publicacion es el proceso de cuantizacion y empaquetado: pesos en W4A16, cache KV en UINT8 y compilacion a binarios de contexto QNN para la NPU Hexagon de Qualcomm. El proyecto se apoya en el repositorio tensix-bfp-gptq de XylolabsInc, que sugiere un flujo de cuantizacion GPTQ con formatos BFP. No se documentan tecnicas de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento paso a paso mediante etiquetas think, caracteristica de la familia DeepSeek-R1.
- Resolucion de problemas matematicos y de logica (el ejemplo de uso de la model card es "What is 23 * 17?").
- Generacion de codigo y tareas de programacion, heredadas del modelo base Qwen3-8B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Modo thinking: si, mediante etiquetas think del modelo base.

## Casos de uso

- Asistencia matematica en dispositivos de borde: el modelo puede resolver operaciones y problemas aritmeticos en local sobre una NPU Hexagon, sin conexion a la nube, lo que es adecuado para entornos industriales o de campo con conectividad limitada.
- Razonamiento offline en terminales embebidas: con 555 MB de RSS y un binario de 3,71-4,32 GB, cabe en plataformas QCS6490 y permite ejecutar tareas de razonamiento en dispositivos con recursos restringidos.
- Prototipado de agentes locales con contexto corto: la ventana de 1024 tokens limita conversaciones largas, pero es suficiente para tareas de un solo turno con instrucciones breves y respuestas acotadas.
- Evaluacion de cuantizacion W4A16 en NPU: util para investigadores que quieran medir el impacto de la cuantizacion de 4 bits en pesos y 8 bits en KV sobre la calidad del razonamiento de un modelo R1.
- Generacion de codigo en dispositivos empotrados: el modelo base Qwen3-8B tiene buen desempeno en codigo; en este formato puede emplearse para autocompletado o generacion de fragmentos cortos en herramientas de desarrollo locales.
- Soporte multilingue en ingles, chino y coreano: adecuado para aplicaciones de atencion al cliente o traduccion asistida en esos tres idiomas, siempre que las consultas no superen el contexto disponible.
- Integracion en pipelines de CI/CD para validacion de modelos: los binarios QNN permiten reproducir benchmarks en hardware Qualcomm con un script de ejecucion incluido (run_qnn_llm.py).

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,32 GB / 3,71 GB | 56,51 | 2,56 | 555 MB / 49,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son exclusivamente de rendimiento y consumo en la plataforma Qualcomm indicada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en NPU Hexagon con 555 MB de RSS y binarios de 3,71-4,32 GB en almacenamiento.
- GPU recomendadas: no aplica; el formato QNN esta disenado para NPU Qualcomm Hexagon (HTP v68).
- Cabe en consumer GPU: no, porque los binarios son especificos de QNN/Hexagon y no son pesos estandar en safetensors o GGUF.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, script run_qnn_llm.py incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 56,51 tokens/s en prefill (pp128) y 2,56 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.
- Requisitos de software: onnxruntime, onnxruntime-qnn, numpy, tokenizers y huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-QC (este) | 8B | 1024 | QNN (Hexagon NPU) | MIT | Qualcomm QCS6490 |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B | 8B | no disponible en esta ficha | safetensors | MIT | GPU/CPU |
| Qwen3-8B | 8B | no disponible en esta ficha | safetensors/GGUF | no disponible en esta ficha | GPU/CPU |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible en esta ficha | safetensors/GGUF | MIT | GPU/CPU |

La comparativa se limita a datos verificables en la informacion proporcionada; no se dispone de benchmarks de calidad comparativos entre estas variantes.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para conversaciones multi-turno largas, documentos extensos o cadenas de razonamiento prolongadas.
- Rendimiento bajo en generacion: 2,56 tokens/s en tg32 sobre QCS6490, lo que hace inviable la interaccion en tiempo real para respuestas largas.
- Especificidad de hardware: los binarios QNN solo funcionan en NPU Hexagon de Qualcomm; no son portables a GPU ni CPU convencionales.
- Riesgo de alucinacion: inherente a los modelos de razonamiento de 8B, especialmente con cuantizacion W4A16, que puede degradar la precision numerica.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan del modelo base DeepSeek-R1-0528-Qwen3-8B.
- Cobertura idiomatica limitada: solo ingles, chino y coreano; el castellano no esta declarado como idioma soportado.
- Licencia MIT: permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base.
- Proyecto comunitario: no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval o GSM8K para esta cuantizacion concreta, por lo que no se puede garantizar la fidelidad respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-0528-Qwen3-8B-QC
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B/tree/6e8885a6ff5c1dc5201574c8fd700323f23c25fa
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia: LICENSE (referenciado en la model card, sin URL directa disponible)
- Aviso legal: NOTICE (referenciado en la model card, sin URL directa disponible)
