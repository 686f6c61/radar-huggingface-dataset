# Xylolabs/LFM2-350M-Extract-QC

## Resumen

LFM2-350M-Extract-QC es una version cuantizada para aceleracion en NPU de Qualcomm del modelo LiquidAI/LFM2-350M-Extract, publicada por Xylolabs. El modelo base, desarrollado por LiquidAI, es un modelo de 350 millones de parametros orientado a extraccion de informacion estructurada a partir de texto en lenguaje natural, tarea que resuelve generando salidas como JSON con los campos solicitados.

Esta variante proporciona binarios de contexto QNN (`onnxruntime-qnn`) compilados para la NPU Hexagon de Qualcomm, con pesos en precision W8A16 y cache KV en UINT8 con longitud de contexto de 1024 tokens. Su relevancia radica en que permite ejecutar un modelo de extraccion estructurada en hardware de borde (edge) con NPU integrada, con un consumo de memoria muy bajo (124 MB de RSS medidos) y un throughput de generacion de 33,79 tokens/s en un SoC QCS6490.

El repo ocupa 0,8 GB e incluye el script de ejecucion `run_lfm3_qc.py`, pensado para desplegar el modelo en dispositivos con aceleracion Hexagon HTP sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2-350M-Extract; transformer segun nomenclatura LFM2, detalles no confirmados en la informacion disponible) |
| Parametros totales | 350M (segun nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM2-350M-Extract mas alla de su pertenencia a la familia LFM2 de LiquidAI y su tamano de 350 millones de parametros. Tampoco se especifican los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la cuantizacion y compilacion para la NPU Hexagon de Qualcomm mediante QNN. Los binarios resultantes tienen un tamano de 358,3 MB en modo `AR=1` (incluyendo head) y 291,9 MB en modo `AR=64`, con pesos W8A16 y cache KV UINT8, optimizados para ejecucion en modo `burst` sobre Hexagon HTP v68.

## Capacidades

- Generacion de texto orientada a extraccion de informacion estructurada (por ejemplo, extraer nombre, ciudad y rol en formato JSON a partir de texto libre).
- Generacion de texto autoregresiva en ingles y soporte multilingue declarado.
- Ejecucion en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de entidades en dispositivos de borde: el modelo convierte texto libre en JSON estructurado (nombre, ciudad, rol, etc.) directamente en la NPU de un SoC Qualcomm, sin enviar datos a la nube, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Procesamiento de formularios y documentos en kioscos o terminales industriales: con 124 MB de RSS y 33,79 tokens/s de generacion, cabe en dispositivos embebidos con QCS6490 y puede extraer campos de texto transcrito localmente.
- Clasificacion y etiquetado en tiempo real en camaras o sensores inteligentes: la ventana de 1024 tokens es suficiente para descripciones cortas o transcripciones breves que deban convertirse en registros estructurados.
- Asistentes de voz en el borde: combinado con un motor de reconocimiento de voz local, el modelo puede transformar la transcripcion en comandos o registros JSON para automatizacion de tareas.
- Pipelines de automatizacion industrial con conectividad limitada: el modelo puede ejecutarse offline en hardware Qualcomm para extraer datos de partes de trabajo o incidencias antes de sincronizarlos.
- Prototipado de aplicaciones de extraccion de informacion en hardware movil: el script `run_lfm3_qc.py` y los binarios QNN permiten validar rapidamente la inferencia en NPU con `onnxruntime-qnn` sin infraestructura de GPU.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 358,3 MB (AR=1 + head) / 291,9 MB (AR=64) | 855,58 | 33,79 | 124 MB / 49,2 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta compilado para NPU Qualcomm Hexagon. El consumo de memoria medido es de 124 MB de RSS en QCS6490.
- GPU recomendadas: no aplica; el objetivo es la NPU Hexagon (HTP v68 en QCS6490). No se documenta soporte para A100, H100 ni RTX 4090 en esta publicacion.
- Cabe en hardware de borde: si, en SoC Qualcomm con Hexagon NPU, como el QCS6490 DragonWing.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_lfm3_qc.py` incluido en el repo; requiere `numpy`, `tokenizers` y `huggingface-hub`.
- Latencia y throughput estimados: 855,58 tokens/s en prefill (`pp128`) y 33,79 tokens/s en generacion (`tg32`) sobre QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2-350M-Extract-QC | 350M | 1024 tokens | ONNX / QNN (NPU Hexagon) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2-350M-Extract | 350M | no disponible en la informacion | no disponible en la informacion | LFM Open License v1.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de calidad ni de otros modelos comparables de la misma categoria (extraccion estructurada en 350M) para establecer una comparativa numerica.

## Limitaciones y advertencias

- La ventana de contexto esta limitada a 1024 tokens en los binarios QNN, lo que restringe la longitud de los textos de entrada.
- El modelo esta compilado especificamente para NPU Qualcomm Hexagon (QNN); no es portable a GPU o CPU sin reconversion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo esta orientado a extraccion estructurada.
- La licencia LFM Open License v1.0 puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE y NOTICE del repo antes de usarlo en produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de 350M orientado a extraccion, conviene validar las salidas JSON en produccion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm Incorporated.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2-350M-Extract-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M-Extract
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repo de Hugging Face)
- Licencia: LICENSE y NOTICE (referenciados en la model card, dentro del repo de Hugging Face)
