# Xylolabs/Qwen3.5-4B-EXL3-5.0bpw

## Resumen
Qwen3.5-4B-EXL3-5.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen3.5-4B, publicada por Xylolabs. El checkpoint reduce el peso original a 4,5 GB mediante cuantización de 5,0 bits por peso (bpw), manteniendo la plantilla de conversación original del modelo base y la relación de cuantización explícita respecto a la revisión `851bf6e806` de Qwen.

La ficha es relevante para desarrolladores que despliegan modelos conversacionales en GPUs de consumo o en servidores con VRAM limitada, ya que una cuantización de 5 bpw permite cargar un modelo de ~4B parámetros en tarjetas de 8-12 GB con una pérdida de fidelidad medida frente a BF16 (KL medio de 0,0129 y concordancia top-1 del 94,96 % sobre ventanas de WikiText-2 y chat).

El metadato del Hub indica 2.229.234.688 parámetros en los pesos y un tamaño de repositorio de 4,5 GB. La librería de referencia es `exllamav3` y la licencia Apache-2.0. La model card no detalla idiomas soportados, ni benchmarks de capacidad (MMLU, HumanEval, GSM8K), ni datos de la arquitectura interna más allá de la herencia del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado en EXL3 (ExLlamaV3); arquitectura interna del base Qwen/Qwen3.5-4B no detallada en la información disponible |
| Parámetros totales | 2.229.234.688 (metadatos del Hub, pesos cuantizados) |
| Parámetros activos | No aplica (no consta que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 5,0 bits por peso (fichero `model.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 cargable con exllamav3) |

## Arquitectura y entrenamiento
Se trata de una copia cuantizada del checkpoint Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). La cuantización se realiza con ExLlamaV3 en formato EXL3 a 5,0 bpw, lo que produce un único fichero `model.safetensors` de 4,458711 GB. La model card no documenta detalles sobre la arquitectura del modelo base (número de capas, dimensión de atención, tipo de atención, uso de expertos, etc.) ni sobre el proceso de entrenamiento original (tokens, composición del dataset, RLHF/DPO).

El autor aporta una evaluación de fidelidad de la cuantización frente al modelo base en BF16, ejecutada con ExLlamaV3 1.7.5 sobre NVIDIA H200: 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out. Los resultados son KL de 0,009375556 (WikiText-2), 0,021002420 (chat) y 0,008405835 (held-out), con un KL medio de 0,012927937 y una concordancia top-1 media del 94,9552 %. No se indica qué método específico de calibración o ajuste se usó para obtener los pesos EXL3.

## Capacidades
- Generación de texto en modalidad conversacional y de completado: el checkpoint incluye la plantilla de chat original del modelo base.
- Hereda las capacidades del modelo Qwen/Qwen3.5-4B, aunque la model card no las enumera explícitamente; por tanto, no se puede confirmar desde la información disponible el soporte de razonamiento, código, matemáticas, visión o audio.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; el campo de idiomas del Hub aparece como no disponible.
- Capacidades especiales (thinking mode, visión, audio): no documentadas en la información disponible.
- Compatibilidad de ejecución con ExLlamaV3 (librería `exllamav3`) y con servidores que la soportan, como TabbyAPI.

## Casos de uso
- Despliegue local en GPUs de consumo: el fichero de 4,5 GB permite cargar un modelo conversacional de ~4B parámetros en tarjetas de 8-12 GB con ExLlamaV3, útil para prototipado y pruebas sin acceso a clusters.
- Servicio de chat en producción con múltiples peticiones concurrentes: al reducir el peso a 5 bpw, se libera VRAM para caché KV y batching, lo que ayuda a servir conversaciones multi-turno en un solo servidor.
- Evaluación de cuantizaciones: el autor publica KL y top-1 frente a BF16 sobre WikiText-2, chat y held-out, lo que permite usar este checkpoint como referencia para comparar configuraciones EXL3 (por ejemplo, 4,0 vs 5,0 bpw) en un proyecto propio.
- Integración en TabbyAPI: la model card proporciona comandos de descarga (`hf download`) y arranque (`./start.sh --model-name ...`), lo que facilita su incorporación en un endpoint OpenAI-compatible para aplicaciones existentes.
- Generación de texto y resumen en entornos con presupuesto de memoria: el formato EXL3 reduce el footprint frente a BF16, permitiendo ejecutar tareas de completado y resumen en máquinas con un único acelerador.
- Investigación de fidelidad de cuantización: usar el checkpoint como baseline de 5 bpw para medir degradación en tareas de chat frente al modelo base y decidir si conviene subir a un formato de mayor precisión.

## Benchmarks y rendimiento

| Modelo | Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 5.0 bpw | EXL3 5,0 bpw | 4,458711 GB | 0,009375556 | 0,021002420 | 0,008405835 | 0,012927937 | 94,9552 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La tabla anterior mide únicamente fidelidad de la cuantización frente al modelo base en BF16, no rendimiento en tareas.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero de pesos ocupa 4,458711 GB; en la práctica se requiere VRAM adicional para caché KV y overhead del runtime ExLlamaV3. La model card no proporciona cifras de VRAM total recomendada ni de longitud de contexto, por lo que no se puede dar una cifra exacta.
- GPU recomendadas: el autor realizó la evaluación de fidelidad en NVIDIA H200; no se indican GPU recomendadas oficialmente para inferencia.
- GPU de consumo: por el tamaño del fichero (4,5 GB), el checkpoint es candidato a caber en GPU de consumo de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB), siempre que el runtime ExLlamaV3 soporte la arquitectura de la GPU; esto no está confirmado en la model card.
- Opciones de despliegue: ExLlamaV3 (librería `exllamav3`) y TabbyAPI (el autor indica cargarlo en el directorio `models` de TabbyAPI). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamaño | Licencia | Benchmarks de capacidad | Notas |
|---|---|---:|---|---|---|
| Qwen/Qwen3.5-4B (base) | BF16 | No disponible en la información | No disponible en la información | No disponible | Checkpoint de referencia; el autor indica la revisión `851bf6e806` |
| Xylolabs Qwen3.5-4B-EXL3-5.0bpw | EXL3 5,0 bpw | 4,458711 GB | Apache-2.0 | KL medio 0,0129; top-1 94,96 % frente a BF16 | Checkpoint evaluado en esta ficha |
| Otras cuantizaciones de Qwen3.5-4B | No disponible | No disponible | No disponible | No disponible | No se referencian en la información disponible |

No se dispone de datos sobre cuantizaciones alternativas (4,0 bpw, EXL2, GGUF Q4/Q5) del mismo modelo base ni de modelos comparables de 4B parámetros en la información proporcionada.

## Limitaciones y advertencias
- Al ser una cuantización de 5,0 bpw, introduce divergencia respecto a BF16 (KL medio 0,0129 y top-1 del 94,96 % sobre los corpus evaluados); tareas sensibles a precisión pueden degradarse.
- La evaluación de fidelidad se realizó en H200 con ExLlamaV3 1.7.5; los resultados en otras GPU, versiones de la librería o backends de cuantización pueden diferir.
- No hay benchmarks de capacidad (razonamiento, código, matemáticas, contexto largo) publicados en la información disponible, por lo que el uso en producción para esas tareas requiere validación propia.
- Idiomas soportados y longitud de contexto no están documentados en la ficha.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y avisos; se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- Uso de un checkpoint cuantizado con una librería específica (exllamav3) implica dependencia del runtime y de su soporte de GPU; no hay documentación de portabilidad a otros motores de inferencia.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta, sin señales de comunidad que respalden su uso extendido.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de assets y cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (referenciados en la model card): `BENCHMARKS.md` y `accuracy-by-size.csv` dentro del repositorio del modelo
- Licencia y avisos: `LICENSE` y `NOTICE` dentro del repositorio del modelo
