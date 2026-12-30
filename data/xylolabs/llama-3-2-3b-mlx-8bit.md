# Xylolabs/Llama-3.2-3B-MLX-8bit

## Resumen

Llama-3.2-3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo meta-llama/Llama-3.2-3B, publicada por Xylolabs. El modelo base es el transformer decoder-only de 3.000 millones de parametros de Meta disenado para generacion de texto; esta version redistribuye los pesos convertidos y cuantizados para ejecutarse en Apple Silicon mediante la libreria ml-explore/mlx-lm.

La relevancia de esta ficha reside en la cuantizacion: Xylolabs aplica cuantizacion afin de 8 bits con grupos de 64 (g=64) y mantiene las normas, escalas y sesgos en BF16, lo que consigue una divergencia KL media de 0.00104 y un 97.68% de acuerdo top-1 frente a la referencia BF16 en WikiText-2, con un peso total de 3.41 GB. El autor publica en paralelo una variante de 4 bits (OBS) de 1.85 GB para comparar el compromiso entre tamano y fidelidad numerica.

El modelo se distribuye bajo Llama 3.2 Community License, con el aviso de uso aceptable en el repositorio, y su pipeline es text-generation. En el momento de redactar esta ficha el repositorio acumula 337 descargas y ningun like, datos que contextualizan su adopcion actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado en MLX |
| Parametros totales | No disponible en la informacion proporcionada (el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8 bits afin (grupos de 64, normas/escalas/sesgos en BF16); el autor ofrece tambien 4 bits OBS en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (LICENSE.txt) con Acceptable Use Policy (USE_POLICY.md) |
| Formato de pesos | MLX safetensors (`mlx`, `safetensors`), 3.41 GB / repo de 3.4 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3.2 3B, un transformer autoregresivo decoder-only, convertido a MLX y cuantizado a 8 bits con cuantizacion afin en grupos de 64 y parametros de norma, escala y sesgo en BF16. El autor indica que los pesos se derivan del checkpoint `13afe512` de meta-llama/Llama-3.2-3B. No se documentan en la model card datos de preentrenamiento (numero de tokens, composicion del dataset) ni metodos de ajuste como RLHF o DPO, ya que se trata de una redistribucion cuantizada y no de un modelo entrenado de nuevo.

El principal dato tecnico destacable es la medicion de fidelidad contra la referencia BF16: KL media de 0.00104 y acuerdo top-1 del 97.68% en WikiText-2, y KL de 0.00109 y 97.64% top-1 en prosa reservada. La variante de 4 bits OBS obtiene 0.03593 y 90.18% de acuerdo top-1 en WikiText-2, lo que cuantifica el coste de comprimir a mitad de tamano.

## Capacidades

- Generacion de texto autoregresiva via `mlx_lm.generate`.
- Prompting conversacional y generacion de codigo y razonamiento propios de la familia Llama 3.2.
- Conexion directa con el ecosistema mlx-lm; la model card muestra un quickstart con el comando `mlx_lm.generate`.
- Multi-step reasoning y tool calling: no se detallan en la model card; dependen de las capacidades heredadas del modelo base Llama 3.2 3B.
- Multilingue: no se especifican idiomas soportados en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de pensamiento (etiquetas think) en esta version.

## Casos de uso

- Prototipado local en Mac: usar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB unificados para pruebas rapidas de generacion de texto sin GPU dedicada.
- Asistentes de redaccion fuera de linea: el modelo de 3B cabe en memoria unificada de 16 GB con contexto de hasta 32K tokens, lo que permite mantener conversaciones largas en un dispositivo sin conexion.
- Generacion de codigo asistida en portatiles Apple Silicon: la cuantizacion de 8 bits conserva un 97.68% de acuerdo top-1 frente a BF16, util para autocompletar o explicar fragmentos con calidad casi identica a la original.
- Lineas base de evaluacion: investigadores que comparan tecnicas de cuantizacion pueden tomar los datos de KL y top-1 del repositorio frente a la variante 4-bit OBS del mismo autor.
- Desarrollo de agentes de codigo: la model card propone un prompt de "Slowstart for humans" para que un agente de codigo arranque el modelo con mlx-lm, lo que permite integrarlo en flujos automatizados sobre equipos Apple.
- Extraccion y procesamiento de texto local: clasificaciones, resumenes o reescritura de documentos sensibles que no deben salir de la maquina, con una ventana de 32K tokens.
- Servicio de generacion de bajo coste en Mac Studio: con 128-256 GB de memoria unificada, el autor documenta ejecucion con contexto de 32K, adecuado para un endpoint interno de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos proporcionados por el autor son metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3.41 GB | 0.00104 | 97.68% | 0.00109 | 97.64% |
| Xylolabs MLX 4-bit (OBS) | 1.85 GB | 0.03593 | 90.18% | 0.03663 | 88.92% |

## Requisitos de hardware

- Disposicion sobre Apple Silicon con memoria unificada; la model card indica compatibilidad con contexto de 32K en equipos de 16 GB en adelante.
- Equipos citados en la tabla de hardware del autor: MacBook Air / Mac mini (16 GB), MacBook Pro / Mac mini (24 GB y 48 GB), MacBook Pro (36 GB), MacBook Pro / Mac Studio (64 GB), Mac Studio (128 GB), Mac Studio Ultra (256 GB).
- Todos los equipos listados figuran con encaje y contexto de 32K para la version de 8 bits.
- No se documentan GPU NVIDIA (A100, H100, RTX) ni despliegue con vLLM, llama.cpp, Ollama o TGI, porque el formato es MLX.
- Despliegue: la libreria de referencia es mlx-lm (`pip install -U mlx-lm`, luego `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-MLX-8bit --prompt "Hello"`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Formato | Licencia |
|---|---:|---:|---|---|
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3.41 GB (8-bit) | 32K | MLX safetensors | Llama 3.2 Community License |
| Xylolabs/Llama-3.2-3B-MLX-4bit | 1.85 GB (4-bit OBS) | No disponible | MLX safetensors | Llama 3.2 Community License |
| meta-llama/Llama-3.2-3B | No indicado en la informacion | No indicado | safetensors (formato original) | Llama 3.2 Community License |

La diferencia medible entre la variante de 8 bits y la de 4 bits OBS es el compromiso entre tamano y fidelidad: 0.00104 frente a 0.03593 de KL en WikiText-2, y 97.68% frente a 90.18% de acuerdo top-1. Frente al modelo base, la cuantizacion de 8 bits mantiene practicamente el comportamiento numerico con un peso de 3.41 GB.

## Limitaciones y advertencias

- Se trata de una cuantizacion de 8 bits; la fidelidad no es exacta (KL 0.00104 y 97.68% top-1), con posible degradacion en tareas sensibles al ruido numerico.
- No es ejecutable en GPU NVIDIA ni en herramientas como vLLM, llama.cpp, Ollama o TGI; el formato es exclusivo de MLX / Apple Silicon.
- Los datos de idiomas soportados no estan disponibles; no se debe asumir multilingue sin verificar el modelo base.
- No hay resultados publicados de benchmarks de tarea, solo metricas de fidelidad de cuantizacion.
- La model card no documenta sesgos, tasas de alucinacion ni limites de contexto por encima de los 32K indicados.
- La licencia Llama 3.2 Community License impone la Acceptable Use Policy incluida en USE_POLICY.md; su uso comercial queda sujeto a esas condiciones y no es una licencia permisiva tipo Apache.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir tamano de pesos ni VRAM.
- El autor indica que solo ha convertido y cuantizado los pesos; la responsabilidad del modelo base y de su comportamiento recae en la version original de Meta.

## Enlaces

- https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- https://huggingface.co/meta-llama/Llama-3.2-3B
- https://github.com/ml-explore/mlx-lm
- https://modelzoo.xylolabs.com/m/llama-3.2-3b-mlx-8bit/
- https://github.com/XylolabsInc/tensix-bfp-gptq
