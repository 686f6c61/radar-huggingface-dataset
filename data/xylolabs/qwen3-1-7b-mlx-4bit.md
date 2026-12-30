# Xylolabs/Qwen3-1.7B-MLX-4bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen3-1.7B de Alibaba, publicada por Xylolabs en formato MLX para su uso con la libreria mlx-lm en Apple Silicon. El objetivo es ofrecer una version compacta del modelo base (0,990 GB de pesos frente a los 1,828 GB de la version de 8 bits) manteniendo una ventana de contexto de 32K tokens y una fidelidad alta respecto al modelo original en BF16.

La relevancia de esta publicacion radica en que permite ejecutar un modelo conversacional de 1.700 millones de parametros en equipos con memoria unificada de Apple, con una degradacion medida y documentada (divergencia KL media de 0,0924 y 86,4% de acuerdo top-1 frente a BF16). El modelo base Qwen3-1.7B incluye modo de razonamiento y generacion de codigo, lo que lo hace adecuado para prototipado local y despliegues ligeros.

La ficha se centra en la version cuantizada; los datos de arquitectura y entrenamiento del modelo base no aparecen detallados en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B); detalles especificos no disponibles |
| Parametros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existen variantes de 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. Se trata de una cuantizacion a 4 bits del modelo Qwen/Qwen3-1.7B, con pesos en formato MLX y una relacion de cuantizacion indicada como inferior a 4,5 bits por peso (bpw). El autor publica comparativas frente a variantes propias de 3, 6 y 8 bits.

La evaluacion de calidad se realizo mediante divergencia KL y acuerdo top-1 frente al modelo en BF16 sobre tres conjuntos: WikiText-2, chat y prosa reservada. Los datos de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3-1.7B, aunque no se detallan en la model card.
- Ventana de contexto de 32K tokens.
- Uso local en Apple Silicon mediante mlx-lm.
- Compatibilidad con agentes de codigo mediante instrucciones de inicio rapido.
- Soporte de tool calling y capacidades multilingues: no confirmado en la informacion disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` para pruebas de generacion de texto sin depender de la nube, aprovechando los 0,990 GB de pesos.
- Asistentes conversacionales en portatiles Apple Silicon: gestionar conversaciones multi-turno con hasta 32K tokens de contexto en memoria unificada.
- Generacion de codigo asistida en entornos locales: usar el modelo como autocompletado o generador de fragmentos en editores sobre equipos de desarrollo con Apple Silicon.
- Evaluacion comparativa de cuantizaciones: emplear las metricas de divergencia KL y top-1 publicadas para decidir entre 3, 4, 6 y 8 bits segun la memoria disponible.
- Pipelines de agentes ligeros: integrar el modelo en flujos automatizados de generacion de texto donde el coste de inferencia deba ser bajo.
- Educacion e investigacion: experimentar con modelos cuantizados en 4 bits y medir fidelidad frente a BF16 en tareas de prosa y chat.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Version | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,749 GB | 0,3800 | 0,3505 | 0,3883 | 0,3729 | 74,4% |
| **Xylolabs MLX 4-bit** | 0,990 GB | 0,0952 | 0,0859 | 0,0960 | 0,0924 | 86,4% |
| Xylolabs MLX 6-bit | 1,504 GB | 0,0059 | 0,0050 | 0,0061 | 0,0057 | 96,7% |
| Xylolabs MLX 8-bit | 1,828 GB | 0,0036 | 0,0029 | 0,0037 | 0,0034 | 97,3% |

Lower KL indica mayor cercania al modelo BF16; top-1 mide la coincidencia en la eleccion del token.

## Requisitos de hardware

- Pesos en 4 bits: 0,990 GB en Apple Silicon (frente a 1,828 GB en 8 bits).
- Recomendado para equipos Apple Silicon con memoria unificada; el modelo cabe en configuraciones consumer de 8 GB o superiores, aunque el consumo total depende del contexto y del runtime.
- Opciones de despliegue: mlx-lm (unica libreria indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7B | 32K | MLX safetensors 4-bit | Apache 2.0 |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7B | 32K | MLX safetensors 8-bit | Apache 2.0 |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | BF16 | Apache 2.0 |

Las variantes del mismo autor permiten elegir entre tamano y fidelidad: la de 4 bits ocupa 0,990 GB con mean KL 0,0924, mientras la de 8 bits ocupa 1,828 GB con mean KL 0,0034. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible frente a BF16 (mean KL 0,0924, top-1 86,4%), mayor que en las variantes de 6 y 8 bits.
- No se detallan sesgos conocidos, idiomas soportados ni comportamiento frente a alucinaciones en la informacion disponible.
- El formato MLX esta orientado a Apple Silicon; no es directamente portable a GPUs NVIDIA o AMD sin conversion.
- Requiere mlx-lm como runtime; otras herramientas de inferencia no estan soportadas segun la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B antes de desplegar en produccion.
- El recuento de parametros aparece marcado como no verificado por Hugging Face; no se deben inferir tamanos de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-4bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
