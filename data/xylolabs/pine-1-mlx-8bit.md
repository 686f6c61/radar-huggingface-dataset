# Xylolabs/Pine-1-MLX-8bit

## Resumen

Pine-1-MLX-8bit es una cuantización en formato MLX de 8 bits del modelo multimodal Pine-1-Preview, desarrollado por Xylolabs. Se trata de un modelo de lenguaje y visión de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, derivado de Qwen4-35B-A3B y ajustado para razonamiento, programación y uso de herramientas en coreano e inglés. La cuantización está pensada específicamente para Apple Silicon y conserva el codificador de visión en BF16 sin pérdida, además de las tablas n-gram PLE y un drafter MTP nativo para decodificación especulativa.

El modelo resulta relevante porque demuestra que es posible comprimir un MoE multimodal de 35B a 61,15 GB manteniendo una fidelidad muy alta respecto al original en BF16 (KL de 0,021 en WikiText-2 y 93,76 % de coincidencia top-1). Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en flujos de trabajo locales sobre Macs con memoria unificada de 96 GB o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (Gated DeltaNet + Sparse Attention) + codificador de visión + MTP nativo |
| Parametros totales | 35B (+ 20B de embedding n-gram) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings) |
| Tipos de cuantizacion | 8-bit affine (group_size=64) con OBS; visión en BF16 sin pérdida |
| Idiomas soportados | Coreano e inglés (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Pine-1-Preview se basa en Qwen4-35B-A3B e incorpora una arquitectura híbrida MoE con 40 capas organizadas en 10 bloques de (3 × Gated DeltaNet + 1 × Sparse Attention). El componente MoE cuenta con 256 expertos enrutados (8 activos más 1 compartido, dimensión 512) y un vocabulario de 248.320 tokens con LM head no atado. La dimensión oculta es de 2.048, con 32 cabezas V / 16 QK para Gated DeltaNet (dimensión de cabeza 128) y 16 Q / 2 KV para Sparse Attention (dimensión de cabeza 256). El modelo incluye un codificador de visión intacto y un cabezal nativo de Multi-Token Prediction (MTP) de 31 tensores entrenado con pesos base congelados.

El post-entrenamiento consistió en ajuste supervisado y aprendizaje por refuerzo verificable en coreano e inglés. La cuantización MLX-8bit aplica cuantización affine de 8 bits con group_size=64 y OBS a los expertos enrutados, la atención densa, DeltaNet, los expertos compartidos, las tablas PLE n-gram, los embeddings y el lm_head; las normas, routers, tensores de control y pesos de visión permanecen en BF16/FP32. El repositorio incluye además un drafter MTP empaquetado en layout 8-bit affine de oMLX (model-mtp.safetensors, 912,9 MB) para decodificación especulativa Lightning.

## Capacidades

- Generación de texto multimodal con soporte de visión mediante el codificador BF16 incluido.
- Razonamiento y resolución de problemas, con ajuste específico para coreano e inglés.
- Generación y comprensión de código, además de uso de herramientas (tool calling / function calling).
- Razonamiento multi-paso y flujos de agente, potenciado por el cabezal MTP nativo para decodificación especulativa.
- Capacidades multilingües limitadas a coreano e inglés según la documentación del modelo base.
- Decodificación especulativa nativa mediante MTP (K=1..3) con el drafter incluido.
- Soporte de contexto largo de hasta 1.048.576 tokens.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede integrarse en entornos de desarrollo sobre Apple Silicon para autocompletar y revisar código, aprovechando su ventana de contexto de 1M tokens para analizar repositorios completos y su soporte de tool calling.
- Atención al cliente en coreano e inglés: gestiona conversaciones multi-turno con contexto extenso gracias a la ventana de 1M tokens y al ajuste específico en ambos idiomas.
- Análisis de documentos con imágenes: el codificador de visión BF16 permite procesar capturas, diagramas o documentos escaneados junto con texto en un único flujo multimodal.
- Agentes autónomos de múltiples pasos: el cabezal MTP nativo y el soporte de function calling facilitan la planificación y ejecución de tareas encadenadas con baja latencia en inferencia local.
- Investigación en modelos MoE híbridos: la combinación de Gated DeltaNet y Sparse Attention con MTP lo convierte en una plataforma útil para estudiar eficiencia de atención y decodificación especulativa.
- Despliegue en estaciones de trabajo Apple Silicon de 96 GB o más: al ser una cuantización MLX de 61,15 GB, permite ejecutar un MoE de 35B en local sin GPU dedicada, con opciones de offload SSD para PLE cuando el checkpoint supera el 70 % de la memoria unificada.
- Evaluación de cuantizaciones: el repositorio incluye métricas de fidelidad (KL y top-1) frente a BF16, lo que lo hace útil como referencia para estudiar el impacto de la cuantización 8-bit en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo en BF16, medidas en mlx-lm sobre WikiText-2, chat y texto reservado:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 61,15 GB | 0,021141 | 93,76 % | 0,027666 | 0,020919 | 94,16 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 61,15 GB (59,35 GB de lenguaje y PLE, 893,2 MB de visión BF16 y 912,9 MB de drafter MTP). La model card recomienda Macs Apple Silicon con 96 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior. No se documentan requisitos para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta (96 GB+); no está pensado para GPUs de consumo convencionales.
- Opciones de despliegue: mlx-lm (>= 0.32.3 con soporte Qwen4) para inferencia de texto; oMLX (>= 0.8.6rc1) para visión multimodal, offload SSD de PLE y decodificación especulativa Lightning MTP. Se requiere mlx >= 0.32.5.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-MLX-8bit | 35B totales / 3B activos (+ 20B n-gram) | 1.048.576 | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Pine-1-Preview (BF16) | 35B totales / 3B activos (+ 20B n-gram) | 1.048.576 | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base Qwen4-35B-A3B y a la versión BF16 de Pine-1-Preview, ambos citados en la documentación. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el ajuste se centra en coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad o alucinación para esta cuantización.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el archivo LICENSE y la atribución en NOTICE.
- Requisitos de software: depende de versiones específicas de mlx (>= 0.32.5), mlx-lm (>= 0.32.3 con soporte Qwen4) u oMLX (>= 0.8.6rc1); versiones anteriores pueden no cargar el modelo correctamente.
- Memoria: en Macs donde el checkpoint supera el 70 % de la memoria unificada es necesario activar qwen4_ple_ssd_offload, lo que puede afectar al rendimiento.
- Cuantización: aunque la fidelidad medida es alta (KL ~0,021), la cuantización 8-bit introduce degradación respecto a BF16 que puede notarse en tareas sensibles.
- Alcance del recuento de parámetros: el dato de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Arquitectura base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark de precisión: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit/blob/main/accuracy-by-size.csv
- Página del autor: https://xylolabs.com/en/
- Perfil de Hugging Face: https://huggingface.co/Xylolabs
- GitHub: https://github.com/XylolabsInc
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
