# Xylolabs/Qwen3.5-4B-Base-EXL3-6.0bpw

## Resumen

Xylolabs/Qwen3.5-4B-Base-EXL3-6.0bpw es una cuantizacion de pesos en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs. El checkpoint aplica una cuantizacion de 6 bits por peso (6.0 bpw) a las capas elegibles del modelo original, incluidas las capas de vision, con el objetivo de reducir el tamano en disco y la VRAM necesaria sin degradar de forma apreciable la calidad respecto al modelo en BF16.

El resultado es un unico fichero `model.safetensors` de 4,90 GB que se carga con ExLlamaV3 (libreria `exllamav3`), pensado para servirse en TabbyAPI. Segun la evaluacion del autor con ExLlamaV3 1.7.5 sobre una NVIDIA H200, el modelo mantiene una divergencia KL media de 0,00163 y una tasa de coincidencia top-1 del 97,83 % frente al BF16, lo que lo hace adecuado para inferencia de texto y conversacion en GPUs de consumo con poca perdida de fidelidad.

Es relevante ahora porque permite ejecutar un modelo de la familia Qwen3.5 de 4B en hardware modesto manteniendo el ecosistema ExLlamaV3 y la licencia Apache-2.0 del modelo original, lo que facilita su integracion en despliegues locales y en pipelines de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B-Base; el repo solo indica cuantizacion EXL3 sobre dicho base) |
| Parametros totales | 2.452.057.088 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 6.0 bpw (capas de vision elegibles a 6 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El repositorio es una cuantizacion de pesos, no un entrenamiento nuevo. La arquitectura subyacente corresponde a Qwen/Qwen3.5-4B-Base (commit `1001bb4d82`), pero en la informacion disponible no se detallan la arquitectura exacta, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de este checkpoint es la cuantizacion EXL3 a 6.0 bpw realizada por Xylolabs, que comprime los pesos del modelo base a un fichero `model.safetensors` de 4,904356 GB. Las capas de vision elegibles se cuantizan tambien a 6 bpw. El autor publica una evaluacion de fidelidad frente a BF16 ejecutada con ExLlamaV3 1.7.5 sobre una NVIDIA H200, usando 80 ventanas de WikiText-2, 40 de chat y 40 held-out, con metricas de divergencia KL y coincidencia top-1. No se documenta en la informacion proporcionada el metodo de cuantizacion (calibracion, algoritmos) mas alla de la etiqueta EXL3.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`) y uso conversacional, segun los tags del repositorio.
- Capacidades de vision: el autor menciona que las capas de vision elegibles se cuantizan a 6 bpw, por lo que el modelo base incorpora componentes de vision (no se detallan tareas concretas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados en el repo).
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en GPU de consumo: el checkpoint EXL3 de 6.0 bpw ocupa 4,90 GB en disco y se sirve con TabbyAPI/ExLlamaV3, lo que permite desplegar un modelo conversacional de 4B en GPUs de 8-12 GB de VRAM con fidelidad cercana al BF16 (97,83 % de coincidencia top-1).
- Asistente integrado en aplicaciones de escritorio: al cargarse mediante ExLlamaV3 y TabbyAPI con una API compatible con OpenAI, puede embeberse en herramientas locales que necesitan generacion de texto sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones de vision-texto: dado que las capas de vision se mantienen cuantizadas a 6 bpw, el modelo puede usarse para experimentar con tareas que combinen texto e imagen, aunque no se detallan las tareas soportadas.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16, por lo que sirve como referencia para comparar el impacto de EXL3 6.0 bpw en tareas de generacion de texto y chat.
- Despliegue en entornos con restricciones de memoria: el peso total de 4,90 GB permite ejecutar inferencia en servidores con GPUs modestas o en estaciones de trabajo compartidas, liberando VRAM frente al modelo en BF16.
- Integracion en pipelines de generacion de texto por lotes: ExLlamaV3 ofrece carga eficiente en GPU y soporta generacion de texto en paralelo, adecuado para tareas de resumen, clasificacion o generacion de contenido en lote; no se dispone de datos de throughput para cuantificarlo.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad de la cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 4,904356 GB |
| WikiText-2 KL | 0,001339531 |
| Chat KL | 0,001866100 |
| Held-out KL | 0,001676227 |
| Mean KL | 0,001627286 |
| Mean top-1 (acuerdo con BF16) | 97,8271 % |

Evaluacion realizada con ExLlamaV3 1.7.5 en NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 4,90 GB; a ello hay que sumar la cache KV y el overhead de ExLlamaV3, por lo que se estima un minimo practico de 6-8 GB de VRAM (estimacion orientativa; no se publica una cifra de VRAM exacta).
- GPU recomendadas: el autor evalua sobre NVIDIA H200; para uso practico, GPUs con 8-12 GB o mas son adecuadas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080/4090), y GPUs de centro de datos como A100 o H100 sobran en capacidad.
- Cabe en GPU de consumo: si, en GPUs de consumo con al menos 8 GB de VRAM, dado que el checkpoint pesa 4,90 GB y ExLlamaV3 anade el overhead de la cache KV.
- Opciones de despliegue: ExLlamaV3 como libreria de inferencia y TabbyAPI como servidor (el autor indica descargar el checkpoint en el directorio `models` de TabbyAPI y arrancar con `./start.sh --model-name Qwen3.5-4B-Base-EXL3-6.0bpw`).
- Latencia y throughput: no disponibles en la informacion proporcionada (la evaluacion se realizo en una H200, pero no se publican cifras de latencia ni tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-EXL3-6.0bpw | 2.452.057.088 (pesos completos; cuantizado a 6.0 bpw, fichero de 4,90 GB) | no disponible | Mean KL 0,001627286; top-1 97,8271 % frente a BF16 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Qwen/Qwen3.5-4B-Base (modelo base) | 2.452.057.088 (pesos completos) | no disponible | Referencia BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | no disponible | Apache-2.0 (hereda del base) | no disponible |

No se dispone de datos de otros modelos similares en la informacion proporcionada; la comparativa se limita al modelo base y a la propia cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; al ser una cuantizacion del modelo base, hereda el comportamiento del base, pero no se documenta su tasa de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican en el repositorio; no se puede garantizar un rendimiento multilingue sin datos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B-Base tambien es Apache-2.0, por lo que se mantienen las obligaciones de atribucion y aviso de copyright (ver LICENSE y NOTICE del repo).
- Requiere EXL3/ExLlamaV3: el checkpoint no es compatible con llama.cpp, Ollama u otros motores que no soporten el formato EXL3; el despliegue queda ligado a ExLlamaV3 y TabbyAPI.
- Cuantizacion a 6 bits: aunque la fidelidad media es alta (97,83 % top-1), puede haber degradacion en tareas especificas no evaluadas; el autor solo publica metricas KL y top-1 en ventanas de WikiText-2, chat y held-out.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario extendido ni de validacion independiente de las metricas publicadas.
- Capas de vision: se indica que se cuantizan a 6 bpw, pero no se documentan las tareas de vision soportadas ni su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/tree/1001bb4d826a52d1f399e183466143f4da7b741b
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark details: BENCHMARKS.md y accuracy-by-size.csv (referenciados en la model card, en el propio repositorio de Hugging Face)
