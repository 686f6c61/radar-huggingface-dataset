# vanch007/AuK-Flash-MLX

## Resumen

AuK-Flash MLX es la conversión a formato MLX (bf16) del modelo de síntesis de voz tencent/AuK-Flash, orientada a ejecución local en Apple Silicon. Lo publica el desarrollador vanch007 como parte del proyecto mlx-AuK, y el objetivo es permitir clonación de voz zero-shot (a partir de un audio de referencia) y edición de voz, sin recurrir a GPUs CUDA. La inferencia emplea 4 pasos fijos de muestreo y no usa CFG.

El pipeline no es un único modelo: combina el transformer/encoder de edición (Flux2Edit, 3,06 GB) y un VAE basado en BigVGAN-Flow (0,29 GB) con un encoder semántico externo obligatorio, Qwen2.5-Omni-3B-Thinker en bf16 (7,46 GB). Ese encoder está bajo licencia Qwen Research (no comercial), de modo que el conjunto del pipeline queda restrictido a uso de investigación aunque los pesos de AuK-Flash sean MIT.

Es relevante ahora porque muestra la maduración de los ports de modelos de audio a MLX, permitiendo experimentar con clonación de voz y edición en portátiles Mac sin GPU dedicada. No obstante, el tamaño del repositorio (10,1 GB), la dependencia del encoder con licencia no comercial y el escaso histórico de descargas (36) implican que debe tratarse como un proyecto experimental antes que como solución de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de edición Flux2Edit con encoder por fusión de capas, más VAE BigVGAN-Flow |
| Parametros totales | No disponible (repo de 10,1 GB en bf16, repartido entre dit.safetensors de 3,06 GB, vae.safetensors de 0,29 GB y el encoder externo Qwen2.5-Omni-3B de 7,46 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (este repo); existe variante 8-bit en vanch007/AuK-Flash-MLX-8bit |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT para los pesos; el encoder semántico Qwen2.5-Omni-3B-Thinker está bajo Qwen Research License (no comercial) |
| Formato de pesos | safetensors (dit.safetensors, vae.safetensors), librería MLX |

## Arquitectura y entrenamiento

AuK-Flash se articula como un sistema de generación de audio en tres piezas. El núcleo es un transformer Flux2Edit (~3,06 GB en bf16) que procesa tanto la edición del contenido como la fusión de capas del encoder. A continuación, un decoder/vocoder BigVGAN-Flow (~0,29 GB) convierte la representación intermedia en forma de onda. Finalmente, la extracción semántica del texto y del audio de referencia corre por cuenta de Qwen2.5-Omni-3B-Thinker en bf16 (~7,46 GB).

El muestreo declarado es fijo en 4 pasos y sin classifier-free guidance, una configuración pensada para reducir coste de inferencia en Apple Silicon. El modelo está afinado sobre tencent/AuK-Flash, pero la información disponible no detalla número de tokens de audio, composición del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del esquema de fusión de capas del encoder.

Un detalle importante del historial: antes del 27 de noviembre de 2026 este repositorio contenía copias byte a byte de los pesos PyTorch fp32 originales, no una conversión MLX, y el código actual no puede cargarlas. Las cifras de velocidad de la tarjeta anterior no fueron medidas con este código. La conversión actual es espejo de la publicada por la comunidad en mlx-community/AuK-Flash-bf16.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en chino e inglés.
- Clonación de voz zero-shot: el input puede incluir un audio de referencia (`reference.wav`) y una instrucción en lenguaje natural del tipo "Say the following with the same voice".
- Edición de voz: el pipeline se anuncia con el tag `speech-editing`, orientado a modificar audio existente guiado por texto.
- Salida de audio cuantificada con control de duración (`gen_seconds`) y semilla reproducible (`seed`).
- Ejecución local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales adicionales más allá de la entrada de audio de referencia y el texto.
- Idiomas limitados a chino e inglés; no hay soporte declarado de español.

## Casos de uso

- Investigación en clonación de voz zero-shot: cargar un audio de referencia y generar frases en inglés o chino con la misma voz, útil para experimentos de personalización en laboratorio.
- Edición de locuciones para podcast/vídeo: emplear el tag de speech-editing para sustituir una frase de una grabación manteniendo el timbre del hablante, sin volver a grabar.
- Prototipado de proyectos de audio en portátiles Apple: inferencia local con MLX sobre chips M sin necesidad de GPU CUDA, ideal para desarrolladores evaluando TTS en Mac.
- Generación de datos de audio sintéticos con seeds reproducibles: usar `seed` fijo y `gen_seconds` para construir lotes controlados en entrenamiento de modelos de ASR o pipelines de datos.
- Evaluación comparativa de ports MLX: como referencia del rendimiento de uno de los primeros modelos de clonación de voz portados a MLX, útil para análisis de viabilidad técnica del formato.
- Demostraciones internas de TTS bilingüe zh/en: generar avisos o pruebas de concepto en esos dos idiomas con un encoder semántico ya resuelto.
- Integración experimental en flujos de accesibilidad: lectura de texto en inglés o chino con una voz clonada específica para usuarios concretos (siempre en contexto de investigación dada la licencia del encoder).

## Benchmarks y rendimiento

La única evaluación publicada en la model card es un test de fidelidad de clonación: 20 prompts de clonación zero-shot de Seed-TTS-Eval (10 en inglés, 10 en chino) transcritos con Qwen3-ASR 1.7B.

| Metric | Valor |
|---|---|
| WER inglés (bf16) | 0,00 % |
| CER chino (bf16) | 0,46 % |
| CER chino (8-bit) | 1,38 % |
| Tamaño de muestra | 20 prompts (10 EN, 10 ZH) |

No se han publicado resultados de benchmarks estándar de ASR/TTS (como MMLU, HumanEval o GSM8K, que no aplican a un modelo de voz) ni comparativas formales frente a otros TTS en la información disponible. El propio autor advierte que la muestra es pequeña y que los dígitos arábigos dentro de texto chino se leen erróneamente a menudo; recomienda escribirlos con letras.

## Requisitos de hardware

- VRAM/unificada: el repo ocupa 10,1 GB; con el encoder Qwen2.5-Omni-3B en bf16 (7,46 GB) el pipeline completo necesita aproximadamente 10,7 GB de pesos más memoria de activaciones y audio, por lo que se recomienda al menos 16 GB de memoria unificada en Mac.
- GPUs recomendadas: usa Apple Silicon (serie M) con el backend MLX; no se documentan requisitos para GPU NVIDIA o AMD con este repo concreto.
- Compatibilidad con consumer GPU: sí en Mac con Apple Silicon de 16 GB o más; no aplica a GPU de consumo NVIDIA con este formato MLX. La variante 8-bit reduce la huella del transformer.
- Opciones de despliegue: MLX con el proyecto vanch007/mlx-AuK (`pip install mlx soundfile numpy torch torchaudio transformers qwen-omni-utils huggingface_hub`); no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de audio y no un LLM de texto.
- Latencia y throughput: no disponible; el autor retiró las cifras de la tarjeta anterior por no haber sido medidas con el código actual.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vanch007/AuK-Flash-MLX (bf16) | No disponible exacto (10,1 GB repo) | zh, en | MIT pesos + Qwen Research encoder | safetensors MLX | TTS + speech editing, 4 pasos sin CFG, 36 descargas |
| tencent/AuK-Flash | No disponible | zh, en | No especificada en la info | PyTorch | Modelo base original; pesos fp32 copiados antes de la conversión |
| mlx-community/AuK-Flash-bf16 | Igual que el anterior | zh, en | MIT | safetensors MLX | Conversión original de la comunidad; este repo es un espejo |
| vanch007/AuK-Flash-MLX-8bit | Igual, cuantizado 8-bit | zh, en | No especificada | MLX 8-bit | Cer 1,38 % vs 0,46 % en bf16; menor huella |

No se identifican en la información disponible otras alternativas MLX de clonación de voz equiparables para comparar con cifras comunes. La comparativa se limita al ecosistema AuK-Flash.

## Limitaciones y advertencias

- Licencia del encoder: Qwen2.5-Omni-3B-Thinker está bajo Qwen Research License (no comercial); por tanto, el pipeline completo queda restringido a investigación aunque los pesos AuK sean MIT. No es apto para uso comercial tal como está.
- Advertencia del autor sobre el repositorio: los archivos anteriores al 27 de noviembre de 2026 eran pesos PyTorch fp32 y no cargan con el código actual; hay que descargar la versión bf16 vigente.
- Alucinación y errores de lectura: los dígitos arábigos dentro de texto chino se leen erróneamente con frecuencia; conviene escribirlos con letras.
- Muestra de evaluación muy pequeña (20 prompts) y el propio autor lo advierte; los resultados de WER/CER no son necesariamente representativos.
- Idiomas limitados a chino e inglés; no se documenta calidad en español.
- Sesgos: no se documentan estudios de sesgo demográfico ni de género en la información disponible.
- Uso ético de la clonación de voz: el modelo permite imitar voces a partir de un audio de referencia; su uso en producción plantea riesgos de deepfake y suplantación que deben contemplarse con consentimiento explícito y controles.
- Proyecto experimental: 36 descargas y 0 likes en el momento de la consulta; sin garantía de mantenimiento ni soporte.
- Requisitos de memoria altos para portátiles de 8 GB; la variante 8-bit introduce un CER chino de 1,38 % frente al 0,46 % de bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/AuK-Flash-MLX
- Modelo base original: https://huggingface.co/tencent/AuK-Flash
- Conversión comunitaria de referencia: https://huggingface.co/mlx-community/AuK-Flash-bf16
- Variante 8-bit: https://huggingface.co/vanch007/AuK-Flash-MLX-8bit
- Encoder semántico requerido: https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-bf16
- Repositorio de inferencia: https://github.com/vanch007/mlx-AuK
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X: https://x.com/vanchYe
