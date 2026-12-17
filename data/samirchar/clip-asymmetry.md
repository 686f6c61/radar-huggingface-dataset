# samirchar/clip-asymmetry

## Resumen

`samirchar/clip-asymmetry` es una coleccion de 30 modelos CLIP (Contrastive Language-Image Pretraining) de doble codificador entrenados sobre el dataset CC12M, publicados por Samir Char, Carles Domingo-Enrich y Randall Balestriero como acompanamiento del articulo *Bigger Text Encoders Can Hurt CLIP Zero-Shot Performance* (TMLR, 2026). El objetivo no es ofrecer un modelo listo para produccion, sino servir de banco de pruebas para estudiar como el reparto de capacidad entre el codificador de vision y el de texto afecta al rendimiento downstream.

La publicacion consiste en una rejilla de 5 x 6 combinaciones: cinco codificadores visuales (`ViT-Tiny-16`, `ViT-Atto-16`, `ViT-B-16`, `ViT-Giant-16`, `ViT-Colossal-16`) cruzados con seis codificadores de texto (`Femto`, `Nano`, `Atto`, `Tiny`, `Base`, `Giant`). Cada combinacion reside en una carpeta `{VisionEncoder}--{TextEncoder}` con un `params.txt` y un checkpoint `checkpoints/epoch_latest.pt`. El repositorio ocupa 66,3 GB y esta liberado bajo licencia MIT.

Su relevancia actual es metodologica: cuestiona la practica habitual de escalar ambos codificadores de forma simetrica y muestra que ampliar el codificador de texto puede degradar el rendimiento zero-shot de CLIP. Las arquitecturas son personalizadas y no forman parte del registro estandar de OpenCLIP, por lo que requieren instalar el repositorio de codigo del autor para registrarlas antes de cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de doble codificador: codificador de imagen ViT (parche 16) y codificador de texto Transformer |
| Parametros totales | no disponible (varia por combinacion en la rejilla 5 x 6) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` (`checkpoints/epoch_latest.pt` por combinacion) |

Variantes de la rejilla:

- Codificadores visuales: `ViT-Tiny-16`, `ViT-Atto-16`, `ViT-B-16`, `ViT-Giant-16`, `ViT-Colossal-16`.
- Codificadores de texto: `Femto`, `Nano`, `Atto`, `Tiny`, `Base`, `Giant`.
- Tamano de imagen de entrenamiento: 224 x 224.

## Arquitectura y entrenamiento

Cada modelo es un CLIP clasico de dos torres: un Vision Transformer con parches de 16 x 16 para las imagenes y un Transformer para el texto, entrenados con objetivo contrastivo de emparejamiento imagen-texto. La innovacion no esta en la arquitectura sino en el diseno experimental: se varian de forma independiente las tallas de ambos codificadores para aislar el efecto de la capacidad de cada modalidad, en lugar de escalar ambos de forma proporcional como en las recetas convencionales.

El entrenamiento se realizo con el framework OpenCLIP sobre CC12M (`pixparse/cc12m-wds`) usando las caption originales, durante 35 epocas, con batch size 256, optimizador AdamW, learning rate 1e-3, weight decay 0.5, 1339 pasos de calentamiento y precision mixta (amp). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el paradigma es puramente contrastivo auto-supervisado.

## Capacidades

- Clasificacion de imagenes zero-shot: asignar etiquetas textuales arbitrarias a una imagen sin fine-tuning.
- Recuperacion imagen-texto y texto-imagen (image-text retrieval).
- Representaciones conjuntas imagen-texto utiles para linear probing y evaluacion de transferencia.
- Estudio de escalado de codificadores y reparto de capacidad entre modalidades.
- Evaluacion sobre suites como ImageNet y sus cambios de distribucion, MSCOCO, Flickr30k y VTAB.
- Soporte exclusivo de ingles en la torre de texto.
- No dispone de generacion de texto, tool calling, modo razonamiento ni capacidades de audio.

## Casos de uso

- Investigacion sobre escalado asimetrico de CLIP: comparar sistematicamente las 30 combinaciones para medir como la talla del codificador de texto afecta a la precision zero-shot en ImageNet y sus variantes de distribucion.
- Clasificacion zero-shot en prototipos academicos: usar, por ejemplo, `ViT-B-16--Base` para etiquetar imagenes con un conjunto de prompts en ingles sin reentrenar, aprovechando que el checkpoint se descarga automaticamente con `hf_hub_download`.
- Recuperacion imagen-texto en experimentos de laboratorio: indexar un corpus de imagenes y consultas textuales en ingles para estudiar el equilibrio entre calidad de recuperacion y coste computacional de cada torre.
- Analisis de linear probes: extraer embeddings de las distintas variantes y entrenar clasificadores lineales para comparar la calidad de las representaciones visuales y textuales por separado.
- Estudio de eficiencia computacional: seleccionar combinaciones con codificador visual grande y codificador de texto pequeno (o viceversa) para medir el compromiso entre coste de inferencia y rendimiento.
- Reproducibilidad de resultados de investigacion: replicar las tablas del articulo de TMLR cargando cada carpeta `{Vision}--{Text}` con `register_models()` y el tokenizador de OpenCLIP.
- Docencia y formacion: ilustrar en un curso de vision-lenguaje el efecto de la asimetria de capacidad entre torres con modelos de distintos tamanos entrenados bajo la misma receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion se realizo en modo zero-shot y con linear probes sobre la suite `clip-benchmark` (ImageNet y sus cambios de distribucion, MSCOCO, Flickr30k, VTAB y otros), pero remite al articulo para los resultados completos y no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende de la combinacion. Las variantes con `ViT-Colossal-16` y codificador de texto `Giant` son las mas exigentes, mientras que `ViT-Atto-16` con `Femto` son las mas ligeras.
- El repositorio completo ocupa 66,3 GB, por lo que conviene descargar solo la carpeta de la combinacion deseada mediante `hf_hub_download`.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano de las variantes mayores se preve el uso de GPU de datacenter (A100, H100) para las configuraciones grandes y GPU consumer para las variantes pequenas.
- Cabe en GPU consumer: no disponible de forma explicita; las combinaciones con codificadores `Atto`, `Tiny` o `Femto` son las candidatas razonables.
- Opciones de despliegue: carga via OpenCLIP tras instalar el repositorio `clip-asymmetry` (`pip install -e .`) y registrar las arquitecturas con `register_models()`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `samirchar/clip-asymmetry` | Rejilla de 30 combinaciones; total no disponible | no disponible | Evaluado en clip-benchmark; cifras no publicadas en la ficha | MIT | Hugging Face, requiere repo de codigo |
| CLIP original (OpenAI) | ViT-B/32, ViT-B/16, ViT-L/14 | 77 tokens de texto | Referencia estandar en zero-shot | MIT (pesos) | Abierto |
| OpenCLIP (LAION) | Multiples escalas ViT | 77 tokens de texto | Ampliamente reportado en clip-benchmark | MIT / Apache segun variante | Abierto |
| SigLIP | ViT-B, ViT-L, etc. | Variable | Superior en zero-shot en varios benchmarks | Apache 2.0 | Abierto |

La comparativa cuantitativa con estas alternativas no esta disponible en la informacion proporcionada; la diferencia principal de `clip-asymmetry` es su proposito experimental y la variacion independiente de las tallas de ambos codificadores.

## Limitaciones y advertencias

- Modelos de investigacion: la model card advierte explicitamente de que no estan listos para produccion y no deben usarse en decisiones de alto riesgo.
- Sesgos: entrenados sobre CC12M, un dataset web-scraped, por lo que pueden reflejar los sesgos presentes en esos datos.
- Idioma: solo ingles; los prompts y consultas en otros idiomas no estan soportados de forma fiable.
- Alucinacion: al ser modelos contrastivos de emparejamiento, no generan texto libre, pero pueden producir similitudes espurias entre imagenes y etiquetas.
- Licencia MIT: permite uso comercial, pero la advertencia de "no production-ready" sigue aplicando.
- Integracion: las arquitecturas no son parte de OpenCLIP estandar; es obligatorio instalar el repositorio `clip-asymmetry` para registrarlas antes de cargar los pesos.
- Contexto de texto: la longitud maxima no se especifica; en CLIP convencional suele ser de 77 tokens, pero no se confirma para estas variantes.
- Repositorio de gran tamano (66,3 GB): conviene descargar solo la combinacion necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/samirchar/clip-asymmetry
- Articulo (TMLR, 2026): https://openreview.net/forum?id=xNXsvdAMbJ
- Codigo: https://github.com/samirchar/clip-asymmetry
- Dataset CC12M: https://huggingface.co/datasets/pixparse/cc12m-wds
- OpenCLIP: https://github.com/mlfoundations/open_clip
- CLIP benchmark: https://github.com/LAION-AI/CLIP_benchmark
