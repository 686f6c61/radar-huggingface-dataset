# SWE-at-Scale/swe-at-scale

## Resumen

SWE-at-Scale es un adaptador LoRA de generación de parches de código desarrollado por el equipo SWE-at-Scale, asociado al artículo *SWE-at-Scale: Software Task Synthesis from Real Fixes*. El modelo parte de la base Qwen/Qwen3.5-9B y se ha entrenado para una tarea muy concreta: generar parches que introducen errores (bug-inducing patches) a partir de un fichero fuente ya corregido y numerado por líneas. No es un modelo conversacional generalista, sino una pieza dentro de un pipeline de síntesis de tareas de ingeniería del software.

La relevancia del artefacto está en su enfoque de "transformación inversa": en lugar de arreglar código, reinyecta bugs plausibles sobre código que ya funciona, lo que permite construir datasets de evaluación y entrenamiento para benchmarks tipo SWE-bench a partir de repositorios reales. El entrenamiento se apoya en 13.407 transformaciones de correcciones reales procedentes de 688 repositorios, con datos de la etapa 5 (Stage 5) que incluyen parches multi-hunk.

Con solo 0,2 GB de repositorio, se distribuye exclusivamente como adaptador PEFT (safetensors + configuración LoRA), por lo que requiere cargar el modelo base Qwen3.5-9B para funcionar. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 9B (según nomenclatura) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo causal Qwen/Qwen3.5-9B, cargable mediante `peft.AutoPeftModelForCausalLM`. La tarea de entrenamiento es la generación directa de parches que introducen bugs: el modelo recibe como entrada un fichero fuente corregido con numeración de líneas y produce un parche que revierte o altera el código para reintroducir un defecto. El objetivo es la generación directa de parches bug-inducing, no una clasificación ni una selección entre candidatos.

Los datos de entrenamiento provienen de 13.407 transformaciones de correcciones reales extraídas de 688 repositorios, con datos de la etapa 5 que contienen parches multi-hunk. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificación (decodificación especulativa, atención lineal, etc.) más allá de las heredadas del modelo base.

## Capacidades

- Generación de parches de código que introducen errores a partir de un fichero fuente corregido y numerado por líneas.
- Generación de parches multi-hunk (varios fragmentos de un mismo fichero), según los datos de la etapa 5.
- Comprensión de contexto de repositorio a nivel de fichero fuente con numeración de líneas.
- Generación de texto de tipo código (pipeline `text-generation`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Síntesis de tareas para benchmarks tipo SWE-bench: el modelo genera parches bug-inducing a partir de repositorios corregidos, de modo que se pueden crear pares (código con bug, corrección de referencia) para evaluar agentes de resolución de incidencias.
- Construcción de datasets de entrenamiento: las transformaciones generadas alimentan pipelines de entrenamiento de modelos de reparación de código, aportando ejemplos negativos y positivos emparejados a escala de repositorio.
- Validación de pipelines de CI/CD: los parches generados se aplican a repositorios corregidos y se comprueban con tests de regresión y de preservación de tests no relacionados, verificando la robustez del sistema de integración.
- Investigación en calidad del software: permite estudiar la detección automática de defectos inyectando bugs controlados en código que ya pasa los tests.
- Evaluación de agentes de código: sirve para medir la capacidad de un agente de localizar y corregir un bug introducido de forma realista, no sintética, sobre ficheros con numeración de líneas.
- Análisis de robustez de test suites: al inyectar bugs que preservan los tests no relacionados, se puede medir qué tests detectan el defecto y cuáles no, identificando huecos de cobertura.
- Reproducción de experimentos del artículo: el adaptador se usa dentro del pipeline SWE-at-Scale para replicar los resultados de síntesis de tareas descritos en el paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-9B. En fp16, un modelo de 9B requiere aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; el adaptador LoRA añade una cantidad marginal (0,2 GB de repositorio).
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo base en fp16 de forma ajustada, y con mayor holgura en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) usando cuantización de 8 o 4 bits; en 16 GB probablemente solo con cuantización de 4 bits, aunque no se dispone de datos verificados.
- Opciones de despliegue: `transformers` + `peft` (carga mediante `AutoPeftModelForCausalLM`), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWE-at-Scale | Adaptador sobre base 9B | No disponible | Generación de parches bug-inducing | No disponible | Hugging Face (adaptador LoRA) |
| Modelos de reparación de código sobre bases similares | 7B-9B | Variable según base | Reparación de bugs (dirección inversa) | Variable | Hugging Face |
| Agentes SWE-bench basados en LLM generalistas | 7B-70B | 8K-128K | Resolución de issues | Variable | Hugging Face / APIs |

No se dispone de datos de rendimiento comparables publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para investigación dentro del pipeline SWE-at-Scale; no es un modelo de propósito general.
- La evaluación debe hacerse aplicando el parche generado a un repositorio corregido y comprobando la aplicación del parche, los tests de regresión y la preservación de tests no relacionados; no se garantiza que los parches sean válidos sintáctica o semánticamente sin esa verificación.
- Riesgo de alucinación inherente a los modelos generativos de código: los parches pueden referenciar líneas, símbolos o hunks inexistentes.
- No se declara licencia, lo que impide confirmar si el uso comercial está permitido; se debe contactar con el autor antes de cualquier uso en producción.
- No se declaran idiomas soportados; el comportamiento fuera de inglés (código y comentarios) no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La dependencia del modelo base Qwen3.5-9B implica asumir también las limitaciones de contexto y licencia de dicho modelo.
- El adaptador no incluye los pesos del modelo base; su uso requiere descargar Qwen/Qwen3.5-9B por separado.

## Enlaces

- Hugging Face: https://huggingface.co/SWE-at-Scale/swe-at-scale
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de referencia: *SWE-at-Scale: Software Task Synthesis from Real Fixes* (citado en la model card; no se proporciona URL directa en la información disponible)
- Repositorio y demos: no disponibles en la información proporcionada
