# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon mediante MLX del modelo Qwen2.5-14B-Instruct-1M, desarrollado originalmente por Alibaba Qwen. Se distribuye como checkpoint conversacional de generacion de texto, con soporte nativo de la libreria `mlx-lm` y pesos en formato safetensors. El modelo base es un transformer denso de 14 mil millones de parametros con ventana de contexto nominal de un millon de tokens.

La relevancia de esta version radica en que reduce el peso del checkpoint a 15,69 GB, haciendo viable la inferencia de un modelo de 14B en Macs con memoria unificada moderada (desde 24 GB), algo imposible con los pesos en BF16. Xylolabs publica metricas de fidelidad de la cuantizacion frente a la referencia BF16: una divergencia KL media de 0,001633 y un 97,74 % de acuerdo en el token top-1 sobre WikiText-2.

Se trata de un lanzamiento reciente (creado en diciembre de 2026) con traccion limitada (315 descargas), y la model card no documenta resultados propios de benchmarks de tareas, solo metricas de degradacion de la cuantizacion. El modelo no esta pensado para GPU CUDA sino exclusivamente para el ecosistema Apple Silicon/MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | ~14,7 mil millones (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.000.000 tokens nominal; en esta cuantizacion la model card recomienda 8K-32K segun memoria disponible |
| Tipos de cuantizacion | 8-bit affine con group size 64 (normas, escalas y sesgos en BF16); existe version 4-bit OBS del mismo autor |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |
| Tamano del repo | 15,7 GB (pesos cuantizados) |
| Libreria | mlx / mlx-lm |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-14B-Instruct-1M (commit 620fad32) |
| Descargas | 315 |
| Creado / actualizado | 2026-12-03 / 2026-12-26 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5-14B-Instruct-1M, un transformer causal denso de aproximadamente 14,7 mil millones de parametros con atencion estandar y contexto extendido hasta 1M de tokens. Xylolabs no entrena el modelo desde cero ni lo afina: su aportacion es la cuantizacion a 8 bits en formato affine (group size 64) para el framework MLX de Apple, manteniendo capas de normalizacion, escalas y sesgos en precision BF16 para preservar la fidelidad numerica.

La model card no detalla el dataset de entrenamiento ni el proceso de RLHF/DPO del modelo base; esa informacion pertenece a la publicacion original de Alibaba Qwen y no viene recogida en esta ficha. El unico dato tecnico de evaluacion publicado es la comparacion de la cuantizacion 8-bit frente a la referencia BF16, con la metrica de divergencia KL y acuerdo top-1 ya citada, y una version 4-bit (OBS) que eleva sensiblemente el error (KL 0,0566 en WikiText-2).

## Capacidades

- Generacion de texto conversacional en formato instruct (pipeline `text-generation`, tags `conversational`).
- Razonamiento y comprension de contexto muy largo: el modelo base soporta hasta 1M de tokens, si bien en esta cuantizacion las recomendaciones de la model card limitan el uso practico a 8K-32K segun la memoria unificada.
- Conversaciones multi-turno: el modelo base es un instruct fine-tuned, lo que permite aplicar plantillas de chat tipo Qwen.
- Capacidad multilingue: no documentada explicitamente en esta tarjeta; heredara los idiomas del modelo base Qwen2.5 (no verificable aqui).
- Capacidades de codigo, matematicas o tool calling: no documentadas en la informacion proporcionada; pertenecen al comportamiento del base Qwen2.5-14B-Instruct-1M y no se verifican en esta cuantizacion.
- Integracion con `mlx_lm.generate` mediante prompt literal.

## Casos de uso

- Inferencia local en Mac con 24 GB de memoria unificada: la cuantizacion 8-bit ocupa 15,69 GB y segun la model card cabe en MacBook Pro o Mac mini de 24 GB con contexto de 8K, permitiendo ejecutar un 14B sin GPU dedicada.
- Analisis de documentos largos en portatil Apple: con 36 GB o mas se habilitan 32K de contexto, adecuado para resumir contratos, informes o expedientes extensos sin enviar datos a servicios en la nube.
- Prototipado de asistentes conversacionales: el modelo es instruct y funciona con la plantilla de chat de Qwen, por lo que sirve para construir demos locales de chat multi-turno con privacidad de datos.
- Aplicaciones de escritorio offline en Apple Silicon: integrable mediante `mlx-lm` en apps nativas macOS que requieran generacion de texto sin conexion y sin coste por token.
- Comparativa de fidelidad de cuantizacion: el propio autor publica KL y top-1 frente a BF16, lo que convierte este checkpoint en pieza de referencia para investigar el impacto de la cuantizacion 8-bit frente a la version 4-bit OBS del mismo autor.
- Investigacion academica en Mac sin acceso a CUDA: permite experimentar con contexto largo (hasta 32K practico) en entornos exclusivamente Apple Silicon, donde alternativas CUDA como vLLM o TGI no ejecutan.

## Benchmarks y rendimiento

La model card no reporta resultados de tareas tipo MMLU, HumanEval o GSM8K. Solo publica metricas de fidelidad de cuantizacion frente al modelo BF16 de referencia:

| Metrica | MLX 8-bit (15,69 GB) | MLX 4-bit OBS (8,54 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,001633 | 0,056638 |
| WikiText-2 top-1 | 97,74 % | 90,77 % |
| Held-out KL | 0,000921 | 0,019256 |
| Held-out top-1 | 98,21 % | 93,36 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: 15,69 GB de memoria unificada para los pesos en 8-bit.
- MacBook Pro / Mac mini con 24 GB: cabe con contexto de 8K (segun model card).
- MacBook Pro con 36 GB, MacBook Pro / Mac mini con 48 GB, MacBook Pro / Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: caben con contexto de 32K (segun model card).
- No esta diseñado para GPU CUDA: la libreria es `mlx-lm` y no hay checkpoints GGUF o vLLM publicados por este autor en la informacion disponible.
- Despliegue: `mlx_lm.generate --model Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit --prompt "Hello"`, o mediante la integracion programatica de `mlx-lm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No cabe en iPhones ni Macs con menos de 24 GB de memoria unificada para esta cuantizacion 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | ~14,7 B | 1M nominal, 8K-32K practico | 15,69 GB | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | ~14,7 B | 1M nominal, variable | 8,54 GB | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen2.5-14B-Instruct-1M (base BF16) | ~14,7 B | 1M | ~30 GB | Apache 2.0 | Hugging Face / Alibaba |

El modelo 8-bit ofrece un compromiso intermedio: frente al 4-bit OBS del mismo autor duplica el peso pero reduce la KL de WikiText-2 de 0,0566 a 0,0016, y frente al BF16 base reduce a la mitad el requisito de memoria. No hay en la informacion disponible otros modelos cuantizados MLX comparables publicados por terceros para esta variante 1M.

## Limitaciones y advertencias

- Cuantizacion: aunque la perdida medida es baja (KL 0,0016 sobre WikiText-2), no se han evaluado tareas complejas (razonamiento, codigo, matemeticas) cuyo comportamiento puede degradarse mas que la perplejidad.
- Contexto: el modelo base soporta 1M, pero la propia model card limita el contexto practico a 8K en 24 GB y a 32K en equipos superiores; usar autores largos puede provocar errores de memoria OOM.
- Dependencia de Apple Silicon: el formato MLX no es portable a CUDA sin reconversiones; no se distribuye GGUF ni safetensors compatibles con transformers estandar.
- Alucinacion: el modelo base Qwen2.5 tiene riesgo conocido de alucinacion; no hay evaluaciones en esta cuantizacion.
- Idiomas: aunque el base es multilingue, esta tarjeta no documenta idiomas soportados ni pruebas en castellano.
- Sesgos: no hay informacion sobre sesgos del modelo en la model card; se heredan los del base Qwen2.5.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Madurez: el repositorio tiene 315 descargas y 0 likes; no hay validacion independiente publicada.
- Sin informacion sobre tool calling ni modo thinking en esta tarjeta: no debe asumirse su disponibilidad en produccion sin probar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Version 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- MLX-LM (repositorio): https://github.com/ml-explore/mlx-lm
- Model Zoo Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-mlx-8bit/
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: BENCHMARKS.md (en el repositorio del modelo en Hugging Face)
