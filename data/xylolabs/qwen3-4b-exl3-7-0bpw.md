# Xylolabs/Qwen3-4B-EXL3-7.0bpw

## Resumen

Xylolabs/Qwen3-4B-EXL3-7.0bpw es una cuantizacion en formato EXL3 (7,0 bits por peso) del modelo Qwen/Qwen3-4B, publicada por Xylolabs para su uso con la libreria ExLlamaV3. El modelo base es un transformer denso de la familia Qwen3, con aproximadamente 2.175 millones de parametros segun los metadatos del Hub y una licencia Apache-2.0 que permite uso comercial. El checkpoint pesa 4,35 GB en safetensors.

El objetivo de esta publicacion es ofrecer una version de 7,0 bpw que reduce el espacio en disco y la VRAM necesaria frente al BF16 original (unos 8 GB para 4B parametros) manteniendo una divergencia KL muy baja respecto al modelo de referencia. Segun la model card, la cuantizacion alcanza un Mean KL de 0,000804 y un Mean top-1 del 99,06 % medido con ExLlamaV3 1.7.5 sobre una H200.

Es relevante ahora porque permite desplegar un modelo de 4B con calidad casi identica al original en GPUs de consumo, usando TabbyAPI como servidor compatible con la API de OpenAI y el ecosistema ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 2.175.424.896 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 a 7,0 bits por peso (bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion del checkpoint Qwen/Qwen3-4B (revision `1cfa9a72`) en formato EXL3, disenado para ExLlamaV3 y consumido mediante TabbyAPI. La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo base; unicamente indica el origen (Qwen3-4B) y el metodo de compresion (EXL3, 7,0 bits por peso). No se especifica informacion sobre RLHF, DPO ni composicion del dataset.

La innovacion principal de esta publicacion es la propia cuantizacion EXL3 de Xylolabs: un esquema de pesos de 7,0 bpw con una evaluacion de perdida de fidelidad frente a BF16. Segun los datos aportados, la divergencia KL media es de 0,000804 y el acierto top-1 medio del 99,06 %, medidos con ExLlamaV3 1.7.5 en una NVIDIA H200 sobre 8 ventanas de WikiText-2, 8 ventanas held-out y 2 ventanas de chat.

## Capacidades

- Generacion de texto y conversacion en el formato del modelo base Qwen3-4B.
- Razonamiento y generacion de codigo, heredados del modelo base (no se documentan capacidades concretas en la model card).
- Soporte de modo "thinking" mediante las etiquetas think, si el modelo base y la plantilla de chat lo habilitan.
- No se documenta tool calling, function calling, vision ni audio en la informacion disponible.
- Capacidades multilingues no documentadas en esta ficha.
- Compatible con servidores de inferencia ExLlamaV3 (TabbyAPI).

## Casos de uso

- Despliegue local en GPU de consumo: el checkpoint de 4,35 GB cabe en tarjetas de 8 GB de VRAM con un contexto moderado, lo que permite ejecutar un 4B con calidad cercana al BF16 en equipos de desarrollo sin GPU de datacenter.
- Servidor compatible con la API de OpenAI: mediante TabbyAPI, el modelo se expone como endpoint de chat completions y se puede integrar en aplicaciones existentes que ya consumen esa API.
- Prototipado de asistentes conversacionales: el modelo admite generacion de chat, por lo que sirve para validar flujos multi-turno en entornos de pruebas antes de pasar a modelos mayores.
- Evaluacion de cuantizaciones: los datos de KL y top-1 publicados permiten usarlo como referencia para comparar el impacto de distintas configuraciones de bpw sobre el modelo Qwen3-4B.
- Generacion de codigo en entornos aislados: se puede integrar en herramientas locales de autocompletado o revision de codigo cuando no se requiere un modelo de mayor tamano.
- Pipelines de inferencia en produccion con ExLlamaV3: al ser un checkpoint EXL3 nativo, encaja directamente en despliegues servidos con ExLlamaV3 y TabbyAPI sin conversion adicional.
- Educacion e investigacion: permite estudiar el efecto de la cuantizacion de 7 bpw sobre un modelo denso de 4B con metricas de fidelidad publicadas.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a BF16 (ExLlamaV3 1.7.5, NVIDIA H200):

| Metrica | Valor |
|---|---|
| WikiText-2 KL | 0,000626860 |
| Held-out KL | 0,001189365 |
| Chat KL | 0,000595513 |
| Mean KL | 0,000803912 |
| Mean top-1 | 99,0601 % |
| Tamano del archivo | 4,350978 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamano del checkpoint: 4,35 GB en disco, lo que implica un requisito de VRAM base cercano a 4,5 GB para los pesos.
- VRAM adicional para la cache KV; no se dispone del valor de longitud de contexto para estimarla con precision.
- Cabe en GPUs de consumo de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 2080), siempre que se ajuste el contexto y el batch.
- GPUs recomendadas: no se especifican en la documentacion; los benchmarks se realizaron en una NVIDIA H200.
- Opciones de despliegue: TabbyAPI y ExLlamaV3 (segun la model card, con el comando `hf download` y `./start.sh --model-name Qwen3-4B-EXL3-7.0bpw`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-EXL3-7.0bpw | ~2,18 M (metadatos) | EXL3 7,0 bpw | 4,35 GB | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B (BF16) | mismo modelo base | BF16 | ~8 GB | Apache-2.0 | Hugging Face |
| ExLlamaV3 / TabbyAPI como runner | no aplica | no aplica | no aplica | no disponible | GitHub |

No se dispone de datos comparativos adicionales (contexto, benchmarks de tareas) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: introduce una perdida minima, pero medible, de fidelidad respecto a BF16 (Mean KL 0,000804).
- La model card no documenta sesgos, idiomas soportados, contexto maximo ni riesgos de alucinacion.
- Uso restringido al ecosistema ExLlamaV3/TabbyAPI: no es un GGUF y no puede cargarse directamente en llama.cpp ni Ollama.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio.
- El repositorio no registra descargas ni likes, por lo que no existe validacion de la comunidad en el momento de la consulta.
- No hay resultados de benchmarks de tareas, solo metricas de fidelidad frente a BF16.
- Para produccion, conviene validar el comportamiento real del modelo base Qwen3-4B (plantilla de chat, manejo de etiquetas think, longitud de contexto) antes de su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-7.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de assets (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: BENCHMARKS.md (referenciado en la model card)
- CSV de accuracy: accuracy-by-size.csv (referenciado en la model card)
