# orca-zhang/SonicJev-2B

## Resumen

SonicJev-2B es un modelo de decisión y enrutamiento de herramientas (tool-routing) multimodal desarrollado por orca-zhang, obtenido mediante destilación del modelo Cloudflare/clef-2 (57B) sobre el modelo base Qwen/Qwen3.5-2B. Su propósito es sustituir la decodificación autorregresiva token a token por una pasada única con una cabeza de lectura lineal de 24 vías (`tool-route.json`), que evalúa texto, estado estructurado, imágenes y vídeo de múltiples fotogramas y devuelve probabilidades calibradas.

El modelo está pensado para escenarios donde la latencia de salida es crítica: clasificación, guardarraíles, selección de herramientas y razonamiento temporal sobre vídeo de 4 fotogramas. Con 1.881.825.088 parámetros totales según los metadatos del Hub, se distribuye también en GGUF cuantizados con SLIM-Q (Sensitivity- and Layer-Informed Mixed Quantization), una técnica que combina la energía de activación de `imatrix` con priors de sensibilidad arquitectónica para comprimir los pesos a IQ4_XS, IQ3_XS o IQ2_XS sin romper la calibración de la cabeza de lectura.

Su relevancia actual radica en que se ejecuta nativamente sobre `llama.cpp` y `llama-server` sin parches de runtime personalizados, y en que ofrece una alternativa de muy baja latencia frente a LLMs generativos que gastan cientos de milisegundos produciendo JSON o prosa solo para elegir una herramienta o clasificar una imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B) con cabeza de lectura lineal de 24 vías para decisión y enrutamiento |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con SLIM-Q: IQ4_XS, IQ3_XS, IQ2_XS; safetensors en el repo |
| Idiomas soportados | Inglés (en) y chino (zh); evaluación zero-shot en 20 idiomas vía `sib200` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (compatible con `qwen35` de `llama.cpp`) |

## Arquitectura y entrenamiento

SonicJev-2B parte de Qwen/Qwen3.5-2B, un transformer multimodal de ~1.88B de parámetros, y le añade una cabeza de lectura lineal de 24 vías que produce probabilidades calibradas en una sola pasada hacia adelante. El entrenamiento es por destilación supervisada desde Cloudflare/clef-2 (57B), usando las distribuciones suaves de probabilidad del profesor en cuatro tareas: enrutamiento de herramientas, clasificación general y guardarraíles, clasificación de visión y razonamiento temporal sobre vídeo de 4 fotogramas. No se ha documentado en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica principal es la eliminación de la decodificación autorregresiva: en lugar de generar tokens hasta producir una respuesta JSON o en prosa, el modelo evalúa la entrada completa en un único forward pass y emite directamente probabilidades sobre 24 clases de enrutamiento. La compresión SLIM-Q aplica `imatrix` (energía de activación) junto con priors de sensibilidad por capa para decidir la precisión mixta de cada tensor, de modo que las capas críticas para la calibración de la cabeza de lectura conservan mayor precisión mientras el resto se comprime a IQ4_XS, IQ3_XS o IQ2_XS. El resultado son GGUFs de 1.173,4 MiB (IQ4_XS) y 1.020,6 MiB (IQ3_XS) para la variante de 2B, más un `mmproj` de 637,3 MiB para la torre de visión.

## Capacidades

- Decisión y enrutamiento de herramientas en una sola pasada, con salida de probabilidades calibradas sobre 24 vías.
- Clasificación general y guardarraíles (evaluado en AG News, SST-2, BBH, WinoGrande, Financial PhraseBank, JudgeBench, RAGTruth, Banking77, MASSIVE 1.1 y DAIR Emotion).
- Clasificación de imágenes (evaluado en `beans` y `cifar10`).
- Razonamiento temporal sobre vídeo de 4 fotogramas.
- Soporte multimodal texto + imagen + vídeo mediante pipeline `image-text-to-text`.
- Capacidad multilingüe: entrenamiento en inglés y chino, con evaluación zero-shot en 20 idiomas (`sib200`, 100,0 % de precisión en la variante 2B).
- Compatibilidad con `llama.cpp` y `llama-server` mediante el tipo de modelo `qwen35`, sin parches de runtime.
- No se documenta soporte explícito de tool calling generativo, agentes multi-paso ni modo de razonamiento extendido; la función del modelo es la decisión, no la generación de texto libre.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el modelo recibe la consulta del usuario y devuelve en una sola pasada la probabilidad de cada una de las 24 herramientas disponibles, con 9/11 (81,8 %) en `eval.json` para la variante 2B en IQ4_XS. Es adecuado porque elimina la latencia de generar el JSON de selección.
- Guardarraíles y moderación de contenido: clasificación de entradas de texto e imagen en una pasada, con 18/20 (90,0 %) en el conjunto general `ag_news`+`sst2`. Se integra como filtro previo a un LLM generativo para descartar peticiones no permitidas.
- Clasificación de imágenes en pipelines de visión: 19/20 (95,0 %) en `beans`+`cifar10` con el `mmproj` de 637,3 MiB, útil para triaje de imágenes en producción sin invocar un modelo generativo.
- Análisis temporal de vídeo de 4 fotogramas: 20/20 (100,0 %) en la tarea de razonamiento temporal, aplicable a detección de eventos en clips cortos de vigilancia o control de calidad.
- Clasificación de intenciones en atención al cliente: con 54,0 % en MASSIVE 1.1 y 42,0 % en Banking77, la variante 2B es más adecuada para dominios acotados que para taxonomías amplias; para estas últimas conviene escalar a 9B o 27B.
- Análisis de sentimiento y emociones en reseñas: 46,0 % en DAIR Emotion y 48,0 % en Financial PhraseBank, suficiente para triaje rápido de opiniones en castellano o inglés cuando se combina con un modelo mayor para los casos ambiguos.
- Despliegue en CPU de baja latencia: con 245,1 ms/req de mediana en CPU de 8 hilos (IQ3_XS) y 33,11 ms/req en RTX 4060, encaja en entornos sin GPU dedicada donde el presupuesto de latencia es de cientos de milisegundos.

## Benchmarks y rendimiento

Resultados publicados por el autor en los checkpoints más recientes (conjuntos held-out multimodales y 10 suites de decisión).

### Benchmarks multimodales y de enrutamiento

| Modelo | Base | Cuantización SLIM-Q | Tamaño GGUF | `mmproj` | Throughput (`llama-bench`) | Tool-Route (`eval.json`) | General (`ag_news`+`sst2`) | Visión (`beans`+`cifar10`) | Vídeo temporal (4 fotogramas) |
|---|---|---|---|---|---|---|---|---|---|
| SonicJev-0.8B | Qwen3.5-0.8B | IQ3_XS | 427,5 MiB | 195,5 MiB | L4 `pp256/tg32`: 18.107,5 / 297,9 tok/s | 7/11 (63,6 %) | 16/20 (80,0 %) | 20/20 (100,0 %) | 20/20 (100,0 %) |
| **SonicJev-2B** | Qwen3.5-2B | IQ4_XS | 1.173,4 MiB | 637,3 MiB | L4 `pp256/tg32`: 10.579,4 / 168,7 tok/s | 9/11 (81,8 %) | 18/20 (90,0 %) | 19/20 (95,0 %) | 20/20 (100,0 %) |
| SonicJev-4B | Qwen3.5-4B | IQ4_XS | 2.483,2 MiB | 641,3 MiB | L4 `pp256/tg32`: 4.930,1 / 83,3 tok/s | 10/11 (90,9 %) | 19/20 (95,0 %) | 19/20 (95,0 %) | 20/20 (100,0 %) |
| SonicJev-9B | Qwen3.5-9B | IQ3_XS | 4.097,8 MiB | 875,6 MiB | A100 `pp512`: 4.020,6 tok/s | 11/11 (100,0 %) | 20/20 (100,0 %) | 20/20 (100,0 %) | 20/20 (100,0 %) |
| SonicJev-27B | Qwen3.5-27B | IQ2_XS | 10.123,1 MiB | 884,6 MiB | A100 CUDA | 11/11 (100,0 %) | 19/20 (95,0 %) | 20/20 (100,0 %) | 20/20 (100,0 %) |

Precisión zero-shot en 20 idiomas (`sib200`) en 0.8B / 2B / 4B: 93,0 % / 100,0 % / 100,0 %.

### 10 suites de decisión (`n=50` por suite)

| Modelo | BBH | Financial PhraseBank | JudgeBench | RAGTruth | WinoGrande | JevBench (hard) | Banking77 | MASSIVE 1.1 | AG News | DAIR Emotion |
|---|---|---|---|---|---|---|---|---|---|---|
| Original Jev (publicado) | 94,3 % | 77,0 % | 78,6 % | 77,3 % | 90,7 % | 74,1 % | 80,3 % | 81,7 % | 91,0 % | 48,0 % |
| SonicJev-0.8B (IQ3_XS) | 45,8 % | 32,0 % | 44,0 % | 38,0 % | 50,0 % | 26,0 % | 32,0 % | 56,0 % | 90,0 % | 82,0 % |
| **SonicJev-2B (IQ4_XS)** | 60,4 % | 48,0 % | 70,0 % | 44,0 % | 52,0 % | 22,0 % | 42,0 % | 54,0 % | 98,0 % | 46,0 % |
| SonicJev-4B (IQ4_XS) | 54,2 % | 62,0 % | 74,0 % | 38,0 % | 62,0 % | 24,0 % | 22,0 % | 72,0 % | 94,0 % | 60,0 % |
| SonicJev-9B (IQ3_XS) | 64,6 % | 62,0 % | 80,0 % | 40,0 % | 66,0 % | 24,0 % | 22,0 % | 84,0 % | 98,0 % | 62,0 % |
| SonicJev-27B (IQ2_XS) | 72,9 % | 74,0 % | 72,0 % | 68,0 % | 82,0 % | 34,0 % | 34,0 % | 88,0 % | 98,0 % | 68,0 % |

### Latencia comparada (misma máquina: CPU de 8 hilos y RTX 4060)

| Modelo | Tamaño en disco | CPU 8 hilos `p50` | RTX 4060 CUDA `p50` | Latencia vs. SonicJev-0.8B (CPU / GPU) | Tool-Route (`eval.json`) | General (20) |
|---|---|---|---|---|---|---|
| SonicJev-0.8B (IQ4_XS) | 495,0 MiB | 169,9 ms/req | 17,19 ms/req | 1,00× / 1,00× | 8/11 (72,7 %) | 18/20 (90,0 %) |
| **SonicJev-2B (IQ3_XS)** | 1.020,6 MiB | 245,1 ms/req | 33,11 ms/req | 1,44× / 1,93× más lento | 10/11 (90,9 %) (GGUF) | 16/20 (80,0 %) |
| SonicJev-4B (IQ3_XS) | 2.063,4 MiB | 562,4 ms/req | 62,42 ms/req | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos GGUF IQ4_XS (1.173,4 MiB) más 637,3 MiB del `mmproj` de visión; en torno a 1,0 GB con IQ3_XS (1.020,6 MiB) más el `mmproj`.
- GPU recomendadas: RTX 4060 (33,11 ms/req de mediana con IQ3_XS), L4 (throughput `llama-bench` `pp256/tg32`: 10.579,4 / 168,7 tok/s con IQ4_XS), A100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 3-4 GB de VRAM libre, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `llama.cpp` y `llama-server` mediante el tipo de modelo `qwen35` (sin parches), GGUF con `imatrix`/SLIM-Q, y carga en `transformers` con los pesos safetensors del repo.
- Latencia y throughput estimados: 245,1 ms/req en CPU de 8 hilos y 33,11 ms/req en RTX 4060 con IQ3_XS; 10.579,4 tok/s de prefill y 168,7 tok/s de generación en L4 con IQ4_XS (aunque el modelo no genera texto libre, la métrica de `llama-bench` se publica como referencia del coste de forward pass).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool-Route (`eval.json`) | General (`ag_news`+`sst2`) | Visión (`beans`+`cifar10`) | Licencia |
|---|---|---|---|---|---|---|
| **SonicJev-2B** | 1,88B | No disponible | 9/11 (81,8 %) | 18/20 (90,0 %) | 19/20 (95,0 %) | Apache 2.0 |
| SonicJev-0.8B | ~0,8B | No disponible | 7/11 (63,6 %) | 16/20 (80,0 %) | 20/20 (100,0 %) | Apache 2.0 |
| SonicJev-4B | ~4B | No disponible | 10/11 (90,9 %) | 19/20 (95,0 %) | 19/20 (95,0 %) | Apache 2.0 |
| Original Jev (publicado) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de la misma categoría fuera de la familia SonicJev no está disponible en la información proporcionada. Frente a las otras variantes de SonicJev, el 2B ocupa un punto intermedio: el 0.8B es más rápido (169,9 ms/req en CPU frente a 245,1 ms/req) pero cae a 63,6 % en tool-routing, mientras que el 4B sube a 90,9 % a costa de duplicar el tamaño en disco y la latencia (562,4 ms/req en CPU).

## Limitaciones y advertencias

- El modelo está diseñado para decisión y enrutamiento, no para generación de texto libre; no debe usarse como sustituto de un LLM conversacional.
- Rendimiento desigual en las 10 suites de decisión: en la variante 2B, JevBench (hard) cae al 22,0 % y Banking77 al 42,0 %, muy por debajo del Original Jev (74,1 % y 80,3 %). Para taxonomías amplias o tareas de razonamiento complejo conviene escalar a 9B o 27B.
- La cuantización agresiva (IQ3_XS en el checkpoint de latencia) reduce la precisión de enrutamiento respecto a IQ4_XS: 10/11 frente a 9/11 en `eval.json`, pero con un conjunto general de 16/20 frente a 18/20; hay que validar la cuantización elegida contra el conjunto de evaluación propio.
- Sesgos conocidos: no se documentan en la información disponible; al estar destilado de Cloudflare/clef-2, hereda los sesgos del profesor, que tampoco se detallan.
- Riesgo de alucinación: limitado por el diseño de salida probabilística sobre 24 clases fijas, pero no se han publicado análisis de calibración fuera de los conjuntos del autor.
- Limitaciones de idioma: el entrenamiento declarado cubre inglés y chino; la evaluación `sib200` en 20 idiomas es zero-shot y no garantiza el mismo rendimiento en producción para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan cláusulas adicionales.
- En producción, el `mmproj` de visión (637,3 MiB) debe desplegarse junto al modelo si se usan entradas de imagen o vídeo; su ausencia desactiva esas modalidades.
- La longitud de contexto no está publicada, lo que impide planificar despliegues con entradas largas sin medirla empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-2B
- GitHub: https://github.com/orca-zhang/SonicJev
- README en chino: https://github.com/orca-zhang/SonicJev/blob/master/README_zh.md
- ModelScope: https://modelscope.cn/models/orcazhang/SonicJev-2B
- Licencia: https://github.com/orca-zhang/SonicJev/blob/master/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo profesor (referenciado): Cloudflare/clef-2 (`@cf/cloudflare/clef-2`)
