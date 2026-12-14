# Xylolabs/kanana-2-o-1.3b-MLX-4bit

## Resumen

Kanana-2-o-1.3b MLX 4-bit es una cuantización de 4 bits del modelo multimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs para su ejecución nativa en Apple Silicon mediante la librería `mlx-lm`. El modelo original es un modelo omnímodo de aproximadamente 1,53 mil millones de parámetros (incluyendo codificadores de visión y audio) que entiende texto, imagen y audio, y responde en texto. Esta versión cuantizada conserva únicamente el decodificador de texto: los codificadores visual y de audio han sido omitidos, por lo que se trata de un modelo estrictamente de texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo bilingüe coreano-inglés de tamaño compacto en hardware de consumo Apple con un peso de solo 0,98 GB, manteniendo una fidelidad razonable respecto a la referencia BF16 (KL de 0,033 en WikiText-2 y 90,06 % de acuerdo top-1). Está pensado para desarrolladores que necesitan desplegar generación de texto conversacional en Macs y dispositivos Apple sin acceso a GPUs dedicadas.

La cuantización se realizó con OBS/GPTQ sobre un corpus de calibración bilingüe coreano, inglés y código (192×1024 tokens), con proyecciones del decodificador a 4 bits g64, embeddings y `lm_head` a 8 bits g64, y normas en bfloat16. La arquitectura subyacente es `step3p5`, con atención deslizante y atención completa YaRN en proporción 3:1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `step3p5` (atención deslizante + atención completa YaRN, proporción 3:1) |
| Parametros totales | ~1,53B en el modelo original (incluye codificadores de visión y audio); el decodificador de texto cuantizado no especifica recuento exacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K+ (según la model card, cabe en 8 GB+ de memoria unificada con 32K+ de contexto) |
| Tipos de cuantizacion | 4-bit g64 en proyecciones del decodificador, 8-bit g64 en `embed_tokens` y `lm_head`, bfloat16 en normas; existen variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License Agreement (`kanana-open-license`, marcada como `other`) |
| Formato de pesos | safetensors (MLX), 0,98 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `step3p5`, un transformer que combina atención deslizante con atención completa YaRN en una proporción de 3:1, lo que permite manejar contextos largos (32K+) con un coste computacional contenido. El modelo original es omnímodo: integra el LLM `kanana-2-1.3b-instruct` con el codificador visual `kanana-2-vision-encoder-tiny` y el codificador de audio `kanana-2-audio-encoder-tiny`. Esta versión MLX 4-bit omite ambos codificadores (`model.visual` y `model.audio_tower`), de modo que solo se conserva el decodificador de texto.

La cuantización se llevó a cabo con OBS/GPTQ sobre un corpus de calibración bilingüe (coreano, inglés y código) de 192×1024 tokens. Las proyecciones del decodificador se cuantizaron a 4 bits con grupo de 64 (escalas y sesgos en bfloat16), mientras que `embed_tokens` y `lm_head` se mantuvieron a 8 bits g64 y las normas en bfloat16. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento general y respuesta a preguntas (el modelo base es un instruct).
- Comprensión de imágenes y documentos (no disponible en esta versión cuantizada, que omite el codificador visual).
- Reconocimiento de voz y transcripción con múltiples hablantes (hasta 7 hablantes y 20 minutos) en el modelo original; no disponible en esta versión de solo texto.
- STT en streaming y traducción coreano-inglés en el modelo original; no disponible aquí.
- Tool calling y function calling desde peticiones escritas o habladas (en el modelo original; en esta versión solo desde texto).
- Capacidades multilingües limitadas a coreano e inglés.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Chat conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en coreano e inglés con 32K+ de contexto, ejecutándose en memoria unificada de 8 GB o más gracias a sus 0,98 GB de pesos.
- Asistente de escritorio para desarrolladores: integración en herramientas de línea de comandos o editores sobre Apple Silicon mediante `mlx-lm`, sin necesidad de GPU dedicada.
- Prototipado rápido de aplicaciones bilingües coreano-inglés: permite validar flujos conversacionales en local antes de escalar a un modelo mayor o a la versión omnímoda completa.
- Generación de texto en entornos con recursos limitados: adecuado para dispositivos Apple con poca memoria donde un modelo de 7B no cabría con contexto largo.
- Traducción y asistencia lingüística coreano-inglés: el modelo base está entrenado en ambos idiomas, por lo que puede emplearse para borradores de traducción y revisión de texto.
- Educación y experimentación: al ser una cuantización con métricas KL publicadas, sirve para estudiar el impacto de la cuantización 4-bit frente a 8-bit en tareas de texto.
- Substitución de texto en pipelines de CI: para tareas de generación de documentación o mensajes de commit en inglés y coreano, con baja latencia en hardware Apple.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia MLX BF16 (6/7 respuestas correctas) medidas en `mlx-lm 0.31.3` sobre WikiText-2 (80×512), Chat (33×512) y un conjunto bilingüe held-out (39×512):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51 % | 0,000655 | 98,43 % | 0,000917 | 97,64 % | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49 % | 0,003245 | 97,61 % | 0,003524 | 96,69 % | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06 % | 0,038114 | 90,79 % | 0,036385 | 90,10 % | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49 % | 0,192692 | 80,83 % | 0,160870 | 79,85 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 0,98 GB de pesos; la model card indica que cabe cómodamente en Apple Silicon con 8 GB o más de memoria unificada y 32K+ de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada; no está pensado para GPUs NVIDIA.
- Cabe en hardware de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada.
- Despliegue: `mlx-lm >= 0.31.3` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| kanana-2-o-1.3b MLX 4-bit (esta ficha) | ~1,53B (original, con codificadores) | 32K+ | ko, en | Kanana Open License | MLX, Apple Silicon |
| kanana-2-o-1.3b MLX 8-bit (Xylolabs) | ~1,53B (original) | 32K+ | ko, en | Kanana Open License | MLX, Apple Silicon |
| kakaocorp/kanana-2-o-1.3b (original) | ~1,53B | 32K+ | ko, en | Kanana Open License | safetensors, multimodal (texto, imagen, audio) |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento con modelos de otras familias; la comparación se limita a las variantes del mismo modelo publicadas por Xylolabs y al modelo base.

## Limitaciones y advertencias

- Esta versión omite los codificadores de visión y audio: no puede procesar imágenes ni audio, solo texto.
- Solo soporta coreano e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La cuantización 4-bit introduce una degradación medible: KL de 0,033 en WikiText-2 y 90,06 % de acuerdo top-1 frente a BF16, inferior a las variantes 6-bit y 8-bit.
- Riesgo de alucinación inherente a los modelos de ~1,5B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La licencia Kanana Open License Agreement puede imponer restricciones al uso comercial; es necesario revisar `LICENSE` y `NOTICE` antes de desplegar en producción.
- Requiere `mlx-lm >= 0.31.3` y hardware Apple Silicon; no es portable a otras plataformas sin reconversión.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño ni la VRAM a partir de él.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- LLM base kanana-2-1.3b-instruct: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador visual: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencias arXiv citadas en los tags: arxiv:2605.27984, arxiv:2604.19782 (no se dispone de título ni contenido)
