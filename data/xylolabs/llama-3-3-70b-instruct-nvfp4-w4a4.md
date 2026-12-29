# Xylolabs/Llama-3.3-70B-Instruct-NVFP4-W4A4

## Resumen

Llama-3.3-70B-Instruct-NVFP4-W4A4 es una cuantización de precisión mixta del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por Xylolabs. Aplica el formato NVFP4 de NVIDIA (4 bits en pesos y 4 bits en activaciones, W4A4) a las 560 capas de atención y MLP del transformer, manteniendo los embeddings, la capa de salida y las normalizaciones en BF16. El resultado es un checkpoint de 42,71 GB pensado para ejecutar prompts largos en GPUs Blackwell, concretamente en una NVIDIA DGX Spark.

La motivación del autor es el rendimiento en prefill: con un prompt de 2.048 tokens alcanza 1.701 tokens/s frente a los 655 tokens/s de su variante solo de pesos (W4A16), a costa de una mayor degradación de precisión (KL medio de 0,08829 frente a 0,039 respecto a BF16). El propio autor recomienda usar esta versión únicamente para prompts largos en Blackwell y recurrir a la variante weights-only para el resto de escenarios.

Al estar construido sobre Llama 3.3 70B Instruct, hereda las capacidades del modelo base (generación de texto, razonamiento, código, tool calling, multilingüe) y su licencia Llama 3.3 Community License, con las restricciones de uso comercial que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3), cuantizado con NVFP4 (ModelOpt) |
| Parametros totales | 70B (modelo base); recuento exacto del checkpoint cuantizado no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en la configuración de ejemplo (`--max-model-len 8192`); el modelo base soporta hasta 128K, no verificado en esta cuantización |
| Tipos de cuantizacion | NVFP4 W4A4: pesos y activaciones en 4 bits en las 560 capas de atención y MLP; embeddings, lm_head y norms en BF16 |
| Idiomas soportados | No disponible en la ficha (heredados del modelo base Llama 3.3) |
| Licencia | Llama 3.3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint instruct de Llama 3.3 70B, un transformer decoder-only denso de 70.000 millones de parámetros con atención agrupada por consultas (GQA) y RoPE. La cuantización se realizó con NVIDIA ModelOpt en formato NVFP4: las 560 capas lineales de atención y MLP almacenan pesos y activaciones en 4 bits con escalas por bloque, mientras que los embeddings, la capa de salida y las normalizaciones permanecen en BF16. No hay reentrenamiento ni ajuste fino adicional documentado; el autor no detalla el dataset de calibración ni el proceso de calibración más allá del uso de ModelOpt.

La innovación técnica principal es la combinación W4A4: vLLM redondea las activaciones a 4 bits únicamente en GPUs Blackwell (como la DGX Spark). El autor advierte explícitamente que en GPUs anteriores debe usarse la variante weights-only (W4A16), ya que el kernel de activaciones en 4 bits no está disponible. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe (heredadas del modelo base Llama 3.3 70B Instruct).
- Razonamiento multi-paso y matemáticas, según las capacidades del modelo base.
- Generación y comprensión de código, con soporte de instrucciones técnicas.
- Tool calling / function calling, heredado del formato instruct de Llama 3.3.
- Uso en agentes y flujos multi-turno con contexto de hasta 8.192 tokens en la configuración recomendada.
- Prefill de alta velocidad para prompts largos en Blackwell (1.701 tokens/s con 2.048 tokens).
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think) documentado.

## Casos de uso

- Procesamiento de prompts largos en DGX Spark: el modelo está optimizado para prefill de 2.048 tokens a 1.701 tokens/s, adecuado para resumir documentos extensos o analizar contratos donde la latencia de prefill domina el tiempo total.
- RAG con contexto amplio: con 8.192 tokens de ventana y KV cache de 2,7 GB, permite inyectar varios fragmentos recuperados en una sola pasada sin fragmentar la consulta.
- Asistentes de código en local sobre Blackwell: soporta tool calling y generación de código, integrándose en flujos de autocompletado o revisión de parches en entornos con GPU Blackwell.
- Clasificación y extracción de información por lotes: el throughput de prefill alto reduce el coste por documento en tareas de extracción estructurada sobre textos largos.
- Chat multi-turno de baja concurrencia: con 5,4 tokens/s de decodificación en una DGX Spark, es viable para uso individual o prototipado, no para servicio con muchos usuarios simultáneos.
- Evaluación comparativa de cuantizaciones: sirve como referencia W4A4 frente a la variante W4A16 del mismo autor para medir el impacto de cuantizar activaciones (KL 0,088 frente a 0,039).
- Despliegue experimental con vLLM: el autor proporciona el comando `vllm serve` y una guía de Model Zoo para reproducir las métricas publicadas.

## Benchmarks y rendimiento

Métricas publicadas por el autor (divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 41 de chat y 46 held-out de 512 tokens, en PyTorch con las escalas que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A4) | 42,71 GB | 0,14759 | 0,04752 | 0,06976 | 0,08829 | 89,22% |

Comparativa de velocidad y perplejidad en una DGX Spark con vLLM 0.34.0:

| Version | Prompt de 2.048 tokens | Un usuario | KL medio | Perplejidad |
|---|---:|---:|---:|---:|
| Weights only (W4A16) | 655 tokens/s | 5,8 tokens/s | 0,039 | 5,90 |
| W4A4 (este archivo) | 1.701 tokens/s | 5,4 tokens/s | 0,088 | 6,37 |

Referencia: BF16 obtiene perplejidad 5,50 en PyTorch sobre WikiText-2 con ventanas de 512 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos: 42,7 GB en disco y en memoria de GPU.
- KV cache: 2,7 GB adicionales para 8.192 tokens de contexto.
- GPU recomendada: NVIDIA DGX Spark (Blackwell), única plataforma donde vLLM redondea activaciones a 4 bits. En GPUs anteriores (Hopper, Ada) debe usarse la variante weights-only.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) por el tamaño de pesos; requiere al menos ~46 GB de VRAM para pesos más KV cache a 8K.
- Despliegue: vLLM (`vllm serve Xylolabs/Llama-3.3-70B-Instruct-NVFP4-W4A4 --max-model-len 8192`, añadiendo `--gpu-memory-utilization 0.6` en DGX Spark). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Rendimiento medido en DGX Spark: 1.701 tokens/s de prefill con 2.048 tokens y 5,4 tokens/s de decodificación con un usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prefill (2K) | KL medio vs BF16 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Xylolabs NVFP4 W4A4 (este) | 70B (4-bit) | 8.192 (config. ejemplo) | 1.701 tokens/s | 0,08829 | Llama 3.3 Community | Hugging Face |
| Xylolabs NVFP4 weights-only (W4A16) | 70B (4-bit) | 8.192 (config. ejemplo) | 655 tokens/s | 0,039 | Llama 3.3 Community | Hugging Face |
| meta-llama/Llama-3.3-70B-Instruct (BF16) | 70B | 128K | No disponible | Referencia (perplejidad 5,50) | Llama 3.3 Community | Hugging Face |

No se dispone de datos de otras cuantizaciones NVFP4 de terceros para comparar en la información proporcionada.

## Limitaciones y advertencias

- Precisión reducida: KL medio de 0,08829 frente a BF16, más del doble que la variante weights-only (0,039); el autor recomienda esta versión solo para prompts largos en Blackwell.
- Dependencia de hardware: las activaciones en 4 bits solo se aplican en GPUs Blackwell; en arquitecturas anteriores el rendimiento o la corrección pueden degradarse.
- Contexto efectivo limitado a 8.192 tokens en la configuración de ejemplo, muy por debajo de los 128K del modelo base.
- Decodificación lenta (5,4 tokens/s en DGX Spark), inadecuada para servicio con concurrencia alta.
- Licencia Llama 3.3 Community: restricciones de uso comercial, obligación de incluir avisos de "Built with Llama" y cumplimiento de la Acceptable Use Policy.
- Riesgo de alucinación y sesgos heredados del modelo base Llama 3.3 70B Instruct; no se documentan evaluaciones de seguridad específicas para esta cuantización.
- Idiomas soportados no verificados en la ficha; deben asumirse los del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4-W4A4
- Variante weights-only: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.3-70b-instruct-nvfp4-w4a4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
