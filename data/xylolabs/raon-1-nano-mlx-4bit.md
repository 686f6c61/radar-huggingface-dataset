# Xylolabs/Raon-1-nano-MLX-4bit

## Resumen

Raon-1-nano MLX 4-bit es una conversion cuantizada a 4 bits en formato MLX del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un modelo de generacion de texto conversacional de KRAFTON, entrenado principalmente en coreano e ingles, y esta version elimina el bloque MTP (multi-token prediction) del modelo original durante la conversion.

La relevancia de esta ficha radica en que permite ejecutar el modelo en equipos con GPU integrada de Apple (M1/M2/M3/M4) con un peso de 2,18 GB, manteniendo una fidelidad respecto al BF16 original de 93,53% top-1 en WikiText-2 y 92,88% top-1 en datos de chat, segun las metricas publicadas por el autor de la conversion. El modelo soporta modo de razonamiento ("thinking") activado por defecto, desactivable mediante configuracion de plantilla de chat.

La informacion disponible sobre arquitectura interna, numero de parametros, longitud de contexto y datos de entrenamiento del modelo base es limitada en la model card proporcionada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible); bloque MTP eliminado en la conversion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe version 8-bit del mismo autor |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base KRAFTON/Raon-1-nano (tipo de atencion, numero de capas, dimensiones, mecanismo de atencion, etc.). Se sabe que el modelo original incluye un bloque MTP (multi-token prediction) que ha sido eliminado en esta conversion a MLX. El modelo base esta etiquetado como conversacional y de generacion de texto, con soporte para coreano e ingles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineacion. Tampoco se documentan innovaciones tecnicas del modelo base mas alla del bloque MTP y el modo de razonamiento (thinking) que el modelo activa por defecto. La conversion a 4 bits se realizo con las herramientas de MLX y se acompana de metricas de divergencia KL y acuerdo top-1 frente al BF16 original.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento ("thinking") activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Conversacion multi-turno mediante `mlx_lm.chat`.
- Generacion de texto general a partir de prompts (ejemplo en la model card: explicar como funciona una bomba de calor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a coreano e ingles segun las etiquetas del modelo.

## Casos de uso

- Asistente conversacional local en equipos Apple Silicon: el modelo puede ejecutarse con `mlx_lm.chat` en un Mac con chip M-series gracias a su tamano de 2,18 GB en 4 bits, ofreciendo conversacion multi-turno sin conexion a la nube.
- Generacion de texto en coreano e ingles para aplicaciones de contenido: adecuado para tareas de redaccion y respuesta en estos dos idiomas, que son los unicos soportados oficialmente.
- Prototipado rapido de aplicaciones de razonamiento: el modo thinking activado por defecto permite obtener respuestas razonadas en tareas de logica o matematicas sencillas, y puede desactivarse cuando se prioriza la latencia.
- Evaluacion comparativa de cuantizacion: el modelo incluye metricas de KL y top-1 frente a BF16, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion 4-bit en modelos conversacionales.
- Despliegue en entornos con memoria limitada: con 2,18 GB de pesos, cabe en equipos con 8 GB de memoria unificada, permitiendo ejecutar el modelo junto a otras aplicaciones.
- Integracion en pipelines de generacion de texto con `mlx-lm`: la API de linea de comandos (`mlx_lm.generate`) facilita su inclusion en scripts de procesamiento por lotes en macOS.
- Experimentacion academica con modelos coreanos: util para investigadores que necesiten un modelo conversacional coreano-ingles ejecutable localmente en Apple Silicon.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo BF16 original publicadas por el autor de la conversion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,18 GB | 0,011911 | 93,53% | 0,025136 | 92,88% | 0,010451 | 94,06% |
| Xylolabs MLX 8-bit | 3,355587 GB | 0,001343 | 97,137% | 0,001630 | 97,745% | 0,001125 | 97,431% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card referencia un archivo `BENCHMARKS.md` con comparativas adicionales, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,18 GB para los pesos en 4 bits, mas overhead de ejecucion (KV cache y buffers); se recomienda al menos 4-6 GB de memoria unificada disponible.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), al ser un formato MLX.
- Compatibilidad con GPU consumer NVIDIA/AMD: no aplica directamente, ya que MLX esta disenado para Apple Silicon; para otras plataformas seria necesario usar el modelo base en otro formato.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX), con comandos `mlx_lm.generate` y `mlx_lm.chat`. Versiones requeridas segun la model card: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-MLX-4bit | no disponible | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (388 descargas) |
| Xylolabs/Raon-1-nano-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, Llama, Qwen o Gemma en versiones nano) en parametros, contexto o rendimiento, ya que la informacion proporcionada no incluye esos datos ni resultados de benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en coreano e ingles, es probable que tenga un sesgo hacia estas culturas e idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, existe riesgo de generar contenido incorrecto.
- Limitaciones de contexto o idioma: solo soporta coreano e ingles; no se documenta la longitud de contexto maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los avisos de KRAFTON incluidos en `NOTICE` y `LICENSES/`, y el codigo `raon_mlx_model.py` es de KRAFTON.
- Caveat de cuantizacion: la version 4-bit pierde aproximadamente un 6,5% de acuerdo top-1 frente a BF16 en WikiText-2 y un 7,1% en chat; para tareas sensibles a la precision puede ser preferible la version 8-bit.
- Dependencia de hardware: el formato MLX solo es ejecutable en Apple Silicon; no es portable a CUDA sin reconversion.
- Eliminacion del bloque MTP: la conversion prescinde del bloque multi-token prediction, por lo que no se dispone de las ventajas de decodificacion especulativa que este pudiera ofrecer.
- Historial de cambios: la model card indica que el 2026-12-02 se reemplazaron los pesos 4-bit, reduciendo la KL en held-out de 0,0217 a 0,0105; versiones anteriores tenian peor fidelidad.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Version 8-bit: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/raon-1-nano-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
