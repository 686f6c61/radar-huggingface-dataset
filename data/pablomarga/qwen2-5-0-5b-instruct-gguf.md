# PabloMarGa/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario PabloMarGa (Pablo Martínez Gallardo) como trabajo de clase de 2º de DAM en Fundamentos de IA Generativa. El modelo base es Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Alibaba Cloud (equipo Qwen), un transformer decoder-only de 494 millones de parámetros diseñado para instrucciones conversacionales en inglés y chino, con soporte adicional para otros idiomas.

El propósito de este repositorio es ofrecer una versión empaquetada en formato GGUF para su uso con llama.cpp y LM Studio, facilitando la ejecución local del modelo en hardware modesto. La cuantización disponible es F16 (948,10 MB), sin versiones de menor precisión como Q4_K_M o Q8_0.

La relevancia de este tipo de repositorios radica en que permiten ejecutar modelos de lenguaje en equipos de consumo sin necesidad de GPU de datacenter, aunque en este caso el conjunto de cuantizaciones es limitado (solo F16) y el modelo base tiene capacidades reducidas por su tamaño (0,5B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16 (unica version publicada) |
| Idiomas soportados | es, en (etiquetas del repo); el modelo base soporta principalmente en y zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de 494 millones de parámetros, perteneciente a la familia Qwen2.5 de Alibaba Cloud. No es un modelo MoE ni híbrido SSM. El entrenamiento del modelo base incluye ajuste fino supervisado (SFT) y optimización con preferencias (DPO/RLHF según la documentación de Qwen), aunque la información proporcionada no detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

Este repositorio concreto no ha realizado entrenamiento adicional: es una conversión de pesos safetensors (BF16) a GGUF F16 mediante `convert_hf_to_gguf.py` de llama.cpp. No se documenta la versión exacta del commit de llama.cpp utilizada (el campo aparece como literal `<git rev-parse --short HEAD>`). Las herramientas empleadas fueron Python 3.14.7 y LM Studio 0.4.28.

## Capacidades

- Generación de texto conversacional en inglés y español (según etiquetas del repo).
- Razonamiento básico y respuesta a instrucciones.
- Generación de código y matemáticas a nivel básico (limitado por el tamaño de 0,5B).
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües limitadas a las etiquetas es y en; el modelo base Qwen2.5 soporta principalmente inglés y chino.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en este modelo.

## Casos de uso

- Pruebas educativas de cuantización: el repositorio está pensado como ejercicio de clase para aprender a convertir modelos Hugging Face a GGUF con llama.cpp; útil en contextos docentes de IA generativa.
- Ejecución local en portátil con GPU de consumo: con 948 MB en F16 y 921,6 MB de RAM ocupada, cabe en equipos con RTX 3050 o similar, permitiendo experimentar con LLMs sin conexión.
- Prototipado rápido de chatbots simples: el modelo puede gestionar conversaciones de una o pocas vueltas para demos internas o pruebas de concepto, aunque su calidad será limitada.
- Validación de pipelines de inferencia: sirve para verificar la integración de llama.cpp o LM Studio con modelos pequeños antes de escalar a modelos mayores.
- Generación de texto corto en español: tareas como resúmenes breves, respuestas a preguntas simples o clasificación básica, siempre con revisión humana.
- Benchmarking de hardware: el autor documenta 65,68 tokens/s medios en RTX 3050 con 16 GB de RAM, útil como referencia para comparar rendimiento de otras configuraciones.

## Benchmarks y rendimiento

El autor publica una validación propia con una batería de 3 preguntas (`validar_modelo.py`) ejecutada en LM Studio 0.4.28 con temperatura 0:

| Version | Tamano en disco | RAM ocupada | Tokens/s medios | Aciertos |
|---|---|---|---|---|
| F16 | 948,10 MB | 921,6 MB | 65,68 | 3/3 |

Equipo de prueba: Intel Core i7 12th Gen, NVIDIA GeForce RTX 3050, 16 GB RAM, Windows 11. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en F16 (948,10 MB de pesos); en cuantizaciones menores (no publicadas) sería inferior.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor validó con NVIDIA GeForce RTX 3050.
- Cabe en GPU de consumo: sí, en RTX 3050, GTX 1650 o superiores; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, LM Studio (validado por el autor), Ollama (compatible con GGUF), y potencialmente vLLM o TGI si se convierte a otro formato.
- Latencia y throughput estimados: 65,68 tokens/s medios en el equipo de prueba del autor (RTX 3050, 16 GB RAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (GGUF, este repo) | 494 M | no disponible | Apache 2.0 | GGUF F16 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (original) | 494 M | no disponible | Apache 2.0 | safetensors | Hugging Face |
| SmolLM2-360M-Instruct | ~360 M | no disponible | Apache 2.0 | safetensors/GGUF | Hugging Face |
| Llama-3.2-1B-Instruct | ~1,2 B | no disponible | Llama 3.2 Community License | safetensors/GGUF | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; el modelo base Qwen2.5 puede presentar sesgos propios de sus datos de entrenamiento.
- Riesgo de alucinación: alto en modelos de 0,5B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en este repo; el modelo base está optimizado para inglés y chino, por lo que el rendimiento en español puede ser inferior al esperado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen2.5-0.5B-Instruct.
- Caveats para producción: solo se publica cuantización F16 (no hay Q4/Q8), lo que limita el ahorro de memoria; el repositorio es un trabajo de clase sin mantenimiento garantizado; la versión de llama.cpp usada no está documentada; el pipeline no está definido en los metadatos del Hub.
- El modelo tiene solo 494 M de parámetros, por lo que no es adecuado para tareas que requieran razonamiento avanzado, generación de código complejo o contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PabloMarGa/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (herramienta de conversión y cuantización): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
