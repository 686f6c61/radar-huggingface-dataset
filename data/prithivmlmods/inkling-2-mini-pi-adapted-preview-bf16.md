# prithivMLmods/Inkling-2-Mini-pi-adapted-preview-bf16

## Resumen

Inkling-2-Mini-pi-adapted-preview-bf16 es un checkpoint autónomo en precisión BF16 publicado por el usuario prithivMLmods. Se construye fusionando el adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted-preview` sobre el modelo base `thinkingmachines/Inkling-2-Mini` y desquantizando los expertos NVFP4/MXFP8 a BF16, de modo que el modelo pueda servirse sin soporte de LoRA ni kernels de expertos cuantizados. El adaptador (r = 32 sobre las proyecciones de atención) se entrenó durante 200 pasos con aprendizaje por refuerzo AsyncGRPO en TRL sobre 1.050 tareas de Harbor/OpenEnv (scale800 y TermGrade) para potenciar el agente de código **pi** en tareas de ingeniería de software y terminal.

El modelo resuelve un problema concreto de despliegue: permite ejecutar el comportamiento entrenado del adaptador pi en infraestructuras que no admiten LoRA en caliente ni kernels de cuantización de expertos, a costa de un mayor tamaño en disco (53,4 GB en 13 shards de safetensors). Cuenta con 26.388.641.280 parámetros totales según los pesos reales, pipeline `image-text-to-text` y licencia Apache 2.0.

Es relevante ahora porque los agentes de código que operan en terminal y repositorios reales necesitan reducir el número de llamadas a herramientas y la generación de tokens sin perder precisión. Según la model card del adaptador, con esfuerzo de razonamiento en `none` mantiene precisión comparable dentro del ruido (56,3% frente a 54,0% en Terminal-Bench 2.1 y 74,5% frente a 70,6% en SWE-bench Pro hard 51) mientras recorta llamadas a herramientas un 27% y 39% y tokens generados un 37% y 47% en tareas que ambos modelos resuelven.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos (MoE, segun la desquantizacion NVFP4/MXFP8 de expertos); detalles completos de capas no disponibles |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este checkpoint); el modelo base usa NVFP4/MXFP8 en expertos; existe variante GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards, BF16), chat_template.jinja, config.json, generation_config.json, hf_quant_config.json |

## Arquitectura y entrenamiento

El checkpoint deriva de `thinkingmachines/Inkling-2-Mini`, un modelo con arquitectura de mezcla de expertos cuyos expertos vienen cuantizados en NVFP4/MXFP8 en el modelo original. Esta versión desquantiza dichos expertos a BF16 y fusiona el adaptador LoRA pi (r = 32 aplicado sobre las proyecciones de atención), dando como resultado un modelo denso en precisión BF16 listo para servirse con `transformers` sin kernels de cuantización específicos.

El adaptador se entrenó con AsyncGRPO (aprendizaje por refuerzo con GRPO asíncrono) en TRL durante 200 pasos sobre 1.050 tareas de los datasets `harness-hub/scale800-harbor` y `harness-hub/termgrade-train-harbor`, orientadas a entornos Harbor/OpenEnv de ingeniería de software y terminal. El objetivo del entrenamiento es el agente pi con esfuerzo de razonamiento desactivado, optimizando la eficiencia en llamadas a herramientas y tokens generados. No se dispone de información sobre el número total de tokens de preentrenamiento del modelo base ni sobre la composición de su dataset original.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia (`chat_template.jinja`).
- Procesamiento de imagen y texto (`image-text-to-text`), aunque la model card no detalla el alcance de la visión.
- Ejecución de tareas de agente de código en terminal y repositorios (agente pi), con esfuerzo de razonamiento configurable (incluido `none`).
- Uso de herramientas y entorno (tool calling) en el marco Harbor/OpenEnv, con reducción medida de llamadas a herramientas.
- Razonamiento multi-paso orientado a ingeniería de software y resolución de issues.
- Compatibilidad con endpoints (`endpoints_compatible`) y con text-generation-inference.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Agente de resolución de issues en repositorios: el modelo puede operar sobre el código y el terminal para localizar, parchear y verificar cambios, aprovechando su entrenamiento específico en SWE-bench Pro y la reducción de tokens generados para abaratar cada ejecución.
- Automatización de tareas de terminal: ejecución de comandos, lectura de salidas y corrección de errores en un bucle de agente, adecuado por su entrenamiento en Terminal-Bench 2.1 y su eficiencia en llamadas a herramientas.
- Integración en pipelines de CI/CD: uso como agente que diagnostica fallos de build o tests y propone parches, sirviéndose de la compatibilidad con text-generation-inference y endpoints.
- Asistente de mantenimiento de código en producción: revisión y refactorización guiada con contexto de repositorio, beneficiándose de la licencia Apache 2.0 para uso comercial.
- Evaluación de agentes y arneses (harness): banco de pruebas para comparar políticas de agente con y sin razonamiento, dado que el adaptador se entrenó sobre tareas Harbor/OpenEnv reproducibles.
- Despliegue en infraestructura sin soporte de LoRA: al ser un checkpoint fusionado en BF16, puede servirse en stacks estándar de `transformers` que no admiten adaptadores en caliente ni kernels de expertos cuantizados.

## Benchmarks y rendimiento

Datos del adaptador sobre el modelo base, según la model card (no reevaluados sobre este checkpoint fusionado y desquantizado):

| Benchmark | Con adaptador pi (reasoning none) | Base sin adaptador | Variacion |
|---|---|---|---|
| Terminal-Bench 2.1 | 56,3% | 54,0% | +2,3 pp (dentro del ruido) |
| SWE-bench Pro hard 51 | 74,5% | 70,6% | +3,9 pp |

| Metrica de eficiencia | Reduccion con adaptador |
|---|---|
| Llamadas a herramientas (Terminal-Bench 2.1) | -27% |
| Llamadas a herramientas (SWE-bench Pro hard 51) | -39% |
| Tokens generados (Terminal-Bench 2.1) | -37% |
| Tokens generados (SWE-bench Pro hard 51) | -47% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos (26,39 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 60-80 GB según longitud de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 24 GB con sharding) para BF16.
- No cabe en una única GPU de consumo de 24 GB en BF16; para ese escenario es preferible la variante GGUF cuantizada (`Inkling-2-Mini-pi-adapted-preview-GGUF`).
- Opciones de despliegue: `transformers`, text-generation-inference (TGI), endpoints compatibles; para cuantizado, llama.cpp/Ollama a través del GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-preview-bf16 | 26,39 B | no disponible | Apache 2.0 | safetensors BF16 | Agente de código pi, checkpoint fusionado |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | NVFP4/MXFP8 | Modelo base sin adaptador pi |
| Inkling-2-Mini-pi-adapted-preview (LoRA) | no disponible | no disponible | no disponible | adaptador LoRA | Requiere soporte LoRA en el servidor |
| Inkling-2-Mini-pi-adapted-preview-GGUF | no disponible | no disponible | Apache 2.0 (segun repo) | GGUF | Variante cuantizada para consumo |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay evidencia de capacidades multilingües.
- Los resultados de benchmarks citados corresponden al adaptador sobre el modelo base y no han sido reevaluados en este checkpoint fusionado y desquantizado; pueden diferir.
- La desquantización de expertos NVFP4/MXFP8 a BF16 puede alterar ligeramente el comportamiento respecto al modelo original cuantizado.
- Riesgo de alucinación inherente a modelos generativos, especialmente en tareas de código donde puede proponer parches incorrectos.
- No se documentan sesgos conocidos ni evaluación de seguridad en la información disponible.
- El tamaño en disco (53,4 GB) y la VRAM necesaria en BF16 limitan el despliegue a hardware de gama alta o a la variante GGUF.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial en producción.
- Es un checkpoint "preview": no se garantiza estabilidad ni soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-preview-bf16
- Variante GGUF: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-preview-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset scale800: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset TermGrade: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
