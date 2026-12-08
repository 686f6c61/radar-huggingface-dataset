# OrbitLabsCo/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la versión cuantizada en formato GGUF del modelo LFM3-1.7B desarrollado por Liquid AI, pensada para inferencia local tanto en CPU como en GPU mediante llama.cpp y sus derivados (LM Studio, Ollama, Llama.app). El modelo original pertenece a la familia LFM3 de Liquid AI, una tercera generación de modelos de lenguaje compactos orientados a despliegue en dispositivo. Con 1.728.801.600 parámetros totales, se posiciona en el segmento de modelos pequeños con requisitos de hardware modestos.

Este repositorio concreto está publicado por OrbitLabsCo, no por Liquid AI, y actúa como redistribución cuantizada del checkpoint oficial. La relevancia de esta versión radica en que permite ejecutar el modelo en equipos de consumo sin necesidad de infraestructura de GPU dedicada, manteniendo el soporte multilingüe de 16 idiomas del modelo base. La licencia lfm1.0 impone condiciones específicas que conviene revisar antes de un uso comercial.

El modelo está etiquetado como compatible con endpoints y orientado a generación de texto conversacional. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada en esta ficha, ya que la model card remite al repositorio original para los detalles técnicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3 de Liquid AI; detalles en la model card original) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF en varias cuantizaciones (p. ej. Q4_K_M); variante NVFP4 con pesos feed-forward en NVFP4 y resto en Q8_0 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base LFM3-1.7B. La model card de esta versión GGUF remite explícitamente al repositorio original de Liquid AI para consultar la arquitectura y los detalles de uso. Lo que sí se conoce es que se trata de un transformer de 1,7 mil millones de parámetros, y que la familia LFM3 se presenta como una generación de modelos compactos de Liquid AI.

En cuanto al proceso de cuantización, el repositorio incluye conversiones estándar a GGUF derivadas de LiquidAI/LFM3-1.7B, además de un fichero NVFP4 independiente convertido desde LiquidAI/LFM3-1.7B-NVFP4, un checkpoint cuantizado a NVFP4 con NVIDIA Model Optimizer. En ese fichero NVFP4, los pesos de las capas feed-forward conservan la cuantización NVFP4 del checkpoint original y el resto de pesos están en Q8_0; en GPUs NVIDIA Blackwell (serie RTX 50, DGX Spark) las capas NVFP4 se ejecutan sobre tensor cores FP4. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Soporte multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Ajuste de muestreo recomendado para matemáticas y ciencia (temperatura 1.0, top_p 0.95, top_k 20), lo que sugiere capacidades de razonamiento técnico.
- Ejecución local en CPU y GPU mediante llama.cpp, LM Studio, Ollama y Llama.app.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede desplegarse con Ollama o LM Studio en un portátil o equipo de sobremesa para atender conversaciones multi-turno sin enviar datos a la nube, lo que resulta adecuado por su tamaño de 1,7B parámetros y su formato GGUF.
- Procesamiento de texto multilingüe: con soporte para 16 idiomas, sirve para tareas de traducción, resumen o clasificación de documentos en entornos con contenido en varios idiomas (español, francés, alemán, árabe, chino, etc.).
- Prototipado rápido de aplicaciones de IA generativa: al ejecutarse en llama.cpp y ser compatible con endpoints, permite validar pipelines de generación de texto antes de migrar a modelos mayores.
- Generación de texto en dispositivos con recursos limitados: el formato GGUF y las cuantizaciones disponibles (como Q4_K_M) permiten ejecutarlo en hardware de consumo, útil para aplicaciones de escritorio o integraciones on-device.
- Tareas de razonamiento matemático y científico: la model card recomienda parámetros de muestreo específicos para matemáticas y ciencia, lo que lo hace apto para asistentes de resolución de problemas técnicos en entornos educativos o de investigación ligera.
- Despliegue en GPUs NVIDIA Blackwell con la variante NVFP4: los equipos con RTX 50 o DGX Spark pueden aprovechar los tensor cores FP4 para acelerar la inferencia con el fichero NVFP4, útil en escenarios de alto rendimiento por vatio.
- Automatización de atención al cliente en local: para empresas que requieren confidencialidad, el modelo puede gestionar respuestas automatizadas dentro de su infraestructura sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,7B parámetros, las cuantizaciones GGUF de 4 bits ocupan aproximadamente 1 GB de pesos, aunque el requisito exacto depende de la cuantización y del contexto.
- GPU recomendadas: no disponible en la información proporcionada. La variante NVFP4 está pensada para GPUs NVIDIA Blackwell (serie RTX 50, DGX Spark), donde las capas NVFP4 se ejecutan en tensor cores FP4.
- Cabe en GPU de consumo: sí, por el tamaño del modelo y el formato GGUF; modelos concretos no especificados en la información disponible.
- Opciones de despliegue: llama.cpp (versión b11960 / v0.8.0 o superior), LM Studio (motor llama.cpp 2.65.1 o superior), Ollama (v0.40.12 o superior), Llama.app (llama.cpp v0.8.0 o superior).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con modelos de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias

- La información sobre arquitectura, contexto y entrenamiento no está publicada en esta ficha; debe consultarse la model card original de LiquidAI/LFM3-1.7B.
- Riesgo de alucinación inherente a los modelos de lenguaje de 1,7B parámetros; no se han publicado evaluaciones específicas de fiabilidad.
- Sesgos conocidos: no disponible en la información proporcionada.
- Longitud de contexto no especificada, lo que limita la planificación de aplicaciones con documentos largos.
- Licencia lfm1.0 (other): es imprescindible revisar el fichero LICENSE del repositorio antes de cualquier uso comercial, ya que impone condiciones específicas.
- Este repositorio es una redistribución de terceros (OrbitLabsCo) del modelo de Liquid AI; la variante NVFP4 proviene de un checkpoint distinto (LiquidAI/LFM3-1.7B-NVFP4) y requiere versiones recientes de llama.cpp.
- El ajuste de muestreo recomendado varía según la tarea (temperatura 0.1 para uso general; 1.0 para matemáticas y ciencia), y usar los valores incorrectos puede degradar la calidad de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrbitLabsCo/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Checkpoint NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Fichero NVFP4 GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/blob/main/LFM3-1.7B-NVFP4.gguf
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Guía de despliegue en llama.cpp: https://docs.liquid.ai/deployment/on-device/llama-cpp
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp v0.8.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.8.0
- Release de llama.cpp b11960: https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
- Release de Ollama v0.40.12: https://github.com/ollama/ollama/releases/tag/v0.40.12
- Llama.app: https://llama.app
