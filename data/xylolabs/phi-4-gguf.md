# Xylolabs/phi-4-GGUF

## Resumen

Xylolabs/phi-4-GGUF es una conversión a formato GGUF y cuantización del modelo microsoft/phi-4, un transformer denso de 14.660 millones de parámetros desarrollado originalmente por Microsoft Research. El repositorio, publicado por Xylolabs, ofrece pesos cuantizados en varios niveles (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS-imat) pensados para ejecutarse con llama.cpp sobre CUDA, Metal o CPU, lo que permite desplegar el modelo en GPUs de consumo y Macs con Apple Silicon.

La relevancia de esta ficha radica en que phi-4 es un modelo de razonamiento y generación de texto de tamaño medio (14B) con buen equilibrio entre capacidad y requisitos de hardware, y esta conversión a GGUF facilita su uso local sin necesidad de infraestructura de servidor. El repositorio incluye métricas de fidelidad de cuantización (KL divergence frente a BF16) y un sidecar imatrix, lo que aporta trazabilidad sobre la pérdida de precisión introducida por la cuantización.

El modelo base está orientado a generación de texto conversacional en inglés y coreano, con licencia MIT heredada del original, y se distribuye como pesos GGUF listos para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 16K según la model card (ejemplo de ejecución con `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base microsoft/phi-4 es un transformer denso de 14.660 millones de parámetros. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde a la ficha del modelo original de Microsoft, no a esta cuantización.

La innovación técnica de este repositorio es la propia cuantización: Xylolabs genera archivos GGUF con distintos esquemas (K-quants y I-quants) y publica métricas de fidelidad frente a la referencia BF16, incluyendo KL divergence en WikiText-2 y en un conjunto held-out, además de top-1 agreement. También se proporciona un sidecar `phi-4.imatrix` (10,70 MB) para cuantizaciones con importance matrix.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento y resolución de problemas de matemáticas y lógica (capacidades heredadas de phi-4).
- Generación de código y tareas de programación.
- Ejecución local mediante llama.cpp en CUDA, Metal y CPU.
- Compatibilidad con `llama-server` para exponer el modelo como endpoint HTTP.
- Soporte de plantilla de chat mediante la opción `--jinja` de llama.cpp.
- No se documentan en esta ficha capacidades de visión, audio, tool calling ni modo de razonamiento extendido para esta conversión concreta.

## Casos de uso

- Asistente conversacional local: ejecutar `llama-server` con `phi-4-Q5_K_M.gguf` para servir un chatbot en inglés o coreano en una estación de trabajo con GPU de 24 GB, sin depender de APIs externas.
- Generación de código en entornos sin conexión: usar el modelo con `llama-cli` o integrado en editores que consuman endpoints compatibles con llama.cpp para autocompletar y explicar código en máquinas de desarrollo.
- Prototipado de agentes y pipelines de texto: aprovechar el contexto de hasta 16K tokens para tareas de resumen de documentos largos y extracción de información en inglés.
- Investigación sobre cuantización: emplear los archivos IQ4_XS e IQ4_XS-imat junto con las métricas KL publicadas para estudiar el impacto de la cuantización en la calidad de salida.
- Despliegue en Apple Silicon: ejecutar el modelo en Macs con Metal usando los GGUF de 8-10,5 GB, adecuado para desarrollo en portátiles.
- Evaluación comparativa de cuantizaciones: usar los distintos niveles (Q5_K_M, Q4_K_M, IQ4_XS) para medir el compromiso entre tamaño en disco y fidelidad frente a BF16 en un caso de uso concreto.
- Servicio de generación de texto en CPU: desplegar el modelo en servidores sin GPU usando los GGUF con llama.cpp para cargas de baja concurrencia.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q5_K_M | 10.500 GB | 0.005030 | 96.270% | 0.003265 | 97.118% |
| Xylolabs Q4_K_M | 9.059 GB | 0.015454 | 94.230% | 0.010314 | 95.324% |
| Xylolabs IQ4_XS | 8.253 GB | 0.017707 | 93.613% | 0.012055 | 94.549% |
| Xylolabs IQ4_XS-imat | 8.187 GB | 0.017889 | 93.598% | 0.012414 | 94.471% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,2 GB (IQ4_XS-imat) y 10,5 GB (Q5_K_M) solo para los pesos; el consumo real depende de la longitud de contexto y del backend.
- GPU recomendadas: GPUs con 24 GB o más (por ejemplo, RTX 3090, RTX 4090, A5000) según la model card, que indica que el modelo cabe en GPUs de 24 GB+ y Macs con Apple Silicon hasta 16K de contexto con `phi-4-Q5_K_M.gguf`.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; en tarjetas de 12-16 GB sería necesario reducir contexto o usar cuantizaciones más agresivas no listadas aquí.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con CUDA, Metal o CPU; requiere la versión `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/phi-4-GGUF | 14.660M | Hasta 16K | GGUF (Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat) | MIT | Cuantización de microsoft/phi-4 con métricas KL publicadas |
| microsoft/phi-4 | 14.660M | No disponible en esta ficha | Pesos originales (no GGUF) | MIT | Modelo base de referencia en BF16 |
| Otras cuantizaciones GGUF de phi-4 | 14.660M | No disponible | GGUF | MIT | Existen en el Hub, pero no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento de esta conversión frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: incluso en Q5_K_M el top-1 agreement frente a BF16 es del 96,27% en WikiText-2, y baja al 93,6% en IQ4_XS.
- El modelo base está orientado a inglés y coreano; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- No se documentan en esta ficha mecanismos de mitigación de sesgos ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje de 14B; conviene validar salidas en producción.
- La licencia MIT permite uso comercial, pero se recomienda revisar la ficha del modelo original microsoft/phi-4 para conocer términos y avisos adicionales.
- La model card no detalla el dataset de entrenamiento ni el proceso de alineación, por lo que no se puede evaluar su composición desde esta ficha.
- El contexto máximo práctico depende del backend y de la memoria disponible; la model card cita hasta 16K con Q5_K_M en hardware de 24 GB+.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciados en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face.
