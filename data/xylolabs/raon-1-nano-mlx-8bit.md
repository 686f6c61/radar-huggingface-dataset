# Xylolabs/Raon-1-nano-MLX-8bit

## Resumen

Raon-1-nano MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, realizada por Xylolabs para su uso con `mlx-lm` en hardware de Apple Silicon. El modelo base es un modelo de generación de texto conversacional desarrollado por KRAFTON, orientado a los idiomas coreano e inglés, y la conversión elimina el bloque MTP (multi-token prediction) del modelo original.

La cuantización a 8 bits reduce el tamaño del repositorio a 3,4 GB manteniendo una fidelidad alta respecto al BF16 original: KL de 0,001343 en WikiText-2 y un 97,14 % de acuerdo top-1. El modelo emplea por defecto un modo de razonamiento con etiquetas think, desactivable mediante configuración de la plantilla de chat. Su licencia Apache 2.0 facilita el uso comercial y la integración en aplicaciones de texto conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la información disponible) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit (MLX); existe también una versión 4-bit de Xylolabs |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano más allá de tratarse de un modelo de generación de texto conversacional con soporte de modo de razonamiento (etiquetas think). La conversión de Xylolabs transforma los pesos a 8 bits en formato MLX para ejecución con `mlx-lm`, eliminando el bloque MTP del modelo original. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card de la conversión incluye métricas de fidelidad frente al modelo en BF16: KL de 0,001343 y 97,14 % de acuerdo top-1 en WikiText-2; KL de 0,001630 y 97,75 % en Chat; y KL de 0,001125 y 97,43 % en un conjunto held-out. La versión 4-bit del mismo modelo presenta métricas notablemente peores (KL de 0,011911 en WikiText-2, 93,529 % top-1), lo que justifica la elección de 8 bits cuando el espacio lo permite.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable con `--chat-template-config '{"enable_thinking": false}'`.
- Conversaciones multi-turno mediante `mlx_lm.chat`.
- Generación de texto con `mlx_lm.generate`.
- No se documentan en la información disponible capacidades de tool calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx-lm` sobre Apple Silicon, lo que permite desplegar un chatbot en coreano o inglés sin conexión a servicios externos y con un peso de 3,4 GB.
- Generación de texto en aplicaciones de escritorio: integrable mediante la librería `mlx` en apps nativas de macOS que requieran generación de texto en local con baja huella de memoria.
- Razonamiento con modo think en tareas de análisis: para consultas que requieren pasos intermedios, se mantiene el modo de razonamiento por defecto; para respuestas rápidas, se desactiva mediante la configuración de la plantilla de chat.
- Prototipado e investigación en NLP coreano: el modelo cubre coreano e inglés, útil para experimentos de generación y evaluación en ambos idiomas.
- Evaluación de cuantizaciones: las métricas KL y top-1 publicadas permiten comparar el impacto de 8 bits frente a 4 bits y BF16 en pipelines de investigación sobre cuantización.
- Chat multi-turno con `mlx_lm.chat`: interfaz de línea de comandos lista para pruebas interactivas sin infraestructura adicional.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente al modelo en BF16 (publicadas en la model card):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,36 GB | 0,001343 | 97,14 % | 0,001630 | 97,75 % | 0,001125 | 97,43 % |
| Xylolabs MLX 4-bit | 2,175 GB | 0,011911 | 93,529 % | 0,025136 | 92,882 % | 0,010451 | 94,059 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 3,4 GB en 8 bits; se requiere memoria unificada suficiente para los pesos más la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- Hardware objetivo: Apple Silicon (MLX); no está pensado para GPU NVIDIA ni CUDA.
- No cabe en GPU consumer NVIDIA mediante este formato; para esas plataformas sería necesario usar el modelo base en otro formato.
- Despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Idiomas | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs/Raon-1-nano-MLX-8bit | 8-bit | 3,36 GB | ko, en | Apache 2.0 | MLX |
| Xylolabs/Raon-1-nano-MLX-4bit | 4-bit | 2,175 GB | ko, en | Apache 2.0 | MLX |
| KRAFTON/Raon-1-nano | BF16 (base) | No disponible | ko, en | Apache 2.0 | No disponible |

La versión 8-bit ofrece una fidelidad muy superior a la 4-bit (KL ~9 veces menor en WikiText-2) a cambio de ~1,2 GB adicionales. El modelo base BF16 es la referencia de calidad, pero no se dispone de su tamaño exacto en la información.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; no se documenta cobertura de otros idiomas, incluido el español.
- El modo de razonamiento está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- La cuantización a 8 bits introduce una degradación menor pero medible frente a BF16 (KL de 0,001343 en WikiText-2).
- El bloque MTP del modelo original se ha eliminado en la conversión, por lo que no se dispone de decodificación especulativa nativa.
- Exclusivo de MLX/Apple Silicon: no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de información sobre sesgos, riesgo de alucinación ni longitud de contexto máxima.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y los ficheros `NOTICE` y `LICENSES/` incluidos en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Versión 4-bit: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/raon-1-nano-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: ./BENCHMARKS.md (en el repositorio de Hugging Face)
