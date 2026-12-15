# SelimKeskin/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt es un empaquetado en formato propietario `.basalt` (cuantizacion Q8_0) del checkpoint `ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic`, publicado por SelimKeskin. El modelo base es una variante "uncensored" y "abliterated" de Llama 3.1 8B, es decir, un ajuste fino de Meta Llama 3.1 8B con las capas de rechazo suprimidas mediante tecnicas de abliteration, orientado a generacion de texto sin filtros de contenido.

El pack esta disenado exclusivamente para el motor de inferencia Basalt (version 0.7.3), una engine propia que anadio soporte para la arquitectura `llama` de Llama 3 mediante los PRs #2452 y #2453 del repositorio `jesdga95/basalt`. El archivo unico pesa 8.398 GiB y esta pensado para ejecutarse en una GPU NVIDIA Blackwell (RTX 5090 de 32 GB) con CUDA 13.5.

Su relevancia es limitada pero especifica: sirve como referencia de fidelidad del soporte de Llama 3 en Basalt (KLD medio de 0.0044 frente a los pesos fp16 del checkpoint) y como ejemplo de cuantizacion Q8_0 aplicada a un checkpoint originalmente en fp16. No es un modelo nuevo ni un ajuste fino original, sino un artefacto de despliegue para un motor concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 (decoder-only), segun el modelo base Llama 3.1 8B |
| Parametros totales | 8B (heredados del modelo base Llama 3.1 8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (131072), segun la model card |
| Tipos de cuantizacion | Q8_0 (bloques int8 con escala fp16 cada 32 valores); `lm_head` en F8_E4M3 con escala FP32 por fila; embeddings en BF16; normas en F32 |
| Idiomas soportados | Ingles (segun la model card; la ficha de HF no lista idiomas) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | `.basalt` (archivo unico de 8.398 GiB, 7 secciones); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B, un transformer decoder-only denso de 8.000 millones de parametros con atencion por cabezas de 128 dimensiones, tokenizer `llama3` y protocolo de chat `llama3` con gramatica de tool calling. Sobre esa base, el checkpoint `ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic` aplica un ajuste fino "uncensored" con abliteration, una tecnica que elimina la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo a peticiones sensibles. No se dispone de informacion sobre el dataset de ajuste, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

El pack Basalt no reentrena el modelo: convierte el checkpoint fp16 a Q8_0 mediante el conversor propio de Basalt (`tools/convert/convert.py`). La innovacion tecnica destacable es el soporte de la arquitectura `llama` en Basalt, con kernels de cabeza de 128 dimensiones, tokenizadores Metaspace y `llama3`, y correccion de un defecto de cuantizacion: leer un checkpoint fp16 como bf16 hace que las escalas de bloque subfluyan a cero y los logits queden planos (KLD 11.29, top-1 0%). El pack reporta KLD medio de 0.00443 frente a los pesos fp16 servidos por vLLM, top-1 del 98.35% y ratio de perplejidad de 1.0030 sobre 410 conversaciones y 192.402 filas de asistente.

## Capacidades

- Generacion de texto en ingles con modo conversacional (protocolo de chat `llama3`).
- Razonamiento y respuesta a instrucciones heredados de Llama 3.1 8B.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en la model card).
- Tool calling / function calling mediante la gramatica `llama3` implementada en Basalt.
- Ventana de contexto de hasta 128K tokens con KV cache cuantizada en int8 (`--kv int8`).
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones sensibles gracias a la abliteration.
- API compatible con OpenAI y Anthropic servida por `basalt serve` (endpoint `/v1/chat/completions`).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Investigacion sobre alineacion y abliteration**: el pack permite reproducir y medir el efecto de la supresion de rechazo comparando las respuestas del modelo con las de Llama 3.1 8B original, usando la misma ventana de 128K tokens.
- **Evaluacion de motores de inferencia**: sirve como referencia de fidelidad para validar el soporte de Llama 3 en Basalt frente a vLLM con pesos fp16, gracias a las metricas KLD y top-1 publicadas.
- **Despliegue en una sola RTX 5090**: el archivo de 8.398 GiB cabe en 32 GB de VRAM con KV cache int8, lo que permite servir el modelo en local con una unica GPU consumer de gama alta.
- **Generacion de texto sin filtros en entornos controlados**: para prototipos de escritura creativa o roleplay donde se requiere menor tasa de rechazo, siempre que el uso cumpla la licencia Llama 3.1.
- **Integracion via API compatible con OpenAI**: `basalt serve` expone `/v1/chat/completions`, de modo que el modelo puede conectarse a clientes existentes sin cambiar el codigo de integracion.
- **Benchmarking de cuantizacion Q8_0 sobre checkpoints fp16**: el pack documenta el flujo completo de conversion fp16 a Q8_0 con escalas por bloque, util para comparar perdidas de precision en otros modelos.
- **Pruebas de tool calling en agentes**: la gramatica `llama3` de Basalt permite validar llamadas a funciones en pipelines de agentes multi-paso, aunque con las limitaciones de un modelo de 8B.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad del pack frente a los pesos fp16 del checkpoint servidos por vLLM (bf16 compute), sobre 410 conversaciones y 192.402 filas de asistente con bootstrap de 2000 remuestreos en una RTX 5090:

| Metrica | Valor |
|---|---|
| KLD medio | 0.00443 ± 0.00019 |
| KLD mediana | 0.00006 |
| KLD p99 | 0.0661 |
| Top-1 agreement | 98.35 ± 0.05% |
| Ratio de perplejidad | 1.0030 ± 0.0003 |
| Perplejidad del pack (Q) | 1.170927 ± 0.004432 |
| Perplejidad de referencia | 1.167429 ± 0.004313 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo `.basalt` ocupa 8.398 GiB; con KV cache int8 y contexto completo de 128K la huella crece de forma proporcional al contexto, por lo que se recomienda margen sobre 12-16 GB para contextos largos.
- **GPU recomendadas**: NVIDIA RTX 5090 de 32 GB (hardware de medida oficial, CUDA 13.5); cualquier GPU Blackwell con al menos 12 GB de VRAM deberia poder cargarlo.
- **Consumer GPU**: cabe en GPUs consumer de gama alta (RTX 4090 de 24 GB, RTX 5090 de 32 GB); en GPUs de 12 GB solo con contextos reducidos.
- **Opciones de despliegue**: exclusivamente el motor Basalt (`basalt serve ... --kv int8 --max-context 131072`); no se publican pesos en GGUF, safetensors ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponible; la model card solo indica que el build tardo 73 segundos y que la generacion greedy mantiene la plantilla y cierra con `<|eot_id|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt | 8B | 128K | `.basalt` (Q8_0) | llama3.1 | Solo motor Basalt |
| ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic (base) | 8B | 128K | safetensors fp16 | llama3.1 | HF, compatible con vLLM/transformers |
| SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt | 8B | 128K | `.basalt` (NVFP4) | llama3.1 | Solo motor Basalt, menor precision |
| Meta Llama 3.1 8B Instruct | 8B | 128K | safetensors, GGUF | llama3.1 | Amplia (vLLM, llama.cpp, Ollama, TGI) |

El pack Basalt se diferencia del checkpoint base en el formato y el motor, no en capacidad; frente a la variante NVFP4 del mismo autor, Q8_0 prioriza fidelidad (KLD 0.0044) sobre tamano.

## Limitaciones y advertencias

- **Sesgos y contenido**: al ser un modelo "uncensored" con abliteration, puede producir contenido sensible, ofensivo o inseguro que Llama 3.1 8B rechazaria; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- **Riesgo de alucinacion**: es un modelo de 8B sin datos de benchmarks de tareas; la alucinacion es esperable en conocimiento factual y matematicas complejas.
- **Idioma**: solo ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- **Restricciones de licencia**: la licencia llama3.1 impone la Llama 3.1 Community License, con obligaciones de atribucion y politica de uso aceptable; el uso comercial esta permitido con condiciones, pero el contenido "uncensored" puede entrar en conflicto con la politica de uso aceptable de Meta.
- **Dependencia de motor**: el formato `.basalt` solo funciona con el motor Basalt 0.7.3 o superior; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- **Madurez del soporte**: el soporte de la arquitectura `llama` en Basalt esta en pull requests (#2452, #2453) no necesariamente fusionados en la version estable; conviene verificar la version del motor.
- **Contexto y calidad**: las 7 conversaciones de mas de 5120 tokens se excluyeron del suite de calidad por defecto, por lo que la fidelidad en contextos muy largos no esta medida.
- **Adopcion**: 14 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SelimKeskin/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt
- Modelo base: https://huggingface.co/ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic
- Variante NVFP4: https://huggingface.co/SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de arquitectura llama: https://github.com/jesdga95/basalt/pull/2452
- PR de vocabulario: https://github.com/jesdga95/basalt/pull/2453
- Tabla de benchmarks de la comunidad: https://github.com/jesdga95/basalt/pull/2478
- Documentacion de precision: https://github.com/Selim-KESGIN/basalt/blob/pr1-llama/docs/precision/llama.md
- Quality suite: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
