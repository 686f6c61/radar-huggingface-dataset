# Xylolabs/Ling-3.0-tiny-MLX-4bit

## Resumen

Ling-3.0-tiny-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Ling-3.0-tiny, publicado por Xylolabs a partir del modelo base inclusionAI/Ling-3.0-tiny. El artefacto está orientado a la ejecución de inferencia de generación de texto en Apple Silicon mediante la librería `mlx-lm`, con pesos que ocupan 5,521 GB en disco frente a los 8,868 GB de su versión de 8 bits.

La arquitectura heredada del modelo base aparece etiquetada como `bailing_hybrid`, lo que indica un diseño híbrido propio de la familia Ling de inclusionAI; los detalles internos de esa arquitectura no se documentan en el recojo disponible. La cuantización permite ejecutar el modelo en equipos Apple con 16 GB de memoria unificada manteniendo una ventana de contexto de 32K.

El interés actual reside en que ofrece un compromiso medido entre tamaño y fidelidad respecto al modelo en BF16: la versión de 4 bits registra una divergencia KL media de 0,0425 y una coincidencia top-1 del 91,2 % sobre WikiText-2, chat y texto reservado. Está distribuido bajo licencia MIT y declara compatibilidad con el pipeline `text-generation` y etiqueta conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (herencia del modelo base inclusionAI/Ling-3.0-tiny) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según la model card, en un Mac de 16 GB) |
| Tipos de cuantizacion | 4 bits MLX (la serie Xylolabs publica también 3, 6 y 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, librería mlx (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un modelo entrenado desde cero. Hereda la arquitectura del modelo base inclusionAI/Ling-3.0-tiny, identificada en los metadatos como `bailing_hybrid`, lo que sugiere un diseño híbrido que combina mecanismos de atención con otros componentes de secuencia; la model card no detalla la proporción ni el tipo exacto de capas.

Xylolabs publica pesos cuantizados con un método de obtención de betas/formatos propio (los repositorios de la organización hacen referencia a `tensix-bfp-gptq`). No se documentan datos de entrenamiento, número de tokens, composición del corpus ni si hubo etapas de RLHF o DPO: esa información pertenece al modelo base y no está disponible en este recogido. La fidelidad de la cuantización se evalúa en la model card mediante KL divergencia frente al modelo BF16 y acuerdo top-1 en tres tipos de texto (WikiText-2, chat y texto reservado).

## Capacidades

- Generación de texto autoregresiva con pipeline `text-generation`.
- Modo conversacional, tal como declara la etiqueta `conversational`.
- Ejecución local en Apple Silicon mediante `mlx-lm` (comando `mlx_lm.generate`).
- Ventana de contexto de 32K en configuraciones de 16 GB de memoria unificada.
- Top-1 del 91,2 % respecto al modelo BF16, lo que respalda tareas de copia, chat y continuación de texto con pérdida de fidelidad medible.
- Soporte de function calling / tool calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible (no se indica la lista de idiomas).
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Inferencia local en Macs de 16 GB: el modelo ocupa 5,521 GB y permite cargar 32K tokens de contexto en memoria unificada, lo que lo hace apto para prototipado y asistentes offline sin GPU dedicada.
- Demos y entornos de investigación en Apple Silicon: `mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-4bit` arranca sin CUDA, útil para validar pipelines de texto antes de pasar a un despliegue en servidor.
- Generación de texto conversacional de bajo coste: el etiquetado incluye `conversational`, por lo que puede integrarse en chats multi-turno dentro de aplicaciones de escritorio o notebooks.
- Evaluación de cuantizaciones: la tabla publicada permite comparar 3, 4, 6 y 8 bits en tamaño, KL y top-1, útil para decidir el trade-off en pipelines de publicación de modelos.
- Relleno y autocompletado de texto en editores locales: con 32K de contexto puede procesar documentos largos y continuar texto manteniendo coherencia sobre un contexto amplio.
- Integración en agentes de programación como tarea lanzada por el propio agente: la model card incluye un prompt pensado para que un agente de código ejecute el `quickstart` en `mlx-lm`.
- Pruebas de regresión de modelos cuantizados: usar la KL y el top-1 frente a BF16 como criterio de aceptación al elegir un nivel de cuantización para producción.

## Benchmarks y rendimiento

Se han publicado métricas de fidelidad de la cuantización frente al modelo en BF16 (KL menor es mejor; top-1 es la tasa de coincidencia del token elegido):

| Pesos | Tamaño (GB) | KL media | Top-1 media |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,062 | 0,1368 | 84,5 % |
| **Xylolabs MLX 4-bit (esta ficha)** | 5,521 | 0,0425 | 91,2 % |
| Xylolabs MLX 6-bit | 6,607 | 0,0127 | 95,1 % |
| Xylolabs MLX 8-bit | 8,868 | 0,0083 | 96,1 % |

Las métricas se calculan sobre WikiText-2, chat y texto reservado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Peso en disco: 5,521 GB (4 bits MLX); el repo completo ocupa 5,5 GB.
- Memoria unificada: un Mac de 16 GB soporta 32K de contexto según la model card.
- Entorno: exclusivamente Apple Silicon con `mlx-lm`; no se documenta ejecución en CUDA.
- GPU recomendadas: no disponibles (el artefacto está orientado a GPU integrada de Apple, no a NVIDIA).
- Ejecución en consumer GPU: no disponible para NVIDIA; sí en Mac de 16 GB.
- Opciones de despliegue: `mlx-lm` (única librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamaño | KL media | Top-1 | Contexto | Licencia |
|---|---|---:|---:|---:|---|---|
| Xylolabs Ling-3.0-tiny MLX 3-bit | 3 bits (MLX) | 4,062 GB | 0,1368 | 84,5 % | no disponible | MIT |
| **Xylolabs Ling-3.0-tiny MLX 4-bit** | 4 bits (MLX) | 5,521 GB | 0,0425 | 91,2 % | 32K en 16 GB | MIT |
| Xylolabs Ling-3.0-tiny MLX 8-bit | 8 bits (MLX) | 8,868 GB | 0,0083 | 96,1 % | no disponible | MIT |
| inclusionAI/Ling-3.0-tiny (base) | BF16 | no disponible | referencia | referencia | no disponible | no disponible en este recogido |

No se dispone de comparativa frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación frente a BF16: KL de 0,0425 y top-1 del 91,2 %, lo que implica errores de generación no presentes en el modelo original.
- Riesgo de alucinación inherente a un modelo de generación de texto cuantizado; no se documenta tasa de alucinación.
- Los parámetros totales no están disponibles; no se debe inferir el tamaño del modelo a partir del peso cuantizado.
- Solo ejecutable en Apple Silicon con `mlx-lm`; no hay soporte GGUF ni CUDA documentado.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- No se documentan soporte de tool calling, agentes, visión ni audio.
- El modelo base es de terceros (inclusionAI); la licencia MIT declarada aplica a estos pesos, pero deben revisarse los términos del modelo base si se explota comercialmente.
- Los tiempos de inferencia y el consumo real de memoria con contextos largos no están medidos en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Guía Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-4bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de métodos de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variantes de cuantización:
  - https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
  - https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
  - https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Detalles metodológicos de benchmarks: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit/blob/main/BENCHMARKS.md
