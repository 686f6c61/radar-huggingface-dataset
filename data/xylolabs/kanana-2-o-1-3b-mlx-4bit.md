# Xylolabs/kanana-2-o-1.3b-MLX-4bit

## Resumen

kanana-2-o-1.3b-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal kanana-2-o-1.3b, desarrollado originalmente por Kakao Corp. y adaptado por Xylolabs para su ejecucion nativa en Apple Silicon mediante la libreria mlx-lm. El modelo base pertenece a la serie Kanana-2-o, una familia omnimodal de Kakao que comprende texto, imagen y audio con salida exclusivamente textual, disenada especificamente para coreano e ingles. Esta variante cuantizada elimina los codificadores de vision y audio del modelo original y conserva unicamente el decodificador de texto, reduciendo el peso de 1.455 millones de parametros a un repositorio de 0,98 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~1,3B parametros con arquitectura step3p5 (atencion con ventana deslizante 3:1 combinada con atencion completa YaRN) en equipos Apple con memoria unificada de 8 GB o superior, manteniendo una fidelidad razonable respecto a la referencia BF16. La cuantizacion emplea calibracion Full-Hessian OBS con reajuste acoplado de escala y sesgo mediante Gauss-Seidel sobre un corpus bilingue coreano-ingles y de codigo.

El modelo esta pensado para generacion de texto conversacional, con soporte declarado de tool calling en el modelo original. Su licencia es la Kanana Open License Agreement, que impone condiciones especificas para uso comercial que deben revisarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer step3p5 (atencion con ventana deslizante 3:1 y atencion completa YaRN) |
| Parametros totales | 1.455.663.872 (decodificador de texto; el modelo base completo ronda 1,53B incluyendo codificadores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card menciona funcionamiento con contexto de 32K+ en 8 GB de memoria unificada |
| Tipos de cuantizacion | 4-bit g64 en proyecciones del decodificador; 8-bit g64 en embed_tokens y lm_head; normas en bfloat16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (other) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 0,98 GB |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal construido sobre el LLM kanana-2-1.3b-instruct de Kakao, al que se anaden el codificador de vision kanana-2-vision-encoder-tiny y el codificador de audio kanana-2-audio-encoder-tiny. La arquitectura del decodificador de texto se identifica como step3p5, que combina capas de atencion con ventana deslizante en proporcion 3:1 con atencion completa extendida mediante YaRN. Esta variante MLX 4-bit omite ambos codificadores (model.visual y model.audio_tower) y conserva unicamente el decodificador textual, por lo que pierde las capacidades multimodales del original.

El proceso de cuantizacion, realizado por Xylolabs, emplea calibracion Full-Hessian OBS con reajuste acoplado de escala y sesgo mediante Gauss-Seidel sobre un corpus bilingue coreano-ingles y de codigo de 192 secuencias de 1024 tokens. Las proyecciones del decodificador se cuantizan a 4 bits con grupo de 64 y escalas/sesgos en bfloat16, mientras que embed_tokens y lm_head se mantienen a 8 bits para preservar fidelidad. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset, mas alla de la mencion a datos bilingues coreano-ingles y codigo.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento general y respuesta a preguntas (el modelo base declara capacidades de chat general).
- Tool calling / function calling segun el modelo original (aunque esta variante textual conserva el decodificador que lo soporta).
- Capacidades multilingues limitadas a coreano e ingles.
- En el modelo base: comprension de imagen y documento, reconocimiento de voz con transcripcion multi-hablante, respuesta a preguntas habladas y traduccion en streaming coreano-ingles. Estas capacidades NO estan disponibles en esta variante MLX 4-bit al haberse eliminado los codificadores de vision y audio.
- No se declara modo de razonamiento explicito (thinking mode) ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional local en coreano e ingles: el modelo puede gestionar dialogos multi-turno en equipos Apple con 8 GB de memoria unificada, lo que lo hace adecuado para prototipos de chatbot en portatiles sin GPU dedicada.
- Generacion de texto en aplicaciones macOS/iOS mediante mlx-lm: integracion en herramientas nativas de Apple Silicon para tareas de redaccion, resumen o respuesta a preguntas con latencia baja.
- Traduccion coreano-ingles en local: aunque el modelo base soporta traduccion en streaming de audio, esta variante textual puede emplearse para traduccion de texto entre ambos idiomas en entornos sin conectividad.
- Filtrado y clasificacion de texto bilingue: su tamano compacto permite ejecutarlo en paralelo con otros procesos para tareas de etiquetado o moderacion de contenido en coreano e ingles.
- Prototipado de agentes con tool calling: el decodificador conserva la capacidad de function calling del modelo base, permitiendo experimentar con agentes multi-paso en local antes de escalar a modelos mayores.
- Educacion y experimentacion: util como modelo de referencia para estudiar el impacto de la cuantizacion 4-bit frente a 8-bit y BF16 en tareas de generacion, gracias a los datos de KL y top-1 publicados.
- Desarrollo de asistentes de voz offline (solo texto): combinado con un motor STT externo, puede emplearse como capa de generacion de respuestas en coreano e ingles en dispositivos Apple.

## Benchmarks y rendimiento

Los datos publicados corresponden a la fidelidad de la cuantizacion respecto a la referencia MLX BF16 del decodificador de texto, no a benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit (esta ficha) | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 0,98 GB de pesos; con overhead de ejecucion y contexto de 32K, la model card indica que cabe comodamente en 8 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm >= 0.31.3. No es compatible con CUDA ni con GPUs NVIDIA/AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (mlx_lm.generate, mlx_lm.chat). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX nativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-4bit (esta ficha) | 1,455B (texto) | no disponible (32K+ segun model card) | ko, en | Kanana Open License | Hugging Face, solo Apple Silicon |
| kanana-2-o-1.3b (base) | ~1,53B (con codificadores) | no disponible | ko, en | Kanana Open License | Hugging Face |
| kanana-2-1.3b-instruct | no disponible | no disponible | ko, en | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en tareas estandar para establecer una comparacion cuantitativa con alternativas de la misma categoria. Las variantes MLX 3-bit, 6-bit y 8-bit del mismo modelo se comparan en la seccion de benchmarks.

## Limitaciones y advertencias

- Esta variante ha eliminado los codificadores de vision y audio, por lo que no puede procesar imagenes ni audio a pesar de que el modelo base es omnimodal.
- La cuantizacion 4-bit degrada la fidelidad: la divergencia KL en WikiText-2 es de 0,033 frente a 0,001 del 8-bit, y el top-1 cae al 90,06% frente al 97,51%. Para tareas sensibles a la precision se recomienda la variante 8-bit.
- Solo soporta coreano e ingles; no se declaran capacidades en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a modelos de ~1,3B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La licencia Kanana Open License Agreement impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de cualquier despliegue en produccion.
- Requiere mlx-lm >= 0.31.3 y hardware Apple Silicon; no es portable a otros entornos sin reconversion.
- No se han publicado benchmarks de tareas estandar, por lo que el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.
- El modelo base declara soporte de tool calling, pero no se ha verificado su comportamiento tras la cuantizacion y eliminacion de codificadores.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
