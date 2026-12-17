# UGREENDEV/LLM-Qwen3-30B-A3B-T20

## Resumen

LLM-Qwen3-30B-A3B-T20 es un repositorio de artefactos de despliegue para el modelo Qwen3-30B-A3B de Alibaba Cloud, publicado por el usuario UGREENDEV. No es un modelo entrenado desde cero: contiene configuraciones convertidas y cuantizadas para su ejecución sobre NPU Rockchip RK1828 mediante el runtime RKNN (version v1.2.0). El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador.

La relevancia de este repositorio es de despliegue en hardware: permite ejecutar un MoE de 30B en tarjetas NPU RK1828 con cuantizacion w4a16 en los pesos y KVCache en int4, repartido en cinco segmentos (llm_seg0 a llm_seg4) con 8 nucleos NPU cada uno y una ventana de contexto de 20.480 tokens por segmento. El repo ocupa 21,1 GB y se distribuye bajo licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun el modelo fuente Qwen3-30B-A3B |
| Parametros totales | 30B (segun nomenclatura del modelo fuente) |
| Parametros activos | 3B (segun nomenclatura del modelo fuente) |
| Longitud de contexto | 20.480 tokens por segmento (configuracion w4a16-8-20480) |
| Tipos de cuantizacion | Pesos w4a16 en los cinco segmentos; KVCache int4 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos RKNN para NPU Rockchip RK1828; tag de repo: gguf |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo; los pesos proceden de Qwen/Qwen3-30B-A3B, un LLM de tipo MoE. La informacion disponible describe unicamente la conversion y cuantizacion para RKNN: el modelo se divide en cinco segmentos (llm_seg0 a llm_seg4), cada uno con 8 nucleos NPU, cuantizacion w4a16 en pesos y KVCache int4, y contexto de 20.480 tokens por segmento. No se detallan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional, segun los tags del repositorio (conversational).
- Inferencia sobre NPU Rockchip RK1828 mediante el runtime RKNN v1.2.0.
- Ejecucion segmentada en cinco tarjetas o segmentos con 8 nucleos NPU cada uno.
- Contexto de hasta 20.480 tokens por segmento con KVCache cuantizada en int4.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes, vision o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en edge con NPU Rockchip RK1828: el repositorio proporciona los artefactos y configuracion listos para ejecutar Qwen3-30B-A3B en cinco segmentos de 8 nucleos NPU, con verificacion de integridad mediante SHA-256 antes del despliegue.
- Asistentes conversacionales en dispositivo: el tag conversational y la ventana de 20.480 tokens permiten mantener conversaciones multi-turno en hardware embebido sin GPU dedicada.
- Inferencia local con cuantizacion agresiva: la combinacion w4a16 en pesos e int4 en KVCache reduce el consumo de memoria, adecuada para entornos con presupuesto de memoria limitado.
- Integracion en pipelines con endpoints compatibles: el tag endpoints_compatible facilita la exposicion del modelo mediante APIs compatibles con clientes existentes.
- Prototipado de MoE en hardware Rockchip: util para evaluar el rendimiento de un MoE de 30B con 3B activos sobre NPU antes de pasar a produccion.
- Distribucion reproducible: el repositorio incluye comandos de descarga por revision (v1.2.0) y sumas SHA-256 para garantizar la integridad de los artefactos en entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1828, runtime RKNN v1.2.0.
- Configuracion de despliegue: cinco segmentos (llm_seg0 a llm_seg4), 8 nucleos NPU por segmento, 5 tarjetas.
- Memoria: no se especifica VRAM ni memoria por tarjeta en la informacion disponible; el repo completo ocupa 21,1 GB.
- GPU consumer: no aplica; los artefactos son para NPU Rockchip, no para CUDA.
- Opciones de despliegue: runtime RKNN de Rockchip; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| LLM-Qwen3-30B-A3B-T20 (este repo) | 30B totales / 3B activos | 20.480 por segmento | Apache 2.0 | RKNN para NPU RK1828 |
| Qwen/Qwen3-30B-A3B (modelo fuente) | 30B totales / 3B activos | No disponible en esta ficha | Apache 2.0 | Pesos originales para GPU/CPU |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo fuente, ya que la informacion proporcionada no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Los artefactos estan ligados al runtime RKNN v1.2.0 y a chips RK1828; no son portables a GPU o CPU sin reconversion.
- Es obligatorio usar los ficheros de la misma configuracion; mezclar segmentos de configuraciones distintas puede fallar.
- Verificar las sumas SHA-256 antes del despliegue; la model card exige que todas las entradas reporten OK.
- La cuantizacion w4a16 e int4 en KVCache puede degradar la calidad respecto a los pesos originales en precision completa; no se publican metricas de degradacion.
- No se documentan idiomas soportados, sesgos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse las atribuciones de Alibaba Cloud y el aviso de licencia al redistribuir.
- El software Rockchip Runtime y SDK se distribuye bajo sus propios terminos, separados de la licencia del modelo.
- El repositorio tiene 145 descargas y 0 likes; no hay evidencia de validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/LLM-Qwen3-30B-A3B-T20
- Modelo fuente: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Configuracion de despliegue: https://huggingface.co/UGREENDEV/LLM-Qwen3-30B-A3B-T20/tree/main/Qwen3-30B-A3B-w4a16-8-20480-normal-kv-int4-5cards
