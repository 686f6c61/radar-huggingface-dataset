# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 8-bit es una cuantizacion en 8 bits para el framework MLX del modelo instructivo Aion 1.0 Instruct 2.3B, desarrollado originalmente por Microsoft y redistribuido aqui por Xylolabs. El modelo resuelve la necesidad de ejecutar un modelo de chat de ~2.3B parametros en hardware Apple Silicon (unified memory) con la libreria mlx-lm, reduciendo el peso en disco a 2.43 GB frente a los pesos BF16 de referencia y manteniendo una fidelidad alta (KL media de 0.00047 y top-1 del 98.96% frente al modelo en float32).

La relevancia practica esta en el ecosistema Apple: no es un modelo nuevo sino una compilacion que combina cuantizacion 8-bit con un port propio del codigo del modelo (`aion_instruct.py`) que mlx-lm carga via `--trust-remote-code`. El contexto declarado en la guia de seleccion de ficheros es de 32K tokens, y cubre ocho idiomas europeos y asiaticos (ingles, aleman, espanol, portugues, italiano, frances, chino y japones). Publicado por Xylolabs el 20 de noviembre de 2026, con licencia MIT y 384 descargas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se indica etiqueta `aion_instruct` y port MLX del modelo base Microsoft Aion 1.0 Instruct 2.3B) |
| Parametros totales | ~2.3B (segun denominacion del modelo base; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de ficheros y hardware de la model card) |
| Tipos de cuantizacion | MLX 8-bit (variante principal); existe tambien publicacion MLX 4-bit de 1.64 GB |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (formato de almacenamiento de MLX); tamano de repo 2.4 GB |

Datos adicionales: libreria `mlx`, pipeline `text-generation`, tag `quantized`, creado el 2026-11-20, actualizado el 2026-12-30.

## Arquitectura y entrenamiento

No se proporciona en la model card informacion sobre la arquitectura interna del modelo base mas alla del identificador de clase `aion_instruct` y del fichero `aion_instruct.py`, que Xylolabs describe como su port MLX del codigo del modelo. Tampoco se documentan en la informacion disponible datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO. El modelo base es Microsoft Aion 1.0 Instruct 2.3B, de caracter instructivo/chat con pipeline de generacion de texto (el nombre comunica el caracter instructivo y el tag `chat`), pero sin especificacion publicada en esta ficha.

La innovacion tecnica documentada por el redistribuidor es la cuantizacion: Xylolabs declara haber cuantizado los pesos a MLX 8-bit y anadido el port `aion_instruct.py`, que mlx-lm solo carga con `--trust-remote-code`. En cuanto a fidelidad, la evaluacion contra los pesos BF16 en float32 sobre chat retenido y WikiText-2 reporta KL media 0.00047 y acuerdo top-1 del 98.96% para la variante 8-bit, frente a KL 0.01738 y top-1 94.17% de la variante 4-bit.

## Capacidades

- Generacion de texto conversacional en modo instructivo/chat.
- Multilingue: ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino, japones).
- Ejecucion nativa en macOS/Apple Silicon mediante MLX y `mlx-lm`.
- Compatible con el comando `mlx_lm.generate` y con los flujos de chat de mlx-lm.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes / multi-step reasoning: no documentado (la model card menciona solo uso por agentes de codigo como modo de instalacion, no como capacidad del modelo).
- Capacidad de vision, audio, modo thinking o decodificacion especulativa: no disponible en la informacion proporcionada.
- Ventana de 32K tokens segun la tabla de seleccion de ficheros de la model card.

## Casos de uso

- Asistente de chat local en Mac: ejecutar `mlx_lm.generate` sobre un MacBook Pro o Mac Studio con memoria unificada, donde el fichero 8-bit de 2.43 GB deja holgada la RAM para los 32K tokens de contexto.
- Agentica de codigo con MLX: usar el prompt de "Quickstart with agents" que propone la model card para que un agente de codigo instale y lance el modelo como servidor local dentro de un flujo de desarrollo en macOS.
- Clasificacion y resumen de texto en ocho idiomas: aprovechar la cobertura en, de, es, pt, it, fr, zh y ja para resumir correos, tickets o documentacion sin salir del dispositivo.
- Prototipado rapido de aplicaciones conversacionales: integrar el modelo en un prototipo Python con mlx-lm (instalacion `mlx_lm==0.32.2`) para validar prompts y formato de chat antes de invertir en despliegues de mayor tamano.
- Procesamiento por lotes offline en portatil: generacion de descripciones, resumenes o respuestas plantilla con la variante 4-bit de 1.64 GB en equipos con memoria unificada mas limitada, aceptando una perdida de fidelidad (top-1 94.17%).
- Investigacion sobre cuantizacion: usar las metricas de divergencia KL y acuerdo top-1 contra BF16 publicadas en la model card como linea base para medir nuevas tecnicas de cuantizacion en MLX.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares). Si aporta metricas de fidelidad de cuantizacion frente a los pesos BF16 evaluados en float32 sobre chat retenido y WikiText-2:

| Variante | Tamano | KL media (mixed-text) | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit (esta) | 2.43 GB | 0.00047 | 98.96% |
| Xylolabs MLX 4-bit | 1.64 GB | 0.01738 | 94.17% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el fichero 8-bit ocupa 2.43 GB en disco; la model card proporciona una tabla de compatibilidad con equipos Apple Silicon (memoria unificada de 36 GB, 48 GB, 64 GB, 96 GB, 128 GB, 256 GB y 512 GB), todos indicados para contexto de 32K.
- GPU recomendadas segun la model card: Mac Studio M5 Max (36/48/64/128 GB), MacBook Pro de 14 pulgadas con M5 Max (32 o 40 nucleos GPU), Mac Studio M5 Ultra (96/256 GB, hasta 80 nucleos GPU).
- GPUs NVIDIA (A100, H100, RTX 4090) y CUDA: no aplicable a esta compilacion, que es MLX para Apple Silicon; para esos entornos habria que recurrir al modelo base Microsoft Aion 1.0 Instruct 2.3B.
- Despliegue: `mlx-lm==0.32.2`, comando `mlx_lm.generate --model Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit --trust-remote-code --prompt "..."`. No se documenta vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible (no se publican cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Formato | Licencia |
|---|---|---|---|---|---|
| Aion 1.0 Instruct 2.3B MLX 8-bit (esta) | ~2.3B | 32K | KL 0.00047, top-1 98.96% frente a BF16 | MLX, safetensors, 2.43 GB | MIT |
| Aion 1.0 Instruct 2.3B MLX 4-bit | ~2.3B | 32K | KL 0.01738, top-1 94.17% frente a BF16 | MLX, safetensors, 1.64 GB | MIT |
| Microsoft Aion 1.0 Instruct 2.3B (base) | ~2.3B | no disponible | no disponible | safetensors (BF16) | no disponible en la informacion |

Datos de disponibles de modelos de terceros (p. ej. Qwen, Llama 3.2 3B) para comparar: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `--trust-remote-code`: mlx-lm no carga `aion_instruct.py` sin esa bandera, lo que implica ejecutar codigo del repositorio; conviene revisar el port antes de usar en entornos sensibles.
- Exclusivo de Apple Silicon: al estar en formato MLX y con codigo de modelo propio, no es directamente portable a CUDA ni a llama.cpp.
- La cuantizacion 8-bit introduce una deriva medible frente a BF16 (KL 0.00047, top-1 98.96%), mayor en tareas de chat retenido; la variante 4-bit pierde mas de cuatro puntos de top-1.
- No se ha evaluado el modelo base en benchmarks publicos de razonamiento, codigo o matematicas en la informacion disponible; no se pueden garantizar prestaciones en esas tareas.
- Licencia MIT sobre los pesos redistribuidos, pero el modelo base declara su propia licencia que no consta en esta ficha; verificar antes de un uso comercial en produccion.
- Riesgo de alucinacion y sesgos: no documentados. Un modelo instructivo de ~2.3B es propenso a errores factuales; conviene limitar su uso a tareas acotadas.
- Soporte multilingue en ocho idiomas, pero sin documentacion sobre el nivel de calidad por idioma.
- Constructor y versionado: se trata de una cuantizacion de terceros (Xylolabs) del modelo de Microsoft, con un codigo de carga propio; la vigencia del port depende de la version de mlx-lm (la model card fija `0.32.2`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs (assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: microsoft/Aion-1.0-Instruct-2.3B (en Hugging Face)
