# netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Group y empaquetado para Apple Silicon por NetProjects. El modelo original es un mixto de expertos (MoE) de tipo vision-lenguaje con 35B parametros declarados por el autor (3B activos por token), al que se anade una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa. Esta version concreta busca hacer viable el modelo en Macs con memoria unificada limitada mediante una cuantizacion selectiva por capas.

La relevancia de esta ficha radica en que el ecosistema MLX aun no soporta Qwen4 en las librerias estandar (mlx-lm, mlx-vlm), por lo que este build depende de un runtime especifico (oMLX 0.8.5) y de un runner offline incluido. Ademas, incorpora mecanismos de offload a SSD de la tabla n-gram y de parte de los expertos enrutados, lo que permite ejecutar el modelo en equipos de 16 GB de memoria unificada a costa de velocidad de decodificacion.

La cuantizacion LayerFit reparte bits segun la sensibilidad medida de cada componente: las rutas siempre activas se mantienen en 5-8 bits, mientras que los expertos enrutados (la mayor parte de los parametros) se comprimen a 3 bits. El resultado son 30,9 GB de pesos en 7 shards con una fidelidad declarada del 91,1% de coincidencia top-1 frente al modelo BF16 original en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje (qwen4_moe) con linear-attention, hyper-connections y cabeza MTP; tabla n-gram de 20B parametros |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el autor declara 35B en el modelo base |
| Parametros activos | 3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit LayerFit (expertos enrutados a 3-bit grupo 64; rutas compartidas a 5-8 bits; cabeza de salida a 6 bits; tabla n-gram afín 4-bit grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 30,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos con 256 expertos enrutados de los que solo 8 se activan por token, lo que da 3B parametros activos sobre un total declarado de 35B. Incorpora proyecciones de atencion lineal, mezcladores de hyper-connection y una cabeza MTP (multi-token prediction) nativa orientada a decodificacion especulativa. Ademas incluye una tabla de embeddings n-gram de 20B parametros (12,8 GB en esta cuantizacion), lo que explica que el recuento real de parametros en safetensors (56,8B) supere ampliamente la cifra nominal de 35B.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La cuantizacion LayerFit se construyo con 1.024 muestras de calibracion de 512 tokens recogidas sobre los pesos BF16 originales, capa a capa, usando redondeo basado en matriz de importancia. La herramienta empleada fue oMLX 0.8.5 (comando `oq`, modo enhanced, calibracion en streaming) sobre la revision upstream `849378c8`. La cabeza MTP se actualizo el 8 de diciembre de 2026 con los nuevos pesos publicados por Qwen el 7 de diciembre (commit e45bb95); los pesos principales no cambiaron.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Entrada de imagen: el build incluye el proyector de imagen y se ha probado con preguntas visuales (por ejemplo, identificar la forma azul de una imagen).
- Tool calling / function calling estructurado: la model card confirma que el paquete paso una llamada a herramienta estructurada y el uso posterior del resultado.
- Cabeza MTP para decodificacion especulativa (multi-token prediction), actualizada a los pesos de diciembre de 2026.
- Razonamiento multi-paso y uso de agentes: soportado por el modelo base, aunque no se documentan detalles adicionales en esta ficha.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona dialogos multi-turno con entrada de imagen y texto en Apple Silicon, adecuado para prototipos de asistente personal que no pueden enviar datos a la nube.
- Automatizacion con tool calling: al soportar llamadas a funciones estructuradas, puede integrarse en flujos donde el modelo decide que herramienta invocar (busqueda, calculo, APIs internas) y consume el resultado, todo en local.
- Analisis de imagenes en escritorio: preguntas sobre capturas, documentos escaneados o fotografias usando el proyector de imagen incluido, util para herramientas de accesibilidad o catalogacion.
- Desarrollo y pruebas en equipos de 16 GB: gracias al offload de expertos al 25% y a la tabla n-gram en SSD, permite validar pipelines de agentes en hardware de consumo antes de desplegar en servidores.
- Generacion de codigo asistida en IDE local: el modelo base esta orientado a texto y codigo (la prueba de fidelidad incluye ventanas de codigo con 85,5% de coincidencia top-1), adecuado para autocompletado y explicacion de fragmentos.
- Investigacion sobre cuantizacion: este build sirve como referencia reproducible para estudiar el impacto de la cuantizacion selectiva por capas (LayerFit) frente a BF16, con metricas de KL y coincidencia top-1 publicadas.
- Despliegue offline en entornos air-gapped: al funcionar con `HF_HUB_OFFLINE=1` y un runner local, encaja en escenarios sin conectividad donde se requiere procesamiento de texto e imagen.

## Benchmarks y rendimiento

Fidelidad frente al modelo BF16 original (medida el 4 de diciembre de 2026, mismos token ids en ambos lados):

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 85,5% | 0,104 |
| Respuestas de chat (12 prompts) | 451 | 91,1% | 0,153 |

Rendimiento de decodificacion con offload de expertos (M5 Max, limite de memoria MLX de 10 GB, prompts cortos; la KV cache crece con el contexto):

| Expertos en memoria | Memoria MLX pico | Top-1 chat vs BF16 | Decodificacion indicativa |
|---|---|---|---|
| 100% | 16,7 GB | 91,1% | ~100 tok/s |
| 25% | 6,8 GB | 90,5% | ~29 tok/s |
| 15% | 5,5 GB | 90,9% | ~24 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,9 GB de pesos; con todos los expertos en memoria el pico medido es de 16,7 GB (gracias al offload de la tabla n-gram a SSD). Con el 25% de expertos residentes baja a 6,8 GB y con el 15% a 5,5 GB.
- GPU recomendadas: exclusivamente Apple Silicon (MLX). Probado en un M5 Max con limite de memoria MLX de 10 GB. No compatible con CUDA ni ROCm en este formato.
- Cabe en consumer GPU: si, en Macs con memoria unificada. El autor indica que con el 25% de expertos residentes esta dimensionado para Macs de 16 GB (probado con limite de 10 GB en M5 Max, no en una maquina de 16 GB).
- Opciones de despliegue: runtime Qwen4 incluido en oMLX 0.8.5 (instalacion via Homebrew, `brew --prefix jundot/omlx/omlx`); runner offline `run_qwen4.py` con decodificacion greedy y una peticion a la vez. Requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2` en un entorno de dependencias aparte. No funciona con mlx-lm ni mlx-vlm estandar.
- Ajustes de offload en oMLX: `qwen4_ple_ssd_offload: true`, `moe_expert_offload_enabled: true`, `moe_expert_offload_resident_fraction: 0.25`.
- Latencia y throughput: ~100 tok/s con todos los expertos residentes, ~29 tok/s al 25% y ~24 tok/s al 15%, medidos con prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-3bit (este) | 35B declarados / 56,8B reales; 3B activos | no disponible | 3-bit LayerFit | safetensors MLX | apache-2.0 | Hugging Face, 418 descargas |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | mismos | no disponible | 4-bit LayerFit | safetensors MLX | apache-2.0 | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-GGUF | mismos | no disponible | IQ2_M a Q8_0 (9 tamanos) | GGUF | apache-2.0 | Hugging Face (mismo autor), compatible con llama.cpp |
| Qwen4-35B-A3B (BF16 original) | 35B declarados; 3B activos | no disponible | ninguna | safetensors | apache-2.0 | Hugging Face (equipo Qwen) |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a modelos de otros fabricantes; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: la coincidencia top-1 frente a BF16 es del 85,5% en texto y codigo y del 91,1% en chat, con KL media de 0,104 y 0,153 respectivamente; no es equivalente al modelo original.
- Ecosistema restringido: no funciona con mlx-lm ni mlx-vlm estandar; depende de oMLX 0.8.5 y de un runner propio, lo que limita la portabilidad y el soporte a largo plazo.
- Solo Apple Silicon: no hay soporte CUDA, ROCm ni CPU generica en este formato. Para otras plataformas existe la variante GGUF.
- Rendimiento degradado con offload: al reducir los expertos residentes, la decodificacion cae de ~100 a ~24-29 tok/s; el autor advierte que el 25% esta dimensionado para 16 GB pero no se ha probado en una maquina de 16 GB real.
- La KV cache crece con el contexto; las cifras de memoria y velocidad se midieron con prompts cortos y no reflejan conversaciones largas.
- Una peticion a la vez en el runner offline (decodificacion greedy), sin batching ni servidor concurrente documentado.
- Idiomas soportados no documentados en esta ficha; riesgo de comportamiento desigual fuera de los idiomas principales del modelo base.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor aclara que no esta afiliado a Alibaba Group ni al equipo Qwen; la atribucion corresponde al equipo Qwen.
- La cabeza MTP se actualizo por separado (8 de diciembre de 2026); conviene verificar que la version descargada incluye el commit e45bb95.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la cabeza MTP actualizada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Variante 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Variante 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Variante 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Variante 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
