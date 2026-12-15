# Sawata97/Gemma-4-12B-it-hermes-adapted

## Resumen

`Gemma-4-12B-it-hermes-adapted` es una adaptación mediante aprendizaje por refuerzo (RL) del modelo multimodal `google/gemma-4-12B-it` (Gemma 4 12B Unified), desarrollada por el usuario Sawata97. El objetivo es convertir el modelo base en un agente de programación eficiente que opere detrás de Hermes Agent en entornos reales de ingeniería de software y terminal, es decir, contenedores con ejecución real de código y comandos.

La adaptación se ha realizado con LoRA (`r=32`, `alpha=64`) y técnicas de GRPO asíncrono sobre dos conjuntos de datos orientados a agentes (`harness-hub/scale800-harbor` y `harness-hub/termgrade-train-harbor`). El repositorio empaqueta tanto el adaptador PEFT original como pesos GGUF cuantizados listos para desplegar (`Q4_K_M` de 7,63 GB y `Q8_0` de 12,67 GB), además de un proyector multimodal `mmproj-BF16.gguf` de 175 MB para visión y audio.

Su relevancia radica en que mejora la tasa de resolución de tareas de ingeniería fuera de dominio en SWE-bench Pro de un 12,50 % a un 22,50 % (1,80×) reduciendo el consumo de tokens entre un 16 % y un 48 %, sin degradar el razonamiento general en AIME 2026 o MMLU-Pro. El modelo está publicado bajo licencia Apache 2.0 y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con adaptación LoRA sobre Gemma 4 12B Unified |
| Parametros totales | No disponible (el modelo base es de 12B; el adaptador LoRA ocupa 557 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (7,63 GB) y `Q8_0` (12,67 GB); adaptador LoRA en precisión original; evaluación en FP8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | Safetensors (PEFT LoRA), GGUF (`Q4_K_M`, `Q8_0`, `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal de 12B parámetros con capacidad de procesar imagen y texto. Sobre él se aplica un adaptador LoRA con rango 32 y alpha 64, entrenado mediante GRPO asíncrono (async-grpo) con la librería TRL. El entrenamiento se realiza en entornos de ejecución reales (contenedores) a través del framework Harbor y OpenEnv, usando los datasets `harness-hub/scale800-harbor` y `harness-hub/termgrade-train-harbor`, orientados a tareas de agente de software y terminal.

La innovación principal es el ajuste por refuerzo en entornos ejecutables reales, que enseña al modelo a razonar de forma más concisa y a usar menos llamadas a herramientas sin perder capacidad de razonamiento general. Según la model card, el estilo de razonamiento conciso se transfiere al modo de etiquetas think, mejorando AIME 2026 con presupuesto de 16k en +11,67 pp y MMLU-Pro con 4k en +5,00 pp. El adaptador se entrenó en Colab G4 con Gemini 4 Neon según las insignias de la model card.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento matemático y de propósito general (evaluado en AIME 2026 y MMLU-Pro).
- Agentes de programación y uso de terminal en entornos contenerizados.
- Soporte de tool calling y uso de herramientas (verificado con Hermes Agent).
- Razonamiento multi-paso con modo de etiquetas think y presupuestos de tokens ajustables.
- Capacidades multilingües limitadas a inglés y chino.
- Procesamiento de visión y audio mediante el proyector `mmproj-BF16.gguf`.
- Compatible con despliegue en vLLM (LoRA), llama.cpp y LM Studio.

## Casos de uso

- Agente de corrección de bugs en repositorios reales: el modelo puede operar en contenedores con ejecución de código y comandos de terminal, resolviendo tareas de SWE-bench Pro con una tasa de éxito del 22,5 % y un 37,7 % menos de tokens en tareas compartidas, lo que lo hace adecuado para pipelines de CI/CD de reparación automática.
- Automatización de tareas de terminal: con Terminal-Bench 2.1 reduce el tiempo de pared mediano un 15,5 %, útil para agentes que ejecutan comandos y verifican resultados en entornos de shell.
- Asistente de programación con tool calling: integrable en Hermes Agent para invocar herramientas, editar archivos y ejecutar pruebas dentro de un bucle agéntico.
- Razonamiento matemático con presupuesto de tokens ajustado: en AIME 2026 con 16k de presupuesto alcanza 67,5 % (frente a 55,8 % del base), adecuado para entornos con límite de cómputo.
- Evaluación y clasificación de código en múltiples lenguajes: el adaptador mejora tareas en TypeScript, Node.js y Python, útil para análisis estático asistido o revisión de código.
- Despliegue local en hardware de consumo: los GGUF `Q4_K_M` (7,63 GB) y `Q8_0` (12,67 GB) permiten ejecución en llama.cpp y LM Studio con el proyector multimodal incluido.
- Servicio de inferencia con LoRA dinámico: el adaptador PEFT (557 MB) se puede cargar en vLLM sobre el modelo base para servir múltiples adaptadores sin duplicar pesos.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Base FP8 | Hermes-Adapted FP8 | Delta | Eficiencia |
|---|---|---|---|---|---|
| SWE-bench Pro | 40 tareas, 11 repos, step_limit=50 | 12,50 % | 22,50 % | +10,00 pp (1,80×) | Tokens totales -16,0 %; compartidos -37,7 % |
| Scale800 Held-Out | 40 tareas | 22,50 % | 27,50 % | +5,00 pp | Tokens compartidos -48,1 %; herramientas -35,3 % |
| Terminal-Bench 2.1 | 87 tareas emparejadas | 16,09 % | 14,94 % | -1,15 pp (p=1,0) | Tiempo de pared mediano -15,5 % |
| AIME 2026 (48k) | 30×4=120, thinking, temp=1,0 | 83,33 % | 84,17 % | +0,84 pp | Tokens medianos -9,7 % |
| AIME 2026 (16k) | 30×4=120, tope 16.384 | 55,83 % | 67,50 % | +11,67 pp | — |
| MMLU-Pro (4k) | tope 4k | 51,0 % | 56,0 % | +5,00 pp | — |
| MMLU-Pro (32k) | tope 32k | 77,29 % | 77,86 % | +0,57 pp | — |

La evaluación se realizó en FP8 (`--quantization fp8 --kv-cache-dtype fp8_e4m3`) en vLLM, con el base reproduciendo los valores oficiales BF16 de Google DeepMind (MMLU-Pro 77,29 % frente a 77,2 % oficial; LiveCodeBench v6 71,43 % frente a 72,0 %).

## Requisitos de hardware

- VRAM estimada: los GGUF `Q4_K_M` (7,63 GB) y `Q8_0` (12,67 GB) indican un consumo aproximado de 8-9 GB y 13-14 GB respectivamente, incluyendo overhead de contexto y el proyector multimodal de 175 MB.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en RTX 4090 (24 GB) en `Q8_0` y en GPUs de 12 GB en `Q4_K_M`; para el modelo base en BF16 se requerirían GPUs de 24 GB o superiores (A100, H100).
- Cabe en GPU de consumo: sí, en `Q4_K_M` en GPUs de 12 GB o más; en `Q8_0` en GPUs de 16 GB o más.
- Opciones de despliegue: vLLM con LoRA, llama.cpp, LM Studio y Hermes Agent (verificado end-to-end).
- Latencia y throughput: no disponibles de forma directa; el modelo reduce tokens y tiempo de pared (hasta -48,1 % en tokens compartidos y -15,5 % en tiempo de pared mediano en Terminal-Bench).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-it-hermes-adapted | 12B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (PEFT + GGUF) | Adaptado para agentes de programación; 22,5 % en SWE-bench Pro |
| google/gemma-4-12B-it (base) | 12B | No disponible | Gemma 4 | Hugging Face | Base multimodal; 12,5 % en SWE-bench Pro, 83,33 % en AIME 2026 (48k) |
| Alternativas de agentes de código de 12B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en inglés y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: no cuantificado en la model card; como modelo de 12B, puede generar código o comandos incorrectos en entornos reales.
- Limitaciones de contexto: la longitud de contexto no está especificada; los benchmarks usan presupuestos de hasta 48k tokens en razonamiento.
- Restricciones de licencia: Apache 2.0, pero con enlace a la licencia de Gemma 4, que puede imponer condiciones adicionales al uso del modelo base.
- Caveats para producción: la evaluación se realizó en FP8 y con harness específico (Hermes Agent); el rendimiento puede variar en otros entornos. Terminal-Bench 2.1 muestra una ligera caída (-1,15 pp, no significativa con p=1,0). El adaptador LoRA requiere cargar el modelo base para servir en vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Sawata97/Gemma-4-12B-it-hermes-adapted
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Notas de entrenamiento: `TRAINING_NOTES.md` (referenciado en la model card del repositorio)
