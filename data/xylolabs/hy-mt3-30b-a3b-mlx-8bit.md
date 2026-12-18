# Xylolabs/Hy-MT3-30B-A3B-MLX-8bit

## Resumen

Hy-MT3-30B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo de traduccion tencent/Hy-MT3-30B-A3B, realizada por Xylolabs y publicada en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con 30 000 millones de parametros totales y 3000 millones activos por token, disenado especificamente para traduccion automatica multilingue en 102 idiomas.

La relevancia de esta variante radica en que permite ejecutar un modelo de traduccion de 30B en equipos con memoria unificada de Apple (Mac con chip M-series), algo inviable con el modelo original en BF16. La cuantizacion 8-bit ocupa 31,96 GB en disco y mantiene una fidelidad muy alta respecto al modelo BF16 original: una divergencia KL de 0,0356 sobre WikiText-2 y un chrF++ medio de 43,91 en seis direcciones de WMT24++, con una caida minima respecto a la version 4-bit en calidad de traduccion.

El modelo esta orientado a pipelines de traduccion multilingue en produccion, con soporte para un amplio conjunto de idiomas que incluye chino, ingles, espanol, aleman, frances, japones, coreano, arabe, hindi y muchos otros, incluyendo lenguas de bajos recursos como cebuano, waray, yiddish o tibetano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hy_v3), inferencia via MLX |
| Parametros totales | 30B (segun model card del modelo base) |
| Parametros activos | 3B (segun model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien variante 4-bit del mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, de, fr, ja, ko, ar, hi, ru, pt, it, vi, th, tr, etc.) |
| Licencia | Apache 2.0 (el codigo `hy_v3.py` bajo licencia MIT) |
| Formato de pesos | safetensors (MLX, 8-bit) |
| Tamano del repositorio | 32,0 GB |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Pipeline | translation |
| Modelo base | tencent/Hy-MT3-30B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE) denominada `hy_v3` por el autor original (Tencent). Con 30B parametros totales y solo 3B activos por token, el modelo combina la capacidad de un modelo grande con un coste de inferencia propio de un modelo mucho mas pequeno, lo que resulta especialmente adecuado para tareas de traduccion donde la calidad depende del conocimiento linguistico acumulado pero la latencia debe ser contenida.

La variante aqui descrita es una conversion a MLX con cuantizacion de 8 bits realizada por Xylolabs. El repositorio incluye el archivo `hy_v3.py` con el codigo del modelo para `mlx-lm`, que debe cargarse con `--trust-remote-code`. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta variante se centra en la evaluacion de la cuantizacion, no en el proceso de entrenamiento original.

La innovacion principal de esta publicacion es la evaluacion rigurosa de la perdida de calidad introducida por la cuantizacion 8-bit: se reportan metricas de divergencia KL frente al modelo BF16 en tres conjuntos (WikiText-2, chat y texto held-out) y chrF++ en seis direcciones de traduccion sobre 1200 segmentos de WMT24++.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, incluyendo pares con lenguas de bajos recursos (cebuano, waray, yiddish, tibetano, mongol, uigur, etc.).
- Traduccion en seis direcciones evaluadas explicitamente: en-zh, zh-en, en-ko, ko-en, en-ja, ja-en.
- Generacion de texto condicionada por prompt de traduccion, con instrucciones del tipo "Translate the following text into English...".
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- El pipeline declarado es exclusivamente `translation`, por lo que su uso previsto es la traduccion, no la generacion generalista.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede ejecutarse en un Mac con chip Apple M-series y memoria unificada suficiente (32 GB o mas), permitiendo traducir documentacion, manuales o articulos sin enviar datos a servicios en la nube.
- Localizacion de productos multilingue: con 102 idiomas soportados, es adecuado para generar versiones localizadas de textos de interfaz, correos o contenidos de marketing hacia mercados como China, Corea, Japon, India o el sudeste asiatico.
- Traduccion de soporte al cliente: el modelo puede integrarse en un pipeline que traduzca tickets o conversaciones de soporte en tiempo real, aprovechando la eficiencia del MoE (3B activos) para mantener latencias bajas.
- Investigacion en traduccion automatica: la evaluacion publicada con chrF++ y KL frente a BF16 permite usar esta variante como referencia reproducible en estudios sobre cuantizacion y su impacto en calidad de traduccion.
- Procesamiento de corpus en ciencia de datos: para proyectos de analisis de textos multilingues en entornos sin GPU dedicada, la variante MLX 8-bit ofrece una alternativa ejecutable en portatiles Apple.
- Traduccion de contenido en tiempo real en aplicaciones de escritorio: al ejecutarse con `mlx-lm` localmente, puede integrarse en aplicaciones macOS que requieran traduccion offline con privacidad de datos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye datos de la variante 4-bit del mismo autor, lo que facilita comparar el compromiso entre tamano (17,76 GB frente a 31,96 GB) y calidad (chrF++ 43,77 frente a 43,91).

## Benchmarks y rendimiento

Datos publicados en la model card para la variante 8-bit frente a la 4-bit del mismo autor:

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 31,96 GB | 17,76 GB |
| WikiText-2 KL | 0,035655 | 0,083759 |
| WikiText-2 top-1 | 95,794% | 91,824% |
| Chat KL | 0,022650 | 0,045647 |
| Chat top-1 | 96,863% | 93,941% |
| Held-out KL | 0,066562 | 0,115990 |
| Held-out top-1 | 95,235% | 91,588% |
| chrF++ medio (6 direcciones) | 43,91 | 43,77 |

chrF++ por direccion:

| Direccion | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| en-zh | 36,33 | 36,42 |
| zh-en | 52,40 | 52,27 |
| en-ko | 36,91 | 36,40 |
| ko-en | 53,97 | 53,60 |
| en-ja | 34,37 | 34,28 |
| ja-en | 49,50 | 49,62 |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el pipeline es exclusivamente de traduccion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 32 GB para cargar los pesos en 8 bits (tamano del repositorio 31,96 GB), mas overhead de contexto y runtime; se recomienda al menos 36-48 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple M-series con memoria unificada de 48 GB o superior (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No es compatible con CUDA; el formato MLX esta disenado para Apple Silicon.
- No cabe en GPUs consumer NVIDIA (RTX 4090 con 24 GB) en su forma actual de 8 bits; la variante 4-bit (17,76 GB) tampoco cabe comodamente en 24 GB junto con el contexto.
- Opciones de despliegue: `mlx-lm==0.32.2` con `--trust-remote-code` para cargar `hy_v3.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-MLX-8bit | 30B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors 8-bit | Este modelo; 102 idiomas; chrF++ 43,91 |
| Xylolabs/Hy-MT3-30B-A3B-MLX-4bit | 30B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors 4-bit | Mismo autor; 17,76 GB; chrF++ 43,77 |
| tencent/Hy-MT3-30B-A3B | 30B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo base original; requiere hardware con mas memoria |

No se dispone de datos comparativos frente a otros modelos de traduccion (NLLB, M2M-100, SeamlessM4T) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en traduccion (pipeline `translation`); no debe esperarse buen rendimiento en generacion general, razonamiento, codigo o matematicas.
- La cuantizacion 8-bit introduce una perdida medible de calidad respecto al BF16 (KL de 0,0356 en WikiText-2), aunque pequena; para aplicaciones donde la fidelidad absoluta sea critica, considerar el modelo base.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 con CUDA.
- Requiere `--trust-remote-code` para cargar `hy_v3.py`, lo que implica ejecutar codigo del repositorio; conviene auditar dicho archivo antes de usarlo en produccion.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion, longitud de contexto maxima ni comportamiento en idiomas de muy bajos recursos mas alla de la lista de 102 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el codigo `hy_v3.py` esta bajo MIT, por lo que conviene revisar ambas licencias (`LICENSE.txt`, `NOTICE`, `LICENSE.mlx-lm`) antes de redistribuir.
- El modelo tiene un numero de descargas bajo (329) y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Variante 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
