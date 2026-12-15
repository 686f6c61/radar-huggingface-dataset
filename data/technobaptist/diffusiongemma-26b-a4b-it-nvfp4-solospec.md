# TechnoBaptist/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec

## Resumen

DiffusionGemma-26B-A4B-it-NVFP4-SoloSpec es un adaptador LoRA (PEFT) publicado por TechnoBaptist que replica el adaptador de borrador (*draft*) de SoloSpec, la técnica de decodificación especulativa de NVIDIA Labs para el decodificador de texto de DiffusionGemma, el modelo de Google DeepMind. El adaptador se aplica sobre el modelo base `nvidia/diffusiongemma-26B-A4B-it-NVFP4` (una versión cuantizada en NVFP4 del DiffusionGemma-it de 26B) y permite que el propio decodificador autoregresivo proponga varios tokens en paralelo antes de verificarlos.

El mecanismo es de dos pasadas: en la primera, el adaptador se activa y el decodificador predice tokens enmascarados con atención bidireccional (borrador); en la segunda, el adaptador se desactiva y el mismo decodificador verifica las propuestas de izquierda a derecha, corrigiendo los tokens rechazados. Esta regla de aceptación preserva la distribución de muestreo del objetivo causal con los mismos ajustes de decodificación, a diferencia del decodificador nativo de difusión por bloques de Google.

Su relevancia radica en que reduce la latencia de generación de un modelo MoE de 25.2B parámetros totales y 3.8B activos sin cambiar la calidad del objetivo, y se integra con SGLang para verificar cadenas o construir árboles a partir de los logits del borrador. El repositorio pesa 1.5 GB y contiene únicamente los pesos del adaptador (367,656,960 parámetros añadidos a las proyecciones de atención).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (decodificador de texto de DiffusionGemma) + adaptador LoRA sobre proyecciones de atención |
| Parametros totales | 25.2B en el modelo base; 367,656,960 en el adaptador |
| Parametros activos | 3.8B (modelo base MoE) |
| Longitud de contexto | 262,144 tokens (modelo base) |
| Tipos de cuantizacion | NVFP4 (modelo base objetivo); adaptador en safetensors (BF16 por defecto en PEFT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (adaptador); el modelo base tiene sus propios términos |
| Formato de pesos | safetensors (PEFT adapter: `adapter_model.safetensors`, `adapter_config.json`, `manifest.json`, `SHA256SUMS`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre el decodificador de DiffusionGemma, un transformer con mezcla de expertos (MoE) de 25.2B parámetros totales y 3.8B activos. Concretamente, añade 367,656,960 parámetros a las proyecciones de atención mediante LoRA. En la implementación de referencia, el decodificador genera un bloque de 32 posiciones en modo borrador: con el adaptador activo, predice tokens enmascarados en paralelo usando atención bidireccional. A continuación, el verificador desactiva LoRA y comprueba causalmente las propuestas de izquierda a derecha, sustituyendo los tokens rechazados y aportando las predicciones para el siguiente bloque.

La innovación clave es que el propio decodificador causal actúa como borrador y verificador, sin necesidad de un modelo auxiliar separado. La regla de aceptación garantiza que la distribución de muestreo del objetivo causal se mantenga con los mismos ajustes de decodificación, algo que el decodificador nativo de difusión por bloques de Google no ofrece. SGLang puede verificar una cadena o construir un árbol a partir de los logits del borrador; los resultados de GB300 y DGX Spark del paper emplean un *tree scorer* aprendido. No se detallan en la información disponible los datos de entrenamiento del adaptador (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto de baja latencia mediante decodificación especulativa en dos pasadas (borrador con LoRA activo, verificación causal con LoRA desactivado).
- Seguimiento de instrucciones, código, razonamiento y chat, según el caso de uso declarado por el autor.
- Verificación de cadenas o construcción de árboles de propuestas a partir de los logits del borrador en SGLang.
- Decodificación con bloques de 32 posiciones en la implementación de referencia.
- El modelo base DiffusionGemma acepta imágenes y vídeo y soporta hasta 262,144 tokens de contexto; el adaptador liberado se evaluó únicamente sobre texto.
- Plantilla de chat con modo *thinking* desactivable (los ejemplos usan la plantilla con *thinking* desactivado y las condiciones de parada del objetivo).
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de chat de baja latencia: el adaptador reduce el coste por token al verificar bloques de 32 posiciones en paralelo, adecuado para endpoints interactivos donde la latencia percibida es crítica.
- Generación de código asistida en IDE: el modelo base cubre código y el adaptador acelera la respuesta sin alterar la distribución del objetivo causal, lo que permite integrarlo en autocompletado en tiempo real.
- Razonamiento de varios pasos en agentes: con 262,144 tokens de contexto en el base, el adaptador mantiene la velocidad en cadenas largas de razonamiento y llamadas a herramientas.
- Procesamiento de documentos extensos: resúmenes y extracción sobre entradas de hasta 262k tokens, donde la decodificación especulativa compensa el coste de generar respuestas largas.
- Evaluación comparativa de técnicas de decodificación especulativa: investigadores pueden reproducir los resultados de SoloSpec sobre el objetivo NVFP4 y medir tasas de aceptación por bloque.
- Despliegue en SGLang sobre GB200: el objetivo NVFP4 con atención y KV cache en BF16 cabe en una sola GB200, lo que permite servir el modelo con verificación de cadenas o árboles.
- Investigación en decodificación con *tree scoring*: el adaptador expone los logits del borrador para construir árboles y probar scorers aprendidos, como en los experimentos de GB300 y DGX Spark del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona resultados de GB300 y DGX Spark procedentes de las ejecuciones de investigación del paper con un *tree scorer* aprendido, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base está cuantizado en NVFP4 (25.2B parámetros totales, 3.8B activos); el adaptador añade 367.6M parámetros en safetensors (1.5 GB de repositorio).
- GPU recomendadas según la información disponible: GB200 para servir el objetivo NVFP4 con SGLang (atención y KV cache en BF16); GB300 para la referencia en PyTorch con decodificador BF16; DGX Spark para los experimentos del paper.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: SGLang (guía de serving para DiffusionGemma en GB200) e implementación de referencia en PyTorch. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGemma-26B-A4B-it-NVFP4-SoloSpec (este adaptador) | 25.2B totales / 3.8B activos + 367.6M adaptador | 262,144 (base) | Decodificación especulativa en dos pasadas sobre MoE | Apache 2.0 (adaptador) | Hugging Face, PEFT |
| `nvidia/diffusiongemma-26B-A4B-it-NVFP4` | 25.2B totales / 3.8B activos | 262,144 | Objetivo NVFP4 sin adaptador de borrador | Términos propios de NVIDIA | Hugging Face |
| `google/diffusiongemma-26B-A4B-it` | 25.2B totales / 3.8B activos | 262,144 | Decodificador nativo de difusión por bloques | Términos de Google DeepMind (Gemma 4) | Hugging Face |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | no disponible | Transformer MoE autoregresivo | Términos de Google DeepMind (Gemma 4) | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo es compatible con el objetivo `nvidia/diffusiongemma-26B-A4B-it-NVFP4` en la revisión indicada en `manifest.json`; no está pensado para otros pesos de DiffusionGemma.
- La regla de aceptación preserva la distribución del objetivo causal con los mismos ajustes de decodificación, pero el decodificador nativo de difusión por bloques de Google usa un procedimiento de muestreo distinto; los resultados no son intercambiables.
- El adaptador se evaluó solo sobre texto, aunque el modelo base acepta imágenes y vídeo.
- Los resultados de GB300 y DGX Spark del paper emplean un *tree scorer* aprendido que no forma parte del adaptador liberado.
- Idiomas soportados: no disponible.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Licencia: el adaptador es Apache 2.0, pero el objetivo descargado por separado tiene sus propios términos (NVIDIA) y el modelo fundacional los de Google DeepMind (Gemma 4); es necesario revisar ambos para uso comercial.
- Repositorio sin descargas ni *likes* en el momento de la consulta y publicado por un autor individual (TechnoBaptist), no por NVIDIA; conviene validar la integridad con `SHA256SUMS` y contrastar con el adaptador oficial de NVIDIA.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/TechnoBaptist/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec
- Adaptador oficial de NVIDIA: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec/tree/main
- Modelo base NVFP4: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4
- Revisión concreta del objetivo: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4/tree/ec4ff3df205028f4e81c954c2227f9312b3ec2ea
- Modelo DiffusionGemma de Google DeepMind: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Pesos BF16 del decodificador: https://huggingface.co/google/diffusiongemma-26B-A4B-it/tree/cd40195554d3cfcb56f34b9adfb66efc790ed5b6
- Configuración y tokenizer: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Paper SoloSpec (PDF): https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- Repositorio GitHub SoloSpec: https://github.com/NVlabs/SoloSpec
- Página del proyecto SoloSpec: https://nvlabs.github.io/SoloSpec/
- Colección de modelos SoloSpec: https://huggingface.co/collections/nvidia/solospec
- Guía de serving con SGLang: https://github.com/NVlabs/SoloSpec/blob/main/serving/diffusiongemma/README.md#sglang-on-gb200
- Guía de referencia en PyTorch: https://github.com/NVlabs/SoloSpec/blob/main/serving/diffusiong
- Licencia Apache 2.0: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec/blob/main/LICENSE
- Términos del objetivo NVIDIA: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4/blob/ec4ff3df205028f4e81c954c2227f9312b3ec2ea/README.md
- Licencia de Google DeepMind (Gemma 4): https://ai.google.dev/gemma/docs/gemma_4_license
