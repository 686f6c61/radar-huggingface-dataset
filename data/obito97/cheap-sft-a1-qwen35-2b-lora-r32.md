# obito97/cheap-sft-a1-qwen35-2b-lora-r32

## Resumen

`obito97/cheap-sft-a1-qwen35-2b-lora-r32` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B` mediante la librería TRL v1.20.0, dentro del proyecto `pmahdavi/cheap-sft`. El adaptador se orienta a SFT de tipo agéntico ("agentic-sft") con un presupuesto de entrenamiento reducido (822 pasos, 65,5 millones de tokens acumulados, 3 épocas) y una configuración LoRA de rango 32 y alpha 64 aplicada a 12 módulos lineales del transformer, incluyendo las proyecciones específicas de la arquitectura híbrida del base (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`).

El artefacto es relevante como ejemplo reproducible de ajuste eficiente en parámetros sobre un modelo de 2B con arquitectura híbrida (atención + componentes de estado lineal), con un informe de benchmarks verificado que muestra mejoras sustanciales sobre el modelo base en una prueba ciega (`test_163`: 45,64 % frente a 13,99 % del base y 35,46 % de la referencia "Official"). El adaptador ocupa 0,1 GB en el repositorio y requiere fusión a BF16 antes de servirse en vLLM 0.32.0, según advierte expresamente la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (modelo base `Qwen/Qwen3.5-2B`; el adaptador es LoRA sobre 12 módulos lineales) |
| Parametros totales | 1.373.265.728 parámetros no-embedding en el modelo base (según el resumen de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16K durante el entrenamiento (configuración 4x1 DDP @ 16K); contexto máximo del base: no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la fusión se realiza a BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; 372 tensores, 186 tensores LoRA-B) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un modelo de 2B parámetros con arquitectura híbrida que combina atención con módulos de estado lineal (los nombres de módulo `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` son característicos de una capa de atención lineal tipo Mamba/Gated DeltaNet). El LoRA tiene rango 32, alpha 64 y se aplica a `down_proj`, `gate_proj`, `up_proj`, `in_proj_qkv`, `q_proj`, `in_proj_b`, `in_proj_z`, `out_proj`, `k_proj`, `in_proj_a`, `o_proj` y `v_proj`. La auditoría de integridad reporta 372 tensores en total (186 tensores LoRA-B), norma L2 total de 45,84089 y norma L2 de LoRA-B de 7,721095.

El entrenamiento se ejecutó con TRL v1.20.0 en un contenedor NGC PyTorch 25.11 (CUDA 13.0), con DDP de 4 GPUs, 822 pasos globales, 3 épocas y 65.537.649 tokens acumulados. El throughput medido fue de 34.798,7 tokens/s totales (8.699,7 tokens/s por GPU), con 22,97 % de MFU, 8,008 GiB de VRAM asignada y 2.179 s por paso; el tiempo total de pared fue de 2.155,09 s. El dataset de entrenamiento no se detalla en la información disponible.

## Capacidades

- Generación de texto y razonamiento en el modelo base, reforzados mediante SFT agéntico.
- Seguimiento de instrucciones: el informe reporta IFEval de 54,5 % / 61,7 % en modo "nothink" con la capa 0 en modo.
- Llamada a funciones/herramientas: BFCL de 70,8 % en el mismo ajuste.
- Razonamiento matemático: GSM8K de 74,7 %.
- Capacidades agénticas de múltiples pasos, dado el etiquetado "agentic-sft" del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento ("thinking"): la model card menciona configuración "nothink" para las métricas reportadas; el soporte completo de etiquetas think depende del modelo base.

## Casos de uso

- Asistentes agénticos de bajo coste: el adaptador mejora el seguimiento de instrucciones y la llamada a herramientas sobre un base de 2B, lo que permite desplegar agentes ligeros en entornos con presupuesto de cómputo limitado.
- Automatización de flujos con function calling: con BFCL de 70,8 %, el modelo es adecuado para orquestar APIs en pipelines internos donde no se requiere un modelo de gran tamaño.
- Razonamiento matemático en producción: GSM8K de 74,7 % lo hace viable para resolución de problemas aritméticos y de word problems en tareas de soporte o educación.
- Evaluación de técnicas de SFT eficiente: el repositorio documenta la configuración completa (LoRA r=32, 822 pasos, 65,5 M tokens), por lo que sirve como referencia reproducible para investigar el ajuste barato de modelos híbridos.
- Clasificación y extracción de información estructurada: el ajuste de instrucciones permite usarlo como extractor de campos en documentos con contexto de hasta 16K tokens.
- Prototipado en GPU de consumo: al tratarse de un adaptador de 0,1 GB sobre un base de 2B, puede fusionarse y ejecutarse en GPUs de gama media para pruebas locales.
- Generación de código asistida: el modelo base Qwen3.5-2B tiene capacidades de código; el adaptador las conserva y refuerza el seguimiento de instrucciones, aunque no se publican métricas específicas de código.

## Benchmarks y rendimiento

| Benchmark | Resultado | Base | Referencia "Official" | Notas |
|---|---|---|---|---|
| test_163 (prueba ciega, BF16 fusionado, k=5) | 45,64 % | 13,99 % | 35,46 % | Anchor #1 SmolDataEnvs Qwen3.5-2B LoRA r=32 |
| IFEval (nothink, capa 0 en modo) | 54,5 % / 61,7 % | No disponible | No disponible | Dos valores reportados |
| BFCL | 70,8 % | No disponible | No disponible | Llamada a funciones |
| GSM8K | 74,7 % | No disponible | No disponible | Razonamiento matemático |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base de 2B en BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5-2 GB (estimación basada en el tamaño del base, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizó con 4 GPUs en DDP con 8 GiB de VRAM asignada por GPU, lo que sugiere que el ajuste cabe en GPUs de 16-24 GB; para inferencia, cualquier GPU con 6 GB o más es suficiente en BF16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060/4060 (12/8 GB) o superiores, una vez fusionado el adaptador.
- Opciones de despliegue: vLLM 0.32.0 solo tras fusionar el LoRA a un checkpoint BF16 independiente (la model card advierte que vLLM ignora silenciosamente los pesos `base_model.model.model.layers.*` sin fusionar). También son viables llama.cpp, Ollama o TGI tras la fusión, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se midieron 34.798,7 tokens/s totales con 4 GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test_163) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `obito97/cheap-sft-a1-qwen35-2b-lora-r32` | 2B (base) + LoRA r=32 | 16K en entrenamiento | 45,64 % | No disponible | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 13,99 % | No disponible | Hugging Face |
| Referencia "Official" del benchmark | No disponible | No disponible | 35,46 % | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros adaptadores LoRA de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base `Qwen/Qwen3.5-2B` antes de desplegar.
- Advertencia de servicio: no servir el LoRA sin fusionar en vLLM 0.32.0; la arquitectura `Qwen3_5ForConditionalGeneration` ignora los pesos sin aviso, lo que produce resultados incorrectos silenciosamente.
- Sesgos conocidos: no documentados; hereda los del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto: el entrenamiento se realizó a 16K; el comportamiento más allá de esa longitud no está verificado.
- Idiomas: no disponibles; no se confirma soporte multilingüe.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- Dataset de entrenamiento no detallado: no se puede evaluar la composición ni posibles sesgos de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-a1-qwen35-2b-lora-r32
- Repositorio del proyecto: https://github.com/pmahdavi/cheap-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
