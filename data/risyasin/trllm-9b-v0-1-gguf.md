# risyasin/trllm-9B-v0.1-GGUF

## Resumen

trllm-9B-v0.1-GGUF es la version cuantizada en formato GGUF del modelo risyasin/trllm-9B-v0.1, un modelo de instrucciones matematicas en turco basado en Qwen3.5-9B. Lo publica el usuario risyasin bajo licencia Apache-2.0 y esta disenado para resolver problemas matematicos en turco siguiendo un formato de respuesta estructurado con etiquetas de pensamiento y respuesta numerica final.

El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) y una ventana de contexto que no se detalla en la informacion disponible. Su relevancia radica en que ofrece una alternativa especializada para razonamiento matematico en turco, un idioma con menos recursos que el ingles, con un rendimiento destacado en el leaderboard turco OpenLLM Turkish v0.2 (puesto #2 en la instantanea del 19 de diciembre de 2026, comparacion local no oficial).

La publicacion incluye tres cuantizaciones de texto (Q4_K_M, Q5_K_M y Q8_0), un proyector de vision heredado del modelo base (mmproj-BF16.gguf) y un Modelfile para Ollama, lo que facilita su despliegue local en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles especificos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (texto); BF16 para el proyector de vision (mmproj) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en FP16 no se distribuye en este repo |

## Arquitectura y entrenamiento

El modelo es una adaptacion por instruction tuning (SFT) del modelo base Qwen3.5-9B, orientada a la resolucion de problemas matematicos en turco. La arquitectura subyacente es la de Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parametros; no se proporcionan detalles adicionales sobre capas, atencion o innovaciones tecnicas concretas en la informacion disponible.

El entrenamiento se realizo mediante supervised fine-tuning (SFT) con datos de matematicas e instrucciones, segun las etiquetas del repositorio (`math`, `sft`, `instruction-tuning`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El formato de respuesta esperado es `Düşünce: ...` (pensamiento) seguido de `Cevap: ...` (respuesta) con el resultado numerico, y el prompt de sistema recomendado es: "Sen Türkçe matematik problemlerini adım adım çözen bir asistansın. Her zaman Türkçe yanıt ver."

Las cuantizaciones GGUF se generaron a partir del mismo GGUF F16 del modelo fusionado en FP16, y el proyector de vision se hereda del modelo base Qwen3.5-9B-GGUF sin reevaluacion.

## Capacidades

- Generacion de texto y razonamiento matematico en turco, con resolucion paso a paso.
- Modo de pensamiento estructurado mediante etiquetas think (el formato `Düşünce:` / `Cevap:`).
- Instrucciones conversacionales (etiqueta `conversational`).
- Capacidades de vision heredadas del modelo base, mediante el proyector `mmproj-BF16.gguf` (pipeline `image-text-to-text`).
- Soporte de plantilla de chat de Qwen3.5 incluida en el GGUF (habilitada por defecto en llama.cpp con `--jinja`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Tutoria de matematicas en turco: el modelo resuelve problemas aritmeticos y de razonamiento paso a paso, mostrando el pensamiento antes de la respuesta numerica, lo que lo hace adecuado para entornos educativos donde se requiere explicar el proceso.
- Despliegue local en portatiles o estaciones de trabajo: las cuantizaciones Q4_K_M (5,63 GB) y Q5_K_M (6,47 GB) permiten ejecutar el modelo en GPU de consumo con VRAM moderada mediante llama.cpp u Ollama.
- Integracion en asistentes conversacionales en turco: el modelo mantiene el idioma turco de forma consistente gracias al prompt de sistema y al ajuste especifico, util para aplicaciones de atencion al cliente con consultas cuantitativas.
- Evaluacion comparativa de modelos turcos: sirve como referencia para investigacion en NLP turco, dado que el modelo base fue evaluado con el harness oficial OpenLLM Turkish v0.2.
- Procesamiento de imagenes con contenido matematico: gracias al proyector de vision heredado, puede recibir imagenes (por ejemplo, problemas escritos o diagramas) junto con texto, aunque la calidad de esta capacidad no ha sido reevaluada tras la cuantizacion.
- Generacion de respuestas estructuradas para pipelines automatizados: el formato fijo `Düşünce:` / `Cevap:` facilita el parseo de la respuesta numerica en sistemas de correccion automatica o validacion de ejercicios.
- Prototipado rapido con Ollama: el repositorio incluye un `Modelfile` que permite ejecutar el modelo con `ollama run risyasin/trllm-9B-v0.1:q4_K_M` sin configuracion adicional.

## Benchmarks y rendimiento

El modelo base en FP16 fue evaluado con el harness oficial OpenLLM Turkish Leaderboard v0.2 (ejecucion completa, sin limite):

| Tarea | Puntuacion (%) | Protocolo |
|---|---:|---|
| MMLU | 68,68 | 5-shot, acc |
| TruthfulQA | 50,55 | 0-shot, mc2 acc |
| ARC | 56,91 | 25-shot, acc_norm |
| HellaSwag | 56,28 | 10-shot, acc_norm |
| GSM8K | 75,40 | 5-shot, strict-match |
| Winogrande | 59,95 | 10-shot, acc |
| **Media** | **61,30** | media de las seis tareas |

Segun la model card, en la instantanea del 19 de diciembre de 2026 de `malhajar/results_v0.2` el modelo base ocuparia el puesto #2 (comparacion local, no entrada oficial del leaderboard). Las conversiones GGUF no han sido reevaluadas, y la cuantizacion puede alterar las puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto ni KV cache):
  - Q4_K_M: ~5,63 GB.
  - Q5_K_M: ~6,47 GB.
  - Q8_0: ~9,53 GB.
  - Proyector de vision (mmproj BF16): ~0,92 GB adicionales si se usa entrada de imagen.
- GPU recomendadas: no se especifican en la documentacion. Por tamano, Q4_K_M y Q5_K_M caben en GPU de consumo de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); Q8_0 requiere al menos 10-12 GB de VRAM libre.
- Cabe en GPU de consumo: si, con Q4_K_M y Q5_K_M en tarjetas de 8 GB o mas (con margen limitado en 8 GB para Q5_K_M).
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante el `Modelfile` incluido). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trllm-9B-v0.1-GGUF | ~9B | No disponible | Media 61,30 en OpenLLM Turkish v0.2 (modelo base FP16) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | ~9B | No disponible | No disponible en la informacion | No disponible en la informacion | Modelo base del que deriva |
| Otros modelos turcos del leaderboard v0.2 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa detallada con alternativas concretas; la unica referencia es la posicion #2 local en la instantanea del leaderboard turco v0.2.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en turco y matematicas, puede tener un rendimiento limitado en otros dominios o idiomas.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en tareas matematicas el formato de respuesta numerica puede dar falsa confianza si el razonamiento intermedio es incorrecto.
- Limitaciones de contexto o idioma: el modelo esta orientado al turco (unico idioma declarado); la longitud de contexto no se especifica.
- Restricciones de licencia: los pesos son Apache-2.0, heredada del modelo base, pero la model card advierte de que las fuentes de datos y las condiciones de licencia de los datos estan documentadas en la model card del modelo fuente y deben verificarse antes de redistribucion o uso comercial.
- Caveat para produccion: las cuantizaciones GGUF no han sido reevaluadas; las puntuaciones de benchmarks corresponden al modelo base en FP16 y pueden degradarse tras la cuantizacion. El proyector de vision se hereda sin reevaluacion, por lo que su calidad en tareas de imagen no esta verificada para este modelo ajustado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/risyasin/trllm-9B-v0.1-GGUF
- Modelo base: https://huggingface.co/risyasin/trllm-9B-v0.1
- Resultados de evaluacion del modelo base: https://huggingface.co/risyasin/trllm-9B-v0.1/blob/main/evaluation/openllm_turkish_v0.2_results.json
- Model card del modelo fuente (fuentes de datos y licencias): https://huggingface.co/risyasin/trllm-9B-v0.1
- Repositorio de resultados del leaderboard turco v0.2: https://huggingface.co/malhajar/results_v0.2
- Modelo base Qwen3.5-9B-GGUF (origen del proyector de vision): no se proporciona URL especifica en la informacion disponible.
