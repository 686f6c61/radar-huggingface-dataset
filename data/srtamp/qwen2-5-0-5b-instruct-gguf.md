# SrtaMP/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Qwen2.5-0.5B-Instruct, publicado por la usuaria SrtaMP (Eva Medina Pérez) en Hugging Face. El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only de 494 millones de parámetros (aproximadamente 0,5B) ajustado para instrucciones, pensado para tareas conversacionales ligeras y despliegue en hardware muy modesto.

Este repositorio no introduce un modelo nuevo, sino que ofrece dos cuantizaciones listas para usar con llama.cpp y LM Studio: Q8_0 (531,07 MB) y Q4_K_M (397,81 MB), generadas a partir de una conversión F16 del modelo original mediante `convert_hf_to_gguf.py` y `llama-quantize`. La plantilla de chat va incluida en el GGUF (`tokenizer.chat_template`), lo que simplifica la integración.

Su relevancia es práctica: permite ejecutar un modelo conversacional de ~0,5B en CPU o GPUs integradas con menos de 1 GB de disco, útil para prototipos, pruebas de concepto y entornos con recursos muy limitados. La licencia Apache 2.0 del modelo base facilita su redistribución y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (formato GGUF) |
| Idiomas soportados | Espanol (es) e ingles (en), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de 494 millones de parámetros, ajustado para seguir instrucciones y mantener conversaciones multi-turno. La model card del repositorio no documenta detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo original.

El trabajo de este repositorio consiste exclusivamente en la cuantización: se convirtió el modelo base a F16 con `convert_hf_to_gguf.py` (llama.cpp, commit `58a8fd55d`) y se generaron las variantes Q8_0 y Q4_K_M con `llama-quantize` (llama.cpp build 13494, commit `22089e2be`). La plantilla de chat se incluye dentro del propio fichero GGUF.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, segun los idiomas declarados.
- Seguimiento de instrucciones y conversaciones multi-turno (modelo Instruct).
- Ejecucion local en CPU o GPU integrada mediante llama.cpp y LM Studio.
- Plantilla de chat embebida en el GGUF, sin necesidad de configurarla manualmente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas para este repositorio.
- Capacidades multimodales (vision, audio): no disponibles (modelo solo de texto).
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo puede gestionar dialogos basicos en espanol e ingles con menos de 1 GB de disco, ideal para pruebas de concepto en equipos sin GPU dedicada.
- Educacion y aprendizaje de IA generativa: el repositorio es un trabajo de clase de 2º DAM que documenta el flujo completo de conversion y cuantizacion, util como ejemplo practico de llama.cpp.
- Despliegue en entornos con recursos limitados: con la cuantizacion Q4_K_M (397,81 MB) cabe en portatiles, Raspberry Pi o contenedores pequenos para tareas de generacion de texto sencillas.
- Generacion de texto auxiliar en aplicaciones de escritorio: integrable via LM Studio o llama.cpp para resumenes cortos, reescritura o clasificacion simple de texto.
- Filtrado y etiquetado ligero de contenido: adecuado para tareas de clasificacion o extraccion de informacion en pipelines donde la latencia y el coste importan mas que la precision maxima.
- Base para experimentos de ajuste fino o comparativas de cuantizacion: al ser Apache 2.0 y de tamano reducido, sirve como punto de partida para medir el impacto de Q8_0 frente a Q4_K_M en calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta una validacion cualitativa: una bateria de 8 preguntas con temperatura 0 ejecutada en LM Studio 0.4.26 sobre un Intel Core Ultra 7 155H con 31 GB de RAM y GPU Intel Arc, con resultados Q8_0 x/8 y Q4_K_M x/8 (el numero de aciertos no se detalla en la informacion proporcionada).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,4 GB para Q4_K_M y 0,53 GB para Q8_0 en disco; en ejecucion se anade una sobrecarga moderada de contexto y buffers.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Probado con GPU integrada Intel Arc.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: llama.cpp, LM Studio (probado en version 0.4.26), y cualquier runtime compatible con GGUF. El repositorio incluye el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Equipo de validacion documentado: Intel Core Ultra 7 155H, 31 GB de RAM, Windows 11, GPU Intel Arc.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SrtaMP/Qwen2.5-0.5B-Instruct-GGUF | ~0,5B | No disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | Cuantizacion del base Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | No disponible | Apache 2.0 | safetensors | Modelo base oficial de Alibaba Qwen |
| Otros modelos ~0,5B GGUF | ~0,5B | No disponible | Variable | GGUF | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo muy pequeno (0,5B): la calidad de generacion es limitada en comparacion con modelos de mayor tamano; la cuantizacion a 4 bits (Q4_K_M) puede reducir aun mas la calidad.
- Validacion muy limitada: solo 8 preguntas, una unica ejecucion y un solo equipo; no hay evidencia de robustez en produccion.
- Riesgo de alucinacion elevado por el tamano reducido del modelo.
- Longitud de contexto no documentada en la informacion proporcionada; conviene verificarla antes de usarlo en tareas que requieran contexto largo.
- Idiomas declarados: espanol e ingles; el rendimiento en otros idiomas no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar la atribucion al modelo base Qwen.
- No hay soporte documentado de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SrtaMP/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
