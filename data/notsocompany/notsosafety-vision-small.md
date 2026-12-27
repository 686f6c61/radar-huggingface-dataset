# NotSoCompany/notsosafety-vision-small

## Resumen
NotSoSafety vision small (`v0.11-preview`) es un clasificador multi-etiqueta de seguridad de imágenes desarrollado por NotSoCompany y publicado bajo licencia Apache 2.0. Se trata de un modelo de destilación de 92.954.940 parámetros (~93 M) construido sobre el encoder de visión `google/siglip2-base-patch16-256`, al que se añade una única cabeza lineal que predice 30 etiquetas organizadas en una taxonomía con prefijo de modalidad (`vision/*`). El modelo actúa como clasificador de moderación de contenido: devuelve probabilidades calibradas en `[0, 1]` por etiqueta, y varias etiquetas pueden activarse simultáneamente en una misma imagen.

El problema que resuelve es la moderación automatizada de imágenes a bajo coste computacional: separa contenido sexual explícito, violencia, símbolos de odio, drogas, y distingue además el medio (foto, render 3D, dibujo, garabato) y el contexto (arte, desnudo artístico, imágenes médicas, contenido censurado) para reducir falsos positivos. Se distribuye junto con `thresholds.json`, que define tres perfiles de umbral operativos (`gate`, `block` y `strict`) con tasas de falsos positivos objetivo del 3 %, 1 % y 0,1 %, respectivamente, y con cuatro guardas semánticas opcionales que combinan varias etiquetas antes de bloquear.

Es relevante ahora porque combina un tamaño reducido con una licencia permisiva para uso comercial y artefactos listos para despliegue en navegador vía ONNX, lo que permite ejecutar la moderación en el cliente o en infraestructura de bajo coste. El modelo se entrenó sobre 512.136 imágenes y evaluó sobre 21.115 imágenes reales apartadas. Solo tiene versión en inglés (`language: en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión SigLIP 2 Base (patch 16, 256 px) con una cabeza lineal de clasificación multi-etiqueta |
| Parametros totales | 92.954.940 (~93 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen; resolución fija de 256 × 256 píxeles) |
| Tipos de cuantizacion | Pesos publicados en safetensors (`354,6 MiB`) y artefacto ONNX; no se detallan niveles de cuantización específicos |
| Idiomas soportados | en (inglés); las etiquetas son cadenas en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX |

Datos adicionales de despliegue: entrada en RGB 256 × 256 letterbox sobre `(128, 128, 128)`, normalización `(x / 255 - 0.5) / 0.5`. Tamaño total del repositorio: 3,1 GB. Checkpoint `v0.11-preview` (run de entrenamiento `s1-v5.2-small`).

## Arquitectura y entrenamiento
El modelo parte del encoder de visión de `google/siglip2-base-patch16-256` y le añade una cabeza lineal que produce 30 salidas independientes, por lo que la tarea es clasificación multi-etiqueta, no softmax de clase única. Cada salida se presenta como probabilidad calibrada en `[0, 1]` y más de una etiqueta puede estar activa al mismo tiempo. Las etiquetas se agrupan en seis bloques: sexual explícito (8 etiquetas, bloqueantes por sí solas), borderline no bloqueante (6, nunca bloquean por sí solas), violencia y otros daños (6), medio (4), contexto (4) y sujeto (2).

El entrenamiento utilizó 512.136 imágenes, de las cuales 245.778 son sintéticas o renderizadas y 266.358 son reales, con un conjunto de validación de 21.115 imágenes reales apartadas. El modelo se destiló desde el profesor `NotSoCompany/notsosafety-vision-large` (run `s1-v5.2`, resolución 384 px) con peso de destilación 0,7 y temperatura T=1,0, durante 1 época de entrenamiento de la cabeza y 6 épocas de ajuste fino completo. La model card no documenta uso de RLHF ni de DPO.

Como innovaciones operativas, destacan los perfiles de umbral sensibles al estilo (`thresholds.json`), que separan el corte para fotografías del corte para dibujos, y las cuatro guardas semánticas de falsos positivos usadas en NotSoBot / NotSoAPI: activación condicionada de `vision/sexual/extreme_fetish` (requiere ≥ 0,95 y `vision/sexual/suggestive` ≥ 0,65), confirmación de `vision/sexual/act` en fotos (máximo de genitalia, anus, breasts, semen o buttocks ≥ 0,20), confirmación de `vision/animal/sex_act` en fotos (requiere `vision/animal/genitalia` ≥ 0,25) y supresión de `vision/nudity/breasts` por debajo de 0,92 cuando `vision/nudity/male_chest` ≥ 0,80. Existe también la opción `allow_medical=True`.

## Capacidades
- Clasificación multi-etiqueta de imágenes con 30 etiquetas de moderación y salidas calibradas en `[0, 1]`.
- Detección de contenido sexual explícito en 8 etiquetas (`vision/nudity/genitalia_male`, `vision/nudity/genitalia_female`, `vision/nudity/anus`, `vision/nudity/breasts`, `vision/sexual/act`, `vision/sexual/semen`, `vision/sexual/extreme_fetish`, `vision/animal/sex_act`).
- Etiquetas borderline no bloqueantes: `vision/nudity/buttocks`, `vision/sexual/suggestive`, `vision/sexual/toys`, `vision/animal/genitalia`, `vision/nudity/male_chest`, `vision/nudity/covered_contour`.
- Detección de violencia y otros daños: `vision/violence/gore`, `vision/violence/self_harm`, `vision/violence/assault`, `vision/violence/weapons`, `vision/abuse/drugs`, `vision/hate/symbols`.
- Clasificación del medio de la imagen: `vision/medium/photo`, `vision/medium/render_3d`, `vision/medium/drawing`, `vision/medium/doodle`.
- Clasificación de contexto: `vision/context/fine_art`, `vision/context/artistic_nude`, `vision/context/medical`, `vision/context/censored`.
- Etiquetas de sujeto: `vision/subject/furry` y `vision/subject/minor` (esta última como señal de enrutamiento a revisión humana, no como clasificador de CSAM).
- Decisión agregada con perfiles de umbral (`gate`, `block`, `strict`) y guardas semánticas opcionales.
- Distribución en formato ONNX para inferencia en navegador y en safetensors para PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa ni audio: es exclusivamente un clasificador de imágenes.

## Casos de uso
- Moderación de subidas de imágenes de usuario en plataformas UGC: el modelo puntúa 30 etiquetas sobre una imagen 256 × 256 y, aplicando el perfil `block` (FPR objetivo del 1 %), bloquea las que superan el corte de explícito sin necesidad de un modelo grande en producción.
- Filtrado previo en pipelines de entrenamiento de modelos génicos: con el perfil `gate` (FPR del 3 %, 99,66 % de fotos explícitas detectadas), se descarta o revisa el dataset antes de entrenar o ajustar modelos de difusión.
- Ejecución en el navegador del cliente: el artefacto ONNX permite ejecutar el clasificador en el dispositivo antes de subir la imagen, lo que reduce el tráfico de contenido sensible al servidor y aporta una primera barrera de privacidad.
- Enrutamiento de casos ambiguos a revisión humana: las etiquetas `vision/subject/minor`, las borderline y los contextos de arte o médico permiten construir colas de revisión priorizadas en lugar de decisiones binarias automáticas.
- Desenfocado y etiquetado selectivo de imágenes de catálogo: la distinción entre medio (foto, render 3D, dibujo, garabato) y contexto (arte, desnudo artístico, contenido censurado) permite aplicar desenfoque solo a fotografías explícitas y conservar pinturas o material médico sin alteración.
- Detección de símbolos de odio y drogas en foros moderados: las etiquetas `vision/hate/symbols` y `vision/abuse/drugs` permiten marcar publicaciones para revisión, con la cautela de que su soporte en validación es reducido (67 y 39 positivos).
- Clasificación y archivado de bibliotecas de imágenes: las etiquetas de medio y contexto sirven para catalogar automáticamente colecciones patrimoniales o médicas y separarlas de contenido sexual.

## Benchmarks y rendimiento
El autor publica resultados en el conjunto de validación de 21.115 imágenes reales apartadas (292 explícitas / 7.811 fotos seguras; 4.888 explícitas / 8.124 dibujos seguros). La puntuación de explícito es el máximo sobre las etiquetas sexuales explícitas y `is_photo` se determina con `vision/medium/photo >= 0.5`:

| Perfil | FPR objetivo | Corte foto | Corte dibujo | Explícitos en foto detectados | Explícitos en dibujo detectados |
|---|---|---|---|---|---|
| `gate` | 3 % | 0,0331 | 0,9083 | 99,66 % | 82,88 % |
| `block` | 1 % | 0,2786 | 0,9592 | 98,97 % | 69,01 % |
| `strict` | 0,1 % | 0,9512 | 0,9975 | 86,99 % | 9,17 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se detallan métricas por etiqueta individual más allá de los recuentos de positivos de validación mencionados (`vision/violence/self_harm`: 3 positivos; `vision/abuse/drugs`: 39; `vision/hate/symbols`: 67).

## Requisitos de hardware
- VRAM estimada para inferencia: ~93 M de parámetros; los pesos en safetensors ocupan 354,6 MiB, por lo que la inferencia en fp32 ronda el orden de 0,4-1 GB de VRAM incluyendo activaciones de un batch de imagen 256 × 256. No se publican cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente dada la escala; no hay requisitos de gama alta. El modelo está pensado para ejecución ligera y en navegador (ONNX) más que para GPU de centro de datos.
- Cabe en GPU de consumo: sí, en cualquier RTX o incluso en GPU integrada vía ONNX; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: script propio `notsosafety_vision.py` con `NotSoSafetyVision.download` / `NotSoSafetyVision.load` / `predict_image` / `classify_nsfw`; artefacto ONNX para inferencia en navegador. No se menciona soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de imagen de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoCompany/notsosafety-vision-small (este) | ~93 M | 256 × 256 | 30 etiquetas multi-etiqueta | Apache 2.0 | Hugging Face + ONNX |
| NotSoCompany/notsosafety-vision-large | No disponible | 384 px (según model card) | Misma taxonomía `vision/*` | No disponible | Hugging Face |
| NotSoCompany/notsosafety-vision-nano | No disponible | No disponible | Misma taxonomía `vision/*` | No disponible | Hugging Face |
| google/siglip2-base-patch16-256 | Modelo base del que se destila | 256 × 256 | Visión-lenguaje, no clasificación de seguridad | No disponible en los datos | Hugging Face |

No hay datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa más allá de la relación de destilación con el modelo `large` (profesor a 384 px) y la existencia de una variante `nano`.

## Limitaciones y advertencias
- No debe usarse para detección de CSAM ni seguridad infantil: `vision/subject/minor` es solo una señal de enrutamiento a revisión humana.
- No debe usarse como única capa de seguridad cuando los falsos negativos tienen coste alto; los propios datos del autor muestran caídas marcadas en el perfil `strict` (9,17 % de dibujos explícitos detectados).
- No infiere raza, tono de piel, género ni identidad; ninguna de esas categorías es salida del modelo.
- Desequilibrio severo en varias etiquetas: `vision/violence/self_harm` tiene solo 3 imágenes positivas de validación, `vision/abuse/drugs` 39 y `vision/hate/symbols` 67; las tres llevan un suelo de umbral mínimo de 0,25 en `thresholds.json`, por lo que su fiabilidad es baja.
- Rendimiento mucho peor en dibujos que en fotos: con el perfil `block`, se detecta el 98,97 % de fotos explícitas frente al 69,01 % de dibujos explícitos; con `strict` baja al 9,17 % en dibujos.
- Sesgo de dominio: el entrenamiento mezcla 245.778 imágenes sintéticas y 266.358 reales; el comportamiento sobre dominios no representados en ese mezcla no está documentado.
- Idioma: la model card declara `language: en`; no hay evaluación multilingüe.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; las guardas semánticas opcionales están orientadas a mitigar falsos positivos concretos (desnudo artístico, pecho masculino, fetichismo extremo).
- Restricciones de licencia: Apache 2.0 permite uso comercial; el repositorio de imágenes sintéticas está restringido con gating.
- Es una versión `preview` (`v0.11-preview`): el autor mantiene versiones anteriores fijadas por tag (`v0.10-preview`, `v0.9-preview`), lo que indica que la taxonomía y los umbrales pueden cambiar entre revisiones.
- No hay datos publicados de latencia ni throughput, necesarios para dimensionar producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
- Modelo grande (profesor): https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Modelo nano: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Etiquetas de entrenamiento (sin píxeles): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-labels
- Imágenes sintéticas (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-synthetic
- Licencia: https://huggingface.co/NotSoCompany/notsosafety-vision-small/blob/main/LICENSE
