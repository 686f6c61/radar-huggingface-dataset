# Renesas/Granite-3.3-8B-Instruct-GGUF

## Resumen
Renesas/Granite-3.3-8B-Instruct-GGUF es una adaptación del modelo instructivo Granite 3.3 8B de IBM, publicada por Renesas para su ejecución sobre la NPU NPX6 del SoC R-Car X5H. El repositorio no contiene el modelo original en formato de pesos estándar, sino un GGUF cuantizado en W8A8 (Q8_0 con escala por fila y la capa ff_down en FP16) construido por Renesas a partir del GGUF FP16 oficial de IBM, junto con los datos de rendimiento medidos en el chip.

La motivación del modelo es llevar inferencia de un LLM conversacional de 8 170 864 640 parámetros a hardware embebido de automoción mediante el SDK NPX_Toolkit, que añade un backend de NPU a llama.cpp y expone herramientas como llama-cli, llama-server (con API compatible con OpenAI) y llama-bench. Es relevante porque demuestra la cuantización y ejecución real de un modelo de este tamaño en un SoC, con métricas de velocidad y divergencia KL verificables contra una referencia CPU en F32.

Se trata de un modelo de 8,17 B de parámetros en arquitectura transformer, con licencia Apache 2.0 heredada del modelo base de IBM. La información disponible no detalla la longitud de contexto nativa ni los idiomas soportados por el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-3.3-8b-instruct) |
| Parametros totales | 8 170 864 640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | FP16 y W8A8 (Q8_0 con escala por fila, ffn_down en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento
El modelo subyacente es Granite 3.3 8B Instruct de IBM, un transformer denso de 8,17 mil millones de parámetros. Esta ficha no dispone de los detalles de arquitectura interna (número de capas, dimensión de cabezas, tipo de atención) ni de los datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que no se pueden especificar.

La aportación técnica de este repositorio es la especialización de despliegue: Renesas genera el W8A8 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, manteniendo la capa de down-proyección de la FFN en FP16 para preservar calidad. Las mediciones se realizaron con una instancia NPX6 (12 núcleos a 1066 MHz), batch 1, y validación de precisión vía `llama-perplexity --kl-divergence` contra CPU en F32 (6 x 256 tokens).

## Capacidades
- Generación de texto conversacional (etiqueta conversacional, pipeline text-generation).
- Ejecución con llama.cpp y NPX_Toolkit: llama-cli, llama-server con API compatible con OpenAI, llama-bench.
- Aceptación de batch 1 y contexto de al menos 4096 tokens en la configuración demostrada (`-c 4096`).
- Herramientas de soporte: función de cuantización a W8A8 reproducible desde FP16.
- Soporte de otras capacidades del modelo base como tool calling, razonamiento o multilingüismo: no detallado en la información proporcionada.

## Casos de uso
- Ejecución de un LLM instructivo de 8B en la NPU de un SoC R-Car X5H para prototipos de asistente a bordo o entornos embebidos. El binario llama-cli permite integrarlo directamente en el sistema operativo del vehículo con 18 432 MB de memoria asignada a NPU.
- Servicio local con API compatible con OpenAI mediante llama-server, útil para sustituir servicios en la nube por inferencia en placa controlable y sin coste de API externo.
- Benchmarking de hardware: llama-bench proporciona prefill (pp512) y decode (tg64) comparables para medir el rendimiento de la NPX6 frente a otras configuraciones.
- Validación de cuantización en producción: el flujo reproducible (FP16 de IBM → W8A8 con `--q8-0-row-scale`) permite verificar la divergencia KL (0,01 en W8A8 frente a 0,00013 en FP16) antes de aceptar una pérdida de precisión mínima a cambio de velocidad.
- Desarrollo de aplicaciones conversacionales con contexto de 4096 tokens, donde el modo W8A8 ofrece 5,67 tok/s de decode y 238 tok/s de prefill, un compromiso razonable para interacción en tiempo cuasi-real.
- Integración de herramientas de desarrollo: el mismo SDK cubre llama-cli, llama-server y llama-bench, lo que facilita pipelines de pruebas unitarias del modelo sobre hardware embebido sin depender de CUDA.

## Benchmarks y rendimiento
Datos medidos en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK / precision | Decode (tok/s) | Prefill 512 tok (tok/s) | KL div vs CPU F32 | Mismo top token |
|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5, FP16 | 3,92 | 208 | 0,00013 | 99,9% |
| NPX_Toolkit 1.0-rc5, W8A8 | 5,67 | 238 | 0,01 | 96,3% |

Con 2048 tokens en caché: FP16 prefill 159 tok/s y decode 3,01 tok/s; W8A8 prefill 177 tok/s y decode 3,93 tok/s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- NPU NPX6 del Renesas R-Car X5H: única configuración medida; requiere 18 432 MB de memoria asignada (`NPX_MEMORY_MB=18432`).
- Repositorio de 10,7 GB; el FP16 GGUF oficial de IBM se descarga aparte.
- SDK NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`) obtenido del portal seguro de Renesas (requiere login myRenesas); probado en R-Car X5H con xOS v4.32.
- Recomendación de GPU A100/H100/RTX: no disponible para esta variante, ya que está pensada para NPU. El GGUF FP16 oficial puede servir en entornos llama.cpp en GPU, pero no hay cifras de VRAM publicadas.
- Opciones de despliegue: llama-cli, llama-server (API OpenAI-compatible) y llama-bench mediante NPX_Toolkit sobre NPU; llama.cpp en otras plataformas usaría el GGUF FP16/W8A8 de forma no validada por este repositorio.
- Latencia y throughput: ver tabla de benchmarks (decode 3,92 tok/s FP16 y 5,67 tok/s W8A8; prefill 208 y 238 tok/s respectivamente).

## Comparativa con modelos similares
No se dispone de datos de rendimiento de otros modelos en la información proporcionada; la comparación queda limitada a las dos precisiones del propio modelo (FP16 frente a W8A8). La URL de comparación proporcionada por Renesas (Renesas AI Dashboard) permite contrastar con otros modelos del catálogo.

## Limitaciones y advertencias
- El repositorio está optimizado para la NPU NPX6 del R-Car X5H; el rendimiento en otras plataformas no está verificado.
- La cuantización W8A8 introduce una divergencia KL de 0,01 frente a 0,00013 en FP16 y reduce la coincidencia del top token de 99,9% a 96,3%, un compromiso a evaluar según el caso de uso.
- El FP16 GGUF debe descargarse del repositorio de IBM en el commit `e40e9dd` para coincidir con las mediciones; usar otro commit invalidaría los resultados.
- El SDK NPX_Toolkit requiere acceso al portal seguro de Renesas con cuenta myRenesas; no es un artefacto público sin autenticación.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas ni límites de contexto del modelo base en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial; el texto de licencia incluido en el repositorio (`LICENSE`) rige para esta adaptación.
- La información de la model card no describe mecanismos de seguridad, filtros ni uso responsivo.

## Enlaces
- Hugging Face del repositorio: https://huggingface.co/Renesas/Granite-3.3-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- GGUF FP16 oficial: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct-GGUF/blob/e40e9dd739c7be00fa965c16ce167088190ce114/granite-3.3-8b-instruct-f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal de descarga del SDK: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Guía de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
