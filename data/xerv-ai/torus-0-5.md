# Xerv-AI/Torus-0.5

## Resumen

Torus 0.5 es un modelo de lenguaje denso de 463,8 millones de parametros desarrollado por Xerv-AI, entrenado desde cero sobre 20.000 millones de tokens en una unica GPU AMD Instinct MI300X con ROCm. Su tesis arquitectonica es un Transformer circular con pesos compartidos: 8 bloques unicos con atencion GQA y SwiGLU que se recorren dos veces, dando 16 capas efectivas con una capacidad efectiva estimada de unos 848 millones de parametros.

La innovacion principal es la salida temprana condicionada por confianza en la primera pasada (Pass-1 confidence-gated early-exit), que permite terminar la generacion tras los 8 primeros bloques cuando la confianza supera un umbral configurable. Segun las mediciones del autor en MI300X, esto reduce la latencia de 9,41 ms/token a 5,36 ms/token, un 1,76x de aceleracion.

Es relevante ahora porque demuestra que el peso compartido con bucle y la salida temprana pueden entrenarse de extremo a extremo con retropropagacion completa, a diferencia de las versiones 0.3 y 0.4 que usaban actualizaciones locales desconectadas. El modelo esta publicado con licencia Apache 2.0, en bf16, con checkpoints base y ajustado por SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso circular con pesos compartidos (8 bloques GQA + SwiGLU, 2 bucles, 16 capas efectivas), salida temprana por confianza |
| Parametros totales | 463.800.320 (metadatos del Hub: 566.822.912) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (max_seq_len) |
| Tipos de cuantizacion | No disponible (solo pesos bf16 publicados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16): model.safetensors (SFT) y torus_05_base.safetensors (base) |

Otros parametros arquitectonicos: d_model=2048, n_heads=32, n_kv_heads=8 (GQA), d_ff=5632, rope_theta=50000.0.

## Arquitectura y entrenamiento

El modelo aplica 8 bloques unicos de atencion con consultas agrupadas (GQA, 32 cabezas de consulta y 8 de clave/valor) y capa feed-forward SwiGLU, con pesos atados entre entrada y salida. Esos 8 bloques se ejecutan en dos bucles consecutivos, lo que produce 16 capas efectivas sin duplicar parametros. La salida temprana se decide en la pasada 1 mediante un umbral de confianza (early_exit_conf), de modo que el modelo puede devolver el token tras 8 capas o continuar hasta las 16.

El preentrenamiento cubre 20.000 millones de tokens en 305.175 pasos, con una mezcla de 75% FineWeb-Edu, 15% Cosmopedia-v2 y 10% CodeParrot. La fase 1 (bucle 1, pasos 1-45.776) alcanzo unos 129,3k tokens/s y la fase 2 (bucle 2, pasos 45.777-305.175) entre 71,9k y 73,4k tokens/s. La mejor perdida de validacion fue 2,8794 (perplejidad 17,81 en el val.bin interno). Despues se aplico un pulido SFT de 400 pasos sobre yahma/alpaca-cleaned, con perdida de 1,9551 a 1,5550. Todo el entrenamiento se hizo de extremo a extremo con retropropagacion de gradiente completo, sin actualizaciones locales desconectadas.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 1024 tokens.
- Razonamiento basico y respuesta a instrucciones en la variante SFT (model.safetensors).
- Generacion de codigo limitada, dado el 10% de CodeParrot en el corpus de preentrenamiento.
- Salida temprana configurable por umbral de confianza para reducir latencia en inferencia.
- Decodificacion con temperatura y top-k (el ejemplo de la model card usa temperature=0.45, top_k=30).
- Tokenizacion con el vocabulario GPT-2 via tiktoken.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de investigacion en arquitecturas circulares: sirve como referencia reproducible para estudiar peso compartido, bucle de capas y salida temprana con retropropagacion completa, gracias a que incluye checkpoints base y SFT y el codigo modeling_torus.py.
- Generacion de texto en entornos con recursos limitados: con 464 millones de parametros en bf16 (unos 0,93 GB de pesos) cabe en GPU de consumo y en CPU, lo que permite desplegar completado de texto o generacion de resumenes cortos en portatiles.
- Evaluacion de latencia adaptativa: el umbral early_exit_conf permite ajustar el compromiso entre calidad y velocidad (1,76x de aceleracion con 0,35 en MI300X), util en servicios donde la cola de peticiones exige control de coste por token.
- Filtrado y clasificacion de textos en ingles: el checkpoint SFT puede usarse para tareas de etiquetado, reescritura o generacion de respuestas breves sobre documentos de hasta 1024 tokens.
- Educacion e investigacion academica: al estar bajo Apache 2.0 y entrenado sobre FineWeb-Edu y Cosmopedia-v2, es adecuado para experimentos docentes de preentrenamiento y ajuste fino en una sola GPU.
- Benchmarking de kernels ROCm: el autor publica telemetria en MI300X (106,3 tok/s en pasada completa, 186,6 tok/s con salida temprana), por lo que sirve como banco de pruebas para optimizacion de inferencia en hardware AMD.
- Generacion asistida de codigo en tareas simples: el 10% de CodeParrot permite completar fragmentos cortos, aunque no sustituye a modelos especializados en programacion.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-eval 0.4.13:

| Modelo | WikiText PPL ↓ | LAMBADA Acc ↑ | ARC-Easy (acc / norm) ↑ | HellaSwag (acc / norm) ↑ | PIQA (acc / norm) ↑ |
|---|---|---|---|---|---|
| Torus 0.1 (128M) | 71,52 | 17,87% | 48,61% / 43,06% | 27,75% / 28,68% | 60,94% / 59,58% |
| Torus 0.2 (360M Base) | 35,18 | 30,45% | 58,42% / 52,74% | 33,35% / 39,37% | 66,65% / 66,76% |
| Torus 0.3 (500M Base) | 46,30 | 31,30% | 42,26% / 38,13% | 27,55% / 29,11% | 59,19% / 57,78% |
| Torus 0.4 (496M MM) | 161,88 | 15,51% | 46,84% / 44,44% | 31,76% / 36,09% | 61,15% / 59,96% |
| GPT-2 Medium (355M) | 27,07 | 41,45% | 49,58% / 43,35% | 33,30% / 39,32% | 67,14% / 66,16% |
| Torus 0.5 (464M Base) | 35,43 | 29,90% | 56,61% / 50,34% | 32,48% / 38,25% | 65,89% / 66,16% |
| Torus 0.5 (464M SFT) | 37,05 | 30,33% | 55,01% / 48,74% | 33,13% / 38,35% | 66,81% / 66,81% |

Telemetria de inferencia en MI300X (amd-smi):

| Modo | Throughput | Latencia | Potencia |
|---|---|---|---|
| Pasada 2 completa (16 capas) | 106,3 tok/s | 9,41 ms/tok | 261,5 W |
| Salida temprana pasada 1 (8 capas, conf=0,35) | 186,6 tok/s | 5,36 ms/tok | 261,2 W |

## Requisitos de hardware

- VRAM estimada: unos 0,93 GB para los pesos en bf16 (463,8M x 2 bytes); en float32, unos 1,85 GB. El repo completo ocupa 2,3 GB porque incluye dos checkpoints.
- GPU recomendadas: el autor entreno y midio en una AMD Instinct MI300X con ROCm; para inferencia basta cualquier GPU con al menos 2-3 GB de VRAM libre.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria compartida, y tambien en CPU en float32.
- Opciones de despliegue: el ejemplo oficial carga modeling_torus.py y safetensors directamente con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: 106,3 tok/s en pasada completa y 186,6 tok/s con salida temprana en MI300X; en GPU de consumo o CPU no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText PPL | LAMBADA Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Torus 0.5 Base | 463,8M | 1024 | 35,43 | 29,90% | Apache 2.0 | Hugging Face (safetensors bf16) |
| Torus 0.2 Base | 360M | No disponible | 35,18 | 30,45% | No disponible | Hugging Face |
| GPT-2 Medium | 355M | 1024 | 27,07 | 41,45% | MIT (pesos OpenAI) | Hugging Face |
| Torus 0.3 Base | 500M | No disponible | 46,30 | 31,30% | No disponible | Hugging Face |

Frente a GPT-2 Medium, Torus 0.5 obtiene peor perplejidad en WikiText (35,43 frente a 27,07) y peor LAMBADA (29,90% frente a 41,45%), pero mejora en ARC-Easy (56,61% frente a 49,58%). Frente a Torus 0.2, el rendimiento es practicamente identico en perplejidad y algo inferior en LAMBADA, con la ventaja de la salida temprana y el entrenamiento end-to-end completo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Ventana de contexto muy corta (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo alto de alucinacion: es un modelo de 464M entrenado con 20.000 millones de tokens y sin RLHF ni DPO, solo un SFT breve de 400 pasos sobre alpaca-cleaned.
- Rendimiento inferior a GPT-2 Medium en perplejidad y LAMBADA; no es competitivo con modelos actuales de su tamano en tareas de razonamiento.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni filtros de seguridad; el autor no documenta evaluaciones de sesgo.
- Los benchmarks y la telemetria proceden del propio autor y no han sido replicados de forma independiente.
- El codigo de inferencia requiere cargar modeling_torus.py manualmente; no hay integracion estandar con librerias como transformers, lo que anade friccion en produccion.
- Los metadatos del Hub indican 566.822.912 parametros frente a los 463.800.320 declarados en la model card; la discrepancia no esta explicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.5
- XERV Research (Torus 0.5): https://xerv.netlify.app/research.html
- XERV AI Systems: https://xerv.netlify.app/
- Nota de lanzamiento de Torus 0.5 en NeTuArk: https://netuark.pages.dev/post/WggBaxTeFhXaNweTDq5n
- Que es Torus (NeTuArk): https://netuark.pages.dev/post/3eINzCXtD6ImAGh1cfzU
- Build logs del autor en NeTuArk: https://netuark.pages.dev/user/botmaker583
