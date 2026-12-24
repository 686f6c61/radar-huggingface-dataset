# Xylolabs/clairic-MLX-4bit

## Resumen

Clairic MLX 4-bit es una cuantizacion en 4 bits del modelo multimodal Cloudflare/clairic (27B parametros, basado en Qwen3.8-27B), realizada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon mediante `mlx-lm`. El modelo original resuelve un problema concreto: convertir un estado textual o JSON (y opcionalmente imagenes, PDF o base64) en respuestas estructuradas tipadas según un esquema de campos, con informacion de puntuacion (confianza de extraccion y probabilidades de nulo) y capacidad de estimacion numerica y pronostico.

La cuantizacion 4-bit reduce el peso del modelo a 17,83 GB, frente a los 28,58 GB de la variante 8-bit, manteniendo una divergencia KL media de 0,012139 en WikiText-2 y una tasa de acuerdo top-1 del 94,765% respecto al modelo en BF16. Es relevante porque permite ejecutar localmente en equipos Mac (con memoria unificada suficiente) un modelo especializado en extraccion estructurada y forecasting que en su version original requiere GPUs CUDA.

Conviene tener en cuenta que esta conversion es solo texto: elimina la torre de vision y la cabeza de scoring presentes en Cloudflare/clairic, de modo que las capacidades de imagen y estimacion/pronostico documentadas del modelo base no estan disponibles en esta variante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.8-27B, convertida a MLX |
| Parametros totales | 27B (segun model card del modelo base Cloudflare/clairic) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (las metricas de fidelidad de la cuantizacion se miden a 512 tokens) |
| Tipos de cuantizacion | 4-bit mixta (MLX 4-bit mixed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Cloudflare/clairic, un transformer de 27B parametros derivado de Qwen3.8-27B. En la variante MLX se han eliminado la torre de vision y la cabeza de scoring, por lo que el grafo de inferencia corresponde unicamente al modelo de lenguaje en modo texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si esta documentado el proceso de cuantizacion post-entrenamiento: la cuantizacion 4-bit mixta se evalua frente al modelo BF16 en tres conjuntos (WikiText-2, chat y datos held-out) mediante divergencia KL media y acuerdo top-1. El changelog indica que los pesos 4-bit se reemplazaron el 2026-12-02.

## Capacidades

- Generacion de texto conversacional, con formatos orientados a extraccion estructurada.
- Extraccion de campos tipados a partir de un estado textual o JSON y un esquema de especificaciones de campo.
- En el modelo base (no en esta cuantizacion): entrada de imagenes (PIL o base64), documentos PDF embebidos y salida con valores tipados, listas, nulos, estimaciones y trayectorias de pronostico.
- Puntuacion de confianza en la extraccion e informacion de uso de tokens en el modelo base; no disponible en esta variante MLX al eliminarse la cabeza de scoring.
- Capacidades multilingues: no disponible (el campo de idiomas no figura en la ficha del modelo).
- Soporte de agentes y razonamiento multi-paso: no documentado para el modelo base.
- Tool calling / function calling: no documentado.

## Casos de uso

- Extraccion de datos de facturas y recibos en local: en la version base, el modelo recibe texto o imagen mas un esquema de campos y devuelve valores tipados (proveedor, total, fecha, lista de conceptos). En esta variante MLX la extraccion funciona sobre el texto ya transcrito o en formato JSON.
- Clasificacion y normalizacion de formularios en pipelines de back office: con un esquema de campos por tipo de documento, el modelo asigna valores tipados y nulos explicitos, lo que simplifica la validacion posterior.
- Enriquecimiento de registros en macOS para aplicaciones de escritorio: al ser un formato MLX, puede integrarse en apps nativas de Apple Silicon sin GPU dedicada, procesando lotes con un subproceso local.
- Prototipado y evaluacion offline en equipos Mac: con 17,83 GB de pesos mixtos 4-bit permite iterar sobre prompts y esquemas en una sola maquina de desarrollo.
- Analisis de series temporales de demanda y pronostico de cantidades: en el modelo base, mediante campos de tipo `estimate` con rangos min/max y `forecast` con horizonte e intervalo; no disponible en esta cuantizacion al no existir cabeza de scoring.
- Procesamiento por lotes de datos tabulares serializados a JSON: el estado puede contener JSON convertido a texto y el modelo devuelve las respuestas tipadas para cada campo definido.
- Evaluacion de calidad de cuantizacion: uso del modelo como referencia cuantizada para comparar divergencia KL y acuerdo top-1 frente a variantes de mayor precision.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion respecto al modelo BF16 en modo texto, medidos a 512 tokens de contexto (informe de accuracy de la model card):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit mixed | 17,83 GB | 0,012139 | 94,765% | 0,079188 | 91,510% | 0,028625 | 94,412% |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001003 | 98,230% | 0,009460 | 97,858% | 0,001054 | 98,451% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria necesaria para inferencia: los pesos ocupan 17,83 GB en 4-bit mixta; con overhead de ejecucion y cache KV, se recomienda disponer de al menos 22-24 GB de memoria unificada o VRAM. Para la variante 8-bit, 28,58 GB de pesos.
- Plataforma: exclusivamente Apple Silicon (MLX). No es ejecutable en GPUs CUDA ni CPU x86 sin conversor adicional.
- Cabe en Mac de consumo: modelos con 32 GB o mas de memoria unificada (Mac Studio, MacBook Pro M-series de 32/36 GB en adelante); con 24 GB no hay margen suficiente para 4-bit con contexto amplio.
- GPU recomendadas: no disponible; el formato no se ejecuta en A100, H100 ni RTX 4090 sin conversion previa.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada en la model card), servidores compatibles con MLX (`mlx_lm.server`) y frameworks de terceros que soporten MLX. No compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

Comando de ejecucion indicado por el autor:

```sh
pip install mlx-lm==0.32.2
mlx_lm.generate --model Xylolabs/clairic-MLX-4bit --prompt 'Summarize the invoice: Northwind Supply, 2026-09-02, pens and paper, total $1080.00.'
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ejecucion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-4bit | 27B (base) | no disponible | MLX 4-bit mixto, 17,83 GB | Apache-2.0 | Solo texto; sin torre de vision ni cabeza de scoring |
| Xylolabs/clairic-MLX-8bit | 27B (base) | no disponible | MLX 8-bit, 28,58 GB | Apache-2.0 | Mayor fidelidad: KL 0,001003 en WikiText-2, top-1 98,230% |
| Cloudflare/clairic | 27B | no disponible | PyTorch/Transformers, CUDA | Apache-2.0 | Multimodal (texto + imagen + PDF), con scoring, estimacion y pronostico |
| Cloudflare/clairic-flash | no disponible | no disponible | PyTorch/Transformers | no disponible | Otro modelo de la familia Clairic; datos no proporcionados |

## Limitaciones y advertencias

- Esta cuantizacion es solo texto: elimina la torre de vision y la cabeza de scoring del modelo base. Por tanto, no procesa imagenes ni documentos PDF y no devuelve confianzas, probabilidades de nulo ni cuantiles.
- La divergencia KL en conversacion (0,079188) es aproximadamente 6,5 veces mayor que en WikiText-2 (0,012139), y el acuerdo top-1 baja al 91,510% en chat frente al 94,765% en WikiText-2: la perdida de fidelidad por cuantizacion afecta mas al uso conversacional.
- Riesgo de alucinacion en la extraccion de campos: al no existir en esta variante la cabeza de scoring que aporta probabilidades de nulo y confianza, no hay senal calibrada para detectar valores inventados.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles en la ficha; no se puede asumir cobertura multilingue amplia.
- Longitud de contexto: no disponible; las metricas de cuantizacion solo se han medido a 512 tokens.
- Ejecucion restringida a Apple Silicon via MLX; no hay soporte directo en CUDA ni en herramientas de inferencia estandar de servidor.
- Los pesos 4-bit fueron reemplazados el 2026-12-02; versiones antiguas podrian presentar comportamiento distinto.
- Licencia Apache-2.0 con archivos `LICENSE` y `NOTICE`; no se indican restricciones adicionales para uso comercial, pero debe conservarse la atribucion.
- No debe inferirse el tamano del modelo ni los requisitos de memoria a partir del recuento de parametros no verificado del repositorio; el dato de referencia es el tamano de 17,9 GB del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/clairic-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md: no disponible como enlace directo en la informacion proporcionada
