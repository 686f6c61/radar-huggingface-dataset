# prithivMLmods/Inkling-2-Mini-pi-adapted-preview-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-preview-GGUF es la versión cuantizada en formato GGUF del checkpoint BF16 resultante de fusionar un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini. El adaptador, de rango 32 sobre las proyecciones de atención, fue entrenado por harness-hub mediante aprendizaje por refuerzo AsyncGRPO en TRL sobre 1.050 tareas de Harbor/OpenEnv (conjuntos scale800 y TermGrade), con el objetivo de potenciar el agente de código "pi" en tareas de ingeniería de software y de terminal. El autor de esta conversión es prithivMLmods.

El modelo es un transformer de arquitectura Mixture-of-Experts (MoE) con capacidades multimodales (image-text-to-text), un total de 26.070.385.152 parámetros y un codificador de visión que permite comprensión de imágenes. Incorpora innovaciones técnicas como decodificación especulativa (dspark), multi-token prediction y cuantización NVFP4/MXFP8 en el checkpoint original, además de soporte para enrutamiento de expertos.

Su relevancia actual radica en que ofrece un agente de código especializado en tareas de terminal y software-engineering con un coste de inferencia reducido (menos llamadas a herramientas y menos tokens generados) manteniendo precisión comparable al modelo base, y todo ello bajo licencia Apache 2.0 con pesos abiertos en múltiples cuantizaciones que van desde 14,2 GB hasta 52,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con codificador de visión |
| Parámetros totales | 26.070.385.152 (26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (en la prueba publicada se usaron 16.384 tokens) |
| Tipos de cuantización | BF16, MXFP4_MOE, Q3_K_L, Q4_K_M, Q5_K_M, Q5_K_S, Q6_K, Q8_0, mmproj-bf16, dspark BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con enrutamiento de expertos y capacidades multimodales mediante un codificador de visión y un proyector multimodal (mmproj). El checkpoint original emplea cuantización NVFP4/MXFP8 en los expertos, pensada para aceleración nativa en hardware NVIDIA Blackwell (SM120, GB202, B200, B300). Esta versión GGUF dequantiza dichos expertos a BF16 y los reempaqueta en distintos formatos de cuantización para inferencia local.

El adaptador LoRA (r = 32 sobre las proyecciones de atención) se entrenó durante 200 pasos con AsyncGRPO, una variante asíncrona de GRPO, en TRL, sobre 1.050 tareas de los conjuntos Harbor/OpenEnv scale800 y TermGrade, con esfuerzo de razonamiento configurado a "none". La fusión se realizó sobre thinkingmachines/Inkling-2-Mini, generando un checkpoint BF16 autónomo que no requiere soporte de LoRA ni kernels de expertos cuantizados. El modelo incorpora además multi-token prediction (MTP) con reempaquetado y soporte para decodificación especulativa mediante el framework dspark.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión y al proyector multimodal.
- Ejecución de tareas de ingeniería de software y de terminal como agente de código "pi".
- Soporte de agentes y razonamiento multi-paso con uso de herramientas (tool calling / function calling).
- Razonamiento con esfuerzo configurable (modo thinking, activable o desactivable).
- Capacidades de codificación y resolución de problemas de software (SWE-bench, Terminal-Bench).
- Soporte de decodificación especulativa (dspark) y multi-token prediction para acelerar la generación.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Agente de terminal automatizado: el modelo puede ejecutar y encadenar comandos de shell en tareas de administración de sistemas, aprovechando su entrenamiento específico en Terminal-Bench y su capacidad de tool calling para reducir llamadas redundantes.
- Resolución automática de incidencias de software: integrado en pipelines de CI/CD, puede leer informes de error, inspeccionar el repositorio y proponer parches, con un 27-39 % menos de llamadas a herramientas según las métricas del adaptador.
- Asistente de programación en IDE: con contexto de hasta 16.384 tokens (en la prueba publicada) y soporte de visión, puede analizar capturas de pantalla de errores junto con el código para diagnosticar fallos.
- Automatización de tareas de refactorización: el modelo puede analizar imágenes de diagramas de arquitectura y código fuente para proponer cambios estructurales, combinando entrada multimodal y razonamiento de código.
- Despliegue local en estaciones de trabajo: con cuantizaciones de 14,2-19,9 GB (Q3-Q5) puede ejecutarse en GPUs de consumo alto o en servidores con llama.cpp, Ollama o llama-server.
- Evaluación de agentes en entornos simulados: sirve como modelo de referencia para comparar estrategias de agente (con y sin adaptador pi) en tareas Harbor/OpenEnv, dado que el adaptador está entrenado específicamente para ese dominio.
- Procesamiento de documentación técnica con imágenes: al ser multimodal, puede extraer información de diagramas, capturas y documentación escaneada junto con texto para generar resúmenes o respuestas.

## Benchmarks y rendimiento

Resultados publicados para el adaptador sobre el modelo base (no reevaluados sobre este checkpoint fusionado):

| Benchmark | Adaptador pi (reasoning none) | Modelo base | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1 | 56,3 % | 54,0 % | +2,3 pp |
| SWE-bench Pro hard 51 | 74,5 % | 70,6 % | +3,9 pp |

Métricas de eficiencia del adaptador (en tareas que ambos modelos resuelven): reducción del 27 % y 39 % en llamadas a herramientas, y del 37 % y 47 % en tokens generados.

Prueba de inferencia publicada (MXFP4_MOE, RTX PRO 6000 Blackwell, 96 GB VRAM, llama-cli, Flash Attention activado, KV cache q8_0, contexto 16.384):

| Métrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 402,44 tokens/s |
| Velocidad media de generación | 103,94 tokens/s |
| Tiempo total | 67,5 s |
| VRAM pico | 14,86 GiB |
| Utilización de GPU pico | 96 % |
| Capas en GPU | 99 (-ngl 99) |

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: MXFP4_MOE ~14,8 GB; Q3_K_L ~14,2 GB; Q4_K_M ~17,5 GB; Q5_K_S ~18,6 GB; Q5_K_M ~19,9 GB; Q6_K ~23,5 GB; Q8_0 ~27,8 GB; BF16 ~52,2 GB. Añadir ~0,6 GB para el proyector multimodal (mmproj-bf16).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (probada, 96 GB), B200/B300 para aceleración FP4 nativa; A100/H100 para BF16 y cuantizaciones altas.
- Cabe en GPU de consumo: sí, con cuantizaciones Q3-Q5 en GPUs de 24 GB (RTX 4090, RTX 3090) y Q4-Q5 en 16 GB con offloading parcial; Q8_0 y BF16 requieren 32 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, text-generation-inference, transformers; soporte de decodificación especulativa vía dspark.
- Latencia y throughput: 402,44 tokens/s de prompt y 103,94 tokens/s de generación en RTX PRO 6000 Blackwell con MXFP4_MOE; el resto de configuraciones no dispone de datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-preview (este) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Multimodal, agente de código pi |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B (MoE) | no disponible | no disponible | safetensors | Sin adaptador pi; 54,0 % Terminal-Bench 2.1 |
| Inkling-2-Mini-pi-adapted-preview-bf16 | 26,07 B (MoE) | no disponible | Apache 2.0 | safetensors (BF16) | Checkpoint fusionado sin cuantizar |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su rendimiento en otros idiomas.
- Los resultados de benchmarks corresponden al adaptador sobre el modelo base y no se han reevaluado sobre este checkpoint fusionado y dequantizado, por lo que pueden diferir.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de código donde puede generar APIs o comandos inexistentes.
- El adaptador está entrenado específicamente para el agente "pi" y tareas Harbor/OpenEnv; su rendimiento fuera de ese dominio puede degradarse.
- La longitud de contexto no está documentada; la prueba publicada usó 16.384 tokens, pero no se garantiza ese límite como máximo.
- La cuantización MXFP4_MOE requiere hardware NVIDIA Blackwell para aprovechar la aceleración FP4 nativa; en otras GPUs el rendimiento será inferior.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial en producción.
- El checkpoint es una "preview" (versión preliminar) y puede contener inestabilidades no documentadas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-preview-GGUF
- Checkpoint BF16 fusionado: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-preview-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
