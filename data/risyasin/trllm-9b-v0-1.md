# risyasin/trllm-9B-v0.1

## Resumen

`trllm-9B-v0.1` es un ajuste fino (SFT mediante LoRA fusionado a FP16) del modelo base `Qwen/Qwen3.5-9B` de Alibaba, desarrollado por el usuario `risyasin`. El objetivo es un modelo conversacional orientado principalmente al turco, con capacidades reforzadas de matematicas e instrucciones, y hereda del base una ventana de contexto nativa de 262.144 tokens. Aunque el modelo base es multimodal (vision-lenguaje), este fine-tune es solo texto.

El modelo se entrena sobre un corpus privado no publicado combinado con tres datasets publicos de matematicas en turco (`kilicai/turkish-gsm8k-perfect-tr-15k`, `onur48/MetaMathQA-Turkish-corrected` e `ituperceptron/turkish-math-186k`). Su relevancia actual radica en que ocupa una posicion competitiva en la evaluacion OpenLLM Turkish Leaderboard v0.2 (61,30% de media local), quedando segundo en la instantanea comparada, por detras de `ytu-ce-cosmos/Turkish-Gemma-9b-v0.1` (63,31) y por delante de `Metin/Gemma-2-9b-it-TR-DPO-V1` (59,60).

Con 9.409.813.744 parametros, licencia Apache-2.0 y disponibilidad en Ollama a 5,63 GB en Q4_K_M, es una opcion practica para despliegues en turco con requisitos de contexto largo y tareas matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `Qwen3_5ForConditionalGeneration`); base multimodal vision-lenguaje, fine-tune solo texto |
| Parametros totales | 9.409.813.744 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q4_K_M (publicado en Ollama, 5,63 GB); FP16 en pesos originales (18,8 GB de repo) |
| Idiomas soportados | Turco (`tr`) como idioma principal; capacidades multilingues heredadas del base no documentadas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF via Ollama |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de entrenamiento | LoRA SFT, adaptador fusionado a FP16 |
| Plantilla de chat | Qwen3.5 chat template con `enable_thinking=False` |
| Libreria | transformers (config guardada con 5.17.0) |
| Tamano del repositorio | 18,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer multimodal de la familia Qwen3.5 con 9B de parametros y ventana de contexto nativa de 262.144 tokens. El fine-tune se realiza mediante LoRA SFT sobre el base y el adaptador se fusiona en pesos FP16. El pipeline declarado en el Hub es `image-text-to-text` porque el base es vision-lenguaje, pero el autor indica explicitamente que este fine-tune es solo texto.

Los datos de entrenamiento combinan un corpus privado no publicado con tres fuentes publicas centradas en matematicas en turco: `kilicai/turkish-gsm8k-perfect-tr-15k`, `onur48/MetaMathQA-Turkish-corrected` e `ituperceptron/turkish-math-186k`. No se documenta el numero total de tokens, la composicion exacta del corpus privado ni si hubo fases de RLHF o DPO posteriores al SFT. El prompt esperado usa la plantilla de chat de Qwen3.5 con `enable_thinking=False`, un system prompt de asistente matematico en turco y una peticion de usuario que solicita el formato `Düşünce:` / `Cevap:` con respuesta numerica final.

## Capacidades

- Generacion de texto conversacional multi-turno en turco.
- Razonamiento matematico reforzado mediante SFT sobre datasets de GSM8K y MetaMathQA traducidos y corregidos al turco.
- Seguimiento de instrucciones con formato de salida estructurado (`Düşünce:` / `Cevap:`).
- Contexto largo nativo de 262.144 tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidades multilingues heredadas del base Qwen3.5, aunque el autor solo declara turco como idioma soportado.
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se documenta vision, audio ni otras modalidades en este fine-tune (el base si es vision-lenguaje).

## Casos de uso

- Tutoria matematica en turco: el modelo esta ajustado para resolver problemas paso a paso en formato `Düşünce:` / `Cevap:`, lo que permite usarlo en plataformas educativas turcas con respuestas trazables y verificables.
- Atencion al cliente en turco con contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos de conversacion y documentos de producto sin truncar.
- Procesamiento de documentos legales o tecnicos en turco: el contexto largo permite resumir, extraer y responder preguntas sobre contratos o manuales completos en una sola pasada.
- Generacion de contenido educativo: redaccion de explicaciones y ejercicios matematicos en turco con estructura consistente gracias al SFT sobre datasets de matematicas.
- Asistente conversacional embebido en aplicaciones turcas: el tamano de 9B en Q4_K_M (5,63 GB) permite desplegarlo en GPUs de consumo o en entornos con VRAM limitada mediante Ollama.
- Evaluacion comparativa de modelos en turco: util como referencia para investigacion en NLP turco, dado que el autor publica resultados locales sobre el OpenLLM Turkish Leaderboard v0.2.
- Chat de proposito general en turco: el modelo mantiene capacidades conversacionales heredadas del base Qwen3.5 con instrucciones en turco.

## Benchmarks y rendimiento

Evaluacion local del autor sobre OpenLLM Turkish Leaderboard v0.2 (no es una entrada oficial del leaderboard):

| Tarea | Puntuacion (%) | Protocolo |
|---|---:|---|
| MMLU | 68,68 | 5-shot, acc |
| TruthfulQA | 50,55 | 0-shot, mc2 acc |
| ARC | 56,91 | 25-shot, acc_norm |
| HellaSwag | 56,28 | 10-shot, acc_norm |
| GSM8K | 75,40 | 5-shot, strict-match |
| Winogrande | 59,95 | 10-shot, acc |
| Media | 61,30 | media de las seis tareas |

Segun el autor, en la instantanea del 2026-12-19 de `malhajar/results_v0.2` (75 entradas validas), estos resultados colocarian al modelo en la posicion #2, por detras de `ytu-ce-cosmos/Turkish-Gemma-9b-v0.1` (63,31) y por delante de `Metin/Gemma-2-9b-it-TR-DPO-V1` (59,60). La variante 5-shot de Winogrande del README puntua 58,61, dando una media de 61,07 sin cambiar la posicion relativa.

Adicionalmente, el autor reporta una evaluacion sobre un benchmark privado no publico: 0,825 de precision global, primer puesto de 9 modelos evaluados, con el siguiente mejor en 0,800. La composicion y metodologia de ese benchmark no son publicas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 18-19 GB (el repo pesa 18,8 GB); requiere GPU con al menos 24 GB para margen comodo (RTX 3090/4090, A10, L4, A100).
- VRAM estimada en Q4_K_M: aproximadamente 5,6-7 GB, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 para FP16 con contexto moderado o Q4_K_M con contexto largo.
- Despliegue: transformers con soporte Qwen3.5 (config guardada con 5.17.0), Ollama (`ollama run risyasin/trllm-9B-v0.1:q4_K_M`), y potencialmente vLLM, TGI o llama.cpp al ser safetensors/GGUF compatibles con la familia Qwen3.5 (no confirmado explicitamente para este fine-tune).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media OpenLLM Turkish v0.2 (local) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| trllm-9B-v0.1 | 9B | 262.144 | 61,30 | Apache-2.0 | HF + Ollama |
| ytu-ce-cosmos/Turkish-Gemma-9b-v0.1 | 9B | no disponible | 63,31 | no disponible | HF |
| Metin/Gemma-2-9b-it-TR-DPO-V1 | 9B | no disponible | 59,60 | no disponible | HF |

Los datos de comparativa proceden de la instantanea del leaderboard citada por el autor; no se dispone de contexto, licencia ni disponibilidad verificados de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion local, no oficial: los resultados de OpenLLM Turkish Leaderboard v0.2 no son una entrada oficial; el benchmark privado (0,825) no tiene metodologia publica, por lo que no es reproducible ni auditable.
- Solo texto: aunque el base es vision-lenguaje, este fine-tune no soporta entrada de imagenes.
- Idioma: declarado solo turco; el rendimiento en otros idiomas no esta documentado y puede degradarse respecto al base.
- Datos de entrenamiento parcialmente opacos: el corpus privado no se describe en detalle (tamano, composicion, filtrado), lo que dificulta evaluar sesgos y riesgos de contaminacion.
- Licencias de datasets: `onur48/MetaMathQA-Turkish-corrected` declara MIT, pero `kilicai/turkish-gsm8k-perfect-tr-15k` e `ituperceptron/turkish-math-186k` no declaraban licencia en el Hub en el momento de la publicacion; conviene revisar los terminos upstream antes de redistribuir o usar comercialmente.
- Riesgo de alucinacion: no se documentan mitigaciones especificas (RLHF/DPO no reportados); el modelo puede generar razonamientos plausibles pero incorrectos en matematicas fuera del dominio de entrenamiento.
- Contexto largo: aunque la ventana nativa es de 262.144 tokens, no se documenta la degradacion de rendimiento en contextos muy extensos ni el coste de memoria asociado.
- Sin soporte documentado de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos sin capas adicionales.
- Uso comercial: los pesos son Apache-2.0, pero las obligaciones de los datasets de entrenamiento podrian imponer restricciones adicionales segun su licencia upstream.

## Enlaces

- Hugging Face: https://huggingface.co/risyasin/trllm-9B-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset `kilicai/turkish-gsm8k-perfect-tr-15k`: https://huggingface.co/datasets/kilicai/turkish-gsm8k-perfect-tr-15k
- Dataset `onur48/MetaMathQA-Turkish-corrected`: https://huggingface.co/datasets/onur48/MetaMathQA-Turkish-corrected
- Dataset `ituperceptron/turkish-math-186k`: https://huggingface.co/datasets/ituperceptron/turkish-math-186k
- Resultados locales de evaluacion: https://huggingface.co/risyasin/trllm-9B-v0.1/blob/main/evaluation/openllm_turkish_v0.2_results.json
- Benchmark privado (imagen): https://huggingface.co/risyasin/trllm-9B-v0.1/blob/main/private_benchmark.png
- Ollama: `ollama run risyasin/trllm-9B-v0.1:q4_K_M`
