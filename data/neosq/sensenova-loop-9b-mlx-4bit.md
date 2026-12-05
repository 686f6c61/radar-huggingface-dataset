# NeosQ/SenseNova-Loop-9B-MLX-4bit

## Resumen

SenseNova-Loop-9B-MLX-4bit es una conversión no oficial del modelo SenseNova-Loop-9B de SenseNova al formato MLX con cuantización de pesos a 4 bits, publicada por el usuario NeosQ. El modelo original emplea una arquitectura propietaria denominada "looped, dual-stream mHC" (multi-head communication), un diseño que no sigue el patrón de un transformer estándar y que, por tanto, no es compatible con la implementación estándar de mlx-lm. Esta conversión incluye el código de runtime personalizado necesario para ejecutarlo.

El paquete contiene únicamente los pesos de generación de texto: la capacidad de visión del modelo original no está soportada. Con 8.956.949.376 parámetros totales (aproximadamente 9B) y un tamaño de repositorio de 5,6 GB, está pensado para ejecutarse en Apple Silicon mediante MLX u oMLX con la implementación `SenseNova_loop` incluida.

La relevancia de esta ficha radica en que documenta una conversión comunitaria con requisitos de runtime muy específicos, tasas de generación medidas en hardware Apple Silicon y comprobaciones de calidad de cuantización frente a la versión BF16. Es un caso útil para quienes evalúan modelos con arquitecturas no convencionales en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped, dual-stream mHC (multi-head communication); no es un transformer estándar |
| Parametros totales | 8.956.949.376 (≈9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, 4 bits, group size 64; 4,511 bits efectivos por peso con metadatos |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` opcional en BF16 |
| Modelo base | sensenova/SenseNova-Loop-9B |
| Libreria | mlx |
| Runtime requerido | MLX/oMLX con implementación `SenseNova_loop` (mlx-lm estándar no lo soporta) |

## Arquitectura y entrenamiento

El modelo original SenseNova-Loop-9B utiliza una arquitectura propietaria descrita como "looped, dual-stream mHC", que combina flujos duales con cabezas de comunicación multi-head en un esquema de procesamiento en bucle. Esta estructura no está soportada por la implementación estándar de mlx-lm, por lo que la conversión incluye un archivo `mlx_sensenova_loop.py` con la implementación personalizada necesaria para la inferencia.

La conversión se realizó con `mlx_lm.convert` partiendo de los pesos BF16 de Hugging Face, aplicando cuantización afín de 4 bits con group size 64. En las pruebas se emplearon los flags de runtime `SENSENOVA_MHC_METAL=1` y `SENSENOVA_MHC_MERGE_METAL=1`, que activan subgrafos compilados del router mHC en Metal; según el autor, esta compilación elevó la velocidad de 16,44 a 20,90 token/s (un 27,1% más) y superó comprobaciones de equivalencia de logits a 32 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

El repositorio incluye además un borrador especulativo MTP opcional (`model-mtp.safetensors`) en BF16, desactivado por defecto y que requiere el flag `SENSENOVA_MTP=1` junto con el runtime personalizado. El autor recomienda profundidad 2 y advierte que profundidades superiores a 3 no son aconsejables.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso (el autor señala que el razonamiento puede producirse en inglés aunque la respuesta final sea íntegramente en chino).
- Generación de código: se han medido tareas como implementación de caché LRU y fusión de intervalos con resultados exactos en 3 de 3 ejecuciones.
- Decodificación especulativa opcional mediante borrador MTP (solo con runtime personalizado y flag `SENSENOVA_MTP=1`).
- Generación de texto largo en chino con decodificación determinista (temperatura 0, top_p 1), validada en cinco tareas de aproximadamente 2.000 caracteres.
- No soporta visión: el paquete contiene solo pesos de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en local sobre Apple Silicon: el modelo produce implementaciones funcionales (caché LRU, fusión de intervalos) con coincidencia exacta frente a la referencia en las pruebas del autor, lo que lo hace adecuado para asistentes de programación en estaciones de trabajo Mac con memoria unificada amplia.
- Redacción de textos largos en chino: con decodificación determinista (temperatura 0, top_p 1) el autor validó cinco tareas de unos 2.000 caracteres (reseñas de libros, ensayo argumentativo, ensayo literario, divulgación científica) sin artefactos lingüísticos, lo que lo hace útil para generación de contenido editorial en chino.
- Experimentación con arquitecturas no convencionales: investigadores que quieran estudiar el comportamiento de un modelo "looped, dual-stream mHC" pueden ejecutarlo en MLX con el runtime incluido y comparar frente a transformers estándar.
- Evaluación de cuantización: el repositorio documenta perplejidad y acuerdo top-1 frente a BF16 sobre 614 posiciones en chino, inglés, Python y matemáticas, lo que sirve como caso de estudio de degradación por cuantización a 4 bits.
- Prototipado de decodificación especulativa: el runner `mlx_mtp_speculative.py` permite medir la aceleración de MTP en cargas de generación de código, con la advertencia de que la ganancia depende de la tarea (9,6% más rápido en caché LRU, 4,4% más lento en fusión de intervalos).
- Asistente conversacional bilingüe en local: para flujos en inglés y chino en entornos sin GPU dedicada, aprovechando los 20,90 token/s medidos en un Mac con 128 GB de memoria unificada.
- Integración en pipelines de CI/CD para generación de código: no recomendable sin validación previa, dado que el runtime personalizado y los flags específicos complican el despliegue automatizado; solo viable si se empaqueta el runtime junto con los pesos.

## Benchmarks y rendimiento

Calidad de cuantización (perplejidad y acuerdo top-1 frente a BF16 sobre 614 posiciones en chino, inglés, Python y matemáticas):

| Variante | Perplejidad | Acuerdo top-1 con BF16 |
|---|---:|---:|
| BF16 | 2,7127 | referencia |
| 8 bits | 2,6938 | 99,02% |
| 4 bits | 2,7875 | 93,81% |

Velocidad de generación en Apple Silicon con 128 GB de memoria unificada, oMLX 0.7.3, mlx-lm personalizado y MLX 0.32.4 (mediana de tres peticiones de 64 tokens):

| Variante | Velocidad de generación |
|---|---:|
| BF16 | 8,50 token/s |
| 8 bits | 13,51 token/s |
| 4 bits | 20,90 token/s |

Decodificación especulativa MTP con objetivo de 4 bits (medianas de tres ejecuciones, generación de código greedy):

| Tarea | Decodificación normal | MTP profundidad 2 | Coincidencia de salida |
|---|---:|---:|---|
| Implementación de caché LRU | 36,00 token/s | 39,43 token/s (≈9,6% más rápido) | exacta en 3/3 |
| Fusión de intervalos | 33,34 token/s | 31,88 token/s (4,4% más lento) | exacta en 3/3 |

Prueba de texto largo en chino con muestreo por defecto del modelo base (temperatura 1,0, top_p 0,95), tres semillas fijas:

| Variante | Palabras extranjeras en 3 ensayos | Palabras extranjeras por 1.000 caracteres chinos |
|---|---:|---:|
| BF16 | 7 | 1,21 |
| 8 bits | 23 | 3,32 |
| 4 bits | 18 | 2,76 |

Con decodificación determinista (temperatura 0, top_p 1) en la variante de 4 bits: 5 de 5 artículos finalizados, 12.109 caracteres totales (10.034 en chino), sin palabras extranjeras sin sentido ni caracteres de reemplazo Unicode.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 5,6 GB en disco; en ejecución, la variante de 4 bits requiere aproximadamente esa cantidad de memoria unificada más el overhead del runtime. El borrador MTP opcional añade el tamaño de `model-mtp.safetensors` en BF16.
- Hardware de referencia del autor: Apple Silicon Mac con 128 GB de memoria unificada. No se han publicado mediciones en otros equipos.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que el paquete es MLX y está orientado a Apple Silicon; no se dispone de datos de ejecución en CUDA.
- Cabe en GPU de consumo: no disponible para CUDA; en Apple Silicon, la viabilidad depende de la memoria unificada disponible (el repo de 5,6 GB sugiere que podría caber en equipos con 16 GB o más, aunque no se ha verificado en la información proporcionada).
- Despliegue: MLX u oMLX con la implementación `SenseNova_loop` incluida; mlx-lm estándar no es suficiente. Flags de prueba: `SENSENOVA_MHC_METAL=1`, `SENSENOVA_MHC_MERGE_METAL=1`; MTP opcional con `SENSENOVA_MTP=1`. El runner incluido `mlx_mtp_speculative.py` soporta `--baseline` para comparar.
- Latencia y throughput: 20,90 token/s en la variante de 4 bits en el equipo de referencia; 39,43 token/s con MTP profundidad 2 en caché LRU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (mismo tamaño o misma tarea), ni datos de benchmarks estándar que permitan una comparación rigurosa. El único punto de referencia interno es el propio modelo base en BF16 y sus variantes de 8 y 4 bits.

## Limitaciones y advertencias

- La cuantización no es sin pérdida: a 4 bits el acuerdo top-1 con BF16 cae al 93,81% y la perplejidad sube de 2,7127 a 2,7875.
- La decodificación determinista no previene errores factuales ni alucinaciones.
- Con el muestreo por defecto del modelo base (temperatura 1,0, top_p 0,95) se observaron palabras extranjeras inapropiadas en todos los niveles de precisión, incluido BF16; la cuantización puede agravarlo, aunque los datos no muestran una relación monótona con la profundidad de cuantización.
- El razonamiento puede producirse en inglés aunque la respuesta final sea en chino.
- Solo idiomas inglés y chino; no se documenta soporte de castellano.
- No soporta visión: el paquete contiene únicamente pesos de texto.
- Requiere runtime personalizado: descargar el repositorio en una instalación estándar de mlx-lm no es suficiente; hay que integrar `mlx_sensenova_loop.py`.
- El toggle genérico de MTP de oMLX no reconoce esta arquitectura personalizada; es necesario usar el runner incluido.
- MTP está desactivado por defecto y su ganancia depende de la carga: fue más rápido en código y más lento en prosa larga en chino y otras tareas; no se recomiendan profundidades superiores a 3.
- Conversión no oficial: no es un lanzamiento de SenseNova y no cuenta con su respaldo.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión comunitaria conviene verificar los términos del modelo base antes de desplegarlo en producción.
- Las mediciones de velocidad y calidad provienen de un único equipo de referencia y de muestras pequeñas (tres semillas, cinco tareas), por lo que no deben generalizarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeosQ/SenseNova-Loop-9B-MLX-4bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- README en chino del repositorio: README.zh-CN.md (incluido en el repositorio)
- Runtime personalizado: `mlx_sensenova_loop.py` (incluido en el repositorio)
- Runner de decodificación especulativa: `mlx_mtp_speculative.py` (incluido en el repositorio)
- Pesos del borrador MTP: `model-mtp.safetensors` (incluido en el repositorio)
