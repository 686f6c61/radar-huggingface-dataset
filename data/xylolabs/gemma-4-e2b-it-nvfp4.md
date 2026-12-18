# Xylolabs/gemma-4-E2B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-E2B-it-NVFP4` es una cuantizacion NVFP4 (formato FP4 E2M1 con grupos de 16) del modelo multimodal `google/gemma-4-E2B-it`, publicada por Xylolabs. El checkpoint original es un modelo image-text-to-text de la familia Gemma 4 con torres de vision y audio, y esta version reduce el peso del decodificador de texto a 4 bits mientras mantiene en BF16 bit-exacto las torres de vision, la torre de audio, los embeddings multimodales, los embeddings de tokens y la cabeza `lm_head`.

La relevancia practica esta en el formato: NVFP4 es el formato de 4 bits nativo de las GPU Blackwell de NVIDIA, y el repo esta preparado para servirse con vLLM mediante `--quantization modelopt_fp4`. El autor publica ademas metricas de fidelidad frente al checkpoint BF16 (KL y top-1 agreement en WikiText-2, chat y textos held-out), lo que permite evaluar la perdida de calidad de la cuantizacion antes de desplegarla.

El repo ocupa 7,6 GB y se distribuye bajo licencia Apache 2.0. El conteo de parametros del modelo base no esta verificado en la informacion disponible y no debe usarse para inferir tamano de pesos ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 35 capas + torre de vision + torre de audio), segun la model card |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) en decodificador de texto y proyeccion por capa; BF16 bit-exacto en torres de vision y audio, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 7,6 GB |
| Metodo de cuantizacion | OBS/GPTQ con ModelOpt NVFP4 |
| Revision upstream | `4adf15748de9` de `google/gemma-4-E2B-it` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un modelo multimodal de la familia Gemma 4 que procesa texto e imagen (pipeline `image-text-to-text`) y, segun la model card de esta cuantizacion, incorpora tambien una torre de audio. La model card de la cuantizacion indica que el decodificador de texto tiene 35 capas y que existe una proyeccion por capa; no se detallan en la informacion disponible el numero de parametros, la composicion del dataset de entrenamiento ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta publicacion es la cuantizacion: se aplica OBS/GPTQ con ModelOpt para producir pesos NVFP4 E2M1 con grupos de 16 en las 35 capas del decodificador de texto y en la proyeccion por capa, dejando sin tocar (BF16 bit-exacto) los 1.411 tensores de las torres de vision y audio, los embeddings multimodales, los embeddings de tokens y `lm_head`. El autor ofrece dos variantes de activacion: W4A16 (pesos 4 bits, activaciones 16 bits) y W4A4 (pesos y activaciones 4 bits), y compara ambas frente a cuantizaciones RTN NVFP4 del mismo tamano.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, tags `conversational`).
- Comprension de imagen: el modelo incluye torre de vision en BF16 bit-exacto.
- Procesamiento de audio: la model card menciona torre de audio en BF16 bit-exacto.
- Razonamiento multimodal texto-imagen-audio segun el pipeline declarado.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Servicio multimodal en produccion con vLLM: el repo esta preparado para `vllm serve Xylolabs/gemma-4-E2B-it-NVFP4 --quantization modelopt_fp4`, de modo que se puede desplegar como endpoint compatible con la API de OpenAI para consultas de imagen y texto.
- Descripcion y etiquetado de imagenes a escala: la torre de vision se mantiene en BF16 bit-exacto, por lo que la calidad de la percepcion visual no se degrada por la cuantizacion del decodificador; util para pipelines de moderacion o catalogacion.
- Asistentes conversacionales con entrada de imagen: el tag `conversational` y el pipeline image-text-to-text permiten construir chatbots que reciben capturas o fotos y responden en texto.
- Transcripcion y analisis de audio combinado con texto: la presencia de torre de audio en BF16 permite tareas de comprension de audio sin perdida por cuantizacion en esa parte del modelo.
- Evaluacion de cuantizacion en Blackwell: el autor publica metricas KL y top-1 frente al BF16, lo que permite usar este checkpoint como referencia para medir el impacto de NVFP4 en tareas propias antes de adoptarlo.
- Despliegue en entornos con restricciones de memoria: al reducir el decodificador a 4 bits, el checkpoint de 7,6 GB permite servir el modelo en GPU con menos VRAM que la version BF16, siempre que el hardware soporte NVFP4.
- Integracion en pipelines de transformers: al usar la libreria `transformers` y pesos safetensors, se puede cargar en scripts de Python para inferencia por lotes.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al checkpoint BF16 (posiciones `256..510`) en WikiText-2, Chat y textos held-out:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,52 GB | 0,236578 | 82,38% | 0,141511 | 88,95% | 0,186179 | 86,42% | 0,188089 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 7,52 GB | 0,644825 | 71,20% | 0,396943 | 81,13% | 0,526326 | 77,20% | 0,522698 | 6/7 |
| RTN NVFP4 (W4A16), mismo tamano | 7,52 GB | 0,379788 | 76,71% | 0,271833 | 84,09% | 0,334541 | 81,60% | 0,328721 | - |
| RTN NVFP4 (W4A4), mismo tamano | 7,52 GB | 0,743420 | 68,08% | 0,510675 | 78,76% | 0,615291 | 75,44% | 0,623128 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo pesa 7,6 GB en disco y la model card indica 7,52 GB para los builds NVFP4. La VRAM real dependera del contexto, del lote y de si se usa W4A16 o W4A4.
- GPU recomendadas: NVIDIA Blackwell (formato NVFP4 nativo). La model card no detalla modelos concretos.
- Compatibilidad con GPU consumer: no disponible en la informacion; NVFP4 requiere hardware con soporte para ese formato.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando indicado por el autor) y carga via `transformers` con pesos safetensors.
- Formatos alternativos publicados por el autor: GGUF, MLX-8bit, MLX-6bit, MLX-4bit, MLX-3bit y Tenstorrent-Tensix.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-NVFP4 | no disponible | no disponible | NVFP4 (decodificador), BF16 (vision/audio/embeddings) | apache-2.0 | Hugging Face (127 descargas, 0 likes) |
| google/gemma-4-E2B-it | no disponible | no disponible | BF16 (checkpoint original) | no disponible en la informacion | Hugging Face |
| Xylolabs/gemma-4-E2B-it-GGUF | no disponible | no disponible | GGUF | apache-2.0 (segun el repo NVFP4) | Hugging Face |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | no disponible | no disponible | MLX 4 bits | apache-2.0 (segun el repo NVFP4) | Hugging Face |

Las alternativas de la misma familia publicadas por el autor (GGUF, MLX en 3/4/6/8 bits y Tenstorrent-Tensix) cubren distintos backends; la version NVFP4 esta orientada a GPU Blackwell con vLLM. No se dispone de datos de parametros ni de contexto para comparar en esos ejes.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: con W4A16 el top-1 agreement frente a BF16 es 82,38% en WikiText-2, 88,95% en chat y 86,42% en held-out; con W4A4 baja a 71,20%, 81,13% y 77,20% respectivamente.
- La variante W4A4 degrada notablemente mas que W4A16 (Mean KL 0,522698 frente a 0,188089); para produccion conviene evaluar W4A16 primero.
- El campo `Answers` del benchmark es 6/7 en ambos builds NVFP4, lo que indica que una de las siete respuestas evaluadas no coincide con la referencia BF16.
- La cuantizacion solo afecta al decodificador de texto y a la proyeccion por capa; las torres de vision y audio y `lm_head` permanecen en BF16, por lo que el ahorro de memoria es parcial.
- Requiere hardware con soporte NVFP4 (Blackwell) y vLLM con `--quantization modelopt_fp4`; no se garantiza funcionamiento en GPU anteriores.
- No hay informacion disponible sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinacion especifico de esta cuantizacion.
- La licencia declarada es Apache 2.0, pero el modelo base es de Google; conviene revisar `LICENSE` y `NOTICE` del repo y la licencia del modelo upstream antes de uso comercial.
- El recuento de parametros del repo no esta verificado; no debe usarse para estimar VRAM ni rendimiento.
- El modelo tiene muy poca traccion (127 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revision upstream: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- GGUF: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- MLX-8bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- MLX-6bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit
- MLX-4bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- MLX-3bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Tenstorrent-Tensix: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (relativo al repo): BENCHMARKS.md
- CSV de precision (relativo al repo): accuracy-by-size.csv
- Manifiesto (relativo al repo): MANIFEST
