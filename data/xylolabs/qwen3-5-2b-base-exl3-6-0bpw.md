# Xylolabs/Qwen3.5-2B-Base-EXL3-6.0bpw

## Resumen

Qwen3.5-2B-Base-EXL3-6.0bpw es una version cuantizada en formato EXL3 (ExLlamaV3) a 6,0 bits por peso del modelo base Qwen/Qwen3.5-2B-Base, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con aproximadamente 1.434 millones de parametros en los pesos originales y una arquitectura propiedad del emisor que no se detalla en la informacion disponible; esta version reduce el checkpoint a 2,87 GB en safetensors para su uso con la libreria exllamav3.

La cuantizacion EXL3 es relevante para desarrolladores que necesitan servir el modelo en GPU de consumo o en entornos con VRAM limitada sin renunciar apenas a precision respecto al BF16 original: segun la model card, la divergencia KL media frente a BF16 es de 0,00155 y la coincidencia top-1 media es del 97,77 % en una evaluacion sobre WikiText-2, conversacion y ventanas reservadas.

Esta ficha documenta unicamente los datos disponibles en la informacion proporcionada; los apartados sin datos publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-2B-Base; inferencia via ExLlamaV3) |
| Parametros totales | 1.434.784.576 (metadatos del Hub, correspondientes al modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (6.0 bpw); el autor indica 6 bpw tambien en las capas de vision elegibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint EXL3 para exllamav3), archivo unico `model.safetensors` de 2,869775 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-2B-Base ni detalles de su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card menciona que hay capas de vision a las que se aplica la cuantizacion a 6 bpw, lo que indica que el modelo base incluye componentes multimodales, aunque no se detalla su configuracion.

La innovacion principal de este repositorio es el proceso de cuantizacion: se aplica EXL3 (el formato de pesos de ExLlamaV3) a 6,0 bpw sobre el commit `b1485b2fa6` del modelo base. El autor publica metricas de fidelidad frente a BF16 obtenidas con ExLlamaV3 1.7.5 sobre una NVIDIA H200, con ventanas de evaluacion de WikiText-2, conversacion y datos reservados. No se detalla el metodo de calibracion ni el procedimiento de cuantizacion.

## Capacidades

- Generacion de texto y modo conversacional, segun el tag de pipeline `text-generation` y el tag `conversational`.
- Presencia de capas de vision en el modelo base (mencionadas en la model card), aunque no se especifican tareas multimodales concretas.
- El modelo base es un modelo "Base", por lo que las capacidades de instruccion, tool calling o agentes no estan confirmadas en la informacion disponible.
- Razonamiento, codigo, matematicas y capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Soporte de function calling y multi-step reasoning: no disponible.

## Casos de uso

- Despliegue en GPU de consumo: el checkpoint ocupa 2,87 GB en disco y, con 6,0 bpw sobre ~1.434 millones de parametros, puede cargarse en tarjetas con VRAM modesta usando ExLlamaV3 o TabbyAPI, lo que permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter.
- Servidor de inferencia local con TabbyAPI: la model card proporciona el comando exacto (`hf download` y `./start.sh --model-name`) para arrancarlo como endpoint compatible con API, adecuado para prototipos de generacion de texto en local.
- Base para fine-tuning o adaptadores: al ser un modelo base cuantizado en EXL3, sirve para evaluar el comportamiento del modelo antes de invertir en versiones de mayor precision; hay que tener en cuenta que los pesos cuantizados no son aptos para reentrenamiento directo.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten comparar esta version con otros niveles bpw o con BF16 en tareas de generacion, util para decidir el compromiso tamano/precision.
- Prototipado de aplicaciones conversacionales: el tag `conversational` y el pipeline de text-generation permiten integrarlo en demos de chat multi-turno, siempre que se valide el comportamiento del modelo base.
- Investigacion sobre cuantizacion de modelos multimodales: el hecho de que las capas de vision "elegibles" usen 6 bpw lo convierte en un punto de partida para estudiar el impacto de EXL3 en modulos visuales.

## Benchmarks y rendimiento

La model card publica unicamente un benchmark de fidelidad de cuantizacion frente a BF16, ejecutado con ExLlamaV3 1.7.5 en una NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de conversacion y 40 reservadas:

| Metrica | Valor (Xylolabs EXL3 6.0 bpw) |
|---|---|
| Tamano del archivo | 2,869775 GB |
| WikiText-2 KL | 0,001228649 |
| Chat KL | 0,001798189 |
| Held-out KL | 0,001628150 |
| Mean KL | 0,001551663 |
| Mean top-1 | 97,7686 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9 GB solo para los pesos; hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto (no disponible). Con overhead de ExLlamaV3, es razonable esperar un uso de entre 3,5 y 4,5 GB en configuraciones tipicas, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: la evaluacion se realizo en NVIDIA H200, pero el tamano del checkpoint permite usar GPU de consumo.
- GPU de consumo: cabe en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060 6 GB, RTX 4060, RTX 4070, RTX 4090). No se dispone de datos para GPUs con menos de 6 GB.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son los soportes explicitos (la model card incluye instrucciones para TabbyAPI). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI; el formato EXL3 no es compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Base-EXL3-6.0bpw | 1.434.784.576 (base) | No disponible | EXL3 6,0 bpw, 2,87 GB | Apache-2.0 | Hugging Face, exllamav3 |
| Qwen/Qwen3.5-2B-Base | 1.434.784.576 | No disponible | BF16 (referencia) | Apache-2.0 (segun la licencia del derivado) | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 1.434.784.576 | No disponible | No disponible | Apache-2.0 | No disponibles en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables en la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo "Base": no se ha confirmado que siga instrucciones ni que soporte chat con plantilla; los tags incluyen `conversational`, pero el autor no documenta comportamiento de instruccion.
- La cuantizacion introduce perdida de precision: aunque la KL media es baja (0,00155) y la coincidencia top-1 es del 97,77 %, aproximadamente un 2,2 % de las predicciones top-1 difieren de BF16, lo que puede acumularse en generaciones largas.
- Los pesos EXL3 solo son compatibles con ExLlamaV3 / TabbyAPI; no son portables a otros runtimes sin reconvertir.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; al tratarse de un modelo base, la probabilidad de generaciones no fieles es relevante y debe evaluarse en el caso de uso concreto.
- La licencia Apache-2.0 permite uso comercial, pero el autor incluye un archivo NOTICE cuya atribucion debe respetarse (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del checkpoint.
- No se especifica si las capas de vision no "elegibles" se cuantizan a otra precision ni como afecta eso a tareas multimodales.
- Para produccion, conviene validar el contexto maximo real y el comportamiento del modelo base antes de reemplazar versiones BF16 o de otros formatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Base-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base/tree/b1485b2fa6dfa1287294f269f5fb618e03d52d7c
- TabbyAPI (runtime recomendado por el autor): https://github.com/theroyallab/tabbyAPI
- Detalles de benchmark (referenciado en la model card): BENCHMARKS.md
- Resultados CSV (referenciado en la model card): accuracy-by-size.csv
- Repositorio de activos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
