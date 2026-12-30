# netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit

## Resumen

Este repositorio publica una cuantización mixta de precisión muy agresiva (2,5 bits efectivos) del modelo `google/gemma-4-26B-A4B-it`, un modelo de mezcla de expertos (MoE) de Google con 26.000 millones de parámetros totales y 3.800 millones activos, capaz de procesar texto e imágenes. La cuantización la firma netprojects (Paris Michalas) mediante su técnica LayerFit, que reparte el presupuesto de bits de forma no uniforme entre capas, expertos y embeddings según su sensibilidad a la baja precisión.

La relevancia de este build es de tipo práctico: reduce los pesos a 10,5 GB en disco (9,3 GB de pesos del modelo de lenguaje, ya que el resto incluye el torre de visión y los embeddings en bf16), lo que permite ejecutar un MoE multimodal de 26B en Mac con 16 GB de memoria unificada a través de MLX y mlx-vlm. Según los datos del autor, con el mismo tamaño que una cuantización estándar de 2,5 bits mejora notablemente la fidelidad al modelo original.

El formato es `mlx`/`safetensors`, el pipeline es `image-text-to-text`, y la licencia declarada es Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal texto-imagen (según modelo base y etiqueta `image-text-to-text`) |
| Parametros totales | 26B (según el identificador y la model card; recuento sin verificar) |
| Parametros activos | 3,8B (según la model card) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 2,5 bits efectivos con precisión mixta por capa (LayerFit); pesos del modelo de lenguaje cuantizados, torre de visión y embeddings en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX / safetensors (tamaño del repositorio: 10,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26.000 millones de parámetros con 3.800 millones activos por token, al que se le añade entrada de imagen. No se dispone en la información proporcionada de la arquitectura interna con detalle (número de capas, número de expertos, dimensión oculta), ni de datos sobre el corpus de entrenamiento, número de tokens, composición del dataset o fases de RLHF/DPO. Tampoco se detallan innovaciones del modelo base más allá de su naturaleza MoE multimodal.

La innovación técnica de este repositorio es LayerFit™, desarrollada por netprojects: un procedimiento de búsqueda por capa que mide cuánto degrada cada componente (atención, expertos y MLP de cada capa, embeddings) al reducirse a baja precisión, y reparte el presupuesto de bits allí donde más ayuda, manteniendo un tamaño objetivo fijo. El build utiliza mlx-vlm 0.7.11 como librería de inferencia y se ha evaluado en un MacBook Pro M5 Max; la receta exacta de cuantización se publica en `layerfit-recipe.json`.

## Capacidades

- Generación de texto conversacional con plantilla de chat (etiqueta `conversational`).
- Entrada y comprensión de imágenes (pipeline `image-text-to-text`), con torre de visión en bf16.
- Generación de código y resolución de razonamiento matemático; el autor evalúa el modelo con ítems de GSM8K.
- Razonamiento con "thinking mode", remitiendo a la model card original de Google para la configuración de muestreo.
- Ejecución local en Apple Silicon sobre el framework MLX, con servidor compatible con la API de OpenAI integrado en mlx-vlm.
- Capacidad de tool calling, uso de agentes y soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en portátiles Mac: con 10,5 GB en disco y 16 GB de memoria unificada recomendados, es adecuado para prototipar análisis de imágenes y conversación en un MacBook sin GPU NVIDIA.
- Servidor privado de chat y visión en red local: `python -m mlx_vlm.server` expone una API compatible con OpenAI, lo que permite conectar un chat interno o una pipeline que envíe capturas de pantalla y preguntas sin salir del equipo.
- Automatización documental en escritorio: el modelo recibe imágenes y texto, por lo que puede extraer información de capturas, formularios o diapositivas en un flujo local de clasificación y resumen.
- Asistente de código en entornos restringidos: la model card demuestra generación de funciones Python y el modelo ha sido evaluado con problemas GSM8K; sirve como asistente local sin enviar código a terceros.
- Prototipado de agentes de investigación: el autor remite a la model card de Google para modo de razonamiento y tool calling del modelo base, lo que habilita experimentos de razonamiento en varios pasos siempre que la pila MLX exponga esas funciones.
- Evaluación comparativa de cuantizaciones: el repositorio incluye una colección de builds LayerFit (4bit, 3bit, 2,5bit y variantes TCQ) y una receta reproducible, útil para investigadores que midan el compromiso tamaño/fidelidad en cuantización de MoE.

## Benchmarks y rendimiento

Los datos publicados por el autor miden los pesos del modelo de lenguaje frente a su conversión MLX en bf16, con texto de plantilla de chat, acuerdo top-1 y divergencia KL sobre los tokens de respuesta, y GSM8K con razonamiento desactivado.

| Build (test de chat del autor) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (este build) | 9,3 GB | 82,1 % | 0,4677 | 20/20 |
| Estándar 2.5-bit (mismo tamaño) | 9,3 GB | 64,7 % | 1,5047 | 6/20 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 12,0 GB | 86,6 % | 0,2660 | 19/20 |

| Test retenido (chats nuevos + GSM8K 50) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (este build) | 9,3 GB | 84,1 % | 0,2507 | 46/50 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 12,0 GB | 87,3 % | 0,1459 | 48/50 |
| bf16 original (referencia) | No disponible | 100 % | 0 | 48/50 |

Nota del autor: los datos son mediciones propias con su arnés, su conversión MLX en bf16 y el build público puntuado sobre los mismos tokens, realizadas el 29 de noviembre de 2026 en un MacBook Pro M5 Max. El autor indica que no está afiliado a Google y que las cifras de benchmarks publicados por Google hay que consultarlas en la model card original. No se han publicado en la información disponible resultados de MMLU, HumanEval u otros benchmarks para este build.

## Requisitos de hardware

- Memoria recomendada por el autor: 16 GB de memoria unificada (para la variante 2,5 bits); los builds de 3 y 4 bits requieren 24 GB.
- Tamaño en disco: repositorio de 10,5 GB, de los cuales 9,3 GB son pesos del modelo de lenguaje; el resto corresponde a la torre de visión y embeddings en bf16.
- Hardware probado: MacBook Pro con M5 Max. No se han publicado mediciones en GPU NVIDIA ni ROCm.
- Cabe en equipos de consumo tipo Apple Silicon con 16 GB o más; para RTX 4090 u otras GPUs de consumo no hay soporte MLX nativo, y no se ha evaluado la conversión a GGUF para ejecución con llama.cpp.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate` y `python -m mlx_vlm.server` con API compatible con OpenAI), requiriendo `pip install -U mlx-vlm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad vs bf16 (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit | 26B totales, 3,8B activos | No disponible | 82,1 % top-1; KL 0,4677 | Apache-2.0 | MLX, 10,5 GB |
| Cuantización estándar 2.5-bit del mismo base | 26B totales, 3,8B activos | No disponible | 64,7 % top-1; KL 1,5047 | Apache-2.0 | MLX, 9,3 GB de pesos de texto |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 26B totales, 3,8B activos | No disponible | 86,6 % top-1; KL 0,2660 | No disponible | MLX, 12,0 GB de pesos de texto |
| google/gemma-4-26B-A4B-it (bf16) | 26B totales, 3,8B activos | No disponible | 100 % (referencia) | Apache-2.0 | Pesos completos en Hugging Face |

El compromiso es claro: frente a la alternativa de 3 bits de unsloth, este build ahorra unos 2,7 GB de pesos de texto a cambio de perder aproximadamente 4,5 puntos de acuerdo top-1 y 2 aciertos en GSM8K sobre 50 ítems en el test retenido; frente al mismo tamaño en cuantización uniforme, gana unas 17 puntos de top-1.

## Limitaciones y advertencias

- La cuantización a 2,5 bits efectivos introduce pérdida de calidad: en el test retenido se pasa de 48/50 a 46/50 en GSM8K y el acuerdo top-1 baja al 84,1 %; no es equivalente al bf16 original.
- Las mediciones de los benchmarks son del autor, con su arnés y su conversión bf16 de referencia; no están verificadas de forma independiente.
- El recuento de parámetros es "sin verificar" según la propia plataforma; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- No se dispone de datos sobre sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto de este build.
- Requiere entorno Apple Silicon y MLX; las variantes TCQ de la misma colección necesitan `--trust-remote-code`, aunque este build no lo indica.
- El pipeline es específicamente `image-text-to-text` y la librería es mlx: no es directamente utilizable en vLLM, TGI u otras pilas sin conversión adicional (no disponible).
- La licencia declarada es Apache-2.0, igual que la del modelo base; conviene revisar el archivo `NOTICE` del repositorio sobre la conversión. LayerFit es marca registrada de NetProjects y el autor declara no estar afiliado a Google.
- El build tiene 67 descargas y 0 likes en el momento de la consulta y se actualizó por última vez el 30 de diciembre de 2026; su adopción en producción es hoy baja.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante LayerFit 4 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Variante LayerFit 3 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Variante TCQ 4 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit
- Variante TCQ 3,5 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit
- Variante TCQ 3 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit
- Variante TCQ 2,5 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit
- Alternativa de 3 bits de unsloth: https://huggingface.co/unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit
- Colección LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Autor: https://netprojects.com
