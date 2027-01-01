# Xylolabs/Qwen3-4B-EXL3-5.0bpw

## Resumen

Qwen3-4B-EXL3-5.0bpw es una cuantizacion EXL3 (ExLlamaV3) a 5,0 bits por peso (bpw) del modelo Qwen/Qwen3-4B, publicada por Xylolabs. El checkpoint ocupa 3,345 GB en formato `safetensors` con `model.safetensors` como unico archivo de pesos, lo que reduce el espacio en disco y la VRAM necesarios frente al modelo base en BF16. La cuantizacion esta pensada para cargarse con la libreria `exllamav3` (por ejemplo, en TabbyAPI) y ejecutarse en GPU mediante los kernels de ExLlamaV3.

El modelo hereda la arquitectura Qwen3 del base (transformer denso de 4B), por lo que cubre generacion de texto, conversacion, razonamiento y codigo, y conserva las capacidades del Qwen3-4B original. El autor no documenta el contexto, los idiomas ni los parametros exactos del base en esta ficha; todo lo que no aparece en la informacion disponible se marca como no disponible.

Es relevante para desarrolladores que quieren desplegar Qwen3-4B con menos memoria y con la calidad preservada: el autor reporta una desviacion KL media de 0,014646304 y un top-1 medio del 96,2443 % en ExLlamaV3 1.7.5 sobre NVIDIA H200 frente a BF16, medidos con 8 ventanas de WikiText-2, 8 held-out y 2 de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B); no se detalla en la ficha |
| Parametros totales | 1.672.640.896 segun metadatos del Hub (no coinciden con los 4B del nombre del base; no disponible la explicacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 a 5,0 bpw (5 bits por peso); 5-bit segun tags |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (EXL3, libreria `exllamav3`); archivo unico `model.safetensors` de 3,345409 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen3-4B (commit `1cfa9a72`) mediante EXL3, el formato de cuantizacion de ExLlamaV3. No se especifica en la ficha el metodo exacto de cuantizacion (por ejemplo, si usa group size, calibracion o transformadas), ni los datos de calibracion empleados. El autor indica que las mediciones de precision se hicieron con ExLlamaV3 1.7.5 sobre NVIDIA H200, comparando 8 ventanas de WikiText-2, 8 held-out y 2 de chat frente a BF16.

No hay informacion sobre el entrenamiento del modelo base en esta ficha (numero de tokens, composicion del dataset, RLHF/DPO). Tampoco se documentan innovaciones tecnicas especificas del base.

## Capacidades

- Generacion de texto y conversacion: hereda las capacidades del Qwen3-4B base (generacion autoregresiva y estilo conversacional, segun los tags `text-generation` y `conversational`).
- Razonamiento: el base Qwen3 incluye modo de razonamiento con etiquetas think; la ficha no lo detalla, pero el checkpoint conserva el modelo original.
- Codigo y matematicas: capacidades propias del Qwen3-4B base; no se documentan resultados en esta ficha.
- Tool calling / function calling: no confirmado en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Multilingue: no disponible (idiomas no listados).
- Capacidades especiales: ninguna documentada de forma independiente en esta ficha.

## Casos de uso

- Despliegue de Qwen3-4B en GPU con memoria limitada: al ocupar 3,345 GB de pesos, es util cuando no se puede cargar el base en BF16 junto al KV cache y el resto de componentes de inferencia.
- Servidor de chat local con TabbyAPI: el flujo documentado descarga el checkpoint en `models/` y lo carga con `./start.sh --model-name Qwen3-4B-EXL3-5.0bpw`, adecuado para pruebas de inferencia en un solo nodo GPU.
- Prototipado de aplicaciones conversacionales: con una perdida de calidad medida de KL media 0,0146 y top-1 96,24 % frente a BF16, sirve para asistentes y generacion de texto donde se acepta una pequena degradacion a cambio de menor huella de memoria.
- Evaluacion de cuantizaciones EXL3: sirve como referencia para comparar la familia ladder de Xylolabs (el autor publica un CSV y graficos de KL frente al tamano del checkpoint).
- Pipelines de generacion de texto en produccion con vLLM/ExLlamaV3: util si el entorno ya usa `exllamav3` y se busca minimizar VRAM con un formato nativo de ExLlama.
- Analisis experto de modelos Qwen3 en entornos de investigacion: al tratarse de una cuantizacion de un checkpoint publico (commit `1cfa9a72`), facilita replicar experimentos con menos recursos que el BF16.

## Benchmarks y rendimiento

El autor publica una tabla de precision de la cuantizacion frente a BF16 (8 ventanas de WikiText-2, 8 held-out y 2 de chat, ExLlamaV3 1.7.5 en NVIDIA H200):

| Quant | File | Size | WikiText-2 KL | Held-out KL | Chat KL | Mean KL | Mean top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 5.0 bpw | `model.safetensors` | 3,345409 GB | 0,011270836 | 0,020661320 | 0,012006756 | 0,014646304 | 96,2443 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No hay comparativas con otras cuantizaciones en la ficha, salvo la referencia a un CSV (`accuracy-by-size.csv`) y una grafica de KL media frente al tamano del checkpoint.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 3,345 GB; sumar KV cache y overhead de ejecucion (depende de la longitud de contexto, no especificada).
- GPU recomendadas: el autor ha medido en NVIDIA H200; la arquitectura es compatible con GPUs NVIDIA con soporte de ExLlamaV3; no se listan GPUs concretas.
- GPU consumer: no confirmado en la informacion proporcionada; con 3,345 GB de pesos, el requisito de VRAM es bajo, aunque el soporte de cuantizacion EXL3 depende de la libreria y del hardware.
- Despliegue: ExLlamaV3 y TabbyAPI (documentado en la ficha); no se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-EXL3-5.0bpw | 1.672.640.896 (metadatos Hub) | No disponible | EXL3 5,0 bpw | Apache-2.0 | Hugging Face, `exllamav3` |
| Qwen/Qwen3-4B (base) | No disponible en la ficha | No disponible | BF16 (referencia) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B | No disponible | No disponible | No disponible | Apache-2.0 (segun base) | No disponible |

No se han publicado comparativas de rendimiento frente a otros modelos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 5,0 bpw introduce perdida de precision respecto a BF16: KL media 0,014646304 y top-1 96,2443 %; la degradacion puede ser mayor en tareas no cubiertas por las ventanas evaluadas.
- Riesgo de alucinacion: no cuantificado en la ficha; es inherente al modelo base y puede aumentar con la cuantizacion.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; hay que consultarlos en el modelo base Qwen/Qwen3-4B.
- Los metadatos del Hub indican 1.672.640.896 parametros, lo que no coincide con el nombre "4B" del modelo base; hay que verificar la configuracion antes de asumir capacidades o requisitos.
- Licencia Apache-2.0: permite uso comercial, pero se debe respetar la licencia del modelo base y los archivos LICENSE/NOTICE del repositorio.
- Dependencia de la libreria `exllamav3`: este formato no es portable a otros motores sin una conversion previa.
- El modelo se ha validado con ExLlamaV3 1.7.5; versiones distintas de la libreria pueden comportarse de forma diferente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-5.0bpw
- Modelo base Qwen/Qwen3-4B (commit `1cfa9a72`): https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- TabbyAPI (commit de referencia): https://github.com/theroyallab/tabbyAPI/tree/263a74089a418e02405573278d215287511dbe5d
- Repositorio de assets Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-5.0bpw/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-5.0bpw/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-5.0bpw/blob/main/LICENSE
- Notice: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-5.0bpw/blob/main/NOTICE
