# Xylolabs/Qwen3.5-4B-EXL3-7.0bpw

## Resumen

Xylolabs/Qwen3.5-4B-EXL3-7.0bpw es una cuantizacion EXL3 de 7,0 bits por peso (bpw) del modelo base Qwen/Qwen3.5-4B, publicada por Xylolabs Inc. en formato ExLlamaV3 (exllamav3) sobre safetensors. El checkpoint conserva la plantilla de chat original del modelo base y esta pensado para servirse directamente con TabbyAPI, el servidor de referencia de ExLlamaV3.

El modelo resuelve el problema de desplegar un LLM conversacional de ~2,75 mil millones de parametros reales con una huella de pesos de 5,51 GB, manteniendo una fidelidad muy alta respecto al BF16 de origen: 98,66 % de acuerdo top-1 y una divergencia KL media de 0,00102 sobre 160 ventanas de evaluacion (80 de WikiText-2, 40 de chat y 40 held-out) medidas en una NVIDIA H200.

Es relevante ahora porque permite ejecutar el modelo base en GPU de consumo con cuantizacion de 7 bits de precision efectiva —muy por encima de los 4 bpw habituales— sin recurrir a GGUF ni a llama.cpp, y con las mejoras de kernels y gestion de KV cache de ExLlamaV3. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3.5-4B; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 2.754.341.888 (metadatos del Hub); nombre comercial del base: 4B |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3, 7,0 bits por peso (7.0 bpw) |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para ExLlamaV3 (libreria exllamav3); un unico fichero `model.safetensors` de 5,508925 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) en formato EXL3 de Qwen/Qwen3.5-4B, tomado del commit `851bf6e806`. La cuantizacion EXL3 combina cuantizacion por bloques con transformaciones y ajuste fino de los factores de cuantizacion para reducir el error respecto al BF16 original; en este caso el resultado son 7,0 bpw sobre un total de 2.754.341.888 parametros. El autor no detalla en la model card el proceso de calibracion, el numero de muestras usadas ni el metodo de optimizacion concreto.

Los datos de entrenamiento del modelo base (corpus, numero de tokens, fases de SFT y RLHF/DPO) no estan disponibles en la informacion proporcionada; esta ficha documenta la cuantizacion, no el entrenamiento del base. El checkpoint incluye la plantilla de chat original del modelo base, lo que permite usarlo en modo conversacional tal cual.

## Capacidades

- Generacion de texto y modo conversacional (pipeline `text-generation`, con plantilla de chat incluida).
- Capacidades derivadas del modelo base Qwen3.5-4B: no disponibles en la informacion proporcionada (no se documentan tool calling, agentes, vision, audio ni modos de razonamiento).
- La ficha upstream no indica que exista etiquetas think ni modo de razonamiento explicito para este modelo.
- Multilingue: no disponible; la model card no enumera idiomas soportados.
- No se documentan capacidades de function calling, multi-step reasoning ni capacidades multimodales en la informacion proporcionada.

## Casos de uso

- Servidor de chat local con TabbyAPI: descargar el checkpoint en `models/` y arrancar con `./start.sh --model-name Qwen3.5-4B-EXL3-7.0bpw`. El modelo incluye la plantilla de chat del base, por lo que funciona como endpoint compatible con OpenAI sin configuracion adicional de prompt.
- Asistentes de texto en GPU de consumo: al ocupar 5,51 GB de pesos, cabe en tarjetas de 8-12 GB de VRAM, lo que permite desplegar un asistente conversacional en una RTX 3060 Ti, 4070 o 4090 sin necesidad de cuantizacion a 4 bits.
- Evaluacion comparativa de cuantizaciones: el autor publica KL y acuerdo top-1 frente a BF16 sobre tres dominios (WikiText-2, chat y held-out), lo que permite usar este checkpoint como linea base de precision para medir el impacto de bajar a 4-5 bpw en tareas de lenguaje y conversacion.
- Procesamiento por lotes de texto en entornos con VRAM limitada: la libreria exllamav3 gestiona la KV cache de forma explicita, lo que permite ajustar el consumo de VRAM al numero de tokens de contexto realmente usados.
- Prototipado de aplicaciones de generacion de texto sin infraestructura de centro de datos: no requiere vLLM ni A100/H100; un servidor con una unica GPU consumer es suficiente.
- Fine-tuning residual o adaptaciones ligeras no son el objetivo del checkpoint (es un formato EXL3 de inferencia), pero puede usarse como modelo de referencia para validar respuestas antes de pasar a una version a menor precision.

## Benchmarks y rendimiento

Los datos disponibles corresponden a fidelidad frente al BF16 del modelo base, medidos con ExLlamaV3 1.7.5 en una NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out.

| Metrica | Valor |
|---|---|
| Fichero | `model.safetensors` |
| Tamano | 5,508925 GB |
| KL WikiText-2 | 0,000990376 |
| KL chat | 0,001489711 |
| KL held-out | 0,000592540 |
| KL medio | 0,001024209 |
| Acuerdo top-1 medio vs BF16 | 98,6644 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card solo reporta las metricas de fidelidad de cuantizacion arriba indicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,51 GB de pesos en EXL3 7,0 bpw, mas la KV cache y overhead del runtime de exllamav3 (depende de la longitud de contexto, no documentada).
- GPU recomendadas: NVIDIA H200 para la evaluacion publicada; para inferencia practica, cualquier GPU consumer de 8 GB o mas.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti 8 GB, RTX 4070 12 GB, RTX 4090 24 GB). Con 6 GB de VRAM el margen es escaso y depende de la longitud de contexto.
- Opciones de despliegue: TabbyAPI (servidor de referencia con ExLlamaV3); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al tratarse de pesos EXL3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo reporta el entorno de medicion (H200, ExLlamaV3 1.7.5).

## Comparativa con modelos similares

| Modelo | Parametros | Formato / precision | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-EXL3-7.0bpw | 2.754.341.888 | EXL3 7,0 bpw, safetensors (ExLlamaV3) | no disponible | KL medio 0,00102; top-1 98,66 % vs BF16 | Apache-2.0 | 0 descargas, 0 likes en el Hub |
| Qwen/Qwen3.5-4B (modelo base) | ~4B (según nombre; detalle no disponible) | BF16, safetensors (transformers) | no disponible | Referencia (fidelidad 100 % por definicion) | Apache-2.0 (segun metadatos del checkpoint) | Modelo publico del autor original |
| Otras cuantizaciones GGUF de Qwen3.5-4B | ~4B | GGUF (Q4_K_M, Q6_K, Q8_0, etc.) | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos publicados para comparar este checkpoint con alternativas de la misma categoria en benchmarks de tareas; la ventaja documentada es la precision efectiva de 7 bpw dentro del ecosistema ExLlamaV3/TabbyAPI.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: inherente al modelo base; la model card no reporta evaluaciones de veracidad.
- Idiomas: la model card no declara lista de idiomas soportados, por lo que el soporte multilingue no esta garantizado mas alla de lo que ofrezca el modelo base.
- Contexto: la longitud de contexto no esta indicada en la informacion proporcionada, lo que limita la planificacion de memoria de la KV cache.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero LICENSE y NOTICE del repositorio (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.) para cumplir con las obligaciones de atribucion.
- Restricciones tecnicas de produccion: los pesos EXL3 solo son cargables por runtimes compatibles con exllamav3 (TabbyAPI); no son directamente utilizables en transformers, vLLM ni llama.cpp sin conversion.
- Popularidad y soporte comunitario: el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion independiente publicada.
- La model card advierte de que el contenido citado es de autoria externa; los datos de precision proceden unicamente del autor de la cuantizacion.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-7.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio del modelo
