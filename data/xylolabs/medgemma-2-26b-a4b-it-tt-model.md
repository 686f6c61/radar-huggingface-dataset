# Xylolabs/medgemma-2-26B-A4B-it-tt-model

## Resumen

`medgemma-2-26B-A4B-it-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo médico `google/medgemma-2-26B-A4B-it` sobre hardware Tenstorrent Blackhole, concretamente una chip P150, mediante los repositorios `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`. No es un modelo nuevo: es un artefacto de inferencia que empaqueta scripts de instalación, servidor HTTP compatible con OpenAI y referencias a pesos cuantizados en bfp4/bfp8 alojados en `Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix`.

El modelo base es un Mixture-of-Experts (MoE) de la familia Gemma 4 orientado a dominio médico, con 26B parámetros totales y aproximadamente 4B activos por token (de ahí el sufijo A4B), en variante instruct. La relevancia de este bundle es que demuestra inferencia de un MoE médico de 26B en aceleradores Tenstorrent de consumo/edge (TT-QuietBox 2) con cuantización de bloque bfp4, alcanzando unos 89,7 tokens/s de generación en batch 1 con un consumo de 59,5 W.

El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc., y está pensado para investigación y desarrollo, no como herramienta de diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Gemma 4 / MedGemma 2), según tags `gemma4`, `moe` |
| Parametros totales | 26B |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | bfp4 (perfil principal) y bfp8 (variante); cuantización de bloque GPTQ sobre formato BFP de Tenstorrent |
| Idiomas soportados | no disponible |
| Licencia | `health-ai-developer-foundations` (pesos); scripts y servidor del bundle: Apache-2.0 |
| Formato de pesos | Pesos específicos de Tenstorrent Tensix (referenciados en `Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix`, revisión `0b20f28b1d82`); no se indica safetensors ni GGUF en la información disponible |

## Arquitectura y entrenamiento

El modelo base `google/medgemma-2-26B-A4B-it` es un transformer con arquitectura Mixture-of-Experts de la familia Gemma 4, con 26B parámetros totales y aproximadamente 4B activos por token, ajustado para dominio médico y en variante instruct. Los detalles concretos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

El bundle de Xylolabs no modifica el modelo, sino que lo adapta para ejecutarse en hardware Tenstorrent Blackhole mediante `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels`. La innovación técnica principal es la cuantización bfp4 de bloque (GPTQ sobre formato BFP nativo de Tensix), que reduce el peso en memoria lo suficiente para caber en una única chip Blackhole P150, con un servidor HTTP compatible con OpenAI y compilación de kernels TT-NN por longitud de prompt en el primer arranque.

## Capacidades

- Generación de texto en dominio médico (el modelo base está ajustado para tareas clínicas y biomédicas).
- Razonamiento y respuesta a preguntas de tipo instruct (variante `-it`).
- Soporte de tool calling / function calling, verificado por el comando `tt-model check --tools` del quickstart.
- Servidor HTTP compatible con la API de OpenAI, lo que facilita integración con clientes y frameworks existentes.
- Ejecución en chip Tenstorrent Blackhole P150 con cuantización bfp4 o bfp8.
- Capacidades multimodales del modelo base: no activas en este bundle (servicio solo texto; la entrada de imagen no está habilitada en Blackhole).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en IA médica sobre hardware alternativo: el bundle permite evaluar un MoE médico de 26B en aceleradores Tenstorrent sin GPU NVIDIA, útil para laboratorios que estudian eficiencia energética (59,5 W medidos en bfp4) y portabilidad de modelos clínicos.
- Asistente de documentación clínica en entornos de I+D: con 4.352 tokens de contexto y tool calling, el modelo puede resumir notas clínicas sintéticas o generar borradores estructurados en pipelines de investigación, siempre fuera de producción clínica.
- Evaluación comparativa de cuantización bfp4 frente a bfp8: el bundle publica perfiles de rendimiento para ambas variantes (89,74 vs 68,58 tokens/s), lo que permite medir el impacto de la cuantización en calidad y latencia.
- Prototipado de agentes médicos de un solo usuario: el servidor OpenAI-compatible con `max_num_seqs: 1` encaja en demos interactivas y pruebas de concepto de razonamiento multi-paso con herramientas.
- Integración en pipelines de CI/CD para verificación de despliegues: los comandos `tt-model pull`, `serve`, `check` y `stop` permiten automatizar pruebas de humo del modelo en hardware Blackhole.
- Benchmarking de infraestructura Tenstorrent: los datos de TTFT (204,3 ms), throughput de prefill (2.506,6 tokens/s) y consumo energético (0,648 J/token en bfp4) sirven para dimensionar despliegues en TT-QuietBox 2.
- Educación y formación en inferencia de MoE: el bundle expone de forma reproducible cómo se sirve un MoE de 26B con 4B activos en un acelerador de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El bundle sí publica métricas de rendimiento de inferencia en hardware Blackhole P150 (TT-QuietBox 2, límite de 125 W TDP, batch 1, decodificación trazada sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 bfp4 | 512 | 128 | 1 | 204,3 | 2.506,6 | 89,74 | 59,5 | 0,648 | tg512: 91,81; d4096: 85,73 |
| p150 bfp8 | 512 | 128 | 1 | 247,6 | 2.067,9 | 68,58 | 62,2 | 0,894 | tg512: 69,58; d4096: 65,88 |

## Requisitos de hardware

- Hardware obligatorio: una chip Tenstorrent Blackhole (P150; las métricas se midieron en una p300c dentro de TT-QuietBox 2 con límite de 125 W TDP).
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager` (`tt-model`); SFPI 7.96.0 se aprovisiona automáticamente en el venv del bundle si es necesario.
- VRAM: no aplica en el sentido de GPU NVIDIA; los pesos bfp4 de un MoE de 26B se cargan en la memoria de la chip Blackhole. El tamaño exacto en memoria no está disponible en la información proporcionada.
- GPU recomendadas: no aplica; este bundle está específicamente construido para Tenstorrent Blackhole, no para A100, H100 ni RTX 4090.
- Cabe en hardware de consumo/edge: sí, en una única chip Blackhole P150 dentro de un TT-QuietBox 2.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` (servidor HTTP compatible con OpenAI en el puerto 20000), con `tensix-runner` y `tensix-kernels`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle (el tag `vllm` aparece en los metadatos, pero el quickstart usa `tt-model`).
- Latencia y throughput estimados: TTFT de 204,3 ms y 89,74 tokens/s de generación en bfp4 (ISL 512, OSL 128, batch 1); 247,6 ms y 68,58 tokens/s en bfp8. Prefill de 2.506,6 tokens/s en bfp4.
- Nota operativa: el primer arranque compila kernels TT-NN por longitud de prompt y construye cachés, por lo que la primera latencia es mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-tt-model (este bundle) | 26B totales / ~4B activos | 4.352 tokens (bundle) | 89,74 tok/s en Blackhole P150 bfp4 | health-ai-developer-foundations (pesos) + Apache-2.0 (scripts) | Hugging Face, requiere hardware Tenstorrent Blackhole |
| google/medgemma-2-26B-A4B-it (modelo base) | 26B totales / ~4B activos | no disponible | no disponible | health-ai-developer-foundations | Hugging Face, orientado a GPU |
| Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix (pesos) | 26B totales / ~4B activos | no disponible | no disponible | health-ai-developer-foundations | Hugging Face, pesos para Tensix |

No se dispone en la información proporcionada de benchmarks ni especificaciones de otros modelos médicos comparables (por ejemplo, de la familia MedGemma previa o alternativas de otros proveedores), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Servicio solo texto: la entrada de imagen del modelo base no está activa en Blackhole en este bundle.
- Uso previsto de investigación y desarrollo; no es una herramienta de diagnóstico clínico. Cualquier uso clínico queda sujeto a los términos de Health AI Developer Foundations.
- Servicio de un solo usuario (`max_num_seqs: 1`) con contexto por defecto de 4.352 tokens; no apto para cargas concurrentes ni para contextos largos sin reconfiguración.
- El primer arranque compila kernels TT-NN por longitud de prompt y construye cachés, lo que añade latencia inicial.
- Requiere Linux x86_64, una chip Tenstorrent Blackhole y TT-KMD >= 2.11; no es desplegable en GPU NVIDIA ni en CPU.
- Licencia de pesos restrictiva (`health-ai-developer-foundations`): revisar los términos antes de cualquier uso comercial o clínico.
- Riesgo de alucinación inherente a modelos de lenguaje en dominio médico; no se han publicado evaluaciones de calidad en la información disponible.
- Sesgos conocidos e idiomas soportados: no disponibles en la información proporcionada.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Pesos Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
