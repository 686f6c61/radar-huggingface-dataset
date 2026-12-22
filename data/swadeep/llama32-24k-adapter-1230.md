# swadeep/llama32-24k-adapter-1230

## Resumen

`swadeep/llama32-24k-adapter-1230` es un adaptador LoRA de tipo PEFT sobre el modelo base `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, una variante cuantizada en 4 bits del Llama 3.2 3B Instruct de Meta. Lo publica el usuario swadeep como artefacto intermedio de un ajuste supervisado (SFT) destinado a producir el modelo fusionado `swadeep/llama32-3b-ckpt1230-merged`.

El adaptador se entrenó con rango LoRA 16, alpha 16 y dropout 0 durante 1230 de 1500 pasos (época 0,984), alcanzando una pérdida de 0,4474 en el tramo denominado "roll25". El conjunto de datos empleado es `swadeep/ultra-llama-24k`, un dataset propio del autor cuyo contenido no está detallado en la información disponible.

Su relevancia es limitada: se trata de un checkpoint de investigación con 3 descargas y 0 likes, sin model card técnica extensa ni evaluación publicada. Resulta útil únicamente como referencia reproducible del proceso de ajuste (se incluye el SHA256 del adaptador), no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre modelo base cuantizado en 4 bits |
| Parametros totales | 3B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros entrenables (r=16, alpha=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el nombre del adaptador sugiere 24k, sin confirmar) |
| Tipos de cuantizacion | Modelo base en bnb-4bit (4 bits); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles (heredados del Llama 3.2 base: inglés y otros, sin detalle) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos (GQA) y RoPE, en su variante cuantizada a 4 bits de Unsloth. Sobre él se aplica un adaptador LoRA con rango 16, alpha 16 y dropout 0, entrenado mediante SFT (supervised fine-tuning) con la librería PEFT.

El entrenamiento cubrió 1230 de los 1500 pasos previstos, equivalente a 0,984 épocas, con una pérdida registrada de 0,4474 en el tramo "roll25". El dataset es `swadeep/ultra-llama-24k`, de autoría propia; no se especifican número de tokens, composición, ni si hubo etapas de RLHF o DPO. El adaptador tiene un SHA256 publicado (`51f4573ca342c6be58701683b266930455777c10fd169b9a261d7f70fb4144f3`) para verificación de integridad.

## Capacidades

- Generación de texto conversacional, heredada del Llama 3.2 3B Instruct base.
- Razonamiento básico y respuesta a instrucciones, condicionados por el ajuste SFT sobre el dataset ultra-llama-24k.
- Generación de código y matemáticas a nivel de un modelo de 3B, sin evaluación específica publicada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Llama 3.2 lo soporta, pero no se confirma su preservación tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de ajuste: el adaptador sirve para replicar el SFT con LoRA r=16 sobre Llama 3.2 3B y verificar el proceso mediante el SHA256 publicado.
- Punto de partida para fusionar y comparar: puede fusionarse con el modelo base para evaluar el efecto del dataset ultra-llama-24k frente al Instruct original.
- Investigación sobre datasets propios: útil para estudiar cómo un dataset de 24k ejemplos afecta a un modelo de 3B en tareas conversacionales.
- Prototipado en entornos con recursos limitados: al partir de una base en 4 bits, permite experimentar en GPU de consumo (por ejemplo, RTX 3060/4060 con 8-12 GB) sin infraestructura dedicada.
- Evaluación de técnicas LoRA: permite comparar configuraciones (rango, alpha, pasos) en un caso concreto y trazable.
- Docencia y formación: como ejemplo práctico de pipeline PEFT + Unsloth + SFT con artefactos verificables.
- No se recomienda su uso en producción sin evaluación adicional, dado que no hay benchmarks ni validación de calidad publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 2-3 GB; con el adaptador LoRA cargado y overhead de inferencia, se estima un rango de 3-5 GB, aunque no hay mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base cuantizado; para el modelo fusionado en precisión completa (FP16) se requerirían aproximadamente 6-8 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o más.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el base; llama.cpp u Ollama tras fusionar y convertir a GGUF; vLLM y TGI tras fusionar el adaptador en el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swadeep/llama32-24k-adapter-1230 | 3B (base) + LoRA | No disponible | Sin benchmarks publicados | llama3.2 | Hugging Face (3 descargas) |
| Llama-3.2-3B-Instruct (Meta) | 3B | 128k tokens | Benchmarks oficiales publicados por Meta | llama3.2 | Hugging Face, ampliamente usado |
| unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit | 3B | 128k tokens (base) | Equivalente al Instruct en 4 bits | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32k tokens | Benchmarks públicos (MMLU, HumanEval) | Apache 2.0 / Qwen | Hugging Face |

El adaptador de swadeep no aporta datos de rendimiento comparables; su única ventaja es la trazabilidad del proceso de ajuste.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de mejora respecto al modelo base.
- Dataset de entrenamiento no documentado en detalle (solo enlace a `swadeep/ultra-llama-24k`), lo que impide evaluar sesgos o calidad de los datos.
- Riesgo de alucinación propio de un modelo de 3B, potencialmente incrementado por un ajuste SFT sin validación.
- Contexto: el nombre sugiere 24k, pero no se confirma la ventana real tras el ajuste.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta.
- Es un checkpoint intermedio (1230/1500 pasos) y no el modelo final; puede presentar comportamiento inestable.
- Sin soporte multilingüe documentado ni evaluación de idiomas distintos del inglés.
- Repositorio con 0 likes y 3 descargas: no hay comunidad ni mantenimiento verificable.

## Enlaces

- Hugging Face: https://huggingface.co/swadeep/llama32-24k-adapter-1230
- Dataset de entrenamiento: https://huggingface.co/datasets/swadeep/ultra-llama-24k
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Modelo fusionado asociado: `swadeep/llama32-3b-ckpt1230-merged` (referenciado en la model card, sin URL directa en la información disponible)
