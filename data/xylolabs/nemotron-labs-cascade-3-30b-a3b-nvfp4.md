# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 es una cuantización a 4 bits en formato NVFP4 del modelo MoE `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, creada por Xylolabs. El modelo original de NVIDIA tiene 30.000 millones de parámetros totales con 3.000 millones activos por token, y está orientado a tareas de programación agéntica. La cuantización reduce el tamaño de las cinco matrices de expertos enrutados del MoE (5.888 matrices) mientras mantiene en BF16 las capas Mamba-2, atención, expertos compartidos, embeddings y proyección de salida.

La relevancia de esta variante radica en la compresión de memoria: los pesos en NVFP4 ocupan 20,93 GB, de modo que el modelo cabe en una GPU de 32 GB con vLLM. La model card reporta una divergencia KL media de 0,0479 (W4A16) y 0,1213 (W4A4), con coherencia Top-1 del 90,30 % y 84,76 % respectivamente respecto al modelo base. El formato requiere calibración específica (`modelopt_fp4`), por lo que no es portable a otros motores de inferencia sin soporte NVFP4.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con atención, capas Mamba-2 y expertos compartidos (`nemotron_h`) |
| Parámetros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 32K (según referencia a caché de 32K en model card) |
| Tipos de cuantización | NVFP4 W4A16 y W4A4, grupo de 16, escala de entrada calibrada |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4) |

## Arquitectura y entrenamiento
La arquitectura del modelo base es un transformer MoE híbrido con capas Mamba-2, propuesta en la librería `transformers` bajo el identificador `nemotron_h`. Dispone de 30B de parámetros con 3B activos, y en esta variante NVFP4 solo los expertos enrutados del MoE se cuantifican, conservando en precisión BF16 las capas críticas de atención, Mamba-2, expertos compartidos, embeddings y salida. La cuantización emplea grupo de 16 elementos con calibración Hessiana y escala de entrada calibrada, según la model card de Xylolabs.

Respecto al entrenamiento del modelo base, la información disponible indica que fue post-entrenado a partir de `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` (misma base que Nemotron-Cascade 2) con un proceso de Cascade RL y destilación on-policy multidominio (MOPD). Se escalaron aproximadamente 1 millón de entornos y tareas en dominios de ingeniería de software (SWE), uso de terminal, programación front-end, ciberseguridad y creación 3D. La model card no detalla la composición del corpus ni el número de tokens de entrenamiento.

## Capacidades
- Generación de texto y razonamiento en tareas de programación agéntica.
- Programación en contexto de repositorios, terminal y front-end, entrenado específicamente con datos de SWE y uso de terminal.
- PSibilidad de ejecutar tareas de ciberseguridad y creación 3D (dominios incluidos en el entrenamiento de Cascade 3).
- Capacidad conversacional (tag `conversational`).
- Compatible con endpoints y vLLM (`endpoints_compatible`).
- Aptitudes de razonamiento complejo y multi-paso derivadas del proceso Cascade RL y MOPD.
- Soporte de agentes: la propia model card propone un prompt para agentes de código.
- No se documenta tool calling ni function calling en la información disponible.

## Casos de uso
- Automatización de revisión de código y pull requests: el modelo puede analizar diffs y sugerir cambios en repositorios con 32K de contexto, aprovechando su entrenamiento en SWE y su capacidad conversacional.
- Asistente de terminal y DevOps: integrable en shells o pipelines de CI/CD para ejecutar diagnósticos, generar comandos y revisar logs, dado su adiestramiento en uso de terminal.
- Generación de código front-end: puede producir componentes y páginas a partir de descripciones, con soporte de contexto suficiente para proyectos medianos.
- Agentes autónomos de resolución de incidencias: el modelo base se entrenó con casi un millón de entornos de SWE, lo que lo hace adecuado para tareas de depuración multinivel.
- Despliegue económico en GPU de 32 GB: al ocupar 20,93 GB de pesos y 0,2 GB de caché para 32K, permite servir el modelo en una sola GPU de gama profesional (por ejemplo, A10G/L4 de 24 GB no serían suficientes; una RTX 5090 de 32 GB o GPU de 32 GB sí), reduciendo costes frente al BF16.
- Prototipado de agentes de programación en entorno vLLM: gracias a `endpoints_compatible`, se puede exponer el modelo como API compatible con OpenAI para pruebas de agentes.
- Tareas de ciberseguridad asistida: análisis de código y generación de scripts defensivos, dado que el dominio estaba en el entrenamiento de Cascade 3.

## Benchmarks y rendimiento
La model card no incluye una tabla completa de benchmarks de tareas (SWE Verified, GPQA-Diamond, etc.) cableada en la información disponible; solo se cita un gráfico comparativo con Qwen3.6, Qwen3.8, Qwen4, Inkling2 Mini y Muse Glimmer-30B, pero sin datos numéricos legibles. Las métricas de cuantización reportadas por Xylolabs son las siguientes:

| Modo de evaluación | Tamaño (GB) | KL media | Top-1 |
|---|---:|---:|---:|
| NVFP4 W4A16 | 20,93 | 0,0479 | 90,30 % |
| NVFP4 W4A4 | 20,93 | 0,1213 | 84,76 % |

Estas métricas comparan la salida de la cuantización frente al modelo base BF16 y no representan rendimiento en tareas finales. Para benchmarks de tareas del modelo base se referencia el blog de NVIDIA (no disponible en esta información).

## Requisitos de hardware
- VRAM estimada: 20,93 GB de pesos en NVFP4 más 0,2 GB de caché para 32K de contexto; con búferes de vLLM se recomienda prever una GPU de 32 GB.
- GPU recomendadas: GPU de 32 GB o superior (por ejemplo, RTX 5090 de 32 GB, A100 de 40/80 GB, H100). En GPU consumer de 24 GB no cabe con los búferes de vLLM a contexto largo.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --trust-remote-code` (única opción documentada); no se soporta llama.cpp/Ollama sin conversión adicional, dado que el formato NVFP4 no es GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 | 30B / 3B activos | 32K | OpenMDW 1.1 | Hugging Face (Xylolabs) | Cuantización NVFP4 en vLLM |
| Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) | Modelo base sin cuantizar |
| Qwen3.6 35B-A3B | 35B / 3B activos | no disponible | no disponible | no disponible | Citado en comparativa de la model card |
| Qwen3.8 27B | 27B | no disponible | no disponible | no disponible | Citado en comparativa |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | Citado en comparativa |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B activos | no disponible | no disponible | no disponible | Citado en comparativa |

Los datos de los modelos comparables provienen únicamente de la comparativa de la model card; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias
- La cuantización NVFP4 introduce degradación medible: la divergencia KL media de 0,0479 (W4A16) implica cierta pérdida de fidelidad frente al BF16, mayor en W4A4 (0,1213).
- El formato `modelopt_fp4` restringe el despliegue a vLLM con el flag específico; no es portable a otros motores sin conversión adicional.
- No se dispone de listado de idiomas soportados; la cobertura multilingüe no está garantizada.
- Riesgo de alucinación inherente a modelos de 30B con 3B activos; en tareas de código conviene validar salidas con tests.
- La model card no detalla número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO, lo que limita la evaluación del sesgo.
- El recuento de parámetros (30B/3B) no ha sido verificado y procede del nombre del modelo.
- La licencia OpenMDW 1.1 es una licencia abierta, pero conviene revisar sus términos por si hubiera restricciones de uso comercial o atribución antes de producción.
- El tamaño del repo (21,0 GB) refleja únicamente pesos cuantizados; con búferes y caché la memoria efectiva puede superar los 22 GB.
- No se han documentado soporte de tool calling ni function calling explícito.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base original (Nano base): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colección Nemotron Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Nemotron Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Guía Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
