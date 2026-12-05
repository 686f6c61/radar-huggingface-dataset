# timmyboy26/aion-1.0-instruct-2.3b-litert-lm

## Resumen

Aion 1.0 Instruct 2.3B LiteRT-LM es una conversión al formato `.litertlm` del modelo `microsoft/Aion-1.0-Instruct-2.3B`, publicada por el usuario timmyboy26. El objetivo es ejecutar el modelo en dispositivos móviles (Android e iOS) mediante el runtime LiteRT-LM, sin necesidad de parchear el runtime: funciona sobre LiteRT-LM 0.19.1 estándar. Los pesos están cuantizados a int8 de rango dinámico (`dynamic_wi8_afp32`) con activaciones en float32.

El modelo base es un transformer de 2,3 mil millones de parámetros con atención híbrida: 21 capas con sliding window y 7 capas con atención completa, además de RoPE por capa. La conversión preserva esa arquitectura y el tokenizador de Hugging Face, e incrusta la plantilla de chat de Aion con un ajuste para que LiteRT-LM, que pasa el contenido de los mensajes como lista de partes, no genere turnos de usuario vacíos.

La relevancia de esta ficha es práctica: documenta un caso real de despliegue on-device con cifras medidas de prefill y decodificación en una decena de SoCs móviles, incluido el rendimiento en CPU y GPU, y advierte de los límites de memoria (unos 8 GB de RAM para la ruta GPU). Es útil para quien evalúe inferencia local en teléfonos y tabletas con un modelo de 2,3B en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (21 capas sliding-window + 7 capas de atención completa), RoPE por capa |
| Parametros totales | 2,3 mil millones (modelo base Aion-1.0-Instruct-2.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de atención deslizante de 2.048 tokens; KV cache de 4.096 tokens en el build LiteRT-LM |
| Tipos de cuantizacion | int8 de rango dinámico (`dynamic_wi8_afp32`), activaciones float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (texto de Microsoft, "Copyright (c) Microsoft Corporation") |
| Formato de pesos | `.litertlm` (LiteRT-LM); existe también un GGUF Q4_0 en otro repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2,3B parámetros con un esquema de atención híbrido: 21 de sus 28 capas usan atención de ventana deslizante y 7 usan atención completa, con parámetros RoPE específicos por capa. Esta mezcla reduce el coste de atención en contextos largos manteniendo capacidad de recuperación global en las capas de atención completa. La model card de esta conversión no aporta datos sobre el corpus de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo base de Microsoft, no incluida aquí.

La conversión se realizó con `litert-torch` 0.10.0 mediante `litert_torch.generative.export_hf` con `--trust_remote_code`, y el empaquetado con `litert-lm-builder` 0.19.1. El artefacto resultante es `Aion-1.0-Instruct-2.3B_q8_ekv4096.litertlm` (2.333.097.680 bytes, SHA-256 `ac4a1d75a948123c7365a50cb75fb27d28da5aad670d22e8ff3f91714749bc1f`), con firmas de prefill de 128 y 1.024 tokens y parada en el token `<|end|>` (200020). El único cambio funcional respecto al original, además de la cuantización y el formato, es la plantilla de chat: une las partes de texto cuando el `content` de un mensaje es una lista, para evitar que LiteRT-LM envíe turnos de usuario vacíos.

## Capacidades

- Generación de texto conversacional e instrucciones, según el comportamiento del modelo base Aion-1.0-Instruct.
- Recuperación de información dentro del prompt: en las pruebas, los dispositivos recordaron un código declarado antes de 3.272 tokens de prompt, superando la ventana deslizante de 2.048 tokens.
- Ejecución on-device en Android e iOS sobre LiteRT-LM 0.19.1 sin parches del runtime.
- Inferencia en CPU y en GPU (ruta GPU disponible en los dispositivos con memoria suficiente).
- Plantilla de chat de Aion incrustada, con parada en `<|end|>`.
- Tool calling, function calling, modo de razonamiento explícito, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en aplicaciones móviles: el modelo corre íntegramente en el dispositivo con LiteRT-LM, de modo que la conversación no sale del teléfono; encaja en apps de notas, productividad o accesibilidad que requieren privacidad y funcionamiento sin red.
- Autocompletado y redacción en teclados y editores móviles: con prefill de 128 tokens y decodificación de 5 a 15 tok/s en GPUs de gama alta, es viable para sugerencias cortas y continuaciones de texto en tiempo casi interactivo.
- Resumen de documentos cortos en el dispositivo: la ventana deslizante de 2.048 tokens y la KV cache de 4.096 permiten procesar correos, mensajes o artículos breves sin enviar el contenido a un servidor.
- Extracción de datos estructurados de textos: clasificación, extracción de entidades o generación de JSON a partir de entradas de menos de 2.000 tokens, ejecutándose en segundo plano en el terminal.
- Respuestas a preguntas sobre contenido pegado por el usuario: el modelo demostró recuperar un dato situado a 3.272 tokens de distancia en el prompt, útil para consultas sobre transcripciones o hilos de conversación largos.
- Demos y pruebas de concepto de IA generativa on-device: sirve para validar latencia y consumo en una flota de dispositivos Android/iOS antes de invertir en modelos mayores, con cifras de referencia por SoC ya publicadas.
- Integración en la app LLM Hub: el artefacto está pensado para el catálogo de esa aplicación, por lo que puede desplegarse como modelo descargable dentro de ella sin trabajo de empaquetado adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay mediciones de rendimiento de inferencia sobre un prompt de 3.272 tokens y una respuesta de unos 75 tokens, con LiteRT-LM 0.19.1:

| Dispositivo | SoC | CPU prefill / decode (tok/s) | GPU prefill / decode (tok/s) |
|---|---|---|---|
| Galaxy S25 | Snapdragon 8 Elite | ~79 / ~8,8 | ~532 / ~15 |
| Galaxy Tab S9+ | Snapdragon 8 Gen 2 | 56 / 7,2 | 391 / 10,6 |
| Pixel 9 | Tensor G4 | 42 / ~4 | 167 / 7,6 |
| Pixel 10 | Tensor G5 | 65 / 5,0 | 179 / 2,8 |
| Galaxy A56 | Exynos 1580 | ~35 / ~3,1 | ~97 / ~4,1 |
| Redmi Note 13+ | Dimensity 7200-Ultra | ~31 / ~2,4 | ~80 / ~4,3 |
| Galaxy A35 | Exynos 1380 | ~27 / ~0,5 a 0,8 | terminado por falta de memoria |
| Galaxy A36 | Snapdragon 6 Gen 3 | ~24 / ~0,2 a 0,3 | terminado por falta de memoria |
| Galaxy A15 | Dimensity 6100+ | ~1,4 a 2,2 (prompts cortos) / ~0,1 | terminado por falta de memoria |
| iPhone 15 Pro Max | A17 Pro | no ejecutado | pasa; 37 a 139 / 6,2 a 9,0 (respuestas cortas) |

Los valores con `~` se estiman a partir de tiempos de reloj y recuentos exactos de tokens; el resto son cifras del propio benchmark de LiteRT-LM. El Galaxy A15 no ejecutó el prompt de 3.272 tokens: su prefill corresponde a prompts de unos 50 tokens. En el iPhone, las respuestas fueron de 2 a 3 tokens ("Paris", "Seine") sobre prompts de 55 y 73 tokens, por lo que esas velocidades son orientativas y no un benchmark de respuestas largas.

## Requisitos de hardware

- VRAM/RAM: la ruta GPU necesita unos 8 GB de RAM; en teléfonos de 4 a 6 GB (Galaxy A35, A36, A15) el proceso se termina por falta de memoria y la decodificación en CPU cae por debajo de 1 tok/s.
- Tamaño del artefacto: 2,3 GB en disco para el archivo `.litertlm` int8.
- GPU recomendadas: SoCs móviles con GPU integrada potente (Snapdragon 8 Elite, Snapdragon 8 Gen 2, Tensor G4/G5); no aplica a GPU de escritorio en esta distribución.
- ¿Cabe en GPU de consumo? No es el objetivo de este build; para escritorio existe la variante GGUF Q4_0 para llama.cpp.
- Opciones de despliegue: LiteRT-LM 0.19.1 (Android e iOS) a través de LLM Hub; para llama.cpp, el GGUF Q4_0 del mismo autor.
- Latencia y throughput: prefill entre 24 y 532 tok/s y decodificación entre 0,2 y 15 tok/s según dispositivo y ruta CPU/GPU (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aion 1.0 Instruct 2.3B (LiteRT-LM, esta ficha) | 2,3B | Sliding window 2.048; KV cache 4.096 | `.litertlm` int8, LiteRT-LM | MIT | Hugging Face, 137 descargas |
| Aion 1.0 Instruct 2.3B (GGUF Q4_0) | 2,3B | no disponible | GGUF Q4_0, llama.cpp | MIT | Hugging Face (repo del mismo autor) |
| microsoft/Aion-1.0-Instruct-2.3B (original) | 2,3B | no disponible | safetensors, transformers | MIT | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoría; la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en esta conversión; el rendimiento en tareas de razonamiento o código no está verificado.
- La ventana de atención deslizante es de 2.048 tokens; aunque el modelo recuperó información a 3.272 tokens en las pruebas, la recuperación más allá de esa ventana no está garantizada de forma general.
- En dispositivos con 4 a 6 GB de RAM la ruta GPU se termina por falta de memoria y la decodificación en CPU puede quedar por debajo de 1 tok/s, lo que hace el modelo poco práctico en gama baja.
- El rendimiento medido en iPhone se basa en respuestas de 2 a 3 tokens; no hay benchmark de respuestas largas en iOS.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; como todo modelo de 2,3B, cabe esperar menor fiabilidad que modelos mayores, pero no hay evaluación publicada.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Licencia MIT (texto de Microsoft), lo que permite uso comercial, pero el autor declara no estar afiliado ni respaldado por Microsoft.
- Es una conversión de terceros, no oficial de Microsoft; los cambios respecto al original se limitan a cuantización, formato y plantilla de chat, pero conviene validar el comportamiento en el caso de uso concreto antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timmyboy26/aion-1.0-instruct-2.3b-litert-lm
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Variante GGUF Q4_0: https://huggingface.co/timmyboy26/aion-1.0-instruct-2.3b-q4_0-gguf
- Repositorio LLM Hub: https://github.com/timmyy123/LLM-Hub
