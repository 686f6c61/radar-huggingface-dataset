# Xylolabs/Arete-27B-MLX-8bit

## Resumen

Arete-27B-MLX-8bit es una cuantizacion afin de 8 bits del modelo NousResearch/Arete-27B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de 27.000 millones de parametros orientado a generacion de texto y conversacion; esta variante cuantizada reduce el peso del checkpoint a 28,58 GB manteniendo una fidelidad muy alta respecto a la referencia en BF16.

La pieza clave de esta publicacion es el metodo de cuantizacion: se aplica cuantizacion afin de 8 bits con grupos de 64 elementos, mientras que las normas, escalas y sesgos se conservan en BF16. Segun los datos del autor, la divergencia KL media frente al modelo BF16 en WikiText-2 es de 0,001099, con un 98,30 % de acuerdo en el token top-1, y de 0,001382 y 98,72 % en el conjunto de prosa reservado.

Es relevante ahora porque permite ejecutar en Mac un modelo de 27B con contextos de 32K sin renunciar practicamente a la calidad del original, en el marco de un par de variantes (8-bit y 4-bit) con el mismo procedimiento de evaluacion publicado. El modelo se distribuye con licencia Apache 2.0 y puede utilizarse con `mlx_lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia del modelo base qwen3_5; no se detalla en la informacion disponible) |
| Parametros totales | 27B (segun la nomenclatura del modelo base; tamano no verificado) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 8 bits, cuantizacion afin con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), tamano del repositorio 28,6 GB |

## Arquitectura y entrenamiento

Esta publicacion no es un modelo entrenado desde cero, sino una cuantizacion del checkpoint NousResearch/Arete-27B (revision `108f0afb`). El modelo base emplea arquitectura de transformer de 27B de parametros, etiquetado con la familia `qwen3_5` en los metadatos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en esta ficha.

La innovacion tecnica de esta variante es el proceso de cuantizacion: pesos de 8 bits en grupos de 64 con escalas y sesgos en BF16, lo que segun los datos del autor reduce la divergencia KL frente al BF16 a 0,001099 en WikiText-2 y a 0,001382 en el conjunto reservado. Se publica junto a una variante de 4 bits con optimizacion OBS, mucho mas agresiva (15,49 GB) pero con una divergencia KL significativamente mayor (0,0196 en WikiText-2).

## Capacidades

- Generacion de texto y conversacion multirronda en modo text-generation.
- Contexto de 32.000 tokens, adecuado para historiales largos y documentos extensos.
- Razonamiento y codigo: no se detallan capacidades especificas del modelo base en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento en varios pasos: no disponible.
- Capacidades multilingues: no disponible; no se declara lista de idiomas.
- Modo de pensamiento o decodificacion especulativa: no disponible.

## Casos de uso

- Ejecucion local de un modelo de 27B en Mac: con 48 GB de memoria unificada se puede cargar la variante de 8 bits con 32K de contexto, lo que permite mantener el modelo residente en un MacBook Pro o Mac Studio sin depender de la nube.
- Asistentes de escritorio y herramientas para desarrolladores en Apple Silicon: la libreria MLX y una interfaz `mlx_lm.generate` sencilla facilitan integrar el modelo en scripts locales y prototipos.
- Analisis de documentos largos: los 32K de contexto y el 98,72 % de acuerdo top-1 con BF16 permiten procesar informes, contratos o articulos extensos con una calidad cercana a la del modelo de referencia.
- Resumenes y reescritura de documentacion interna: la fidelidad en tareas de generacion de prosa (medida en el conjunto reservado de prosa) hace que esta variante sea adecuada para tareas de produccion textual donde la calidad importa mas que el tamano.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica metricas KL y top-1 frente al BF16, por lo que sirve como referencia para investigar el compromiso entre tamano y calidad en cuantizaciones de 8 bits y de 4 bits.
- Flujos offline o con requisitos de privacidad: al ejecutarse integramente en el dispositivo, permite procesar datos sensibles sin enviarlos a APIs externas.
- Inferencia en produccion con memoria limitada en Mac Studio: si la carga se distribuye entre variantes 8-bit y 4-bit segun latencia y presupuesto de memoria, esta version 8-bit cubre los casos donde la fidelidad es prioritaria.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion (divergencia KL media y acuerdo top-1 frente al BF16), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,001099 | 98,30 % | 0,001382 | 98,72 % |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,019636 | 93,39 % | 0,034444 | 93,48 % |

## Requisitos de hardware

- Memoria unificada estimada: 48 GB para la variante de 8 bits (checkpoint de 28,58 GB) con 32K de contexto; el autor tabla 48, 64, 128 y 256 GB de memoria unificada como configuraciones validas.
- Equipos recomendados: MacBook Pro, Mac mini y Mac Studio con 48 GB o mas de memoria unificada.
- GPU consumer x86 (RTX 4090, A100, H100): la variante esta empaquetada en MLX, por lo que no se documenta su uso fuera de Apple Silicon en la informacion disponible.
- Opciones de despliegue: MLX y `mlx_lm` (por ejemplo, `mlx_lm.generate --model Xylolabs/Arete-27B-MLX-8bit --prompt "Hello"`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Arete-27B-MLX-8bit | 28,58 GB | 32K | KL 0,001099 / top-1 98,30 % (WikiText-2) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Arete-27B-MLX-4bit | 15,49 GB | 32K (no especificado en la variante 4-bit) | KL 0,019636 / top-1 93,39 % | Apache 2.0 | Hugging Face, MLX |
| NousResearch/Arete-27B (BF16) | No disponible | 32K | Referencia | Apache 2.0 (segun la ficha) | Hugging Face |

No se dispone de alternativas de terceros comparables con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha no declara los idiomas soportados; el rendimiento en castellano no se puede garantizar a partir de los datos disponibles.
- Los unicos benchmarks publicados miden fidelidad de cuantizacion, no capacidad de tareas (razonamiento, codigo, matematicas). No hay evidencia de rendimiento en esos dominios.
- No se documentan capacidades de tool calling, uso de agentes ni modo de pensamiento en esta variante.
- Al ser una cuantizacion de 8 bits, existe una perdida residual de calidad frente al BF16 (KL media de 0,0011 en WikiText-2), pequena pero no nula.
- Esta empaquetada especificamente para MLX y Apple Silicon; usarla en GPUs NVIDIA u otros entornos requiere conversion de pesos no cubierta por el autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de NousResearch y conviene verificar los terminos del repositorio original.
- El recuento de parametros de 27B proviene de la nomenclatura del modelo base y no esta verificado; no se debe inferir el tamano en memoria a partir de el, sino del repository de 28,6 GB.
- No hay informacion sobre sesgos ni tasas de alucinacion del modelo base en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/arete-27b-mlx-8bit/
- Repositorio MLX LM: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit/blob/main/BENCHMARKS.md
