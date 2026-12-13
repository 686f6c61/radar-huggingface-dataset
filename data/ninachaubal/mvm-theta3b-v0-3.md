# ninachaubal/mvm-theta3b-v0.3

## Resumen

`mvm-theta3b-v0.3` es un checkpoint del generador latente de **Model Vending Machine (mvm)**, un sistema que sintetiza pesos de redes neuronales directamente en el espacio latente de 128 dimensiones del modelo fundacional `weightspacelabs/theta-3B`. Lo desarrolla el usuario `ninachaubal` y se publica bajo licencia MIT. El problema que aborda es el de la generación de modelos sin entrenamiento específico: dado un prompt en lenguaje natural, el checkpoint produce pesos funcionales para arquitecturas predefinidas (blueprints) sin pasos de gradiente sobre datos objetivo (zero-shot, K=0).

El checkpoint unifica 19 blueprints y 832 modelos en una arquitectura denominada Dual-Manifold `LapeFlowTransformer`, con un modelo de flujo rectificado (rectified flow / flow matching) que opera sobre tokens Theta. Cubre desde modelos conversacionales de 11,01M de parámetros hasta cartuchos LoRA PEFT para LLMs de 26,4B–35B, pasando por vision, audio, series temporales, tabulares, RL y difusión.

Es relevante porque propone un paradigma alternativo al fine-tuning clásico: en lugar de entrenar, "despacha" (vende) pesos ya sintetizados en un espacio latente compartido, con verificación de manifold mediante `ThetaVerifier`. La versión v0.3 es un snapshot histórico; la versión actual del autor es v0.4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Manifold `LapeFlowTransformer` (flow matching / rectified flow sobre espacio latente Theta de 128-d); genera pesos para blueprints de arquitecturas diversas (Llama causal, ViT, UNet, Conv1d, MLP, LoRA PEFT) |
| Parametros totales | No disponible (el checkpoint es un generador; los modelos generados van de <1M a 35B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el generador; los modelos generados incluyen un LLM de 11,01M con contexto de 2.048 tokens (ByteLevel BPE) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería `model-vending-machine`); tamaño del repo 0,8 GB |
| Modelo base | `weightspacelabs/theta-3B` |
| Blueprints soportados | 19 en stock (27 registrados) en 11 slots y dos tiers (micro, mini) |
| Entrenamiento | 9.600 pasos batch-64 (696 s en 1 GPU), flow loss final 0,172, sobre 832 modelos codificados en Theta |
| Descargas / likes | 39 / 0 |

## Arquitectura y entrenamiento

El núcleo es un `LapeFlowTransformer` que aprende una transformación de prompt en lenguaje natural a pesos sintéticos dentro del espacio latente Theta de 128 dimensiones del modelo `theta-3B`. Se entrena con flow matching (rectified flow) sobre 832 modelos especialistas codificados previamente en Theta: 570 del tier `micro`, 182 del tier `mini`, 60 LoRAs SVD-alineados de 26,4B–35B y 20 LLMs conversacionales de 11,01M. El entrenamiento se completó en 9.600 pasos con batch 64 durante 696 segundos en una sola GPU, con una pérdida de flujo final de 0,172.

La innovación principal es la generación zero-shot (K=0 pasos de gradiente sobre datos objetivo) combinada con verificación de manifold mediante `ThetaVerifier`, que comprueba el round-trip de los pesos generados. Para el tier `mini` se aplica un escalado QK Log-N sin entrenamiento que estira las ventanas Theta hasta 21.980 tokens. Los LoRAs generados cubren arquitecturas específicas: Gated-DeltaNet + QSA + `shared_expert` para Qwen4-35B-A3B, atención deslizante + `attention_k_eq_v` global para Gemma-4-31B-it, y atención con puerta de 48 pasos en bucle para Inkling-2-Mini.

## Capacidades

- Generación de pesos de LLM causal conversacional de 11,01M de parámetros (4 capas, d=512, RoPE, RMSNorm sin estado, SwiGLU, arquitectura Llama) con BPE ByteLevel de 2.048 tokens.
- Generación de cartuchos LoRA PEFT para LLMs de 26,4B–35B: Qwen4-35B-A3B, Gemma-4-31B-it e Inkling-2-Mini.
- Generación de LoRA PEFT de módulo completo o de `q/v` para Qwen3-1.7B (28 capas).
- Generación de modelos de visión: ViT de 6 capas d=256 con resolución dinámica, ConvNeXt pico y mini ViT.
- Generación de modelos de difusión: UNet 64×64 RGB de 4 escalas y 8 cabezas, y UNet 32×32 RGB.
- Generación de modelos de audio (Conv1d + LayerNorm a 16 kHz), texto raw-string, series temporales de 4 canales y tabulares MLP.
- Generación de políticas RL para LunarLander en bucle cerrado y embeddings MiniCLIP de 64 dimensiones.
- Fusión multimodal: composición de 2 a 5 torres de modalidad `micro` o `mini` (hasta 4,08M de parámetros / 16.317 tokens) con fusión log-prob de entropía inversa.
- Generación de Character-GPT de 4 y 2 capas.
- Interfaz CLI (`mvm`) con selección de tamaño `auto`, `micro` o `mini` y prompt en lenguaje natural.

## Casos de uso

- Prototipado rápido de LLM conversacionales pequeños: con un prompt se obtiene un LLM causal de 11,01M de parámetros funcional, útil para demos, tests de pipeline o entornos con recursos mínimos, sin entrenar desde cero.
- Generación de adaptadores LoRA para LLMs grandes: el modelo despacha cartuchos LoRA de 1–3M de parámetros para Qwen4-35B-A3B, Gemma-4-31B-it o Inkling-2-Mini, que se aplican sobre el modelo base congelado para imponer estilos o formatos concretos (JSON estricto, XML, líneas clave-valor).
- Experimentación con formatos estructurados: los cartuchos LoRA generados están orientados a emitir formatos específicos (XML packet tags, objetos JSON, badges), lo que permite montar pipelines de extracción estructurada sin fine-tuning manual.
- Generación de clasificadores de visión bajo demanda: un prompt como "distinguir zapatilla de vestido" produce un ViT de 6 capas operativo para 64×64, adecuado para pruebas de concepto de visión embebida.
- Generación de modelos de difusión pequeños: UNet de 64×64 o 32×32 RGB para síntesis de imágenes de baja resolución en entornos de investigación o educativos.
- Modelos de series temporales y tabulares: MLPs y Conv1d generados para tareas de clasificación/regresión sobre datos estructurados, útiles como baseline inmediato en experimentos.
- Políticas RL para entornos de control: generación de una política MLP para LunarLander en bucle cerrado, útil para experimentos de RL con bajo coste de entrenamiento.
- Fusión multimodal: composición de torres de modalidad para construir clasificadores multimodales ligeros (hasta 4,08M de parámetros) sin entrenamiento conjunto.

## Benchmarks y rendimiento

Los datos disponibles se refieren a la evaluación zero-shot de los cartuchos LoRA de 26,4B–35B sobre modelos base congelados. La model card solo incluye la primera fila de la tabla de forma completa; el resto de filas quedó truncado en la información proporcionada.

| Modelo base congelado | Blueprint | Params LoRA / tokens Theta | NLL base sin adaptar | NLL zero-shot (K=0) | Strict format hit (K=0) | Manifold R² |
|---|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` (31B, 60L) | `lora_gemma4_31b` | 2,89M / 11.280 | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) |
| `Qwen/Qwen4-35B-A3B` | `lora_qwen4_35b_a3b` | 2,40M / 9.360 | no disponible | no disponible | no disponible | no disponible |
| `thinkingmachines/Inkling-2-Mini` | `lora_inkling2_mini` | 1,09M / 4.272 | no disponible | no disponible | no disponible | no disponible |

Datos agregados mencionados en la model card: 12/12 cartuchos LoRA held-out pasan las comprobaciones de round-trip de `ThetaVerifier` con R² = 0,905–0,949. El LLM de 11,01M alcanza 37/39 hits exactos en el almacén LAPE de Theta-3B con R² = 0,991. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- El checkpoint del generador ocupa 0,8 GB en disco; la inferencia del generador requiere PyTorch >= 2.2 (CUDA, ROCm o CPU).
- El entrenamiento reportado se completó en 1 GPU durante 696 s, lo que sugiere que la generación puede ejecutarse en una GPU consumer moderna, aunque no se especifica el modelo exacto.
- Para ejecutar los modelos generados: el LLM de 11,01M cabe en CPU; los LoRA de 26,4B–35B requieren cargar el modelo base completo (Qwen4-35B-A3B, Gemma-4-31B-it o Inkling-2-Mini), por lo que necesitan GPUs de 40–80 GB (A100, H100) o cuantización del base.
- Los modelos `mini` y `micro` (ViT, UNet, Conv1d, MLP) caben holgadamente en cualquier GPU consumer (RTX 3060 en adelante) o incluso CPU.
- Opciones de despliegue: CLI `mvm` (repositorio GitHub), PyTorch nativo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia del generador: no disponibles.

## Comparativa con modelos similares

No hay modelos directamente comparables en la información disponible. El enfoque de generación de pesos en espacio latente (prompt-to-weights) no tiene equivalentes estándar entre los generadores de modelos publicados; los sistemas más cercanos serían hiperredes o meta-aprendizaje, pero no se aportan referencias. Se indica "no disponible".

## Limitaciones y advertencias

- La versión v0.3 es un snapshot histórico; el autor mantiene v0.4.0 como versión actual, por lo que v0.3 puede no recibir mantenimiento.
- El sistema es experimental: la generación zero-shot de pesos funcionales tiene verificación limitada a R² de manifold (0,905–0,949 en LoRA held-out), sin garantía de calidad downstream.
- Los LoRA generados dependen de blueprints concretos y versiones específicas de modelos base (Qwen4, Gemma-4, Inkling-2); cambios en el base pueden invalidarlos.
- El LLM de 11,01M es extremadamente pequeño y su calidad conversacional será limitada; los 2.048 tokens de contexto restringen su uso.
- No se documentan sesgos, idiomas soportados ni evaluación de alucinación.
- La licencia MIT permite uso comercial, pero los modelos base sobre los que se aplican los LoRA (Gemma, Qwen, Inkling) tienen sus propias licencias que deben respetarse.
- El repositorio tiene 39 descargas y 0 likes, lo que indica adopción muy baja y escasa validación por la comunidad.
- El pipeline de Hugging Face no está definido, lo que limita la integración automática con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b-v0.3
- Repositorio de código y CLI: https://github.com/ninachaubal/model-vending-machine
- Modelo fundacional Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- Transcripción sintética de 11M: https://github.com/ninachaubal/model-vending-machine/blob/main/benchmarks/synthetic_11m_conversation.md
