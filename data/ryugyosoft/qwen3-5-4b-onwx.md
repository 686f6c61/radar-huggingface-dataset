# ryugyosoft/Qwen3.5-4B-onwx

## Resumen

Qwen3.5-4B-onwx es una conversión del modelo multimodal Qwen3.5-4B de Alibaba, empaquetada por ryugyosoft para ejecutarse íntegramente en la NPU XDNA2 de los procesadores AMD Ryzen AI (arquitecturas Strix Point y Strix Halo). El repositorio no contiene únicamente pesos: incluye también los programas NPU precompilados (xclbin e instrucciones) necesarios para que la inferencia corra sobre los 32 motores de IA del chip, sin compilación en el equipo del usuario.

El modelo original es un transformer híbrido de 4B parámetros con capas Gated DeltaNet y atención clásica, capaz de procesar texto e imágenes. Esta versión aplica cuantización int4 con GPTQ y rotaciones Hadamard para reducir el error de cuantización, y mantiene el codificador visual (ViT de 24 capas) en CPU mediante numpy. La ventana de contexto se conserva en 262.144 tokens.

Su relevancia es práctica: permite ejecutar un modelo multimodal de 4B con contexto largo en portátiles y mini-PC con Ryzen AI sin GPU dedicada, con un consumo de memoria de unos 3,4 GB más 13 MB por cada 1.000 tokens de contexto. Está pensado para el ecosistema onwx, que expone una API compatible con OpenAI en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet y atención, más ViT de 24 capas para visión |
| Parámetros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | int4 con escala y mínimo cada 128 pesos (GPTQ), activaciones int8 en prompt y caché KV int8; bf16 para embeddings y ViT |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Blobs propietarios `.wgt` (int4 empaquetado para NPU), `embed.bf16`, `vision.npz`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida en la que conviven capas Gated DeltaNet (atención lineal con estado recurrente) y capas de atención tradicional. La conversión a onwx mantiene esa estructura, pero adapta la anchura de la capa oculta de 2560 a 3072 en la NPU rellenando con ceros, y comparte los pesos del LM head con los embeddings de tokens, como en el modelo original.

El proceso de cuantización combina tres técnicas: rotación de las entradas con matrices Hadamard y signos aleatorios (W·D·H/32) para dispersar valores atípicos, cuantización GPTQ con datos de calibración para redistribuir el error de redondeo, y escalas más mínimos bf16 por cada 128 pesos. Durante el prefill, los pesos int4 se expanden a bfp16 en la propia NPU justo antes de cada capa, sin retenerlos en memoria. La decodificación reparte el trabajo entre los 32 motores de IA: 16 para las matrices, 8 para DeltaNet y 4 para atención. No se dispone de información sobre el dataset de entrenamiento ni sobre fases de RLHF o DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Comprensión de imágenes: el ViT procesa imágenes de hasta 512×512 píxeles equivalentes (256 tokens), respetando la relación de aspecto.
- Razonamiento multi-paso mediante modo de pensamiento (etiquetas think).
- Tool calling y function calling, según indica la model card.
- Procesamiento de contexto largo de hasta 262.144 tokens, útil para documentos extensos.
- Integración con la API compatible con OpenAI de onwx, incluyendo entrada de imágenes mediante `image_url` con data URL.
- No admite vídeo.

## Casos de uso

- Asistente local en portátiles Ryzen AI: el modelo corre en la NPU sin GPU dedicada, con unos 3,4 GB de memoria, lo que permite tener un asistente conversacional siempre disponible sin penalizar la autonomía del equipo.
- Análisis de documentos largos: con 262.144 tokens de contexto y un prefill de unos 77 segundos para 32.000 tokens, se pueden resumir o extraer información de contratos, informes o manuales completos en una sola pasada.
- Procesamiento de imágenes en local: digitalización de tickets, capturas o fotografías (hasta 512×512) para extraer texto o describir contenido sin enviar datos a la nube, con un coste de codificación de unos 6 segundos por imagen en CPU.
- Automatización de flujos con tool calling: integración en scripts o agentes que necesiten llamar a funciones locales (sistemas de ficheros, APIs internas) aprovechando la API compatible con OpenAI en `http://127.0.0.1:8100/v1`.
- Atención al cliente en japonés e inglés: conversaciones multi-turno con contexto amplio para mantener el hilo de la conversación y consultar historiales extensos.
- Prototipado de aplicaciones de IA en Windows: desarrolladores que quieran validar pipelines multimodales con un endpoint local compatible con el SDK de OpenAI, sin depender de servicios externos ni de tarjetas gráficas.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse íntegramente en el equipo, es adecuado para datos sensibles que no pueden salir de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se incluyen métricas de rendimiento medidas en un Ryzen AI Max+ 395 con Windows y modo de energía performance:

| Métrica | Valor |
|---|---|
| Prefill 1.000 tokens | ~2,1 s (~400-620 tok/s) |
| Prefill 4.000 tokens | ~6,4 s |
| Prefill 32.000 tokens | ~77 s |
| Prefill con CPU auxiliar (4K / 32K) | ~5,7 s / ~71 s |
| Generación de texto | ~18 tok/s (~12 tok/s con contexto de 32K) |
| Codificación de imagen | ~6 s (CPU, hasta 512×512) |
| Descarga | 4,8 GB |
| Memoria en uso | ~3,4 GB + ~13 MB por 1.000 tokens de contexto (+~1,3 GB con imágenes) |

Comparado con FastFlowLM 1.0.8 en el mismo equipo, onwx genera entre un 20 % y un 40 % más rápido en todas las longitudes, mientras que FastFlowLM es más rápido en prefill puro (5,8 s frente a 6,4 s para 4K; 53 s frente a 77 s para 32K).

## Requisitos de hardware

- NPU XDNA2 de AMD Ryzen AI: Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) y Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395).
- Windows 11 con controlador NPU de AMD 32.0.203 o superior; Ubuntu es experimental (requiere controlador amdxdna y XRT).
- 16 GB de RAM como mínimo.
- No requiere GPU dedicada; el ViT se ejecuta en CPU.
- Despliegue mediante la aplicación onwx (versión 0.2.2 o superior), que expone API compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están empaquetados para la NPU.
- El modo de energía performance de la NPU se activa con `xrt-smi.exe configure --pmode performance`; en modo estándar el rendimiento cae en torno a un 20 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-4B-onwx | 4B | 262.144 | Texto + imagen | Apache-2.0 | NPU AMD XDNA2 (onwx) |
| Qwen3.5-4B (base) | 4B | 262.144 | Texto + imagen | Apache-2.0 | GPU/CPU (safetensors) |
| FastFlowLM (runtime) | según modelo cargado | según modelo | según modelo | según modelo | NPU AMD XDNA2 |

La comparación de calidad frente a otros modelos de 4B no está disponible en la información proporcionada. La diferencia principal con el modelo base es el formato de pesos y el runtime: Qwen3.5-4B-onwx solo funciona en onwx sobre NPU AMD, mientras que el original se puede desplegar en GPU con las herramientas habituales.

## Limitaciones y advertencias

- Solo funciona en NPU XDNA2 de AMD Ryzen AI; no es portable a GPU NVIDIA, CPU genérica ni otras NPU.
- Idiomas limitados a japonés e inglés según la model card; el rendimiento en castellano no está documentado.
- No procesa vídeo.
- Las imágenes se reducen a 512×512 píxeles equivalentes, lo que limita la lectura de textos pequeños o detalles finos.
- El prefill de contextos muy largos es lento en comparación con GPUs (77 s para 32K tokens), aunque la generación es aceptable para uso interactivo.
- El uso de la NPU por parte de otras funciones de Copilot+ puede degradar el rendimiento.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en tareas de razonamiento complejo o contextos muy largos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3.5-4B y las dependencias del runtime onwx.
- Ubuntu está en estado experimental y requiere configuración adicional de controladores.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ryugyosoft/Qwen3.5-4B-onwx)
- [Modelo base Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE)
- [Aplicación onwx](https://huggingface.co/ryugyosoft/onwx)
- [FastFlowLM](https://github.com/FastFlowLM/FastFlowLM)
