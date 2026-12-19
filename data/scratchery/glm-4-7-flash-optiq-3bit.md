# scratchery/GLM-4.7-Flash-OptiQ-3bit

## Resumen

GLM-4.7-Flash-OptiQ-3bit es una cuantizacion de precision mixta del modelo zai-org/GLM-4.7-Flash (base en bf16), publicada por el usuario scratchery. La cuantizacion se ha realizado con la herramienta OptiQ (mlx-optiq 0.8.6) y asigna bits por modulo de forma guiada por calibracion, eligiendo entre candidatos de 2, 3, 4 y 8 bits con tamano de grupo 64. El resultado promedia 3,99 bits por peso y ocupa 14,2 GB en formato MLX affine, manteniendo el router MoE en bf16.

El modelo resuelve el problema de ejecutar un LLM grande de arquitectura MoE (glm4_moe_lite) en hardware Apple Silicon con memoria unificada limitada, sin degradar tanto la calidad como una cuantizacion uniforme de 3 bits. Segun la model card, esta variante obtiene un 78,0 % en GSM8K-50, frente al 68,0 % de una cuantizacion uniforme de 4 bits de mlx-community y el 46,0 % de una cuantizacion uniforme de 3 bits.

Es relevante porque demuestra que la asignacion de bits por modulo guiada por calibracion permite reducir el peso del checkpoint a menos de un cuarto del original (de unos 62 GB en bf16 a 14,2 GB) manteniendo o mejorando la precision en tareas de razonamiento matematico. Esta es la variante "headless": la cabeza MTP (capa 47) solo se conserva en la variante de 2,5 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (MoE, segun el tag del repositorio) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta OptiQ, candidatos {2, 3, 4, 8} bits, grupo 64, media 3,99 bpw; router MoE en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX affine (libreria mlx) |
| Modelo base | zai-org/GLM-4.7-Flash |
| Tamano del repositorio | 27,7 GB (checkpoint cuantizado de 14,2 GB) |
| Herramienta de cuantizacion | mlx-optiq 0.8.6 |
| Variante | Headless (sin cabeza MTP, capa 47) |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-4.7-Flash, con arquitectura glm4_moe_lite, es decir, un transformer de mezcla de expertos. Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: los pesos se derivan del checkpoint bf16 original mediante el comando `optiq convert zai-org/GLM-4.7-Flash --target-bits 3.0 --candidate-bits 2,3,4,8 --group-size 64`, con la busqueda por rangos de bajo bit activada por defecto.

La innovacion tecnica principal es la asignacion de bits por modulo guiada por calibracion: en lugar de aplicar un unico numero de bits a todas las capas, el asignador reparte el presupuesto de precision (objetivo de 3,0 bits por peso, resultado de 3,99 bpw) entre candidatos de 2, 3, 4 y 8 bits con grupo 64. El mapa de bits por modulo queda registrado en el bloque `quantization` de `config.json`, y los metadatos del asignador se guardan en el directorio `optiq/`. El router MoE se mantiene en bf16 para no degradar la seleccion de expertos, que es especialmente sensible a la cuantizacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, porque la informacion proporcionada no los incluye.

## Capacidades

- Generacion de texto y razonamiento: la model card menciona texto de razonamiento coherente con decodificacion voraz (temperatura 0) en una prueba de secuencia de Fibonacci.
- Razonamiento matematico: evaluado en GSM8K-50 con 3 ejemplos, plantilla de chat y configuracion concisa de bajo razonamiento.
- Codigo y matematicas: no hay evaluacion especifica publicada en la informacion disponible, aunque el modelo base pertenece a la familia GLM.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales: el checkpoint base incluye una cabeza MTP (multi-token prediction, capa 47) que esta variante no conserva; para conservarla hay que usar la variante de 2,5 bits.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 14,2 GB cabe en un Mac con memoria unificada de 32 GB o mas, permitiendo ejecutar un MoE grande en local con mlx-lm sin depender de la nube.
- Razonamiento matematico en el dispositivo: con un 78,0 % en GSM8K-50, es adecuado para resolver problemas aritmeticos de varios pasos en aplicaciones educativas o de calculo asistido que exijan privacidad de datos.
- Prototipado de agentes en local: al ser un MoE con router en bf16 y pesos mixtos, permite probar flujos de razonamiento multi-paso en portatiles Apple antes de desplegar en servidor, aunque el soporte de tool calling no esta documentado.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica resultados de GSM8K-50 frente a cuantizaciones uniformes de 3 y 4 bits, por lo que sirve como referencia reproducible para estudiar el impacto de la precision mixta.
- Generacion de texto y asistencia conversacional local: la model card reporta texto coherente con decodificacion voraz; es util para asistentes de escritura o chat en entornos sin conexion.
- Investigacion sobre asignacion de bits: los metadatos en `optiq/` y el bloque `quantization` de `config.json` permiten analizar que modulos reciben mas precision y reproducir el proceso de calibracion.
- Despliegue en pipelines de mlx-lm: al estar en formato MLX affine y libreria mlx, se integra directamente en scripts de generacion de mlx-lm en macOS.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a GSM8K-50 (50 muestras, 3-shot, plantilla de chat, decodificacion voraz, configuracion concisa de bajo razonamiento), ejecutados de forma identica en un M5 Max:

| Checkpoint | ~bpw | Tamano | GSM8K-50 |
|---|---|---|---|
| zai-org/GLM-4.7-Flash (bf16 base) | 16 | ~62 GB | no ejecutado (no cabe) |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0 % |
| scratchery/GLM-4.7-Flash-3bit (uniforme mlx-lm 3-bit, eliminado) | ~3,4 | 12,4 GB | 46,0 % |
| este repositorio (OptiQ 3-bit) | 3,99 | 14,2 GB | 78,0 % |
| scratchery/GLM-4.7-Flash-OptiQ-2.5bit | 3,10 | 11,4 GB | 76,0 % |
| scratchery GLM-4.7-Flash-OptiQ-2bit (no publicado) | ~2,5 | 9,0 GB | 4,0 % |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: el checkpoint cuantizado ocupa 14,2 GB; con overhead de mlx-lm y contexto, se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el formato es MLX affine, por lo que esta pensado para Apple Silicon (la model card cita un M5 Max). No esta documentado para GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU consumer: si, en Macs con memoria unificada de 32 GB o superior; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: mlx-lm (libreria declarada en el repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card solo indica que la evaluacion se ejecuto en un M5 Max.

## Comparativa con modelos similares

| Modelo | ~bpw | Tamano | GSM8K-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este repositorio (OptiQ 3-bit) | 3,99 | 14,2 GB | 78,0 % | MIT | publico en HF |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0 % | no disponible | publico en HF |
| scratchery/GLM-4.7-Flash-OptiQ-2.5bit | 3,10 | 11,4 GB | 76,0 % | MIT (segun el autor) | publico en HF |
| scratchery/GLM-4.7-Flash-3bit (uniforme) | ~3,4 | 12,4 GB | 46,0 % | no disponible | eliminado |

Frente a la cuantizacion uniforme de 4 bits de mlx-community, esta variante ocupa 1,8 GB menos y obtiene 10 puntos mas en GSM8K-50. Frente a la variante OptiQ de 2,5 bits del mismo autor, la de 3 bits ocupa 2,8 GB mas y obtiene 2 puntos mas, ademas de conservar la cabeza MTP solo la de 2,5 bits. La cuantizacion uniforme de 3 bits, ya eliminada, queda muy por debajo (46,0 %).

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; el tamano de pesos y la VRAM no deben inferirse a partir de el.
- La evaluacion de calidad se limita a GSM8K-50 (50 muestras, 3-shot, configuracion de bajo razonamiento): es una senal de humo, no una evaluacion completa; no hay datos de MMLU, HumanEval ni otros benchmarks.
- La variante de 2 bits no publicada cae al 4,0 % en GSM8K-50, lo que muestra que la precision mixta tiene un umbral por debajo del cual la calidad se degrada drasticamente.
- Esta es la variante headless: no incluye la cabeza MTP (capa 47), por lo que no se puede usar decodificacion especulativa basada en MTP.
- El formato MLX affine limita el despliegue a Apple Silicon y a la libreria mlx; no hay soporte documentado para vLLM, llama.cpp ni GPUs NVIDIA.
- No se declaran idiomas soportados ni datos de sesgo; el riesgo de alucinacion no esta cuantificado en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base zai-org/GLM-4.7-Flash, que no se detallan en la informacion proporcionada.
- El checkpoint se creo con mlx-optiq 0.8.6; versiones distintas de la herramienta o de mlx-lm pueden no cargar correctamente los metadatos de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-3bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante OptiQ 2.5-bit (conserva la cabeza MTP): https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-2.5bit
- Cuantizacion uniforme 4-bit de referencia: https://huggingface.co/mlx-community/GLM-4.7-Flash-4bit
