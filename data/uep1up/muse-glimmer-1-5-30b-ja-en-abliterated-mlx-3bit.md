# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit es una cuantizacion en 3 bits de precision mixta, publicada por el usuario uep1up, del checkpoint bilingue (ingles/japones) y "abliterated" (sin las capas de rechazo) derivado de meta-models/Muse-Glimmer-1.5-30B. El modelo original tiene 30.000 millones de parametros y una torre de vision, y esta pensado para tareas de image-text-to-text, es decir, comprension de imagenes combinada con generacion de texto conversacional.

La relevancia de esta version concreta es que permite ejecutar un modelo multimodal de 30B en Macs con Apple Silicon y 24 GB de memoria unificada mediante MLX y mlx-vlm, algo que el checkpoint BF16 no permite. La receta de cuantizacion combina `mixed_3_6` en el texto (base de 3 bits con group_size 64, y capas clave como `embed_tokens`, `lm_head`, `v_proj` y `down_proj` en 6 bits) con una torre de vision en 4 bits, lo que da una media de 4.190 bits por peso y reduce el peso en disco a 14,55 GiB.

El autor reporta 15,06 GiB de memoria unificada pico en inferencia independiente, un 0,0% de rechazos en una prueba de 40 prompts en cuatro cuadrantes (ingles/japones por chat/think), y verificaciones de OCR sobre graficos, matematicas en modo de razonamiento extendido y generacion de codigo en Python. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + torre de vision); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo y el checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits de precision mixta (`mixed_3_6`, group_size 64) + torre de vision en 4 bits (group_size 64); media de 4,190 bpw |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parametros con torre de vision, orientado a la tarea image-text-to-text. La variante publicada aqui es una cuantizacion post-entrenamiento realizada directamente desde el checkpoint BF16 bilingue "abliterated" `C01_pl_r2_t11x1.25`, con un valor reportado de Harmless KL de 0,0563. La cuantizacion usa `mixed_3_6` en el bloque de texto (3 bits base con group_size 64, elevando a 6 bits `embed_tokens`, `lm_head` y capas clave `v_proj`/`down_proj`) y 4 bits en la torre de vision.

La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla la arquitectura exacta (atencion, capas, mecanismos de vision). Se menciona que el modelo tiene un modo de razonamiento extendido (`xhigh`) y etiquetas think, y que la version "abliterated" elimina las capas de rechazo del modelo original, lo que explica el resultado de 0/40 rechazos en la prueba del autor.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y japones.
- Comprension de imagenes (image-text-to-text) con torre de vision cuantizada a 4 bits.
- OCR sobre graficos y lectura de valores numericos finos, verificado por el autor con KL=0,056.
- Razonamiento matematico en modo extendido (`xhigh`), con ejemplo verificado de calculo monetario en yenes.
- Generacion de codigo, con ejemplo verificado de implementacion de LIS en Python O(n log n).
- Prosa literaria en japones.
- Modo de razonamiento con etiquetas think (chat y think).
- Comportamiento "abliterated": sin rechazos en la prueba de cuatro cuadrantes del autor (0/40).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 24 GB de memoria unificada (15,06 GiB pico), por lo que se puede ejecutar con `mlx-vlm` en un MacBook o Mac Studio sin GPU dedicada, gestionando conversaciones bilingues en ingles y japones.
- Analisis de imagenes y graficos en local: la torre de vision en 4 bits permite extraer datos de graficos y tablas (OCR verificado por el autor) sin enviar imagenes a servicios en la nube, util en entornos con requisitos de privacidad.
- Generacion de codigo en un flujo de desarrollo personal: el modelo produce soluciones en Python (verificado con LIS O(n log n)) y puede usarse como asistente de programacion offline en el portatil.
- Razonamiento matematico y calculos financieros: el modo `xhigh` con etiquetas think permite resolver problemas de varios pasos, como el calculo de importes en yenes verificado por el autor.
- Escritura creativa en japones: la model card verifica prosa literaria en japones, adecuada para generacion de ficcion o textos editoriales en ese idioma.
- Evaluacion de investigacion sobre modelos "abliterated": al eliminar los rechazos, sirve para estudiar el comportamiento de modelos sin capas de seguridad en un entorno controlado, con la advertencia de responsabilidad del usuario.
- Despliegue en entornos con restricciones de red: al ser un paquete MLX autocontenido de 14,55 GiB, se puede distribuir y ejecutar en maquinas Apple Silicon aisladas de internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta verificaciones cualitativas y metricas de cuantizacion:

| Metrica | Valor |
|---|---|
| Bits por peso (media) | 4,190 bpw |
| Tamano en disco | 14,55 GiB |
| Memoria unificada pico (inferencia independiente) | 15,06 GiB |
| Harmless KL (checkpoint base) | 0,0563 |
| Tasa de rechazo (40 prompts, EN/JA x Chat/Think) | 0/40 (0,0%) |
| KL en OCR de grafico (vision 4 bits) | 0,056 |
| JA Think | 1,0% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,06 GiB pico en Apple Silicon (medido por el autor); 14,55 GiB en disco.
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada (Mac con chip M-series). No se indica compatibilidad con GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer GPU: si, en Macs Apple Silicon de 24 GB (con unos 9 GB de margen segun el autor). Para Macs de 16 GB el autor recomienda la version GGUF `IQ2_M` de 9,50 GiB.
- Opciones de despliegue: `mlx-vlm` (libreria `mlx`); el autor menciona tambien versiones GGUF para llama.cpp/Ollama en el repo hermano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit (este) | 30B | no disponible | MLX 3-bit mixto + vision 4-bit | Apache 2.0 | 14,55 GiB en disco, 15,06 GiB pico, 24 GB Mac |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit | 30B | no disponible | MLX 4-bit `mixed_4_6` | Apache 2.0 | Version para 32 GB Mac, mayor precision |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B | no disponible | GGUF (incluye IQ2_M de 9,50 GiB) | Apache 2.0 | Para 16/24/32 GB Mac y GPU |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | 30B | no disponible | BF16 | Apache 2.0 | Precision completa, mayor huella de memoria |

No se dispone de datos de rendimiento comparativo con modelos de otras familias (por ejemplo, Llama, Qwen o Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo "abliterated", es previsible que tenga menos filtros de seguridad, pero no se documentan sesgos concretos.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad; como todo LLM, puede generar contenido incorrecto, especialmente en OCR de imagenes complejas o en razonamiento largo.
- Limitaciones de contexto o idioma: solo se declaran ingles y japones; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la `USAGE_POLICY.md` de Meta del modelo base, que puede imponer condiciones adicionales; conviene revisarla antes de desplegar en produccion.
- Caveat de produccion: la cuantizacion a 3 bits puede degradar tareas sensibles a precision numerica; el autor solo verifica casos concretos (OCR de grafico, matematicas, codigo) y no benchmarks completos.
- El modelo es "uncensored"/"abliterated": no es adecuado para aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Compatibilidad limitada a MLX/Apple Silicon; no se puede ejecutar directamente en GPU NVIDIA sin convertir o usar la version GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Version MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Version GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Version BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
