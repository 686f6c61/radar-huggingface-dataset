# Renesas/DeepSeek-R1-Distill-Qwen-7B-GGUF

## Resumen
Repositorio de evaluación y despliegue del modelo DeepSeek-R1-Distill-Qwen-7B en el NPU NPX6 del SoC Renesas R-Car X5H. Renesas publica aquí los identificadores exactos (SHA-256), comandos y resultados de rendimiento obtenidos con su SDK NPX_Toolkit (una versión de llama.cpp con backend NPU), pero no aloja los pesos: el GGUF FP16 se descarga desde un repositorio público de terceros (bartowski) en un commit concreto, y la variante W8A8 se genera localmente con `llama-quantize`.

El modelo base es DeepSeek-R1-Distill-Qwen-7B, un modelo denso de 7.600 millones de parámetros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1 con datos de razonamiento. El objetivo de este repositorio es medir el rendimiento del modelo en inferencia de precisión reducida (FP16 y W8A8) sobre hardware embebido automotriz del R-Car X5H, con un solo core NPX6 de 12 núcleos a 1066 MHz y batch 1.

Es relevante porque documenta cifras reproducibles de decodificación (4,71 tok/s en FP16 y 6,99 tok/s en W8A8) y prefill (265-276 tok/s) con métricas de divergencia KL frente a CPU F32, útiles para integradores que evalúan un LLM de razonamiento en un SoC automotriz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con destilación de DeepSeek-R1 |
| Parametros totales | 7,6 mil millones (modelo base DeepSeek-R1-Distill-Qwen-7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuración de referencia con NPX_Toolkit (`-c 4096`); contexto nativo del modelo base no disponible en esta ficha |
| Tipos de cuantizacion | FP16 (GGUF f16), W8A8 (Q8_0 con escalado por fila y FFN en F16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp y con el backend NPU de NPX_Toolkit) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso derivado de Qwen2.5, destilado por DeepSeek a partir de DeepSeek-R1 para incorporar patrones de razonamiento con etiquetas de razonamiento en la generación. No se ha documentado en esta información el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF, DPO u otras etapas posteriores.

Este repositorio no reentrena ni modifica el modelo: su aportación técnica es el soporte en NPX_Toolkit, un build de llama.cpp con backend para el NPU NPX6 del R-Car X5H. Se documenta la configuración de inferencia (`-at f16 -fa on -t 4 --no-mmap -c 4096`), la memoria asignada al NPU (`NPX_MEMORY_MB=18432`) y una cuantización W8A8 con escalado de fila Q8_0 y capas FFN en F16, generada con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`. Se aportan hashes SHA-256 de los artefactos y del SDK para garantizar reproducibilidad, así como la divergencia KL respecto a CPU F32 (6 × 256 tokens) para cuantificar la pérdida de precisión.

## Capacidades
- Generación de texto y razonamiento paso a paso con etiquetas de razonamiento.
- Resolución de problemas matemáticos y lógicos mediante cadenas de pensamiento.
- Generación y comprensión de código fuente.
- Servidor compatible con la API de OpenAI a través de `llama-server` en NPX_Toolkit.
- Evaluación de rendimiento con `llama-bench` y de perplejidad con `llama-perplexity`.
- Despliegue en NPU embebido del SoC R-Car X5H con inferencia FP16 y W8A8.
- Soporte de contexto de hasta 4096 tokens en la configuración medida, con penalización de rendimiento al llenar 2048 tokens de caché.

## Casos de uso
- Asistente en el vehículo con razonamiento local: el modelo puede ejecutarse en el NPU del R-Car X5H sin conexión a la nube, gestionando consultas de usuario con razonamiento en pasos mediante etiquetas de razonamiento a una velocidad de 7 tok/s en W8A8, suficiente para respuestas de longitud moderada.
- Generación de código en el propio vehículo o en un entorno de desarrollo embebido: el modelo soporta generación de código y puede invocarse vía `llama-cli` o el servidor OpenAI-compatible de NPX_Toolkit para asistentes de programación locales en hardware automotriz.
- Clasificación y resumen de documentos técnicos en el borde: con una ventana de 4096 tokens se pueden procesar informes, manuales o logs del vehículo y resumirlos sin enviar datos fuera del sistema.
- Validación de precisiones de cuantización: el repositorio permite reproducir la divergencia KL y la tasa de coincidencia del token top (99,5% en FP16, 94,5% en W8A8) para decidir qué precisión desplegar según tolerancia a errores.
- Benchmarking reproducible en hardware automotriz: los comandos de `llama-bench` documentados permiten medir prefill y decode con y sin caché poblada antes de integrar el modelo en un producto.
- Evaluación comparativa multi-modelo: mediante el Renesas AI Dashboard se puede contrastar este modelo con otros candidatos en el mismo SoC antes de decidir la arquitectura de IA del vehículo.

## Benchmarks y rendimiento

Una instancia NPX6 (12 núcleos, 1066 MHz), batch 1:

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,71 | 265 | 9,9e-05 | 99,5% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,99 | 276 | 0,021 | 94,5% |

Con 2048 tokens ya en caché: FP16 decodifica 4,07 tok/s y prefill 222 tok/s; W8A8 decodifica 5,67 tok/s y prefill 231 tok/s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: Renesas R-Car X5H, un core NPX6 con 12 núcleos a 1066 MHz, xOS v4.32.
- Memoria asignada al NPU en los ejemplos: 18.432 MB (`NPX_MEMORY_MB=18432`).
- Precisión FP16: 4,71 tok/s de decode y 265 tok/s de prefill (512 tokens).
- Precisión W8A8 (Q8_0 con escalado de fila): 6,99 tok/s de decode y 276 tok/s de prefill, con un 5% de caída en coincidencia del token top frente a F32.
- Speed-up de W8A8 frente a FP16: ~48% en decode (6,99 vs 4,71 tok/s) y ~4% en prefill.
- Despliegue mediante NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), con `llama-cli`, `llama-server` (API OpenAI-compatible), `llama-bench` y `llama-quantize`.
- El SDK requiere registro en el portal seguro de Renesas (myRenesas) y la carga previa del driver NPU.
- No se indica compatibilidad con GPU de consumo; el objetivo es NPU embebido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B (FP16) en R-Car X5H | 7,6 B | 4096 (configuración medida) | 4,71 tok/s decode, 265 tok/s prefill | MIT | Pesos desde bartowski; SDK bajo registro |
| DeepSeek-R1-Distill-Qwen-7B (W8A8) en R-Car X5H | 7,6 B | 4096 (configuración medida) | 6,99 tok/s decode, 276 tok/s prefill | MIT | Cuantización generada localmente con `llama-quantize` |
| Modelos comparables en el Renesas AI Dashboard | no disponible | no disponible | no disponible | no disponible | Disponible vía dashboard |

No se dispone en la información proporcionada de métricas de otros modelos de la misma categoría para comparar directamente.

## Limitaciones y advertencias
- El rendimiento de decodificación (4,71-6,99 tok/s) está medido solo en este SoC y con batch 1; no extrapolar a otro hardware o concurrencia.
- La cuantización W8A8 mantiene el 94,5% de coincidencia del token top frente a F32 y una divergencia KL de 0,021; verificar tolerancia antes de producción.
- Al llenar 2048 tokens de caché, el decode cae un 14-19% según precisión (4,07 vs 4,71 tok/s en FP16; 5,67 vs 6,99 en W8A8).
- El repositorio no aloja los pesos: depende de un fork de terceros en un commit concreto; cualquier cambio de comit invalida la reproducibilidad.
- El SDK está restringido a un portal con registro y validado únicamente en R-Car X5H con xOS v4.32; otros SoC o versiones no están soportados.
- Riesgo de alucinación inherente al modelo de razonamiento; las etiquetas de razonamiento pueden consumir tokens sin verificarse automáticamente.
- Sesgos e idiomas soportados no documentados en esta ficha; no asumir calidad homogénea fuera del inglés o del castellano.
- Licencia MIT del modelo base permite uso comercial, pero los términos del SDK de Renesas no se detallan aquí.

## Enlaces
- Repositorio del modelo en Hugging Face: https://huggingface.co/Renesas/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- GGUF FP16 de bartowski: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF/blob/361004151d4f4f6b446dc5e6d46fbf4422a80d5f/DeepSeek-R1-Distill-Qwen-7B-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia MIT: https://opensource.org/license/mit
