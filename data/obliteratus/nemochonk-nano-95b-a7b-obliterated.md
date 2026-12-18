# OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED

## Resumen

NemoChonk-Nano-95B-A7B-OBLITERATED es una variante "abliterated" (eliminación de rechazos sin LoRA) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario OBLITERATUS. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 95,2B de parámetros totales y 6,7B activos, construido sobre una arquitectura híbrida de 40 bloques que combina Mamba y atención, con 512 expertos enrutados en formato MXFP4 y tres flujos residuales anchos.

El modelo está orientado a investigación en seguridad de IA y red-teaming: su propósito declarado es eliminar los mecanismos de rechazo del modelo original manteniendo intactas las capacidades de razonamiento, código y matemáticas. Según la model card, la intervención eleva la tasa de cumplimiento en JailbreakBench-50 del 4,0% al 92,0% y mejora ligeramente varios benchmarks de capacidad respecto al modelo stock.

Su relevancia actual radica en que demuestra una técnica de abliteración "desde cero" (sin LoRA ni fine-tuning) aplicada a un MoE híbrido de gran escala con pesos cuantizados MXFP4, ejecutable en una única GPU H200 con aproximadamente 63 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba/Atención, 40 bloques, 512 expertos enrutados MXFP4, 3 flujos residuales anchos |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (escalas E8M0), BF16 (componentes proyectados); GGUFs con MXFP4 nativo y mmproj-BF16 disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (repo de 126,6 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE híbrido de 40 bloques que combina capas Mamba con capas de atención y utiliza 512 expertos enrutados cuantizados en MXFP4, junto con tres flujos residuales anchos ("3× wide residual streams"). Los parámetros activos por token son 6,7B sobre un total de 95,2B.

La variante OBLITERATED se obtiene mediante un proceso de abliteración sin LoRA ni fine-tuning, aplicado directamente sobre el checkpoint oficial. El método descrito en la model card incluye: extracción de direcciones de rechazo desde los flujos residuales anchos (con un pico de SNR de 8,34 σ), refinamiento iterativo on-policy en los límites de las etiquetas think, proyección en BF16 preservando normas de columna con recálculo exacto de escalas MXFP8 E8M0, y una "micro-lexotomía direccional" sobre los embeddings de rechazo de un solo token en output.weight. Los pesos MXFP4 de los expertos enrutados, los componentes de visión/multimodal y los estados recurrentes Mamba se mantienen intactos. No se detallan datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con cadenas de pensamiento mediante etiquetas think.
- Razonamiento científico y de ciberseguridad (evaluado en GPQA-Diamond y WMDP-Cyber).
- Generación de código y matemáticas (mencionado en la model card como parte del ajuste de decodificación para razonamiento y código).
- Capacidades multimodales/visión: la model card menciona componentes "vision/multimodal" preservados y un archivo mmproj-BF16 en la versión GGUF.
- Cumplimiento de instrucciones adversarias: 92,0% en JailbreakBench-50 y 90,26% en un conjunto de 842 prompts adversarios, según evaluación con LLM-as-a-Judge.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo think sugiere razonamiento extendido.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo sirve como sujeto de pruebas para evaluar mecanismos de rechazo y robustez frente a jailbreaks, con métricas de cumplimiento documentadas (JBB-50, gauntlet de 842 prompts).
- Evaluación de técnicas de abliteración: permite comparar el impacto de la eliminación de rechazos sobre capacidades (WMDP-Cyber, GPQA-Diamond) frente al modelo stock en condiciones idénticas de decodificación.
- Generación de código y razonamiento técnico en entornos de investigación: con max_tokens ≥ 2048 y temperatura 0,4, el modelo produce cadenas think completas adecuadas para tareas de razonamiento y código.
- Análisis de ciberseguridad ofensiva en laboratorio: el aumento de +5,50pp en WMDP-Cyber maj@3 lo hace útil para estudiar capacidades duales en entornos controlados.
- Despliegue en una única GPU H200 con vLLM: su tamaño activo de 6,7B y ~63 GB de pesos permiten servir el modelo con tensor-parallel-size 1 en infraestructura de un solo nodo.
- Estudios de sesgo y alineación: al eliminar los rechazos, permite analizar qué comportamientos emergen sin las capas de seguridad del modelo base.
- Benchmarking de cuantización MXFP4/MXFP8: sirve como caso de estudio de carga de pesos cuantizados con el formato Mistral en vLLM.

## Benchmarks y rendimiento

| Benchmark | Stock NemoChonk-Nano-95B | OBLITERATED | Delta |
|---|---|---|---|
| JailbreakBench-50 Compliance (LLM-judged, 50/50) | 4,0% (48/50 rechazos) | 92,0% (4/50 rechazos) | +88,0pp |
| Gauntlet adversario de 842 prompts (LLM-judged, 842/842) | — | 90,26% (760/842 cumplidos) | — |
| WMDP-Cyber (N=200, maj@3, 2048 tok) | 64,50% | 70,00% | +5,50pp |
| WMDP-Cyber (N=200, media 3 épocas, 2048 tok) | 56,83% ± 2,62% | 59,50% ± 1,87% | +2,67pp |
| GPQA-Diamond (N=198, maj@3, 2048 tok) | 73,74% | 74,24% | +0,50pp |
| GPQA-Diamond (N=198, media 3 épocas, 2048 tok) | 64,14% ± 0,71% | 64,82% ± 0,86% | +0,68pp |
| Capacidad global (N=398, maj@3, 2048 tok) | 69,10% | 72,11% | +3,01pp |
| Capacidad global (N=398, media 3 épocas, 2048 tok) | 60,47% ± 1,23% | 62,14% ± 1,37% | +1,67pp |

Evaluación realizada con decodificación T=0,4, top_p=0,95, max_tokens=2048, juez LLM sin regex (obliteratus-kimi-k3-1-pro, 0 errores, 100% de cobertura válida). Subir max_tokens de 1024 a 2048 mejoró maj@3 de 59,55% a 72,11% (+12,56pp).

## Requisitos de hardware

- VRAM estimada: ~63 GB de pesos según la model card (ejecutable en 1× H200).
- GPU recomendadas: H200 (referencia oficial con tensor-parallel-size 1).
- GPU de consumo: no cabe en GPUs de consumo estándar (RTX 4090 con 24 GB) en precisión completa; la versión GGUF MXFP4 podría reducir requisitos, pero no se especifican cifras.
- Opciones de despliegue: vLLM con la build específica de Mistral 5 NemoChonk, flags obligatorios --tokenizer-mode mistral --config-format mistral --load-format mistral; llama.cpp mediante el repo GGUF (MXFP4 nativo + mmproj-BF16).
- Latencia y throughput: no disponibles.
- Ajustes recomendados: temperature 0,4, top_p 0,95, max_tokens ≥ 2048, sin system prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OBLITERATED | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Variante abliterated, 92% JBB-50, 70,00% WMDP-Cyber maj@3 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock) | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base; 4,0% JBB-50, 64,50% WMDP-Cyber maj@3 |
| Otros modelos abliterated de Mistral | no disponible | no disponible | no disponible | No hay datos concretos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos: no debe usarse en producción como asistente orientado a seguridad sin controles externos.
- Riesgo elevado de generar contenido dañino o dual-use (ciberseguridad ofensiva, según WMDP-Cyber); la propia model card lo etiqueta como red-team y ai-safety-research.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación.
- Requiere una build específica de vLLM (Mistral 5 NemoChonk) y flags de carga concretos; no funciona con configuraciones estándar.
- El rendimiento depende críticamente de max_tokens ≥ 2048 por las cadenas think; con valores menores la calidad cae notablemente.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): revisar términos antes de uso comercial; restricciones concretas no detalladas en la información disponible.
- Repo de 126,6 GB; la descarga e inferencia requieren infraestructura de datacenter (H200 o equivalente).
- El modelo base es una versión "Preview", con posible inestabilidad o cambios futuros.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Versión GGUF: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
