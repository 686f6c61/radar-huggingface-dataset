# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit

## Resumen
Ministral-3-14B-Instruct-2512-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs el 3 de diciembre de 2026. El modelo base pertenece a la familia Ministral 3 de 14 000 millones de parametros, orientada a generacion de texto conversacional y tareas agenticas con licencia Apache 2.0. Esta version permite ejecutar el modelo entero en hardware Apple Silicon con el runtime mlx-lm, reduciendo el tamano del checkpoint a 14,35 GB frente a los pesos BF16 de referencia.

El problema que resuelve es el despliegue local de un modelo de 14B con calidad cercana al original: frente a BF16, la cuantizacion 8-bit affine con grupo de 64 conserva una divergencia KL media de 0,01305 y una coincidencia top-1 del 95,48 % en WikiText-2, y 0,00790 y 96,58 % en prosa reservada. Xylolabs publica tambien una variante 4-bit de 7,82 GB que sirve como alternativa de menor huella de memoria.

Es relevante ahora porque combina un modelo instructivo de 14B con licencia permisiva Apache 2.0, formato safetensors y una herramienta estandar (mlx-lm) para inferencia en macOS, lo que facilita prototipado y despliegue local sin GPU dedicada. Los datos de contexto, parametros activos o composicion del entrenamiento del modelo base no estan incluidos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mistral3), modelo base Ministral-3-14B-Instruct-2512 |
| Parametros totales | 14B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con grupo de 64 (normas, escalas y sesgos en BF16); existe variante 4-bit OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
La ficha corresponde a una cuantizacion del modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16 (arquitectura mistral3). La cuantizacion es de tipo affine en 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para limitar la perdida de precision. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

La model card documenta la fidelidad de la cuantizacion mediante divergencia KL y coincidencia top-1 frente a la referencia BF16. La variante 4-bit de Xylolabs se describe como cuantizada con OBS (optimal brain surgery / quantizacion basada en importancia), mientras que la 8-bit usa cuantizacion affine estandar con grupo 64.

## Capacidades
- Generacion de texto conversacional en formato instructivo, segun el pipeline declarado (text-generation, conversational).
- Compatible con el runtime mlx-lm para Apple Silicon, con comandos de generacion directa (`mlx_lm.generate`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, razonamiento multi-paso ni modo thinking.
- Soporte multilingue: no disponible.

## Casos de uso
- Prototipado local en macOS: ejecutar el modelo con `mlx_lm.generate` en un Mac con Apple Silicon para pruebas de prompts y evaluacion cualitativa sin depender de la nube.
- Asistentes conversacionales de escritorio: integrar el modelo en aplicaciones locales de macOS mediante mlx-lm, aprovechando la licencia Apache 2.0 para uso interno y comercial.
- Generacion de texto en pipelines offline: procesar lotes de prompts en un entorno sin GPU mediante el checkpoint safetensors de 14,35 GB.
- Comparacion de cuantizaciones: usar la 8-bit como referencia de alta fidelidad y la 4-bit (7,82 GB) para entornos con menos memoria unificada en Apple Silicon.
- Investigacion sobre cuantizacion: reproducir las metricas KL y top-1 frente a BF16 con los scripts y cuadros publicados por Xylolabs.
- Despliegue en portatiles Apple Silicon: servir el modelo localmente con mlx-lm para tareas de redaccion y generacion de codigo, siempre que el contexto y el hardware lo permitan.

## Benchmarks y rendimiento
Metricas de fidelidad de cuantizacion frente a la referencia BF16 publicadas en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64) | 14,35 GB | 0,01305 | 95,48 % | 0,00790 | 96,58 % |
| Xylolabs MLX 4-bit (OBS) | 7,82 GB | 0,02896 | 91,38 % | 0,02314 | 92,43 % |

No se han publicado resultados de benchmarks de calidad general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada: el checkpoint 8-bit ocupa 14,35 GB, por lo que se necesita algo mas que esa cifra en memoria unificada de Apple Silicon para inferencia.
- Hardware recomendado: equipos Apple Silicon (familia M), ya que el formato es MLX y la libreria declarada es `mlx`. No se aplica a GPU NVIDIA/AMD con vLLM o TGI.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs Ministral-3-14B MLX 8-bit | 14B (segun nombre) | no disponible | safetensors MLX, 14,35 GB | Apache 2.0 | Hugging Face |
| Xylolabs Ministral-3-14B MLX 4-bit (OBS) | 14B (segun nombre) | no disponible | safetensors MLX, 7,82 GB | Apache 2.0 | Hugging Face |
| mistralai Ministral-3-14B-Instruct-2512-BF16 | 14B (segun nombre) | no disponible | BF16 (referencia) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- La cuantizacion 8-bit introduce divergencia frente a BF16 (KL 0,01305 en WikiText-2); para tareas sensibles a precision exacta debe evaluarse frente al modelo original.
- El modelo solo es utilizable con Apple Silicon y el runtime MLX; no hay conversion documentada a GGUF u otros formatos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio.
- No se dispone de datos sobre contexto maximo, idiomas soportados, sesgos o riesgo de alucinacion del modelo base en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir del nombre.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
