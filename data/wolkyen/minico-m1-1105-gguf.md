# Wolkyen/Minico-M1-1105-GGUF

## Resumen

Minico M1 1105 es un modelo de lenguaje de aproximadamente 354 millones de parametros desarrollado por Mincofficial, derivado mediante fine-tuning de LiquidAI/LFM2.5-350M. Se trata de uno de los pocos modelos de su tamano que incorpora razonamiento controlable mediante el parametro `reasoning_effort`, con cinco niveles seleccionables, ademas de soporte nativo de tool calling. La arquitectura es Lfm2ForCausalLM, un transformer hibrido con 16 capas y atencion GQA de 8 cabezas KV, con una ventana de contexto de 128k tokens.

La ficha que nos ocupa, Wolkyen/Minico-M1-1105-GGUF, no contiene el modelo original sino unicamente cuantizaciones GGUF del mismo, generadas a partir de los safetensors BF16 sin modificar pesos, tokenizer ni plantilla de chat. Incluye cuantizaciones estandar (BF16, FP16, Q8_0, NVFP4, Q4_K_M, Q4_0) y una linea "Flash" con cuantizaciones IQ3 e IQ2 calibradas con una importance matrix real generada sobre WikiText-2.

El interes del modelo reside en su relacion capacidad/tamano: con menos de 400 MB en Q4_K_M ofrece razonamiento, tool calling y contexto largo, lo que lo hace adecuado para despliegue en edge, dispositivos con poca memoria y pipelines donde el coste por token es critico. La licencia es LFM1.0, con restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer hibrido conv + GQA, 16 capas, 8 cabezas KV) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | BF16, FP16, Q8_0, NVFP4, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_XS, IQ2_XXS, IQ1_S |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Minico-M1-1105 se construye sobre LiquidAI/LFM2.5-350M, un transformer de 16 capas con atencion GQA de 8 cabezas KV y un componente convolucional hibrido que reduce el coste de memoria en contexto largo. La ventana de contexto declarada es de 128.000 tokens. El fine-tuning anade soporte nativo de tool calling y un mecanismo de razonamiento controlable mediante `reasoning_effort`, con niveles off, low, medium, high y max, que ajustan el presupuesto de tokens de razonamiento (medianas de aproximadamente 40, 54, 66 y 78 tokens respectivamente, segun la model card).

Esta ficha concreta no modifica el modelo: todas las cuantizaciones se convierten directamente desde los safetensors BF16 originales. La linea Flash emplea una importance matrix real (`Minico-M1.imatrix`, 100 chunks de WikiText-2 con c=512) generada a partir de Minico-M1-FP16.gguf, lo que permite cuantizaciones IQ2 e IQ3 con perdida de calidad mas contenida que una cuantizacion sin calibracion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con profundidad controlable mediante `reasoning_effort` (off, low, medium, high, max).
- Tool calling / function calling nativo, integrable en plantillas de chat Jinja.
- Modo thinking con etiquetas think gestionadas por la plantilla de chat.
- Soporte de agentes y razonamiento multi-paso, limitado por el tamano del modelo.
- Contexto largo de hasta 128k tokens, util para documentos extensos o historiales de conversacion largos.
- Capacidades multilingues limitadas al ingles.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en edge: con Q4_K_M (~229 MB) o Flash_IQ3_XS (~175 MB) cabe en moviles, Raspberry Pi o dispositivos embebidos, permitiendo conversaciones multi-turno sin conexion.
- Clasificacion y extraccion de informacion en local: procesamiento de tickets, correos o formularios con contexto de hasta 128k tokens sin enviar datos a la nube.
- Tool calling en agentes ligeros: integracion en pipelines donde el modelo decide que funcion invocar (APIs, consultas a bases de datos) con bajo coste por llamada.
- Razonamiento con presupuesto ajustado: uso de `reasoning_effort=low` o `medium` en tareas de soporte donde se necesita cierta cadena de pensamiento sin disparar la latencia.
- Prototipado rapido de aplicaciones LLM: su tamano permite iterar en portatiles sin GPU dedicada, con llama.cpp u Ollama.
- Filtrado y preprocesado en pipelines de datos: generacion de resumenes, etiquetado o reescritura de texto a gran escala donde el coste por token es determinante.
- Educacion y demos: modelo ligero para ensenar tecnicas de razonamiento controlable y cuantizacion en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima (contexto 2k): desde ~280 MB (IQ1_S) hasta ~900 MB (BF16/FP16); Q4_K_M requiere ~420 MB.
- VRAM/RAM minima (contexto 8k): desde ~480 MB (IQ1_S) hasta ~1,1 GB (BF16/FP16); Q4_K_M requiere ~620 MB.
- El modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU y CPU.
- Despliegue recomendado: llama.cpp (`llama-server`, `llama-cli`) con `-ngl 99 -fa on`; tambien compatible con Ollama y otros runners GGUF. La model card menciona compatibilidad con endpoints OpenAI.
- Para contexto largo conviene usar cuantizacion de cache KV (`-ctk q8_0 -ctv q8_0`) por la arquitectura GQA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Minico M1 1105 (esta ficha) | ~354M | 128k | LFM1.0 | GGUF | Razonamiento controlable y tool calling en ~350M |
| LiquidAI/LFM2.5-350M (base) | ~350M | 128k | LFM1.0 | safetensors | Modelo upstream sin fine-tuning de razonamiento |
| Qwen2.5-0.5B | ~494M | 32k | Apache 2.0 | safetensors, GGUF | Mayor contexto limitado, sin razonamiento controlable |
| SmolLM2-360M | ~360M | 8k | Apache 2.0 | safetensors, GGUF | Contexto mucho menor, sin tool calling nativo declarado |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Con 354M de parametros, la calidad en razonamiento complejo, matematicas y codigo es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion elevado en tareas de conocimiento factual, especialmente en cuantizaciones de 2 bits.
- Las cuantizaciones IQ2 e IQ1 introducen perdida de calidad notable; la propia model card califica IQ1_S como "not really usable".
- La licencia LFM1.0 impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El modelo base es de terceros (Mincofficial); esta ficha solo redistribuye cuantizaciones y no ofrece garantias sobre el modelo original.
- El uso de `reasoning_effort` depende de que el runner respete la plantilla Jinja; en entornos que no la apliquen, el comportamiento puede degradarse.
- No hay benchmarks publicados en la informacion disponible, por lo que las afirmaciones de calidad deben validarse con evaluacion propia.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Wolkyen/Minico-M1-1105-GGUF
- Modelo base: https://huggingface.co/Mincofficial/Minico-M1-1105
- Modelo upstream de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-350M
