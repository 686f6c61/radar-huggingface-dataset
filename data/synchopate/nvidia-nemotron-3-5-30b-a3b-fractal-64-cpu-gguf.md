# Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF

## Resumen

NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF es una cuantización GGUF del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por el usuario Synchopate. Se trata de una variante orientada a inferencia en CPU con un tipo de tensor propietario denominado FRACTAL_64 (identificador GGML_TYPE_FRACTAL_64 = 44), que reduce los pesos a 3,75 bits por peso (bpw) en los 46 tensores MoE enrutados, manteniendo el resto de la arquitectura intacta.

El modelo base emplea una arquitectura híbrida Mamba-2 + MoE con 52 bloques (23 bloques SSM Mamba-2, 23 bloques MoE dispersos y 6 bloques de atención GQA-2), con 31,58 mil millones de parámetros totales y aproximadamente 3,5 mil millones activos por token. El checkpoint cuantizado ocupa 14,36 GiB en disco y está pensado para hosts con 16-24 GB de RAM en CPU, con soporte de contexto de hasta 256K tokens (con requisitos adicionales de memoria).

La relevancia de esta ficha radica en que el modelo no es ejecutable en llama.cpp estándar, Ollama ni LM Studio: requiere el runtime llama-modchip v4.2.0 o superior, lo que condiciona por completo su despliegue en producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 SSM + MoE disperso + atención GQA-2 (52 bloques: 23 Mamba-2, 23 MoE, 6 GQA-2) |
| Parámetros totales | 31.577.940.288 (31,58B) |
| Parámetros activos | ~3,5B por token (Top-6 enrutado, sin podar) |
| Longitud de contexto | Hasta 256K tokens (32K medido en ~15,8-16,1 GiB de RAM; contextos mayores requieren más RAM) |
| Tipos de cuantizacion | GGML_TYPE_FRACTAL_64 = 44 (3,75 bpw en los 46 tensores MoE enrutados); 0 tensores Q2_0 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (14,36 GiB / 15,42 GB, SHA256 3a3a09eac29b5906397ca6a93d2ff0f566fca0bdd365294d067aeb5d0ebf4a1b) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina capas de espacio de estados Mamba-2 con capas de mezcla de expertos dispersa (MoE) y un pequeño número de capas de atención con query grouping (GQA-2). El checkpoint cuantizado conserva los 52 bloques del modelo original sin poda: 23 bloques Mamba-2, 23 bloques MoE y 6 bloques GQA-2. La cuantización Fractal-64 aplica una codificación jerárquica no lineal de dos niveles en bloques de 64 elementos, alcanzando 3,75 bpw en los tensores MoE enrutados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card del cuantizador no detalla el proceso de entrenamiento del modelo original. La innovación técnica destacable de esta ficha es el tipo de tensor propietario FRACTAL_64 (enum 44), que requiere el runtime llama-modchip para su decodificación, junto con soporte de decodificación especulativa y optimizaciones para AVX-512, AVX2, ARM64 NEON y Metal en Apple Silicon (M1-M5).

## Capacidades

- Generación de texto conversacional con plantilla Jinja y modo de razonamiento activado por defecto (etiquetas think), configurable mediante chat_template_kwargs o --reasoning-budget 0.
- Razonamiento multi-paso con presupuesto de tokens configurable (se recomienda max_tokens >= 4096 cuando el modo think está activo).
- Generación de código y tareas de programación, con integración mencionada para Claude Code.
- Inferencia en CPU pura con aceleración AVX-512, AVX2 y ARM64 NEON, además de shaders Metal para Apple Silicon.
- Decodificación especulativa (speculative decoding) integrada en el runtime llama-modchip.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo cabe en hosts con 16-24 GB de RAM y puede ejecutarse en CPU pura con AVX-512 o AVX2, lo que lo hace adecuado para estaciones de trabajo sin acelerador gráfico dedicado. En un AMD Threadripper PRO 7985WX se midieron 73,84 tok/s en prosa y 111,62 tok/s en modo warm.
- Despliegue en Apple Silicon: con llama-modchip v4.2.0 y los shaders Metal FRACTAL_64, el modelo alcanza 72,47 tok/s en M4 Max, 78,60 tok/s en M3 Max y 57,65 tok/s en M1 Max, lo que permite usarlo en portátiles Mac con 16 GB o más de memoria unificada.
- Asistente de programación integrado en Claude Code: la model card menciona explícitamente la integración con Claude Code, y el modelo puede generar código y razonamiento multi-paso con el modo think activado.
- Servidores ARM64 de bajo coste: en AWS Graviton3 m7g.2xlarge (8 vCPU, 31 GB DDR5) se midieron 41,05 tok/s en C++20 y 44,97 tok/s, lo que lo hace viable para despliegues en instancias ARM sin GPU.
- Procesamiento de contexto largo: con hasta 256K tokens de contexto (requiriendo RAM adicional), el modelo puede emplearse en tareas de resumen de documentos extensos, análisis de repositorios de código o conversaciones multi-turno con historial largo.
- Evaluación de razonamiento con presupuesto controlado: el modo think con --reasoning-budget 0 permite alternar entre respuestas directas en JSON y razonamiento extendido, útil en pipelines que requieren salidas estructuradas o análisis profundo según el caso.
- Investigación sobre cuantización no lineal: el tipo FRACTAL_64 y su comparativa de perplejidad (6,6533 wiki-alt / 7,3610 WikiText-2 frente a 6,9582 en BF16) sirven como referencia para estudiar el impacto de cuantizaciones sub-4-bit en arquitecturas híbridas Mamba-2 + MoE.

## Benchmarks y rendimiento

| Plataforma | Arquitectura | Tokens/s (decodificación) | Configuración |
|---|---|---|---|
| AMD Threadripper PRO 7985WX (64C/128T, DDR5 8 canales) | x86_64 Zen 4 | 73,84 prosa / 80,14 cold / 111,62 warm | CPU pura, -t 32 (4C/CCD), prefill 386,0 tok/s |
| Apple M4 Max | Apple Silicon Metal | 72,47 | Shaders Metal FRACTAL_64 |
| Apple M3 Max | Apple Silicon Metal | 78,60 | Shaders Metal FRACTAL_64 |
| Apple M1 Max | Apple Silicon Metal | 57,65 | Shaders Metal FRACTAL_64 |
| AMD Ryzen 9 9955HX (16C/32T, DDR5 2 canales) | x86_64 Zen 5 | 25,02 (Gate E2E) | CPU pura, Fractal-64 + Stockfish-PVS, 181,5-306,8 pp512 |
| AWS Graviton3 m7g.2xlarge (8 vCPU, 31 GB DDR5) | ARM64 Neoverse-V1 | 41,05 C++20 / 44,97 | CPU pura |

Perplejidad medida por el autor:

| Métrica | Fractal-64 | BF16 |
|---|---|---|
| wiki-alt PPL | 6,6533 | 6,9582 |
| WikiText-2 PPL | 7,3610 | 6,9582 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 14,36 GiB en disco; el autor mide ~15,8 a 16,1 GiB de RAM a 32K de contexto. Hosts de 16-24 GB de RAM en CPU; contextos de hasta 256K requieren RAM adicional.
- GPU recomendadas: el modelo está orientado a CPU y Apple Silicon Metal. No se especifican GPU NVIDIA recomendadas; la model card menciona Windows CUDA/CPU como plataforma soportada por llama-modchip.
- Cabe en GPU consumer: no se indica; el foco es CPU y Metal.
- Opciones de despliegue: exclusivamente llama-modchip v4.2.0 o superior (mínimo v3.1.1). No funciona en llama.cpp estándar, Ollama ni LM Studio. Instalación mediante ./install.sh --preset nemotron-fractal o binarios estáticos con libgomp y GLIBC_2.30.
- Latencia y throughput: ver tabla de benchmarks. Prefill de 386,0 tok/s en Threadripper PRO 7985WX; 181,5-306,8 pp512 en Ryzen 9 9955HX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF (esta ficha) | 31,58B totales / ~3,5B activos | Hasta 256K | 73,84 tok/s (Threadripper), 72,47 tok/s (M4 Max) | OpenMDW-1.1 | Requiere llama-modchip v4.2.0+ |
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF | 31,58B totales / ~3,5B activos | Hasta 256K | No disponible | OpenMDW-1.1 | GGUF estándar, compatible con llama.cpp, Ollama y LM Studio (13,39 GiB) |
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF | 31,58B totales / ~3,5B activos | Hasta 256K | No disponible | OpenMDW-1.1 | Requiere llama-modchip; 13,30 GiB, AVX-512 VBMI |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,58B totales / ~3,5B activos | Hasta 256K | No disponible | OpenMDW-1.1 | Pesos BF16, ~63 GB en disco |

## Limitaciones y advertencias

- Requiere llama-modchip v4.2.0 o superior (mínimo v3.1.1): no es ejecutable en llama.cpp estándar, Ollama, LM Studio ni con backends Metal, CUDA o Vulkan estándar. Para esos entornos debe usarse la variante MaxQ-16GB.
- La cuantización sub-4-bit introduce una degradación de perplejidad frente a BF16 (7,3610 frente a 6,9582 en WikiText-2), lo que puede afectar a tareas sensibles a la precisión.
- El modo de razonamiento (etiquetas think) está activado por defecto en la plantilla Jinja; si se usa max_tokens inferior a 4096 con razonamiento activo, las respuestas pueden truncarse. Es necesario configurar chat_template_kwargs o --reasoning-budget 0 para respuestas directas.
- La licencia OpenMDW-1.1 debe revisarse para términos comerciales; la model card remite a https://openmdw.ai/license/1-1/ sin detallar restricciones.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.
- El contexto de 256K requiere RAM adicional más allá de los 16-24 GB recomendados para 32K.
- El modelo está marcado con inference: false en los metadatos de la model card, lo que indica que no se ha validado la inferencia en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante GGUF estándar: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF
- Variante VQ3-64 CPU-Turbo: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF
- Runtime llama-modchip: https://github.com/synchopate/llama-modchip
- Release v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
- Pull request Metal FRACTAL_64: https://github.com/synchopate/llama-modchip/pull/24
- Issue Metal: https://github.com/synchopate/llama-modchip/issues/16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Variantes Qwen3.8 MaxQ-32GB: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-32GB-GGUF
- Variantes Qwen3.8 MaxQ-64GB: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-GGUF
