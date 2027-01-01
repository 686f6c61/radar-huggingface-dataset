# Xylolabs/Qwen3.5-4B-Base-EXL3-5.0bpw

## Resumen

Qwen3.5-4B-Base-EXL3-5.0bpw es una version cuantizada en EXL3 (formato nativo de ExLlamaV3) a 5 bits por peso del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 de Qwen (Alibaba), con arquitectura de transformer denso y un total de 2.229.234.688 parametros en los metadatos del Hub. La cuantizacion reduce el checkpoint a un unico fichero `model.safetensors` de 4,458 GB (repositorio de 4,5 GB), lo que facilita su despliegue en GPUs de consumo con motores basados en ExLlamaV3.

La ficha se orienta a desarrolladores que quieren ejecutar un modelo de ~2,2B parametros con contexto y capacidades de la familia Qwen3.5 en local, usando TabbyAPI como servidor de inferencia. La quantizacion emplea 5,0 bits por peso de media, con capas de vision (si existen en el modelo base) a 6 bpw, y se evalua la perdida de fidelidad frente a BF16 mediante KL divergence y top-1 agreement.

Es relevante ahora porque ExLlamaV3 es la nueva generacion de motores de cuantizacion de larga duracion (sucesor de EXL2), y Xylolabs publica pesos listos para usar con metricas de fidelidad frente a BF16, algo poco comun en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B-Base) |
| Parametros totales | 2.229.234.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5,0 bpw (6 bpw en capas de vision elegibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-4B-Base: un transformer denso con 2.229.234.688 parametros. No se dispone de detalles sobre el numero de capas, dimension de atencion, tipo de atencion (full attention o hibrida) ni vocabulario en la informacion proporcionada. El modelo base se identifica con el commit `1001bb4d826a52d1f399e183466143f4da7b741b`.

El entrenamiento corresponde al del modelo base (no disponible en esta informacion). La contribucion de esta ficha es la cuantizacion: pesos EXL3 a 5,0 bits por peso generados con ExLlamaV3, un formato de cuantizacion con escalas por grupo y cuantizacion en punto fijo que busca reducir el error frente a BF16. La evaluacion publicada indica una perdida muy baja con respecto a BF16 (ver tabla de benchmarks). No hay informacion sobre el proceso de calibracion (datos de calibracion, grupos, capas excluidas) aparte de que las capas de vision elegibles usan 6 bpw.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Capacidades multimedia: no disponible en la model card; se menciona que existen capas de vision elegibles con cuantizacion a 6 bpw, pero no se detalla el soporte multimodal.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible. No se describen modos think, audio ni vision.

## Casos de uso

- Inferencia local en GPU de consumo: el checkpoint cabe en una GPU con 8-12 GB de VRAM gracias a su tamano de 4,5 GB en disco y al formato EXL3 optimizado para GPUs NVIDIA. Uso tipico: asistente de codigo o chat local.
- Servidor de generacion de texto con TabbyAPI: la model card indica el flujo de descarga con `hf download` y arranque con `./start.sh --model-name`, lo que permite exponer el modelo como API compatible con OpenAI para multiples clientes.
- Prototipado de pipelines de texto en entornos con VRAM limitada: sirve como sustituto economico de modelos mayores durante desarrollo y pruebas antes de pasar a produccion con un modelo base en BF16 o FP8.
- Evaluacion de fidelidad de cuantizacion: util para investigadores que quieran comparar KL divergence y top-1 agreement de EXL3 5 bpw frente a otras cuantizaciones (GPTQ, AWQ) del mismo modelo base.
- Generacion de texto en scripts batch: al cargar un unico `model.safetensors` de 4,5 GB, se reduce el tiempo de carga y el espacio en disco frente al modelo base completo.
- Base para fine-tuning ligero o extraccion de embeddings (si el modelo base lo soporta): no disponible confirmarlo en esta informacion; verificar con el modelo base antes de uso en produccion.

## Benchmarks y rendimiento

La model card incluye una evaluacion de fidelidad de cuantizacion con ExLlamaV3 1.7.5 sobre NVIDIA H200, sobre 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas reservadas (held-out). Compara la cuantizacion con el modelo en BF16:

| Quant | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 5.0 bpw | `model.safetensors` | 4,458711 GB | 0,005415717 | 0,007266687 | 0,006599977 | 0,006427460 | 95,9627% |

No se han publicado en la informacion disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Tampoco hay comparacion directa con otras cuantizaciones (GPTQ, AWQ, EXL2) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para pesos EXL3 5 bpw a 4,5 GB en disco, mas overhead de KV cache y activaciones. El KV cache depende de la longitud de contexto, que no esta disponible; para contexto largo, asumir 2-4 GB adicionales.
- GPU recomendadas: la model card cita evaluacion en NVIDIA H200, pero el tamano del modelo permite GPUs mucho menores. Para contexto corto-medio es razonable en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 12GB, RTX 4080 16GB y RTX 4090 24GB. En GPUs de datacenter: A10, L4, L40S, A100 y H100/H200 con RAM de sobra.
- Cabe en consumer GPU: si, en GPUs NVIDIA con 8-12 GB de VRAM (contexto corto). Con 16-24 GB hay margen para contexto y batching.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (indicado en la model card). No se proporciona soporte para llama.cpp, Ollama, vLLM o TGI en la informacion disponible; EXL3 requiere motores compatibles con ExLlamaV3.
- Latencia y throughput estimados: no disponibles. No se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-EXL3-5.0bpw | 2.229.234.688 | no disponible | EXL3 5,0 bpw (6 bpw vision) | Apache-2.0 | Hugging Face (repo publico) |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | BF16/FP16 (original) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo modelo (GPTQ, AWQ) | no disponible | no disponible | GPTQ/AWQ | Apache-2.0 | no disponible en esta informacion |

La unica comparativa solida es frente al modelo base en BF16, ya que no se dispone de datos de otros modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada. El modelo base es Apache-2.0, por lo que las obligaciones de licencia son permisivas para uso comercial con atribucion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al ser heredados del modelo base, revisar la model card de Qwen/Qwen3.5-4B-Base para sesgos y contenidos sensibles.
- Riesgo de alucinacion: no se documenta. El modelo tiene 2,2B parametros y es de tipo base, por lo que la tendencia a alucinar puede ser alta en tareas factuales; validar en uso en produccion.
- Limitaciones de contexto o idioma: longitud de contexto no disponible; comprobar en el modelo base. Idiomas no documentados; no asumir soporte multilingue sin verificar.
- Restricciones de licencia: Apache-2.0 permite uso comercial con preservacion de avisos de copyright y avisos de licencia. El NOTICE del repositorio cita Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.
- Dependencia de ExLlamaV3: los pesos EXL3 requieren motores compatibles (ExLlamaV3, TabbyAPI). No son directamente utilizables con llama.cpp ni Ollama.
- Fidelidad de cuantizacion: el Mean top-1 frente a BF16 es del 95,96%, por lo que existe un ~4% de divergencia de token top-1 en la evaluacion; en tareas sensibles, considerar fp16/bf16 o cuantizaciones de mayor bit.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha; el modelo esta recien creado (2027-01-01) y no tiene historial de uso en comunidad. Validar la calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/tree/1001bb4d826a52d1f399e183466143f4da7b741b
- TabbyAPI (motor de inferencia): https://github.com/theroyallab/tabbyAPI
- Repositorio de assets Xylolabs (referenciado en la model card): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Ficheros de benchmark indicados en la model card: `BENCHMARKS.md`, `accuracy-by-size.csv` (rutas relativas al repositorio, no hay URL absoluta publicada en la informacion disponible)
