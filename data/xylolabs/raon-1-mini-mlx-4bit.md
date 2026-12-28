# Xylolabs/Raon-1-mini-MLX-4bit

## Resumen

Raon-1-mini MLX 4-bit es una cuantizacion a 4 bits en formato MLX del modelo base KRAFTON/Raon-1-mini, publicada por Xylolabs. Se trata de un modelo de generacion de texto de arquitectura MoE (mixture of experts) orientado a conversacion, con soporte para coreano e ingles, distribuido bajo licencia Apache 2.0 y pensado para ejecutarse en el ecosistema MLX de Apple (libreria mlx-lm).

La relevancia de esta ficha radica en que ofrece una version cuantizada que ocupa 19,90 GB de pesos, 10,70 GB menos que la variante 8-bit del mismo autor (30,60 GB), lo que facilita su despliegue en equipos con memoria unificada de Apple Silicon. El modelo conserva el modo de razonamiento por defecto (etiquetas think) y puede desactivarse mediante configuracion del chat template.

Al estar construido sobre un modelo base de KRAFTON y cuantizado por un tercero, conviene distinguir entre las capacidades del modelo original y las del artefacto cuantizado; esta ficha se centra en lo documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun etiquetas del repo; detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (pesos de 19,90 GB); existe variante 8-bit MLX de 30,60 GB |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es KRAFTON/Raon-1-mini, etiquetado como MoE en el repositorio. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta si emplea innovaciones como decodificacion especulativa o atencion lineal.

Xylolabs ha realizado la conversion de los pesos a MLX en cuantizacion de 4 bits, manteniendo el codigo de modelo `raon_mlx_model.py` de KRAFTON con sus avisos en el fichero NOTICE. La evaluacion de fidelidad de la cuantizacion se mide frente a una referencia BF16 del modelo MXFP8 liberado, usando MLX CUDA, con metricas de divergencia KL y acuerdo Top-1.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Ejecucion en el ecosistema MLX de Apple mediante mlx-lm, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Soporte de chat multi-turno mediante el template de conversacion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS con Apple Silicon: el modelo puede ejecutarse con `mlx_lm.chat` en equipos con memoria unificada suficiente para alojar los 19,90 GB de pesos 4-bit, ofreciendo respuestas en coreano e ingles sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio para Mac: integrable mediante la libreria mlx-lm en herramientas nativas que requieran inferencia local y privacidad de datos.
- Prototipado de aplicaciones bilingues coreano-ingles: adecuado para experimentar con modelos MoE cuantizados en flujos de investigacion donde el coste de memoria es critico.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para comparar fidelidad 4-bit frente a 8-bit usando las metricas KL y Top-1 publicadas.
- Despliegue en entornos de desarrollo con memoria limitada: al reducir 10,70 GB respecto a la variante 8-bit, permite cargar el modelo en equipos donde la version de mayor precision no cabria.
- Experimentacion con modo de razonamiento: permite alternar entre respuestas directas y razonamiento extendido segun la tarea, ajustando el chat template.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 19,90 GB | 0,0443 | 91,5% | 0,0147 | 94,2% | 0,0138 | 93,9% |
| Xylolabs MLX 8-bit | 30,60 GB | 0,0095 | 95,4% | 0,0050 | 96,5% | 0,0036 | 96,5% |

Menor KL es mejor; Top-1 indica la frecuencia con la que el token mas probable coincide con la referencia.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: al menos 19,90 GB para los pesos 4-bit, mas memoria adicional para el contexto KV y overhead de ejecucion; la cifra exacta no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; el formato MLX esta orientado a Apple Silicon (memoria unificada).
- Cabe en GPU de consumo: no se especifica; en Apple Silicon requeriria configuraciones con memoria unificada igual o superior a los 20 GB aproximadamente.
- Opciones de despliegue: mlx-lm (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias mlx==0.32.4, mlx-lm==0.32.2 y transformers==5.20.1 segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-4bit | no disponible (MoE) | no disponible | KL WikiText-2 0,0443; Top-1 91,5% | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Raon-1-mini-MLX-8bit | no disponible (MoE) | no disponible | KL WikiText-2 0,0095; Top-1 95,4% | Apache 2.0 | Hugging Face, MLX |
| KRAFTON/Raon-1-mini | no disponible (MoE) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad frente a 8-bit: KL de 0,0443 frente a 0,0095 en WikiText-2 y Top-1 de 91,5% frente a 95,4%.
- Solo se documentan coreano e ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- El modelo piensa por defecto (etiquetas think), lo que puede incrementar la latencia y el consumo de tokens si no se desactiva.
- Requiere `--trust-remote-code` en mlx-lm, lo que implica ejecutar codigo del repositorio; conviene revisar `raon_mlx_model.py` y NOTICE antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de KRAFTON y Xylolabs.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Variante 8-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/raon-1-mini-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de conversion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md (en el repositorio del modelo)
