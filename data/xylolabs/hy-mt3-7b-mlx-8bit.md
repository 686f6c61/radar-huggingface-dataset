# Xylolabs/Hy-MT3-7B-MLX-8bit

## Resumen

Hy-MT3-7B-MLX-8bit es una cuantizacion a 8 bits del modelo de traduccion tencent/Hy-MT3-7B, publicada por Xylolabs en formato MLX para su uso con mlx-lm sobre hardware Apple Silicon. El modelo base es un transformer denso de 7B parametros desarrollado por Tencent, especializado en traduccion automatica y con cobertura declarada de 102 idiomas, incluidos pares poco representados como cebuano, waray, yiddish, gaélico escoces o kurdo sorani.

El problema que resuelve esta version concreta es el despliegue eficiente en Macs con memoria unificada: al pasar de BF16 a 8 bits, el peso del repositorio queda en 8,0 GB y la divergencia respecto al original es minima (KL de 0,001188 sobre WikiText-2 y 98,922% de top-1). Frente a la variante de 4 bits del mismo autor, la de 8 bits mantiene una fidelidad mucho mayor (KL 0,075343 en 4 bits) a costa de duplicar el tamano en disco.

Es relevante ahora porque permite ejecutar un modelo de traduccion multilingue de 7B en local, sin GPU dedicada, con contexto declarado de hasta 256K tokens en configuraciones de 64 GB o mas de memoria unificada. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia hunyuan_v1_dense) |
| Parametros totales | 7.504.568.320 (7,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256K tokens segun memoria disponible (126K con 36 GB, 193K con 48 GB) |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits del mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, de, fr, ja, ko, ar, hi, ru, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan, identificado en los tags como `hunyuan_v1_dense`, con 7.504.568.320 parametros. Esta publicacion no entrena el modelo: aplica una cuantizacion de 8 bits sobre los pesos BF16 de tencent/Hy-MT3-7B y los convierte al formato MLX para que mlx-lm pueda cargarlos en Apple Silicon. El repositorio ocupa 8,0 GB.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta cuantizacion no lo detalla. La validacion de la cuantizacion se hizo midiendo la divergencia KL respecto a BF16 en tres conjuntos (WikiText-2, chat y texto reservado) y evaluando calidad de traduccion con chrF++ sobre 1.200 segmentos de WMT24++ en seis direcciones.

## Capacidades

- Traduccion automatica multilingue entre 102 idiomas, con especial cobertura de lenguas de bajos recursos.
- Traduccion bidireccional verificada en las direcciones en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.
- Generacion de texto condicionada por instrucciones: el prompt de ejemplo pide traducir y limitar la salida al resultado, sin explicaciones adicionales.
- Manejo de contexto largo: hasta 256K tokens en equipos con memoria suficiente, util para documentos completos.
- Ejecucion local en Apple Silicon mediante mlx-lm (version fijada 0.32.2 en el ejemplo).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Traduccion de documentacion tecnica en local: con contexto de hasta 256K tokens en un Mac Studio de 64 GB, se puede pasar un manual completo en una sola peticion y mantener coherencia terminologica entre secciones.
- Localizacion de productos para mercados asiaticos: las direcciones en-zh, en-ko y en-ja tienen chrF++ medidos (35,57, 35,58 y 32,48 respectivamente), lo que permite priorizar estos pares con expectativas calibradas.
- Procesamiento por lotes en estaciones de trabajo Mac: al no requerir GPU dedicada y ocupar 8,0 GB, se puede ejecutar en segundo plano en un Mac Studio mientras se trabaja en otras tareas.
- Traduccion de contenido para comunidades linguisticas minoritarias: la lista de idiomas incluye cebuano, waray, yiddish, gaélico escoces, kurdo sorani y nepalí, pares que los modelos generalistas suelen cubrir mal.
- Subtitulado y transcripcion multilingue en pipelines editoriales: el modelo acepta instrucciones de formato estricto (solo la traduccion, sin comentarios), lo que simplifica el post-procesado automatico.
- Prototipado de funciones de traduccion en aplicaciones macOS: al estar en formato MLX y con licencia Apache 2.0, se puede integrar en una app nativa sin depender de APIs externas ni de costes por token.
- Investigacion sobre cuantizacion: la model card publica metricas KL y top-1 frente a BF16, lo que sirve como referencia para estudiar el impacto de 8 bits frente a 4 bits en tareas de traduccion.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion y calidad de traduccion, no benchmarks estandar como MMLU o HumanEval.

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 7,97 GB | 4,35 GB |
| WikiText-2 KL | 0,001188 | 0,075343 |
| WikiText-2 top-1 | 98,922% | 89,343% |
| Chat KL | 0,000574 | 0,039120 |
| Chat top-1 | 99,373% | 93,412% |
| Held-out KL | 0,002071 | 0,085422 |
| Held-out top-1 | 98,725% | 90,765% |
| chrF++ (media 6 direcciones) | 43,75 | 43,69 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 35,57 | 53,63 | 35,58 | 54,98 | 32,48 | 50,24 |
| MLX 4-bit | 35,45 | 53,34 | 35,64 | 55,07 | 32,59 | 50,02 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 8,0 GB de pesos; el consumo real depende del contexto solicitado.
- Contexto maximo por memoria unificada segun la model card: 126K con 36 GB, 193K con 48 GB, 256K con 64 GB o mas.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Apple Silicon con memoria unificada (Mac Studio M5 Max, M5 Ultra y equivalentes).
- Cabe en GPU de consumo (RTX 4090, etc.): no disponible; el formato MLX esta orientado a Apple Silicon y no se documenta despliegue en CUDA.
- Opciones de despliegue: mlx-lm (version 0.32.2 en el ejemplo), con `mlx_lm.generate`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7,5B | hasta 256K segun memoria | MLX safetensors, 8 bits | Apache 2.0 | chrF++ medio 43,75; KL 0,001188 |
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7,5B | no disponible | MLX safetensors, 4 bits | Apache 2.0 | 4,35 GB; chrF++ medio 43,69; KL 0,075343 |
| tencent/Hy-MT3-7B | 7,5B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |

No se dispone de datos de otros modelos de traduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA ni a CPU x86 sin reconversion.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula respecto a BF16 (KL 0,001188 en WikiText-2).
- El contexto maximo depende de la memoria del equipo: en un Mac de 36 GB baja a 126K tokens.
- La calidad de traduccion varia mucho por direccion: chrF++ de 32,48 en en-ja frente a 54,98 en ko-en, lo que exige validacion por par de idiomas.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento fuera de tareas de traduccion.
- El modelo esta optimizado para traduccion; su uso como modelo generalista de razonamiento o codigo no esta documentado.
- Aunque la licencia es Apache 2.0, conviene revisar `LICENSE.txt` y `NOTICE` del repositorio para obligaciones de atribucion.
- La model card fija mlx-lm 0.32.2; versiones distintas pueden no cargar los pesos correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit/blob/main/BENCHMARKS.md
- MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
