# VOIDASI/voidasi-gpt-0.6b-gguf

## Resumen

VOIDASI GPT 0.6B GGUF es la distribucion cuantizada en formato GGUF del modelo VOIDASI/voidasi-gpt-0.6b, un checkpoint denso de 596.049.920 parametros construido sobre la arquitectura Qwen3-0.6B. Lo publica el usuario VOIDASI y esta pensado para ejecutarse con llama.cpp, llama-server y aplicaciones basadas en llama.cpp en CPU, portatil o telefono, sin necesidad de GPU ni de PyTorch.

El repositorio ofrece dos builds: Q4_K_M (396.706.304 bytes), recomendado como opcion de produccion, y Q8_0 (639.448.544 bytes) como referencia de calidad. El modelo es una vista previa de 0.6B, no el modelo de produccion de 8B del mismo proyecto, y esta orientado a comprobaciones de identidad, modo, limites y respuestas cortas.

Su relevancia practica esta en que documenta con mediciones reales el coste de cuantizar un checkpoint pequeno: Q4_K_M sube la perplejidad un 6,0% respecto a BF16, mientras que Q2_K se dispara a 1219,12 de perplejidad y fue retirado del repositorio. Es un caso util para quien necesite evaluar cuantizaciones agresivas en modelos sub-1B con datos reproducibles y no solo con afirmaciones de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-0.6B, transformer denso |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de llama-server; no se especifica maximo oficial en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (recomendado) y Q8_0; Q2_K e IQ3_XXS fueron medidos y rechazados |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint fuente en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso Qwen3-0.6B de 596.049.920 parametros. La conversion a GGUF se hizo con llama.cpp `convert_hf_to_gguf.py --outtype bf16` seguida de `llama-quantize`, con el engine en el build `b1-4ce0974`. El checkpoint fuente es `VOIDASI/voidasi-gpt-0.6b` en la revision `1f0e28d508388b1821e4c2a0a2040463b4119e6a`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Si se documenta la evaluacion de las cuantizaciones: perplejidad sobre `VOIDASI/voidasi-gpt-corpus` con `llama-perplexity -c 512 --chunks 30 -t 4`, obteniendo 88,41 en BF16, 93,73 en Q4_K_M (+6,0%), 160,36 en IQ3_XXS (+81%) y 1219,12 en Q2_K (+1279%). El calibrado de IQ3_XXS uso solo 303 KB de texto, por lo que esa medicion debe leerse como una observacion puntual y no como un veredicto sobre el formato.

## Capacidades

- Generacion de texto en ingles, con respuestas cortas y directas propias de un modelo de 0.6B.
- Compatibilidad con el chat template de Qwen3: el modelo emite un bloque think vacio antes de la respuesta, heredado de la plantilla, que el cliente debe eliminar o gestionar.
- Comprobaciones de identidad, de modo de operacion y de limites de comportamiento, segun la propia model card.
- Ejecucion local en CPU, portatil o telefono mediante llama.cpp, sin GPU y sin PyTorch.
- Servidor compatible con la API de chat completions de llama-server (endpoint `/v1/chat/completions`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni matematica avanzada en la informacion disponible.
- Multilingue: no disponible; solo se declara ingles (`en`).

## Casos de uso

- Pruebas de identidad y limites de un asistente: el modelo esta declarado explicitamente como adecuado para comprobaciones de identidad, modo y fronteras, por lo que sirve para validar plantillas de prompt y filtros de seguridad antes de pasar al modelo de 8B.
- Demo y prototipado en local sin GPU: con 0,39 GB de pesos en Q4_K_M y 292,44 tok/s de prompt en 4 vCPU, se puede levantar un chat funcional en un portatil o contenedor ligero sin infraestructura GPU.
- Integracion en aplicaciones de escritorio o moviles basadas en llama.cpp: al no requerir PyTorch y tener un binario de menos de 400 MB, encaja en distribuciones de apps locales con requisitos de memoria bajos.
- Servicio de respuestas cortas en entornos restringidos: las respuestas breves y simples son adecuadas para tareas de clasificacion ligera, etiquetado o contestacion de una linea donde no se necesita razonamiento largo.
- Referencia para evaluar pipelines de cuantizacion: el repositorio documenta hashes SHA-256, MANIFEST.json, scripts reproducibles (`scripts/export_gguf.py`, `scripts/publish_gguf.py`) y un notebook de Colab, por lo que se puede usar como caso base para medir perplejidad y throughput de otras cuantizaciones en modelos sub-1B.
- Backend de pruebas para clientes de la API: llama-server expone `/v1/chat/completions`, lo que permite desarrollar y depurar clientes OpenAI-compatibles con un modelo barato antes de apuntarlos a un modelo mayor.
- Pruebas de regresion de chat templates: el bloque think vacio heredado de Qwen3 permite verificar que los clientes lo eliminan o lo gestionan correctamente antes de migrar a modelos Qwen3 mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de perplejidad y velocidad de generacion con llama.cpp.

| Build | Perplejidad (corpus VOIDASI) | Cambio vs BF16 | Generacion 64 tokens |
|---|---:|---:|---:|
| BF16 sin cuantizar | 88,41 | - | no medido |
| Q4_K_M | 93,73 | +6,0% | 58,90 tok/s |
| IQ3_XXS (rechazado) | 160,36 | +81% | 29,40 tok/s |
| Q2_K (rechazado) | 1219,12 | +1279% | 66,37 tok/s |

Throughput medido en una maquina de 4 vCPU, 15 GB de RAM y sin GPU, con llama.cpp `b1-4ce0974` y `llama-bench -p 128 -n 64 -r 3 -t 4`:

| Cuantizacion | Prompt 128 tokens | Generacion 64 tokens |
|---|---:|---:|
| Q4_K_M | 292,44 tok/s | 58,90 tok/s |
| Q8_0 | 207,13 tok/s | 41,71 tok/s |

Las repeticiones varian con la carga de la maquina: en el mismo contenedor, Q4_K_M llego a medir 245,95 y 289,02 tok/s de prompt en ejecuciones posteriores. El rendimiento esta limitado por el ancho de banda de memoria, ya que deben leerse 0,39 GB por cada token generado.

## Requisitos de hardware

- VRAM: 0 GB en inferencia por CPU. En el repositorio solo se documenta ejecucion con llama.cpp en CPU; no se dan cifras de VRAM para despliegue en GPU.
- Memoria de trabajo: Q4_K_M ocupa 396.706.304 bytes y Q8_0 639.448.544 bytes. El entorno de referencia es 4 vCPU y 15 GB de RAM sin GPU.
- GPU recomendadas: no disponible. La model card afirma que no se necesita GPU ni PyTorch.
- Compatibilidad consumer: cabe en cualquier portatil, contenedor o telefono con mas de 0,4 GB libres de memoria para Q4_K_M.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), con API compatible con `/v1/chat/completions`. Tamien se menciona una demo Space en `VOIDASI/voidasi-gguf`. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: 292,44 tok/s de prompt y 58,90 tok/s de generacion para Q4_K_M en 4 vCPU; 207,13 tok/s de prompt y 41,71 tok/s de generacion para Q8_0. La generacion esta limitada por ancho de banda de memoria.

## Comparativa con modelos similares

No existen datos de benchmarks de tareas para este modelo, por lo que la comparativa se limita a especificaciones verificables.

| Modelo | Parametros | Formato | Contexto | Licencia | Rendimiento en tareas |
|---|---:|---|---|---|---|
| VOIDASI GPT 0.6B GGUF | 596.049.920 | GGUF (Q4_K_M, Q8_0) | 8192 en ejemplo de servidor; no se declara maximo oficial | Apache 2.0 | No disponible |
| Qwen3-0.6B (base arquitectonica) | 596.049.920 | Safetensors / GGUF | no disponible en la informacion | Apache 2.0 (segun la base declarada) | No disponible en la informacion |
| Modelos sub-1B GGUF alternativos | no disponible | GGUF | no disponible | no disponible | no disponible |

La unica comparacion solida que se puede hacer con la informacion proporcionada es frente a la propia base arquitectonica (Qwen3-0.6B) y frente a otras cuantizaciones del mismo checkpoint: Q2_K e IQ3_XXS se descartaron por perdida de calidad, con perplejidad de 1219,12 y 160,36 frente a 93,73 de Q4_K_M.

## Limitaciones y advertencias

- Es una vista previa de 0.6B, no el modelo de produccion de 8B del proyecto. No debe usarse como sustituto del modelo mayor.
- Las respuestas son cortas y simples por diseno; no se debe esperar razonamiento profundo, codigo ni conocimiento tecnico extenso.
- El modelo emite un bloque think vacio antes de la respuesta debido al chat template de Qwen3; hay que eliminar ese bloque o gestionarlo en el cliente.
- Las cuantizaciones se evaluaron solo por perplejidad, no por precision en tareas. La calidad real en tareas concretas esta sin medir.
- Q2_K se rompe a este tamano: perplejidad 1219,12 frente a 93,73 de Q4_K_M. Fue retirado del repositorio en lugar de publicarse con avisos.
- IQ3_XXS dio peor resultado en ambas dimensiones (160,36 de perplejidad y 29,40 tok/s) con una matriz de importancia calibrada con solo 303 KB de texto; el resultado podria cambiar con un conjunto mayor y alineado al dominio.
- Solo se declara soporte de ingles (`en`); no hay informacion sobre multilingue.
- La model card advierte de que el modelo no es una ASI, una superinteligencia ni un sistema consciente, y que la capa de conciencia de VOIDASI es simbolica.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion y conservacion de avisos, pero no se documentan excepciones adicionales.
- El repositorio no presenta descargas ni likes en el momento de la consulta (0 y 0), por lo que el soporte de la comunidad y la verificacion externa son limitados.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b-gguf
- Modelo base: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b
- Demo Space: https://huggingface.co/spaces/VOIDASI/voidasi-gguf
