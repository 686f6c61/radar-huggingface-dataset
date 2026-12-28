# Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx

## Resumen
Qwen3-Coder-30B-A3B-Instruct-nbx es una conversión/optimización del modelo Qwen3-Coder-30B-A3B-Instruct publicado por el proyecto Neurobrix, orientada a inferencia local mediante su runtime basado en Triton. El modelo base es un transformer de tipo Mixture-of-Experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, diseñado específicamente para tareas de generación de código, razonamiento y ejecución de agentes.

La versión nbx se distribuye en la librería `neurobrix` y emplea kernels Triton para acelerar la inferencia en entornos locales. Se trata de un repositorio grande (61,2 GB) con acceso restringido (gated) en Hugging Face, lo que obliga a aceptar las condiciones de uso antes de descargarlo. Resulta relevante para desarrolladores que quieran ejecutar un modelo de código de 30B MoE en hardware propio sin depender de servicios en la nube.

Dado que la información disponible sobre la ficha de Hugging Face es limitada, varios campos (idiomas, benchmarks, formato exacto de pesos) no están confirmados y se indican como "no disponible".

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según el modelo base Qwen3-Coder-30B-A3B-Instruct |
| Parámetros totales | 30.000 millones (30B) |
| Parámetros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería `neurobrix`, repo de 61,2 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Qwen3-Coder-30B-A3B-Instruct: un transformer con capas MoE y enrutamiento disperso, con 30B parámetros totales y ~3B activos por token. Esta configuración permite mantener la calidad de un modelo de 30B con el coste computacional de inferencia de un modelo de ~3B.

La variante nbx introduce kernels Triton del proyecto Neurobrix para acelerar operaciones en inferencia local. No se dispone de información detallada sobre el proceso de entrenamiento, dataset, uso de RLHF/DPO o innovaciones adicionales más allá del empaquetado y la capa de ejecución propia.

## Capacidades
- Generación de texto y código fuente en múltiples lenguajes de programación (heredado del modelo base Qwen3-Coder).
- Razonamiento multi-paso y resolución de problemas de programación.
- Ejecución de agentes y tool calling, según las capacidades del modelo base Qwen3-Coder-Instruct.
- Capacidades de matemáticas y razonamiento lógico aplicadas al código.
- Inferencia local acelerada con Triton mediante la librería `neurobrix`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo pensamiento (etiquetas think): no confirmado para esta variante, aunque el modelo base Qwen3-Coder suele soportarlo.

## Casos de uso
- Autocompletado de código en el editor local: el modelo puede integrarse vía API local o plugin de IDE, aprovechando que solo activa ~3B parámetros por token para mantener latencias razonables en GPU de consumo.
- Asistente de programación en equipo con privacidad: al ejecutarse localmente con el runtime Neurobrix, el código sensible no sale de la infraestructura del equipo.
- Generación de tests unitarios y documentación técnica: el modelo produce tests y docstrings a partir de fragmentos de código, reduciendo trabajo manual en pipelines de CI.
- Refactorización asistida y migración entre lenguajes: utiliza el modelo para transformar código entre versiones o lenguajes y revisar el resultado antes de aplicar el cambio.
- Agentes de desarrollo con tool calling: enlaza el modelo con herramientas (git, ficheros, terminal) para tareas de corrección de bugs o scaffolding de proyectos.
- Educación y prototipado: entorno local para experimentar con un modelo MoE de 30B sin costes de API en cursos, workshops o pruebas de concepto.
- Generación de consultas SQL y scripts de análisis: el modelo base Qwen3-Coder está orientado a tareas de código, por lo que puede generar y explicar consultas sobre esquemas dados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No se dispone de resultados específicos de esta variante (nbx) ni comparaciones directas con el modelo base original en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: al ser un MoE de 30B totales con ~3B activos, los pesos requieren almacenamiento de los 30B totales. En cuantización de 16-bit (bf16) se estiman ~60 GB de VRAM; en 8-bit ~30 GB; en 4-bit ~15-16 GB. Los valores dependen del formato de cuantización admitido por el runtime Neurobrix (no confirmado).
- GPU recomendadas: para bf16 completo, A100 80GB o H100 80GB. Para cuantizaciones más agresivas, GPUs de 24 GB (RTX 4090, L40S, A6000) son suficientes.
- GPU de consumo: cabe en RTX 4090 (24 GB) si la cuantización disponible es 4-bit o 8-bit; en GPUs de 12 GB no es viable con el tamaño total del modelo.
- Despliegue: runtime `neurobrix` con kernels Triton y librería del mismo nombre. No se ha confirmado soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx | 30B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Gated en HF, librería `neurobrix` |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B totales / ~3B activos (MoE) | no disponible | Apache 2.0 (según model card del base) | Público en HF |
| Qwen/Qwen3-Coder-480B-A35B-Instruct | 480B totales / 35B activos (MoE) | no disponible | Apache 2.0 (según model card del base) | Público en HF |
| Qwen2.5-Coder-32B-Instruct | 32B densos | 128K tokens (según documentación de Qwen) | Apache 2.0 | Público en HF |

La variante nbx se diferencia del modelo base principalmente por el runtime Triton y el empaquetado, no por cambios en arquitectura o tamaño.

## Limitaciones y advertencias
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga.
- Dependencia de la librería `neurobrix`: no se ha confirmado compatibilidad con ecosistemas estándar (llama.cpp, vLLM, Ollama, TGI), lo que puede complicar la integración en producción.
- El repo pesa 61,2 GB; el almacenamiento y el tiempo de descarga son considerables.
- Riesgo de alucinación de APIs y código, inherente a modelos de lenguage; se recomienda validar el código generado con tests.
- Sesgos del modelo base no evaluados en esta variante.
- Idiomas y calidad multilingüe no documentados en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, las condiciones adicionales de la descarga gated deben revisarse antes de producción.
- No hay resultados de benchmarks publicados para esta variante, por lo que el impacto del runtime Neurobrix en calidad y rendimiento es desconocido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
