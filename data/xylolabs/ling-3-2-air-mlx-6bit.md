# Xylolabs/Ling-3.2-air-MLX-6bit

## Resumen

Ling-3.2-air-MLX-6bit es una cuantización en 6 bits (formato MLX) del modelo Ling-3.2-air de inclusionAI, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un MoE híbrido de tipo "hybrid-linear" con 124.000 millones de parámetros totales y 5.500 millones activos por token, diseñado para automatización de flujos de trabajo, razonamiento sobre documentos profesionales y tareas agénticas.

La relevancia de esta ficha radica en que ofrece los pesos del modelo en un formato y nivel de cuantización que reduce drásticamente los requisitos de memoria respecto al BF16 original, manteniendo una fidelidad alta: la model card reporta un KL medio de 0,016242 frente al BF16, con un 95,15% de acuerdo top-1 en WikiText-2 y un 96,45% en datos de chat. El repositorio ocupa 102,941 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, ratio 5:1; 2 capas densas) |
| Parametros totales | 124B |
| Parametros activos | 5.5B |
| Longitud de contexto | no disponible (la receta de inferencia recomendada menciona 256K, pero no se confirma como contexto nativo máximo) |
| Tipos de cuantizacion | 6-bit MLX (6,62 bits por peso); la familia Xylolabs ofrece también 3-bit, 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 102,941 GB |
| Expertos enrutados | 512 (8 activados por token) + 1 experto compartido |
| Cabezas de atencion | 32 |
| Hidden size | 2560 |
| Tamano intermedio de experto | 768 |
| Tamano intermedio denso | 6144 |
| Vocabulario | 157184 |
| Libreria | mlx / mlx-lm (>= 0.32.2) |
| Modelo base | inclusionAI/Ling-3.2-air |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida lineal-MoE: 35 capas con atención KDA (kernelized/linear attention) combinadas con 7 capas de Gated MLA en proporción 5:1, más 2 capas densas. El bloque MoE cuenta con 512 expertos enrutados, de los cuales se activan 8 por token, y un experto compartido. Esta configuración permite 124B parámetros totales con solo 5,5B activos, lo que reduce el coste computacional por token frente a un modelo denso equivalente.

La cuantización de Xylolabs se realizó con su pipeline `tensix-bfp-gptq` (repositorio público en GitHub) y requiere cargar `bailing_moe_v3_clamped.py` mediante `--trust-remote-code` para que los clamps SwiGLU del `config.json` se apliquen en las capas 34 a 41. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. Se menciona soporte de decodificación especulativa MTP (NEXTN) en la imagen de SGLang recomendada para el modelo base.

## Capacidades

- Generación de texto conversacional y de tipo base.
- Razonamiento sobre documentos profesionales y análisis cuantitativo de datos.
- Automatización de flujos de trabajo (workflow automation) y tareas agénticas multi-paso.
- Ejecución de tareas en terminal (Terminal-Bench 4.0: 27% de tasa de aprobación en el modelo base).
- Trabajo legal especializado (Harvey LAB-AA v1.1: 87,7% de aprobación de criterios).
- Capacidad multimodal nativa en el modelo base (comparte arquitectura con Ling-3.0-flash-VL), aunque esta cuantización se distribuye como "text-only weights".
- Soporte de tool calling / function calling: no disponible como dato explícito en la model card.
- Modo de pensamiento (etiquetas think): no disponible como dato explícito.
- Idiomas: no disponible.

## Casos de uso

- Automatización de flujos de trabajo empresariales: el modelo base obtiene 61% en AutomationBench-AA (frente a 15,7% de su predecesor), por lo que esta cuantización es adecuada para orquestar tareas multi-paso con 5,5B parámetros activos y baja latencia por token.
- Análisis de documentos profesionales y financieros: el aumento del 8,4% al 16% en la tasa all-pass de GDP.pdf lo hace viable para extracción y razonamiento sobre informes, contratos y memorandos.
- Asistencia legal: con un 87,7% de aprobación de criterios en Harvey LAB-AA v1.1, puede emplearse en revisión de cláusulas y resumen de expedientes, siempre con verificación humana por la tasa de alucinación material.
- Agentes de terminal y DevOps: el 27% de aprobación en Terminal-Bench 4.0 permite integrarlo en asistentes que ejecutan comandos y diagnostican entornos, con supervisión.
- Despliegue local en Apple Silicon: al estar en formato MLX 6-bit y pesar 102,941 GB, es apto para estaciones de trabajo Mac con memoria unificada amplia (por ejemplo, Mac Studio de 192 GB) que necesiten un MoE de 124B sin GPU dedicada.
- Evaluación rápida de modelos en investigación: el KL medio de 0,016242 frente a BF16 lo convierte en un sustituto fiel para experimentos de prompting y agentes sin cargar los pesos completos.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización frente a BF16 (medidos en NVIDIA H200 con backend MLX CUDA):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 6-bit (esta) | 102,941 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| MLX 3-bit | 57,642 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |
| MLX 4-bit | 72,742 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| MLX 8-bit | 131,001 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |

Resultados del modelo base Ling-3.2-air reportados en la model card:

| Benchmark | Resultado |
|---|---|
| AutomationBench-AA | 61% (predecesor: 15,7%) |
| GDP.pdf all-pass | 16% (predecesor: 8,4%) |
| AA-Briefcase v1.1 (Elo) | 1340 (predecesor: 987; +353 puntos) |
| Terminal-Bench 4.0 | 27% (predecesor: 0%) |
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| Harvey LAB-AA v1.1 (criterios) | 87,7% |
| Harvey LAB-AA v1.1 (all-pass, sin check de alucinación) | 8,3% |
| Harvey LAB-AA v1.1 (all-pass, con check) | 0,8% |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 102,941 GB de pesos en 6-bit, más overhead de contexto y KV cache. Con 256K de contexto la memoria adicional puede ser sustancial.
- GPU recomendadas: la model card reporta mediciones en NVIDIA H200; la receta de inferencia del modelo base recomienda 4 GPU de clase 141 GB (H20-3e, H200) o nodos Blackwell de 4 GPU (B300, GB300).
- Consumo en GPU de consumo: no cabe en tarjetas consumer (RTX 4090 con 24 GB, etc.) por el tamaño de los pesos.
- Hardware Apple Silicon: es el destino natural del formato MLX; requiere equipos con memoria unificada de al menos ~128 GB (Mac Studio M2/M3 Ultra de 192 GB o superiores) para cargar los pesos con margen.
- Opciones de despliegue: `mlx-lm` (>= 0.32.2) con `--trust-remote-code`; para el modelo base, SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`) con decodificación especulativa MTP y optimizaciones Hopper. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-6bit (esta) | 124B (5,5B activos) | no disponible | MIT | MLX safetensors 6-bit | 102,941 GB; KL medio 0,016242 |
| Ling-3.2-air-MLX-4bit | 124B (5,5B activos) | no disponible | MIT | MLX safetensors 4-bit | 72,742 GB; KL medio 0,041219 |
| Ling-3.2-air-MLX-8bit | 124B (5,5B activos) | no disponible | MIT | MLX safetensors 8-bit | 131,001 GB; KL medio 0,013633 |
| inclusionAI/Ling-3.2-air (BF16) | 124B (5,5B activos) | no disponible | MIT | safetensors BF16 | Referencia de precisión completa |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | no disponible | Predecesor multimodal con arquitectura compartida |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la model card del modelo base reporta una caída de la tasa all-pass en Harvey LAB-AA v1.1 del 8,3% al 0,8% tras aplicar el check de alucinación material, lo que indica un riesgo significativo en tareas legales y documentales.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto máximo no está confirmado (la receta menciona 256K pero no como límite nativo).
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio.
- Requiere `--trust-remote-code` para cargar `bailing_moe_v3_clamped.py` y aplicar los clamps SwiGLU en las capas 34 a 41; sin ello el comportamiento puede degradarse.
- Es una cuantización "text-only": aunque el modelo base es multimodal, esta versión no incluye capacidades de visión.
- El tamaño de 102,941 GB impide su despliegue en GPU de consumo; está orientada a Apple Silicon de alta memoria o a nodos multigpu.
- La model card no detalla datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Predecesor multimodal: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit/blob/main/BENCHMARKS.md
