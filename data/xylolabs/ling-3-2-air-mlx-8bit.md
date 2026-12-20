# Xylolabs/Ling-3.2-air-MLX-8bit

## Resumen

Ling-3.2-air-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Ling-3.2-air de inclusionAI, publicada por Xylolabs para su uso con la librería `mlx-lm` en Apple Silicon y en el backend CUDA de MLX. El modelo base es un transformer MoE híbrido de 124.000 millones de parámetros totales y 5.500 millones activados por token, con 35 capas KDA (atención lineal) y 7 capas Gated MLA en proporción 5:1, y una ventana de contexto recomendada de 256K tokens.

La relevancia de esta versión reside en que reduce el peso a 131,001 GB (8,42 bits por peso) manteniendo una divergencia KL media de 0,013633 frente a BF16 y una tasa de coincidencia top-1 del 96,11% en WikiText-2, lo que permite ejecutar el modelo en nodos de 4 GPU con 141 GB (H20-3e, H200) o Blackwell B300/GB300. La model card destaca mejoras frente a Ling-3.0 en automatización de flujos de trabajo, análisis de documentos profesionales y tareas de terminal, con una puntuación de 23 en el Artificial Analysis Intelligence Index v5.0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 KDA + 7 Gated MLA, ratio 5:1; 2 capas densas) |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5.5B (8 expertos enrutados + 1 compartido, de 512 enrutados) |
| Longitud de contexto | 256K (receta recomendada en SGLang) |
| Tipos de cuantizacion | 8-bit MLX (8,42 bpw); existen variantes 3-bit, 4-bit y 6-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (requiere `mlx-lm` >= 0.32.2) |

Otras especificaciones del modelo base: 32 cabezas de atención, hidden size 2560, tamaño intermedio de experto 768, tamaño intermedio denso 6144, vocabulario de 157184 tokens.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina capas de atención lineal KDA (35 capas) con capas Gated MLA (7 capas) en proporción 5:1, más 2 capas densas. El componente MoE dispone de 512 expertos enrutados y 1 experto compartido, con 8 expertos activados por token, lo que da lugar a 5.5B parámetros activos sobre un total de 124B. El vocabulario es de 157184 tokens y el tamaño de hidden es 2560.

La model card indica que el modelo base comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, aunque esta cuantización es text-only. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La conversión a MLX incluye el archivo `bailing_moe_v3_clamped.py`, que aplica los clamps SwiGLU definidos en `config.json` en las capas 34 a 41, y requiere `--trust-remote-code`. El modelo base soporta decodificación especulativa MTP (NEXTN) en SGLang.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento sobre documentos profesionales y flujos de trabajo de automatización (AutomationBench-AA: 61%).
- Análisis de datos cuantitativos y tareas legales (Harvey LAB-AA v1.1: 87,7% de criterios superados).
- Ejecución de tareas en terminal (Terminal-Bench 4.0: 27% de tasa de éxito).
- Extracción y procesamiento de documentos PDF (GDP.pdf all-pass: 16%).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades de visión: el modelo base es multimodal nativo, pero esta cuantización es text-only.

## Casos de uso

- Automatización de flujos de trabajo documentales: el modelo alcanza un 61% en AutomationBench-AA, por lo que es adecuado para pipelines que encadenan extracción, validación y generación de informes sobre documentos profesionales con contexto de hasta 256K tokens.
- Análisis legal asistido: con un 87,7% de criterios superados en Harvey LAB-AA v1.1, puede emplearse para revisión de contratos y resúmenes de expedientes, siempre con verificación humana dada la caída del all-pass del 8,3% al 0,8% tras el control de alucinaciones materiales.
- Procesamiento de PDF largos: la ventana de 256K tokens permite cargar informes financieros o expedientes completos y responder preguntas sobre ellos sin troceado agresivo.
- Agentes de terminal y operaciones: el 27% en Terminal-Bench 4.0 lo hace utilizable como agente de ejecución de comandos en entornos controlados, con supervisión en tareas críticas.
- Análisis cuantitativo de datos: la model card destaca su rendimiento en análisis de datos cuantitativos, aplicable a generación de scripts de análisis y explicación de resultados tabulares.
- Despliegue en infraestructura Apple Silicon: al estar en formato MLX, permite inferencia local en Mac con memoria unificada suficiente, útil para prototipado y evaluación sin GPU dedicada.
- Servicio de chat conversacional de largo contexto: con 5.5B parámetros activos por token, el coste de decodificación es bajo en relación con el tamaño total, adecuado para atención al cliente con historial extenso.

## Benchmarks y rendimiento

Evaluación de la cuantización frente a BF16 (medida en NVIDIA H200, backend CUDA de MLX 0.32.5, mlx-lm 0.32.3.dev27):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 131.001 GB | 0.014297 | 96.11% | 0.010946 | 96.73% | 0.015656 | 95.75% | 0.013633 | 40/40 |
| Xylolabs MLX 6-bit | 102.941 GB | 0.018666 | 95.15% | 0.012296 | 96.45% | 0.017765 | 95.75% | 0.016242 | 40/40 |
| Xylolabs MLX 4-bit | 72.742 GB | 0.060078 | 91.42% | 0.028995 | 94.41% | 0.034585 | 93.30% | 0.041219 | 40/40 |
| Xylolabs MLX 3-bit | 57.642 GB | 0.158470 | 85.41% | 0.069223 | 91.07% | 0.081186 | 88.94% | 0.102960 | 40/40 |

Resultados del modelo base Ling-3.2-air citados en la model card:

| Benchmark | Ling-3.2-air | Referencia anterior (Ling-3.0) |
|---|---:|---:|
| AutomationBench-AA | 61% | 15.7% |
| GDP.pdf all-pass | 16% | 8.4% |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 |
| Terminal-Bench 4.0 | 27% | 0% |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| Harvey LAB-AA v1.1 (criterios) | 87.7% | no disponible |
| Harvey LAB-AA v1.1 (all-pass, antes/después de control de alucinación) | 8.3% / 0.8% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 131 GB de pesos en 8 bits, más overhead de KV cache y activaciones; la model card recomienda 4 GPU de 141 GB (H20-3e o H200) o nodos Blackwell de 4 GPU (B300/GB300) para contexto de 256K.
- Alternativas de menor huella: las variantes 6-bit (102,9 GB), 4-bit (72,7 GB) y 3-bit (57,6 GB) del mismo autor reducen el requisito de memoria a costa de mayor divergencia KL.
- GPU recomendadas: H20-3e, H200, B300/GB300 en configuraciones de 4 GPU; no cabe en GPU de consumo (RTX 4090 con 24 GB) ni en una única GPU de 80 GB en 8 bits.
- Apple Silicon: al ser formato MLX, puede ejecutarse en Mac con memoria unificada; no se especifica el mínimo en la información disponible.
- Opciones de despliegue: `mlx-lm` (>= 0.32.2) con `--trust-remote-code`; el modelo base se sirve con SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`) con decodificación especulativa MTP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-8bit | 124B totales / 5.5B activos | 256K | MIT | MLX safetensors | Cuantización 8-bit, Mean KL 0.013633 |
| Ling-3.2-air (base) | 124B totales / 5.5B activos | 256K | MIT | safetensors | Pesos originales en BF16; multimodal nativo |
| Ling-3.2-air-MLX-4bit | 124B totales / 5.5B activos | 256K | MIT | MLX safetensors | 72,7 GB, Mean KL 0.041219 |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | no disponible | Predecesor con arquitectura multimodal compartida |

No se dispone de datos de otros modelos de la misma categoría (MoE híbrido de ~120B con atención lineal) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación material: en Harvey LAB-AA v1.1 el all-pass cae del 8,3% al 0,8% tras aplicar el control de alucinaciones, lo que indica que la mayoría de las respuestas correctas en criterios contienen afirmaciones no verificadas.
- La cuantización 8-bit introduce una divergencia KL media de 0,013633 frente a BF16; aunque la coincidencia top-1 supera el 95,7%, no es equivalente al modelo original.
- Requiere `--trust-remote-code` para cargar `bailing_moe_v3_clamped.py`; sin él, los clamps SwiGLU de las capas 34 a 41 no se aplican y el comportamiento puede degradarse.
- Esta versión es text-only, aunque el modelo base es multimodal nativo; no ofrece capacidades de visión.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del inglés.
- El tamaño de 131 GB impide el despliegue en hardware de consumo; requiere nodos multi-GPU de gama alta.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit/blob/main/BENCHMARKS.md
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
