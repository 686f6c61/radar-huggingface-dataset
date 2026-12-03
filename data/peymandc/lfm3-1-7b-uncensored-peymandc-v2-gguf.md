# Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2-GGUF

## Resumen

LFM3-1.7B-Uncensored-Peymandc-V2-GGUF es una cuantización en formato GGUF del modelo Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2, una modificación del modelo LFM3-1.7B desarrollado por Liquid AI. La modificación consiste en una reducción de los rechazos (refusals) mediante la herramienta Heretic v2.1.0, que aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) para eliminar el comportamiento de censura sin reentrenar el modelo desde cero. El resultado es un modelo conversacional de 1.728 millones de parámetros orientado a generación de texto local.

El modelo base LFM3-1.7B de Liquid AI es un transformer de texto con una longitud de contexto nativa de 256.000 tokens, diseñado para ejecutarse en hardware modesto, incluidos teléfonos y portátiles. Esta versión GGUF conserva esa arquitectura y ventana de contexto, y se distribuye en cuatro cuantizaciones (BF16, Q8_0, Q6_K y Q4_K_M) para facilitar su despliegue en llama.cpp, Ollama y LM Studio.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo pequeño y de contexto largo, con métricas declaradas de reducción de rechazos (del 98% del original al 1% en esta V2) y de divergencia KL respecto al modelo original (0.0537). Es un caso de estudio útil para quienes evalúan técnicas de modificación de comportamiento en modelos open weight y su impacto en la fidelidad al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, familia Liquid AI); texto únicamente |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 256.000 tokens nativos en el modelo original; los ejemplos de la model card usan 8.192 |
| Tipos de cuantizacion | BF16 (3,47 GB), Q8_0 (1,85 GB), Q6_K (1,43 GB), Q4_K_M (1,10 GB) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia "other" en Hugging Face, enlazada a LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors BF16 |

## Arquitectura y entrenamiento

La arquitectura corresponde a LFM3 de Liquid AI, un transformer de texto de 1.728 millones de parámetros con soporte de contexto nativo de 256.000 tokens. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esa información pertenece al modelo base de Liquid AI y no se reproduce en esta ficha. El modelo es exclusivamente de texto y no requiere proyector de visión ni archivo mmproj.

La innovación técnica de esta variante es la aplicación de Heretic v2.1.0 sobre el modelo base. Heretic utiliza una técnica de ablación de rangos arbitrarios (ARA) que modifica los pesos para reducir la probabilidad de respuestas de rechazo, midiendo simultáneamente la divergencia KL respecto al modelo original para limitar la degradación del comportamiento. Según la model card, la V2 reduce los rechazos del 3% al 1% (una reducción relativa del 66,7%) y baja la divergencia KL de 0,0732 a 0,0537 (un 26,6% menos) respecto a la V1. Estas métricas describen la release en safetensors BF16; las cuantizaciones GGUF pueden desviarse ligeramente.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat en llama.cpp (flag `--jinja`).
- Contexto largo: el modelo original admite hasta 256.000 tokens, lo que permite conversaciones y documentos extensos si el backend y la memoria lo permiten.
- Reducción de rechazos: según la model card, solo 1 de cada 100 prompts evaluados produce rechazo, frente a 98 de 100 en el modelo original.
- Ejecución local en hardware modesto: la cuantización Q4_K_M ocupa 1,10 GB y está pensada para teléfonos y dispositivos de baja memoria.
- Compatibilidad con servidor OpenAI-compatible mediante `llama-server`.
- Ajuste de muestreo recomendado por Liquid AI para chat, herramientas y agentes (temperatura 0,1; top-k 50; penalización de repetición 1,1) y para matemáticas y STEM (temperatura 1,0; top-p 0,95; top-k 20).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Asistente conversacional local en dispositivos de gama baja: con Q4_K_M (1,10 GB) el modelo cabe en teléfonos y portátiles sin GPU dedicada, y puede gestionar conversaciones multi-turno con la plantilla de chat de llama.cpp.
- Procesamiento de documentos largos en local: gracias a los 256.000 tokens de contexto nativo, se pueden resumir o consultar contratos, informes o hilos de correo extensos siempre que el backend soporte esa ventana y la memoria lo permita.
- Prototipado de aplicaciones con API OpenAI-compatible: `llama-server` expone un endpoint compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Evaluación de técnicas de modificación de comportamiento: investigadores pueden comparar esta variante con el LFM3-1.7B original para estudiar el efecto de la ablación ARA en la fidelidad y en la tasa de rechazos, usando las métricas de divergencia KL publicadas.
- Generación de texto creativo sin filtros en entornos controlados: para escritura de ficción, guiones o narrativa donde los rechazos del modelo base resultan un obstáculo, con la advertencia de que la licencia y el uso responsable siguen aplicando.
- Chatbot de soporte interno en una intranet: al ejecutarse íntegramente en local, los datos no salen de la infraestructura, lo que resulta adecuado para entornos con requisitos de privacidad.
- Experimentación educativa con cuantizaciones: las cuatro variantes (BF16, Q8_0, Q6_K, Q4_K_M) permiten estudiar el compromiso entre tamaño, calidad y velocidad en un mismo modelo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan las métricas de la modificación Heretic:

| Metrica | Este modelo (V2) | Version anterior (V1) | Modelo original (LFM3-1.7B) |
|---|---:|---:|---:|
| Rechazos (menor es mejor) | 1/100 (1%) | 3/100 (3%) | 98/100 (98%) |
| Divergencia KL (menor es mejor) | 0,0537 | 0,0732 | 0 (por definición) |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: BF16 ~3,47 GB; Q8_0 ~1,85 GB; Q6_K ~1,43 GB; Q4_K_M ~1,10 GB (tamaños de archivo; el consumo real añade overhead del backend y de la caché KV).
- La caché KV crece con la longitud de contexto: los ejemplos de la model card usan 8.192 tokens para mantener bajo el uso de memoria; con 256.000 tokens el consumo es considerablemente mayor y depende del backend.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en GPU consumer con 4 GB o más de VRAM en cuantizaciones Q4_K_M y Q6_K; las variantes BF16 y Q8_0 requieren algo más de margen.
- Cabe en GPU consumer (RTX 3060, RTX 4060, RTX 4090, entre otras) y en dispositivos sin GPU dedicada, incluidos teléfonos y portátiles, según la model card.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/...`), LM Studio y otras aplicaciones compatibles con GGUF.
- Requisito: build reciente de llama.cpp con soporte de la arquitectura LFM3 y de la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Formato |
|---|---:|---:|---:|---|---|
| LFM3-1.7B-Uncensored-Peymandc-V2-GGUF | 1,728 B | 256.000 (nativo) | 1% | lfm1.0 | GGUF |
| LFM3-1.7B (Liquid AI, original) | 1,728 B | 256.000 | 98% | lfm1.0 | safetensors |
| LFM3-1.7B-Heretic-Uncensored (V1) | 1,728 B | 256.000 (nativo) | 3% | lfm1.0 (según modelo base) | safetensors |

No se dispone de datos de benchmarks estándar para comparar el rendimiento en tareas (MMLU, HumanEval, GSM8K) con alternativas de la misma categoría. La comparación se limita a parámetros, contexto, tasa de rechazos y licencia.

## Limitaciones y advertencias

- Modelo "uncensored": la reducción de rechazos implica que puede generar contenido que el modelo original bloquearía; requiere supervisión y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible; un modelo de 1,7 B tiene capacidad limitada para tareas de conocimiento intensivo.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe más allá de lo que herede del modelo base.
- Licencia lfm1.0: es una licencia "other" enlazada a LiquidAI/LFM3-1.7B; deben revisarse sus términos antes de uso comercial, especialmente al tratarse de una modificación de pesos.
- Las métricas de rechazos y divergencia KL describen la release BF16; las cuantizaciones GGUF pueden desviarse.
- Los parámetros de muestreo recomendados provienen del modelo original de Liquid AI y no han sido ajustados específicamente para esta variante.
- Contexto largo: aunque el modelo nativo soporta 256.000 tokens, los ejemplos usan 8.192; ventanas mayores requieren backend y memoria adecuados y pueden degradar la calidad.
- Generaciones repetitivas: la model card advierte de que pueden aparecer y sugiere ajustar la penalización de repetición y el muestreo.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no deben asumirse.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2-GGUF
- Modelo base en safetensors BF16: https://huggingface.co/Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2
- Versión anterior (V1): https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Página de soporte del autor: https://huggingface.co/spaces/Peymandc/support
- Perfil del autor: https://huggingface.co/Peymandc
