# OpenferenceLabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicado por Openference Labs, la división de investigación de Openference. El modelo base lo desarrolla el equipo Qwen (Alibaba). Se trata de una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, aunque las métricas reales del repositorio de safetensors reportan 446.571.248 parámetros, dato que no coincide con el nombre del modelo y que conviene tratar con cautela.

El repositorio incluye cuantizaciones del modelo principal, además de un proyector de visión (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,9 GB) y una cabeza draft MTP (`mtp-Qwen4-35B-A3B-BF16.gguf`, 3,8 GB) para decodificación especulativa. Esto sugiere que el modelo base es multimodal y soporta modos de razonamiento extendido.

Es relevante ahora porque ofrece pesos Apache-2.0 listos para `llama.cpp` con soporte de visión y decodificación especulativa, lo que facilita su despliegue en infraestructura propia. No obstante, el autor advierte explícitamente que es una "quick release" sin benchmarks medidos: solo se ha verificado que cada fichero carga y responde a dos preguntas triviales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer; multimodal con proyector de visión y cabeza MTP |
| Parámetros totales | 35B según denominación; 446.571.248 según safetensors del repo (dato inconsistente) |
| Parámetros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (BF16, Q4_K_M y otras variantes con `--imatrix`) |
| Idiomas soportados | no disponible (la calibración incluye prosa en inglés, chino y código Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B de parámetros totales y 3B activos, lo que reduce el coste computacional por token manteniendo capacidad. El repositorio añade dos artefactos auxiliares: un proyector de visión en BF16 para entrada de imágenes y una cabeza MTP (Multi-Token Prediction) en BF16 que actúa como draft head para decodificación especulativa dentro de `llama.cpp`.

Las cuantizaciones se generaron con `convert_hf_to_gguf.py --outtype bf16` y `llama-quantize --imatrix` a partir del commit `d8c5a344f5c0` de `llama.cpp`. La matriz de importancia se calculó sobre un corpus de calibración compuesto por wikitext-2, código de la librería estándar de Python, prompts de usuario inocuos, prosa en chino y párrafos breves de seguridad defensiva. No se usaron conjuntos de evaluación (AdvBench, JailbreakBench, XSTest, MMLU) en la calibración. No hay información sobre el entrenamiento del modelo base (tokens, RLHF/DPO, composición del dataset) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento configurable mediante `reasoning_effort` (incluye la opción `off`).
- Procesamiento de imágenes mediante el proyector de visión (`--mmproj`).
- Decodificación especulativa mediante la cabeza MTP opcional.
- Soporte de plantilla de chat Jinja (`--jinja`), lo que habilita tool calling y formateo estructurado en `llama-server`.
- Capacidades multilingües: no confirmadas explícitamente, aunque la calibración incluye prosa en chino e inglés.
- Ejecución local en `llama.cpp` con offload completo a GPU (`-ngl 99`).

## Casos de uso

- Inferencia local en estación de trabajo: cargar el GGUF Q4_K_M en `llama-server` con `-ngl 99` para disponer de un MoE de 35B en hardware de gama alta sin depender de API externa.
- Asistente con entrada de imagen: usar el proyector `mmproj` para tareas de descripción, OCR o respuesta a preguntas sobre capturas, diagramas o documentos escaneados.
- Generación de código asistida: combinar el soporte de plantilla Jinja con tool calling para integrar el modelo en editores o pipelines de CI/CD con verificación de sintaxis.
- Razonamiento multi-paso con control de coste: activar o desactivar el modo de pensamiento según la tarea para equilibrar latencia y calidad en flujos de agentes.
- Despliegue en servidor propio con decodificación especulativa: añadir la cabeza MTP para aumentar el throughput en cargas de generación larga.
- Prototipado de investigación: al ser Apache-2.0 y pesos abiertos, sirve para experimentar con cuantización, calibración de imatrix o evaluación de robustez sin restricciones de uso comercial.
- Sustitución de API cerrada en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen de la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la perplejidad, la divergencia KL, la precisión en tareas y la velocidad no se han medido, y que la única comprobación realizada es que cada fichero carga y responde a dos preguntas triviales (`17 * 23` y una explicación de dos frases sobre un hash map).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 35B en Q4_K_M suele ocupar del orden de 20-22 GB, pero este dato no está confirmado por el autor y debe validarse con el tamaño real de los ficheros del repo (4,7 GB totales, lo que sugiere que las cuantizaciones publicadas son más pequeñas de lo esperado o que el repo no incluye todos los quants).
- GPU recomendadas: no disponible. Por tamaño del repo, cabría en GPUs consumer con 24 GB de VRAM (RTX 3090, RTX 4090) si el quant Q4_K_M se ajusta a ese presupuesto, pero no hay confirmación.
- Despliegue: `llama.cpp` (build con soporte Qwen4, commit `d8c5a344f5c0` o posterior) mediante `llama-server`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Repositorio en estado "quick release": sin benchmarks, sin medición de perplejidad ni de velocidad. No apto para decisiones de producción basadas en calidad sin evaluación propia.
- Inconsistencia en el recuento de parámetros: el nombre indica 35B pero los safetensors reportan 446.571.248 parámetros. Verificar antes de asumir capacidades.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación de robustez publicada.
- Idiomas soportados no documentados; el multilingüismo no está garantizado más allá de lo observado en la calibración.
- Longitud de contexto no documentada.
- Requiere una build específica de `llama.cpp` con soporte Qwen4; versiones anteriores pueden fallar al cargar.
- La cabeza MTP y el proyector de visión son ficheros separados; sin ellos se pierden visión y decodificación especulativa.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.
- No se han publicado evaluaciones de sesgo ni de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Openference Labs (metodología): https://labs.openference.com
- Benchmark de Openference: https://benchmark.openference.com
- Código de build y evaluación: https://github.com/openferencelabs/ofl-uncensored-recipes
- Acceso alojado: https://openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
