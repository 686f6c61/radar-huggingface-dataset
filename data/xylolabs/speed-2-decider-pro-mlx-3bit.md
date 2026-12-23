# Xylolabs/Speed-2-Decider-Pro-MLX-3bit

## Resumen

Speed-2-Decider-Pro-MLX-3bit es una cuantización de 3 bits (group_size=64) en formato MLX del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs Inc. El modelo base es un Mixture-of-Experts (MoE) ligero entrenado desde cero para tomar decisiones tipadas: dado un estado y un conjunto de opciones, selecciona la mejor junto con probabilidades calibradas. La cuantización está pensada para Apple Silicon y reduce el peso a 0,416 GB, lo que permite ejecutarlo en equipos con memoria muy limitada.

La relevancia de esta variante radica en su relación tamaño/precisión: mantiene los embeddings ligados y la atención en 8 bits, y los routers MoE en FP16, con una pérdida media de KL de 0,047 y una tasa de acierto top-1 del 81,77% frente al modelo original. Es una opción práctica para desplegar clasificadores de decisión ligeros en local sobre macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a MixtralForCausalLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits, group_size=64 (embeddings ligados y atención en 8 bits, routers MoE en FP16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider-Pro es un Mixture-of-Experts entrenado desde cero para decisiones tipadas. La cuantización MLX-3bit mapea sin pérdida el modelo original desde la clase `Speed2CausalLM` a la arquitectura estándar `MixtralForCausalLM` (PCC = 1.000000), lo que permite usar el ecosistema `mlx-lm` sin modificaciones. Durante la cuantización se preservan en mayor precisión los componentes críticos: embeddings ligados y atención en 8 bits, y routers MoE en FP16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto orientada a decisiones tipadas: dado un estado y una lista de opciones, devuelve la opción óptima.
- Cálculo de probabilidades calibradas sobre las opciones candidatas (mediante log-softmax sobre los tokens de cada opción).
- Razonamiento de clasificación y enrutamiento (por ejemplo, asignar un ticket a un equipo).
- Soporte de conversación multi-turno básica mediante plantilla `### User:` / `### Assistant:`.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y reasoning multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y las opciones de equipo (facturación, envíos, técnico) y devuelve la asignación con probabilidades, útil para triaje automático en atención al cliente.
- Clasificación binaria de políticas: decisiones como reembolsar o no (`true`/`false`) con probabilidad calibrada, integrable en flujos de negocio que requieren umbrales de confianza.
- Automatización de decisiones en pipelines: selección de la siguiente acción en un agente ligero, ejecutándose localmente en Apple Silicon sin depender de la nube.
- Filtrado y moderación: elección entre categorías predefinidas para clasificar contenido entrante con baja latencia.
- Asistente de decisión en dispositivos con poca memoria: el peso de 0,416 GB permite ejecutarlo en portátiles Mac con 8 GB de RAM unificada.
- Prototipado de clasificadores de decisión: sustituir modelos grandes en pruebas de concepto donde la precisión del 81,77% top-1 es suficiente.

## Benchmarks y rendimiento

| Build | Pesos (GB) | KL medio | Top-1 medio | Decision 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.047158 | 81.77% | 52/64 (81.2%) |
| MLX-4bit | 0.491 | 0.027540 | 86.58% | 57/64 (89.1%) |
| MLX-6bit | 0.642 | 0.017639 | 89.24% | 58/64 (90.6%) |
| MLX-8bit | 0.793 | 0.017214 | 89.43% | 58/64 (90.6%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: alrededor de 0,42 GB solo para pesos; con overhead de inferencia, menos de 1 GB en la práctica.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX; no está pensado para CUDA en este formato.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior, y en GPUs consumer solo si se convierte a otro formato (existen builds GGUF y NVFP4 del mismo modelo).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Speed-2-Decider-Pro-MLX-3bit`), y variantes GGUF para llama.cpp/Ollama y NVFP4 para CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Pesos | Cuantización | Top-1 medio | Licencia | Formato |
|---|---:|---|---:|---|---|
| Speed-2-Decider-Pro MLX-3bit | 0.416 GB | 3 bits | 81.77% | apache-2.0 | MLX safetensors |
| Speed-2-Decider-Pro MLX-4bit | 0.491 GB | 4 bits | 86.58% | apache-2.0 | MLX safetensors |
| Speed-2-Decider-Pro MLX-6bit | 0.642 GB | 6 bits | 89.24% | apache-2.0 | MLX safetensors |
| Speed-2-Decider-Pro MLX-8bit | 0.793 GB | 8 bits | 89.43% | apache-2.0 | MLX safetensors |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación notable frente a 4 bits o superiores (81,77% frente a 86,58% top-1); está indicada solo para entornos con memoria muy limitada.
- El modelo está especializado en decisiones tipadas; no es un modelo generalista de generación de texto libre.
- Riesgo de alucinación en opciones no contempladas o estados ambiguos: las probabilidades pueden no estar bien calibradas fuera del dominio de entrenamiento.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- El formato MLX está restringido a Apple Silicon; para otros entornos hay que usar las builds GGUF o NVFP4.
- El número de descargas (340) y likes (0) es bajo, por lo que el soporte comunitario es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Guía de ejecución: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
