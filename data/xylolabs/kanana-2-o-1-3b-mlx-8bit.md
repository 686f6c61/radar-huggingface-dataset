# Xylolabs/kanana-2-o-1.3b-MLX-8bit

## Resumen

kanana-2-o-1.3b-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal kanana-2-o-1.3b de Kakao Corp, publicada por Xylolabs para su ejecucion con la libreria MLX de Apple. Se trata de una variante solo texto: los codificadores de vision y audio del modelo original se han omitido, por lo que el artefacto resultante pesa 1.58 GB y esta pensado para inferencia local en Macs con Apple Silicon de 8 GB o mas de memoria unificada.

El modelo base es un modelo omnimodal de unos 1.53B parametros (1.29B de LLM, 98.7M de codificador de vision y 122M de codificador de audio) orientado a coreano e ingles, con capacidades de comprension de imagen, reconocimiento de voz con multiples hablantes y tool calling. Esta cuantizacion conserva unicamente el decodificador de texto, cuantizado con precision de 8 bits y grupo de 64 (`g64`), mientras que las capas de normalizacion permanecen en BF16.

Su relevancia practica radica en que permite ejecutar un modelo conversacional bilingue coreano-ingles de forma totalmente local en hardware de consumo Apple, con una perdida de fidelidad muy baja respecto al BF16 original segun las metricas publicadas por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto de kanana-2-1.3b-instruct) |
| Parametros totales | 1.29B en el decodificador de texto cuantizado (1.53B en el modelo omnimodal original, incluyendo codificadores de vision y audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica que cabe en Macs de 8 GB con contexto de 32K o superior) |
| Tipos de cuantizacion | 8-bit `g64` en proyecciones del decodificador, `embed_tokens` y `lm_head`; normas en BF16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La cuantizacion deriva del decodificador de texto de kanana-2-o-1.3b, que a su vez se construye sobre el LLM kanana-2-1.3b-instruct de Kakao Corp. El modelo original combina ese LLM con un codificador de vision tiny (98.7M parametros) con un proyector MLP de fusion de parches 2x2 (6.8M) y un codificador de audio tiny (122M) con un proyector 1-D C-Abstractor (11M). En esta variante MLX solo se conserva el decodificador de texto, por lo que las capacidades de vision y audio del modelo original no estan disponibles.

La cuantizacion aplica 8 bits con grupo de 64 a las proyecciones del decodificador, a `embed_tokens` y a `lm_head`, manteniendo las capas de normalizacion en BF16. El autor publica metricas de fidelidad frente al modelo BF16 en `mlx-lm 0.31.3`: divergencia KL de 0.001099 en WikiText-2 (97.51% de coincidencia top-1), 0.000655 en chat (98.43% top-1) y 0.000917 en texto bilingue retenido (97.64% top-1), con 6 de 7 respuestas correctas en la comprobacion de respuestas. El modelo base de Kakao incluye, segun su model card, una rama cuantizada w4a16 y un modelo borrador dflash2 de ~259M para decodificacion especulativa, aunque no se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas generales en el dominio textual.
- Tool calling mediante la interfaz estandar `tools` de OpenAI (en el modelo original, tanto desde peticiones escritas como habladas; en esta variante solo texto).
- Capacidades multilingues limitadas a coreano e ingles.
- En el modelo base (no en esta cuantizacion): comprension de imagen y documentos, reconocimiento de voz con transcripcion de hasta 7 hablantes y 20 minutos con etiquetas de hablante y marcas temporales, STT en streaming y traduccion coreano-ingles en tiempo real, y preguntas habladas sobre imagenes.
- No incluye modo de razonamiento explicito ni etiquetas think segun la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en coreano e ingles con un consumo de memoria reducido (1.58 GB de pesos), adecuado para aplicaciones de escritorio que requieren privacidad y funcionamiento sin conexion.
- Tool calling en aplicaciones de escritorio: al soportar la interfaz `tools` de OpenAI, puede integrarse en agentes locales que invocan funciones del sistema o APIs externas desde peticiones en texto.
- Prototipado rapido de chatbots bilingues coreano-ingles: su tamano compacto permite iterar en un portatil Apple Silicon sin necesidad de GPU dedicada.
- Evaluacion de cuantizaciones en pipelines de investigacion: las metricas de divergencia KL y coincidencia top-1 publicadas permiten comparar el impacto de 8, 6, 4 y 3 bits sobre el mismo modelo base.
- Generacion de texto en entornos con restricciones de memoria: con 8 GB de memoria unificada y contexto de 32K o superior, es viable en Macs base (M1/M2/M3 con 8 GB).
- Base para fine-tuning o destilacion en dominio coreano: al ser un checkpoint cuantizado de un modelo de 1.3B, sirve como punto de partida para experimentos de adaptacion ligera en tareas de texto en coreano.
- Integracion en servidores de inferencia local con `mlx-lm`: el comando `mlx_lm.generate` permite desplegar el modelo en scripts y servicios HTTP locales para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor de la cuantizacion publica metricas de fidelidad frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.58 GB | 0.001099 | 97.51% | 0.000655 | 98.43% | 0.000917 | 97.64% | 6/7 |
| Xylolabs MLX 6-bit | 1.27 GB | 0.003622 | 96.49% | 0.003245 | 97.61% | 0.003524 | 96.69% | 6/7 |
| Xylolabs MLX 4-bit | 0.98 GB | 0.033129 | 90.06% | 0.038114 | 90.79% | 0.036385 | 90.10% | 6/7 |
| Xylolabs MLX 3-bit | 0.84 GB | 0.152931 | 79.49% | 0.192692 | 80.83% | 0.160870 | 79.85% | 6/7 |

## Requisitos de hardware

- VRAM/memoria estimada: 1.58 GB de pesos en 8 bits; la model card indica que cabe en cualquier Mac Apple Silicon con 8 GB o mas de memoria unificada y contexto de 32K o superior.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) en su formato actual.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate`); no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no soportan el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-MLX-8bit | 1.29B (texto) | No disponible (32K+ segun model card) | ko, en | kanana-open-license | MLX safetensors |
| Xylolabs/kanana-2-o-1.3b-MLX-6bit | 1.29B (texto) | No disponible | ko, en | kanana-open-license | MLX safetensors |
| kakaocorp/kanana-2-o-1.3b (original) | 1.53B (omnimodal) | No disponible | ko, en | kanana-open-license | safetensors |
| kakaocorp/kanana-2-1.3b-instruct | 1.29B (solo texto) | No disponible | ko, en | No disponible | safetensors |

No se dispone de datos de rendimiento comparativo con modelos de otras familias (por ejemplo, Llama, Qwen o Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Esta cuantizacion omite los codificadores de vision y audio: no puede procesar imagenes ni audio, a diferencia del modelo base kanana-2-o-1.3b.
- Solo soporta coreano e ingles; no hay soporte declarado para espanol ni otros idiomas.
- La licencia kanana-open-license es una licencia propia de Kakao Corp con terminos especificos; es necesario revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a modelos de 1.3B parametros; no se han publicado evaluaciones de robustez ni de sesgos.
- La cuantizacion a 8 bits introduce una divergencia minima pero no nula respecto al BF16 (KL de 0.001099 en WikiText-2); para tareas sensibles a la precision podria ser preferible el checkpoint original.
- El modelo esta disenado para MLX y Apple Silicon; no es directamente desplegable en infraestructura CUDA sin reconversion.
- El recuento de parametros de la tarjeta de Hugging Face no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de VRAM.
- No se dispone de informacion sobre la longitud de contexto exacta, los datos de entrenamiento ni si el modelo base fue sometido a RLHF o DPO.

## Enlaces

- Hugging Face (cuantizacion 8-bit): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM subyacente: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Rama w4a16 del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Rama dflash2 (modelo borrador): https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- Articulos referenciados en los tags: arxiv:2605.27984 y arxiv:2604.19782
