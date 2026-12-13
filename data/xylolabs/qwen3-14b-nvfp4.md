# Xylolabs/Qwen3-14B-NVFP4

## Resumen

Xylolabs/Qwen3-14B-NVFP4 es una cuantizacion NVFP4 (FP4 de NVIDIA con escalas FP8 E4M3) del modelo Qwen3-14B de Alibaba Qwen, publicada por Xylolabs. El checkpoint mantiene la arquitectura original del transformer denso de Qwen3 con 14.768.307.200 parametros, pero comprime las 280 proyecciones lineales del decodificador (40 capas) a pesos empaquetados uint8 NVFP4, dejando `embed_tokens`, `lm_head` y las normalizaciones en BF16 bit-exacto. El resultado es un repositorio de 10,544 GB en 3 shards, frente a los aproximadamente 29 GB del modelo BF16 original.

La relevancia de esta publicacion es practica: permite servir un modelo de 14B en GPUs con menos memoria y con soporte nativo de FP4 en hardware Blackwell (SM100) y H200 (SM90) bajo el formato ModelOpt, manteniendo una fidelidad medida frente al BF16 de referencia con divergencia KL de 0,025985 en WikiText-2 y una coincidencia top-1 del 93,68% en esa misma prueba. La cuantizacion emplea una tecnica propietaria combinada de Full-Hessian Block-OBS, GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas, que segun el autor reduce el error cuadratico medio un 80,09% frente a RTN del mismo tamano.

El modelo hereda las capacidades del Qwen3-14B base: generacion de texto, razonamiento con etiquetas think, codigo, matematicas y soporte multilingue, con una licencia Apache 2.0 que facilita su uso comercial. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas metricas son las de fidelidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 40 capas, cuantizacion NVFP4 en proyecciones lineales del decodificador |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos uint8 empaquetados, escala FP8 E4M3 y `weight_scale_2` FP32; activaciones BF16; `embed_tokens`, `lm_head` y normas en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen3-14B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4, 3 shards, 10,544 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del Qwen3-14B original (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`), no un modelo entrenado desde cero. La arquitectura subyacente es un transformer denso de 40 capas con atencion y MLP estandar; la intervencion de Xylolabs se aplica exclusivamente a las 280 proyecciones lineales del decodificador, unificando `gate_proj` y `up_proj` bajo una misma `weight_scale_2`. Las capas de embedding, la cabeza de salida y las normalizaciones se conservan en BF16 sin perdida, lo que evita degradar la representacion de tokens y la distribucion final de logits.

El pipeline de cuantizacion combina Full-Hessian Block-OBS (optimizacion por bloques con informacion de segundo orden), GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas. Segun el autor, esta combinacion reduce el MSE un 80,09% frente a RTN del mismo tamano. La validacion se realizo en una NVIDIA H200 (SM90) con PyTorch y `transformers 5.27.0`, usando pesos dequantizados en proceso (W4A16) y comparando contra la referencia BF16 completa; el control de auto-KL del BF16 fue 0,000000 con top-1 del 100,00%. No se documenta en la informacion disponible ningun proceso de RLHF, DPO o ajuste fino adicional sobre el checkpoint cuantizado.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen3-14B base.
- Razonamiento explicito mediante etiquetas think (modo thinking del Qwen3 original).
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de tool calling y function calling (capacidad del modelo base).
- Razonamiento multi-paso y uso en flujos de agentes.
- Capacidades multilingues (heredadas del Qwen3-14B; el conjunto de idiomas no se detalla en la informacion disponible).
- Inferencia en precision mixta W4A16 con activaciones BF16.
- No se declara soporte de vision ni audio en esta ficha.

## Casos de uso

- Despliegue de un asistente conversacional de 14B en GPUs con 16-24 GB: el checkpoint NVFP4 de 10,544 GB permite cargar el modelo completo con margen para cache KV, algo inviable con el BF16 de aproximadamente 29 GB en hardware de consumo.
- Razonamiento y generacion de codigo en produccion: al conservar las capacidades del Qwen3-14B, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores, con el ahorro de memoria que aporta la cuantizacion.
- Agentes con tool calling: el modelo base soporta function calling, por lo que este checkpoint puede usarse en orquestadores de agentes que encadenen llamadas a APIs, con la ventaja de un footprint reducido por instancia.
- Servicio de atencion al cliente multi-turno: la ventana de contexto del Qwen3-14B (no detallada aqui) y su capacidad conversacional permiten gestionar dialogos largos; la cuantizacion reduce el coste por replica en clusters de inferencia.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye BENCHMARKS.md, accuracy-by-size.csv, graficos de KL y top-1, y un MANIFEST, lo que lo convierte en un caso de estudio reproducible para comparar NVFP4 frente a BF16 y RTN.
- Despliegue en entornos con aceleracion FP4 (Blackwell SM100, H200 SM90): el formato ModelOpt NVFP4 esta pensado para motores que exploten FP4 nativo, reduciendo latencia y memoria frente a alternativas de 8 bits.
- Prototipado rapido con Text Generation Inference: el tag `text-generation-inference` y `endpoints_compatible` indican compatibilidad con TGI y endpoints gestionados, util para levantar demos sin infraestructura propia.

## Benchmarks y rendimiento

Las unicas metricas publicadas son de fidelidad de cuantizacion frente al BF16 de referencia, medidas en una H200 con `transformers 5.27.0` (W4A16, activaciones BF16). No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Xylolabs NVFP4 | Referencia BF16 |
|---|---|---|
| Tamano | 10,544 GB | no disponible (aprox. 29 GB por parametros) |
| WikiText-2 KL | 0,025985 | 0,000000 (control) |
| WikiText-2 top-1 | 93,68% | 100,00% |
| Chat KL | 0,030929 | no disponible |
| Chat top-1 | 94,29% | no disponible |
| Held-out KL (multilingue/codigo/prosa) | 0,019684 | no disponible |
| Held-out top-1 | 94,90% | no disponible |
| Answer check | 39/40 (BF16 38/40; 0 regresiones) | 38/40 |
| KL medio 3 textos (W4A16) | 0,025533 | no disponible |
| Reduccion MSE vs RTN mismo tamano | 80,09% | no aplica |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 10,544 GB; con cache KV y overhead de runtime, se recomienda un minimo de 14-16 GB para contextos cortos y 20-24 GB para contextos largos.
- GPU recomendadas: NVIDIA H200 (SM90) y Blackwell (SM100) para explotar FP4 nativo; A100 y H100 pueden ejecutar el modelo con dequantizacion en proceso, con menor ventaja de rendimiento.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 5080, 5090) para contextos moderados; en 12 GB queda muy justo y dependera de la longitud de contexto.
- Opciones de despliegue: `transformers` (con dequantizacion en proceso), Text Generation Inference (tag `text-generation-inference`), y motores compatibles con ModelOpt NVFP4. No se documenta soporte de llama.cpp, Ollama ni GGUF en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica mediciones de serving, solo evaluacion en proceso con PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-NVFP4 | 14,77B | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (BF16) | 14,77B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| RTN NVFP4 mismo tamano (referencia interna) | 14,77B | no disponible | NVFP4 W4A16 | no disponible | no disponible como checkpoint publico |
| Alternativas de 14B cuantizadas (p. ej. GPTQ/AWQ de Qwen3-14B) | 14,77B | no disponible | W4A16 | Apache 2.0 | Hugging Face (no verificado en esta busqueda) |

La comparativa con GPTQ/AWQ genericos no se ha verificado con datos publicados en la informacion disponible; el autor solo compara contra RTN del mismo tamano, donde reporta una reduccion del 80,09% en MSE.

## Limitaciones y advertencias

- El checkpoint tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- Las metricas de fidelidad proceden del evaluador en proceso del propio autor; no se ha ejecutado ningun motor de serving real, por lo que el rendimiento en produccion (TGI, vLLM) no esta verificado.
- La cuantizacion introduce divergencia respecto al BF16: KL de 0,025985 en WikiText-2 y top-1 del 93,68%, con posibles degradaciones en tareas sensibles a precision (matematicas exactas, codigo con sintaxis estricta).
- Riesgo de alucinacion inherente al Qwen3-14B base, no mitigado por la cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Limitaciones de idioma: no se detalla el conjunto de idiomas soportados en esta ficha; se asume la cobertura multilingue del Qwen3-14B.
- Requiere hardware con soporte de FP4 o dequantizacion en proceso; en GPUs sin aceleracion FP4 el beneficio de rendimiento es limitado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio por si hay avisos adicionales.
- La fecha de creacion del repositorio (2026-12-13) y la version de `transformers 5.27.0` citada deben verificarse contra el ecosistema real antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/accuracy-by-size.csv
- Grafico KL medio: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico top-1: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/resolve/main/accuracy-top1-dark.png
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
