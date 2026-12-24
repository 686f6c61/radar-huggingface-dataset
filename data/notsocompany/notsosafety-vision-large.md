# NotSoCompany/notsosafety-vision-large

## Resumen

NotSoSafety vision large es un clasificador multi-etiqueta de seguridad de imágenes desarrollado por NotSoCompany, construido sobre la torre de visión de SigLIP 2 SO400M a 384 px y publicado bajo licencia Apache 2.0. Su función es puntuar imágenes frente a una taxonomía de 30 etiquetas con prefijo de modalidad (`vision/*`) que cubre contenido sexual explícito, violencia, drogas, símbolos de odio, contexto artístico o médico, y el medio de la imagen (foto, render 3D, dibujo, garabato).

El modelo está en versión `v0.10-preview` (run de entrenamiento `s1-v5.1`) y actúa como el clasificador principal de producción que alimenta NotSoBot y NotSoAPI. Frente a un clasificador binario NSFW, aporta probabilidades calibradas por etiqueta, perfiles de umbral ajustados por estilo (foto frente a dibujo) con tasas de falsos positivos objetivo del 3 %, 1 % y 0,1 %, y cuatro guardas semánticas multiparte pensadas para reducir falsos positivos en producción.

Su relevancia ahora radica en que combina un backbone abierto ampliamente conocido (SigLIP 2) con un conjunto de umbrales y guardas publicados y medidos sobre 21.113 imágenes reales de validación, lo que permite reproducir el comportamiento de un sistema de moderación comercial sin depender de una API cerrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Torre de visión SigLIP 2 SO400M (patch 14, 384 px) más una cabeza lineal de clasificación multi-etiqueta |
| Parámetros totales | 428.262.524 (unos 428 millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica: clasificación de imagen única a 384 × 384 px |
| Tipos de cuantización | No disponible (el repositorio distribuye safetensors y ONNX; no se documentan cuantizaciones concretas) |
| Idiomas soportados | Inglés (`en`) en las etiquetas y la documentación |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (1.633,7 MiB) y ONNX; el repositorio ocupa 9,5 GB en total |

## Arquitectura y entrenamiento

El modelo parte de la torre de visión de `google/siglip2-so400m-patch14-384`, un transformer de visión con patches de 14 px a resolución 384 × 384, y añade una única cabeza lineal que produce 30 probabilidades calibradas en el rango [0, 1], sin restricción de exclusividad mutua: varias etiquetas pueden activarse simultáneamente sobre la misma imagen. El preprocesado es fijo: redimensionado con letterbox a 384 × 384 en RGB sobre fondo `(128, 128, 128)` y normalización `(x / 255 - 0.5) / 0.5`.

El entrenamiento se realizó directamente sobre la torre de visión de SigLIP 2 SO400M, con una época de ajuste de la cabeza seguida de cinco épocas de fine-tuning, dejando descongelados los 19 bloques superiores de 27 y aplicando EMA con decaimiento 0,999. El conjunto de entrenamiento consta de 514.070 imágenes (248.517 sintéticas y 265.553 reales), con 21.113 imágenes reales reservadas para validación. No se documentan fases de RLHF ni DPO: es un ajuste supervisado multi-etiqueta sobre un backbone preentrenado. La versión anterior, `v0.9-preview` (runs `s1-v3*`), con 28 etiquetas positivas y 4 negativas en un esquema heredado de dos partes, permanece fijada en su etiqueta de git.

## Capacidades

- Clasificación multi-etiqueta de imágenes con 30 etiquetas agrupadas en seis bloques: sexual explícito (8), borderline no bloqueante (6), violencia y otros daños (6), medio de la imagen (4), contexto (4) y sujeto (2).
- Salida de probabilidades calibradas en [0, 1] por etiqueta, aptas para umbralizado configurable.
- Perfiles de decisión NSFW conscientes del estilo de la imagen: `gate` (FPR objetivo 3 %), `block` (1 %) y `strict` (0,1 %), con umbrales distintos para fotografías y dibujos.
- Detección del medio de la imagen (`photo`, `render_3d`, `drawing`, `doodle`) que permite enrutar o tratar de forma distinta ilustraciones y fotografías.
- Etiquetas de contexto (`fine_art`, `artistic_nude`, `medical`, `censored`) para modular la política antes de bloquear.
- Cuatro guardas semánticas multiparte opcionales activables con `semantic_guards=True`, orientadas a falsos positivos en producción.
- Modo `allow_medical=True` para eximir diagramas médicos 2D.
- Integración con el ecosistema Hugging Face (`huggingface_hub`) y distribución en safetensors y ONNX.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión generativa ni capacidades de audio.

## Casos de uso

- Moderación de subidas de usuario en plataformas UGC: el modelo puntúa cada imagen contra las 30 etiquetas y permite aplicar el perfil `block` (1 % de FPR objetivo) para bloquear automáticamente contenido sexual explícito con una tasa de detección del 98,38 % en fotos y del 76,12 % en dibujos.
- Enrutado a revisión humana con el perfil `gate` (3 % de FPR): útil como primera capa de filtrado que reenvía a moderadores solo las imágenes con puntuaciones altas, reduciendo el volumen de revisión manual con una detección del 99,68 % en fotos explícitas.
- Difuminado o blur selectivo en lugar de bloqueo: al disponer de etiquetas separadas para `vision/nudity/breasts`, `vision/nudity/buttocks` o `vision/sexual/suggestive`, se puede aplicar censura parcial en lugar de rechazo total de la imagen.
- Plataformas de arte y museos digitales: las etiquetas `vision/context/fine_art`, `vision/context/artistic_nude` y la distinción foto/dibujo permiten aplicar políticas más permisivas a ilustraciones y obras de arte, compensando la caída de detección en dibujos mediante umbrales específicos (`0.8885` en `gate` frente a `0.0422` en fotos).
- Documentación médica o científica: el modelo etiqueta `vision/context/medical` y ofrece `allow_medical=True` para eximir diagramas médicos 2D (dibujo con puntuación >= 0,85 y etiqueta médica >= 0,25), evitando bloqueos indebidos de material clínico en plataformas editoriales o educativas.
- Detección de símbolos de odio y contenido violento en foros: las etiquetas `vision/hate/symbols`, `vision/violence/weapons` y `vision/abuse/drugs` permiten construir reglas de escalado a revisión humana o a políticas de comunidad específicas.
- Servicios de moderación como API: el modelo alimenta NotSoAPI y NotSoBot, y puede desplegarse detrás de un microservicio de clasificación para terceros que necesiten una capa de seguridad propia bajo licencia Apache 2.0.
- Filtrado previo a datasets de entrenamiento: al ser un clasificador independiente, puede ejecutarse sobre corpus de imágenes antes de incorporarlas a pipelines de entrenamiento multimodal para descartar contenido no deseado.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de detección y tasas de falsos positivos sobre el conjunto de validación real de 21.113 imágenes (309 explícitas y 7.791 fotos seguras; 4.896 explícitas y 8.117 dibujos seguros), no benchmarks académicos estándar.

| Perfil | FPR objetivo | Umbral foto | Umbral dibujo | Explícitas detectadas (foto) | Explícitas detectadas (dibujo) |
|---|---|---|---|---|---|
| `gate` | 3 % | 0,0422 | 0,8885 | 99,68 % | 89,67 % |
| `block` | 1 % | 0,3806 | 0,9567 | 98,38 % | 76,12 % |
| `strict` | 0,1 % | 0,9298 | 0,9944 | 90,94 % | 23,53 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es coherente con la naturaleza de clasificador de imágenes del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 1.633,7 MiB, por lo que FP32 ronda los 1,7 GB de memoria y FP16/BF16 aproximadamente 0,85 GB; sumando el pico de activaciones del tower de SigLIP 2 a 384 px, un presupuesto de 2-4 GB de VRAM es razonable.
- GPU recomendadas: cabe en cualquier GPU de consumo con al menos 4 GB de VRAM, como RTX 3060, RTX 4060 o superiores; para procesamiento por lotes a gran escala se recomiendan A10, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en toda la gama de GPUs NVIDIA con 4 GB o más; también es viable en CPU para cargas de baja concurrencia, aunque con mayor latencia.
- Opciones de despliegue: PyTorch mediante el script `notsosafety_vision.py` del propio repositorio; ONNX para inferencia optimizada en CPU o GPU; y servicios propios de la familia (NotSoBot, NotSoAPI). No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de lenguaje.
- Latencia y throughput: no disponible (la model card no publica tiempos de inferencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety vision large (`v0.10-preview`) | 428 M | Imagen 384 × 384 px | Clasificación multi-etiqueta de 30 etiquetas de seguridad | Apache 2.0 | Hugging Face, safetensors y ONNX |
| NotSoSafety vision small | No disponible | No disponible | Clasificación de seguridad de imágenes | No disponible en los datos proporcionados | Hugging Face (`NotSoCompany/notsosafety-vision-small`) |
| NotSoSafety vision nano | No disponible | No disponible | Clasificación de seguridad de imágenes | No disponible en los datos proporcionados | Hugging Face (`NotSoCompany/notsosafety-vision-nano`) |
| `google/siglip2-so400m-patch14-384` (base) | Original SO400M | Imagen 384 × 384 px | Clasificación imagen-texto de propósito general | No disponible en los datos proporcionados | Hugging Face |

La comparativa con clasificadores NSFW de terceros no está disponible en la información proporcionada: no se han encontrado en la búsqueda datos de parámetros, contexto, rendimiento ni licencia de alternativas comparables. La familia NotSoSafety vision small y nano es la alternativa más directa dentro del mismo ecosistema, pensada presumiblemente para entornos con menos recursos, aunque la información disponible no detalla sus especificaciones.

## Limitaciones y advertencias

- No es un clasificador de CSAM: la etiqueta `vision/subject/minor` es únicamente una señal de enrutado que envía imágenes posiblemente sensibles a revisión humana, no una detección de abuso infantil.
- No debe usarse como única capa de seguridad en contextos donde los falsos negativos tengan un coste alto; incluso el perfil `gate` produce un 0,32 % de fallos en fotos explícitas y un 10,33 % en dibujos explícitos.
- El rendimiento en dibujos explícitos cae drásticamente al endurecer el umbral: 89,67 % en `gate`, 76,12 % en `block` y 23,53 % en `strict`.
- Etiquetas con muy pocos ejemplos positivos en validación: `vision/violence/self_harm` solo tiene 3 imágenes positivas, `vision/abuse/drugs` 39 y `vision/hate/symbols` 67; las tres llevan un suelo mínimo de 0,25 en `thresholds.json`, lo que indica baja fiabilidad estadística de esos umbrales.
- El modelo no infiere ni debe usarse para inferir raza, tono de piel, género o identidad: ninguna de esas categorías forma parte de las etiquetas.
- Riesgo de alucinación en el sentido de falsos positivos sobre contenido legítimo: la model card documenta cuatro guardas semánticas específicas para mitigar falsos positivos en fetichismo extremo, actos sexuales en fotos, sexo animal y pecho masculino, lo que da una idea de los modos de fallo más frecuentes.
- Las guardas semánticas están desactivadas por defecto (`semantic_guards=False`); para reproducir el comportamiento de NotSoBot y NotSoAPI hay que activarlas explícitamente.
- Los umbrales de ejemplo están preconfigurados para los tres perfiles documentados; salirse de ellos exige recalibrar sobre datos propios.
- Compatibilidad de idioma: solo inglés (`en`), por lo que sistemas de captions o documentación en otros idiomas no están cubiertos por la model card.
- Compatibilidad de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del backbone SigLIP 2 por separado.
- El modelo se encuentra en versión preview (`v0.10-preview`) y la release anterior (`v0.9-preview`) usa un esquema de etiquetas distinto, por lo que hay que fijar la revisión correcta al integrar.
- El repositorio ocupa 9,5 GB, lo que indica la presencia de múltiples artefactos (safetensors, ONNX, posiblemente revisión anterior), y requiere espacio y ancho de banda considerables al descargarlo.
- El modelo no publica datos de latencia ni throughput, por lo que el dimensionamiento de infraestructura debe medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Dataset de benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Dataset de etiquetas de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-labels
- Dataset de imágenes sintéticas (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-synthetic
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Miembro de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Miembro de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
