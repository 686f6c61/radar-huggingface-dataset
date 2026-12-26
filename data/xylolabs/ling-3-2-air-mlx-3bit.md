# Xylolabs/Ling-3.2-air-MLX-3bit

## Resumen
Ling-3.2-air-MLX-3bit es una cuantización a 3 bits en formato MLX de Ling-3.2-air, un modelo de lenguaje de pesos abiertos desarrollado por inclusionAI (Ant Group). El modelo base emplea una arquitectura híbrida de mezcla de expertos (MoE) con atención linear KDA y Gated MLA, con 124 000 millones de parámetros totales y 5 500 millones activos por token. Esta variante, publicada por Xylolabs el 13 de diciembre de 2026, está pensada para ejecución en Apple Silicon mediante la librería `mlx-lm` y reduce el peso del modelo a 59,4 GB.

El modelo resuelve tareas de generación de texto, razonamiento, automatización de flujos de trabajo y análisis de documentos profesionales, con mejoras notables frente a su predecesor en AutomationBench-AA (61 % frente a 15,7 %) y Terminal-Bench 4.0 (27 % frente a 0 %). Su relevancia actual reside en que combina una ventana de contexto amplia, un modo de pensamiento y capacidades de agente en un formato cuantizado que cabe en equipos de consumo con memoria unificada alta.

Esta ficha describe la cuantización MLX de 3 bits; los datos de arquitectura y entrenamiento corresponden al modelo base, ya que la model card de la cuantización no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, ratio 5:1; 2 capas densas) |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5.5B (modelo base; 8 expertos enrutados + 1 compartido de 512) |
| Longitud de contexto | 128K tokens (modelo base) |
| Tipos de cuantizacion | 3-bit MLX (esta variante); el autor publica tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con sidecar MTP `model-mtp.safetensors` de 1,78 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer híbrido de mezcla de expertos con 35 capas de atención linear KDA y 7 capas de atención Gated MLA en proporción 5:1, más 2 capas densas. Cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, 32 cabezas de atención, tamaño oculto de 2560, tamaño intermedio de experto de 768, tamaño intermedio denso de 6144 y vocabulario de 157 184 tokens. Incorpora modo de pensamiento y decodificación especulativa MTP (NEXTN).

La model card del modelo base no detalla el número de tokens de entrenamiento ni la composición del dataset. La cuantización de Xylolabs aplica clamps SwiGLU mediante el código incluido en `config.json` y requiere `mlx-lm` 0.32.2 o superior. Las métricas de fidelidad frente a BF16 se midieron en una NVIDIA H200 con el backend CUDA de MLX (`mlx 0.32.5`, `mlx-lm 0.32.3.dev27+g7b35ab571`).

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Automatización de flujos de trabajo y uso de agentes con razonamiento multi-paso.
- Ejecución de tareas en terminal (Terminal-Bench 4.0).
- Análisis de documentos profesionales y trabajo jurídico (evaluaciones GDP.pdf y Harvey LAB-AA v1.1).
- Análisis cuantitativo de datos.
- Capacidades multimodales nativas en el modelo base (arquitectura compartida con Ling-3.0-flash-VL); esta cuantización MLX es solo de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Automatización de flujos de trabajo: el modelo alcanza un 61 % en AutomationBench-AA, por lo que es adecuado para orquestar tareas multi-paso con llamadas a herramientas en entornos de agente.
- Tareas de terminal y administración de sistemas: su 27 % de tasa de éxito en Terminal-Bench 4.0 lo hace útil como agente de línea de comandos asistido, siempre con supervisión humana.
- Análisis de documentos jurídicos: obtiene un 87,7 % de criterios superados en Harvey LAB-AA v1.1 y puede revisar contratos o expedientes en pipelines de extracción y verificación.
- Procesamiento de documentos financieros y PDF: el 16 % de tasa all-pass en GDP.pdf lo sitúa como candidato para extracción y razonamiento sobre informes extensos, con validación posterior.
- Ejecución local en Apple Silicon: al ser una cuantización MLX de 3 bits, permite desplegar un modelo de 124B en Mac con memoria unificada alta mediante `mlx-lm`, sin depender de la nube.
- Razonamiento cuantitativo sobre tablas y series: su evaluación en análisis de datos cuantitativo lo hace apto para generar y comprobar cálculos en cuadernos o informes.
- Prototipado de asistentes conversacionales de texto: el pipeline `text-generation` y el formato conversacional permiten integrarlo en aplicaciones de chat con contexto largo.

## Benchmarks y rendimiento
La model card de esta cuantización publica métricas de fidelidad frente a BF16 (no benchmarks de tareas). Se midieron en NVIDIA H200 con el backend CUDA de MLX:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **Xylolabs MLX 3-bit** | 59,418 GB | 0,158470 | 85,41 % | 0,069223 | 91,07 % | 0,081186 | 88,94 % | 0,102960 | 40/40 |
| Xylolabs MLX 4-bit | 74,518 GB | 0,060078 | 91,42 % | 0,028995 | 94,41 % | 0,034585 | 93,30 % | 0,041219 | 40/40 |
| Xylolabs MLX 6-bit | 104,717 GB | 0,018666 | 95,15 % | 0,012296 | 96,45 % | 0,017765 | 95,75 % | 0,016242 | 40/40 |
| Xylolabs MLX 8-bit | 134,287 GB | 0,014297 | 96,11 % | 0,010946 | 96,73 % | 0,015656 | 95,75 % | 0,013633 | 40/40 |

Resultados del modelo base publicados en su model card:

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| AutomationBench-AA | 61 % (predecesor: 15,7 %) |
| GDP.pdf all-pass | 16 % (predecesor: 8,4 %) |
| AA-Briefcase v1.1 Elo | 1340 (predecesor: 987) |
| Terminal-Bench 4.0 | 27 % (predecesor: 0 %) |
| Harvey LAB-AA v1.1 criterios | 87,7 % |
| Harvey LAB-AA v1.1 all-pass | 8,3 % antes del control de alucinación de material; 0,8 % después |

## Requisitos de hardware
- VRAM/memoria para esta cuantización: 59,4 GB de pesos; se requiere memoria unificada o VRAM por encima de esa cifra más margen para KV cache.
- Diseñada para Apple Silicon con memoria unificada alta (equipos de 64 GB o más son el mínimo práctico; 96 GB o 128 GB ofrecen mayor margen para contexto largo).
- GPU NVIDIA: no es el destino principal del formato MLX, aunque las métricas de precisión se midieron en H200 con el backend CUDA de MLX.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior; sidecar MTP para oMLX; el modelo base dispone de soporte en SGLang (imagen `lmsysorg/sglang:dev-Ling`) con decodificación especulativa NEXTN.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Variante | Tamano | Mean KL | Top-1 medio | Licencia |
|---|---:|---:|---:|---|
| Ling-3.2-air-MLX-3bit | 59,418 GB | 0,102960 | ~88,5 % | MIT |
| Ling-3.2-air-MLX-4bit | 74,518 GB | 0,041219 | ~93,0 % | MIT |
| Ling-3.2-air-MLX-6bit | 104,717 GB | 0,016242 | ~95,8 % | MIT |
| Ling-3.2-air-MLX-8bit | 134,287 GB | 0,013633 | ~96,2 % | MIT |

Frente a otros modelos de la misma categoría (MoE de ~120B con contexto de 128K) no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias
- La cuantización a 3 bits introduce una divergencia apreciable frente a BF16: KL medio de 0,103 y acuerdo top-1 de ~88,5 %, claramente inferior a las variantes de 4, 6 y 8 bits. Está pensada para entornos con memoria limitada.
- Los resultados de Harvey LAB-AA v1.1 caen del 8,3 % al 0,8 % de all-pass tras el control de alucinación de material, lo que indica riesgo relevante de fabricar contenido en tareas documentales.
- El modelo base es multimodal, pero esta cuantización es solo de texto: no procesa imágenes.
- Idiomas soportados no disponibles; verificar el comportamiento multilingüe antes de producción.
- Requiere `mlx-lm` 0.32.2 o superior y `--trust-remote-code`; el código incluido aplica los clamps SwiGLU.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero conviene revisar el archivo NOTICE y la licencia del modelo base.
- El recuento de parámetros no está verificado en la información proporcionada; el tamaño de 59,4 GB corresponde al repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante 4 bits: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/ling-3.2-air-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
