# Synaptics/Qwen2.5-0.5B-Instruct-GPTQ-int4-torq

## Resumen

Synaptics/Qwen2.5-0.5B-Instruct-GPTQ-int4-torq es una compilación cuantizada a INT4 de Qwen2.5-0.5B-Instruct, el modelo decoder-only de 0,5 mil millones de parámetros desarrollado por el equipo Qwen (Alibaba). En lugar de distribuir pesos en formato estándar para GPU, el repositorio entrega artefactos compilados en formato `vmfb` para la NPU Torq de la serie SL2610 de Synaptics, pensados para ejecución embebida en dispositivos Astra SL.

La cuantización se realizó con GPTQ asimétrico (tamaño de grupo 32) usando `llmcompressor` y calibración sobre `HuggingFaceH4/ultrachat_200k` (256 muestras × 1024 tokens). El modelo conserva la licencia Apache 2.0 del original y está orientado a inferencia de texto en un contexto estático de 256 tokens, con el vocabulario recortado a caracteres latinos, puntuación y dígitos.

Es relevante porque muestra un flujo completo de despliegue de un LLM en hardware de bajo consumo: el modelo se divide en dos artefactos (`transformer.vmfb` y `lm_head.vmfb.trim`), con embeddings y lookup de vocabulario en el host, y alcanza 11,5 tokens/s en una placa SL2610 con la NPU a 1 GHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 24 capas, hidden 896, 14 query heads y 2 KV heads (GQA) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens, estático (prompt y generación) |
| Tipos de cuantizacion | INT4 GPTQ asimétrico, group size 32, escalas bf16, zero points INT4; activaciones en bf16 |
| Idiomas soportados | no disponibles; el vocabulario está recortado a texto latino, puntuación y dígitos (no genera CJK ni otros alfabetos no latinos) |
| Licencia | Apache 2.0 |
| Formato de pesos | `vmfb` (artefactos compilados para NPU Torq SL2610), `token_embeddings.npy`, `token_id_lut.npy`, `gptq/` y ficheros de tokenizer/config |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen2.5 con 24 capas, dimensión oculta 896 y atención con 14 cabezas de query y 2 de key/value (grouped-query attention). La compilación para Torq convierte la exportación ONNX de `optimum` en un decoder estático de un solo token con una caché KV fija de 256 posiciones y máscara causal. Los embeddings se mueven al host, el vocabulario se recorta de 151.936 a 99.473 tokens (con padding hasta 99.520) y la proyección LM se separa en un segundo artefacto. La GQA lee directamente las 2 cabezas KV sin copiar la caché mediante `repeat_kv`.

Los 168 MatMuls del transformer y el LM head usan `DequantizeLinear(block_size=32)` con escalas bf16 y zero points INT4; solo los pesos están cuantizados y las activaciones permanecen en bf16. La calibración GPTQ se hizo con `llmcompressor` sobre 256 muestras de 1024 tokens de `HuggingFaceH4/ultrachat_200k`. La compilación final se ejecutó con torq-compiler 2.3.0 para SL2610, con prefetch de entrada (stream-schedule). El error de cuantización medido frente al modelo estático fp32 (logits teacher-forced en 288 posiciones de 6 prompts de chat) da KL 0,352, coseno 0,956 y 77,1 % de acuerdo top-1, frente a KL 0,442, coseno 0,930 y 73,3 % de RTN INT4. La mayor parte del error proviene del transformer (KL 0,335); el LM head INT4 aporta KL 0,011.

## Capacidades

- Generación de texto en modo chat/instrucciones heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a preguntas dentro del contexto estático de 256 tokens.
- Generación de código y matemáticas de complejidad baja (capacidades del modelo base de 0,5B, no verificadas en los artefactos cuantizados).
- Soporte multilingüe limitado: el vocabulario recortado cubre texto latino, puntuación y dígitos; no puede generar CJK ni otros alfabetos no latinos.
- Inferencia en un solo token por paso con caché KV fija de 256 posiciones; no hay soporte de tool calling, agentes ni multi-step reasoning documentado en los artefactos Torq.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Asistente conversacional embebido en dispositivos IoT con NPU SL2610: el modelo cabe en el presupuesto de memoria de la NPU y responde a preguntas cortas con un contexto fijo de 256 tokens, adecuado para diálogos breves de atención al usuario en el dispositivo.
- Clasificación y extracción de información en el borde: con prompts cortos y salidas estructuradas, se puede usar para etiquetar texto, extraer campos o resumir fragmentos sin enviar datos a la nube.
- Generación de respuestas en interfaces de voz o texto de bajo consumo: 11,5 tokens/s y 1,1 s hasta el primer token permiten interacciones conversacionales simples en hardware sin GPU.
- Autocompletado y sugerencias en aplicaciones de escritorio o móviles: el modelo de 0,5B cuantizado a INT4 ocupa poco espacio y puede ejecutarse localmente para sugerir texto o completar formularios.
- Filtrado y moderación básica de contenido en el dispositivo: clasificación de mensajes cortos antes de enviarlos a un servicio externo, aprovechando la latencia baja de la NPU.
- Demostraciones y prototipos de despliegue de LLM en NPU: el repositorio sirve como referencia reproducible con `torq-tools` (`torq-export-model qwen -s qwen2.5-0.5b-instruct`) para validar pipelines de cuantización GPTQ y compilación Torq.
- Evaluación de cuantización en entornos de investigación: los artefactos y las métricas KL/coseno/top-1 permiten comparar GPTQ frente a RTN en un modelo pequeño y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas de error de cuantización y rendimiento en placa SL2610:

| Metrica | GPTQ INT4 (este modelo) | RTN INT4 (referencia) |
|---|---|---|
| KL divergence | 0,352 | 0,442 |
| Coseno | 0,956 | 0,930 |
| Acuerdo top-1 | 77,1 % | 73,3 % |

| Metrica de rendimiento (SL2610, NPU 1 GHz) | Valor |
|---|---|
| `transformer.vmfb` | 72,1 ms por llamada |
| `lm_head.vmfb.trim` | 14,0 ms por llamada |
| Decode (demo de chat) | 11,5 tok/s |
| Time to first token (pregunta de 13 tokens tras system prompt) | 1,1 s |
| Perfil de compilación del transformer | 58,3 ms, 92 % de cómputo oculto bajo DMA |
| Perfil de compilación del LM head | 12,0 ms, 99,8 % oculto |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 2,4 GB; los pesos INT4 del transformer y el LM head son sustancialmente menores, pero no se publica el desglose exacto de memoria en la NPU.
- GPU recomendadas: no aplica; el modelo está compilado para la NPU Torq de la serie SL2610 de Synaptics (Astra SL), no para GPU.
- Cabe en consumer GPU: no está pensado para GPU; los artefactos `vmfb` requieren el runtime Torq y la NPU SL2610.
- Opciones de despliegue: runtime Torq con los artefactos `transformer.vmfb` y `lm_head.vmfb.trim`, más `token_embeddings.npy`, `token_id_lut.npy` y los ficheros de tokenizer/config; el flujo de construcción usa `torq-tools` y torq-compiler 2.3.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,5 tok/s en decode y 1,1 s hasta el primer token en una placa SL2610 con NPU a 1 GHz (demo `qwen2_5` de torq-examples).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synaptics/Qwen2.5-0.5B-Instruct-GPTQ-int4-torq | 0,5B | 256 tokens (estático) | 11,5 tok/s en NPU SL2610; KL 0,352 vs fp32 | Apache 2.0 | Hugging Face, runtime Torq |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (modelo base) | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |
| Qwen2.5-0.5B-Instruct cuantizado INT4 GPTQ genérico | 0,5B | según runtime | no disponible | Apache 2.0 | Hugging Face |
| Otros LLM embebidos de ~0,5B (p. ej. variantes TinyLlama/SmolLM) | ~0,5B | variable | no disponible | variable | Hugging Face |

La comparativa se limita a alternativas del mismo tamaño; no se dispone de datos de benchmarks comunes para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Contexto estático de 256 tokens: no admite prompts largos ni conversaciones multi-turno extensas; el truncado es obligatorio.
- Vocabulario recortado a texto latino, puntuación y dígitos: no puede generar CJK ni otros alfabetos no latinos, lo que limita su uso multilingüe.
- Error de cuantización medible: 77,1 % de acuerdo top-1 y KL 0,352 frente al modelo fp32; la calidad puede degradarse en tareas sensibles a logits.
- Modelo base de 0,5B: capacidad limitada de razonamiento, matemáticas y código; riesgo de alucinación alto en preguntas abiertas o factuales.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; hereda los del modelo base y del dataset de calibración `ultrachat_200k`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue requiere el runtime Torq y hardware SL2610 de Synaptics; la licencia del runtime y del compilador no se detalla en la información disponible.
- Dependencia de hardware propietario: los artefactos `vmfb` no son portables a GPU ni a otros aceleradores sin recompilación.
- No se documenta soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades en producción.
- El pipeline de Hugging Face no está disponible y el número de descargas es bajo (49), lo que reduce la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Synaptics/Qwen2.5-0.5B-Instruct-GPTQ-int4-torq
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- torq-tools: https://github.com/synaptics-torq/torq-tools
- torq-examples: https://github.com/synaptics-torq/torq-examples
- Synaptics AI Developer Zone: https://developer.synaptics.com?utm_source=hf
- Astra Support Portal: https://synacsm.atlassian.net/servicedesk/customer/portal/543?utm_source=hf
- Synaptics (web corporativa): https://www.synaptics.com/
- Synaptics en Wikipedia: https://en.wikipedia.org/wiki/Synaptics
