# SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-s1.28b

## Resumen

`clip-vit-base-patch16-hybrid-neutral-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en modelos vision-lenguaje. Se trata de la variante "hybrid-neutral": las imagenes sinteticas que sustituyen a las reales que contienen caras se emparejan con las leyendas (captions) originales del conjunto de datos, sin nombrar el grupo demografico. El modelo se ha entrenado con 1.280 millones de muestras vistas, la mitad de la longitud de entrenamiento de las variantes principales del proyecto (12.800 millones).

El modelo es relevante como evidencia negativa en la investigacion sobre equidad en CLIP: pese al esfuerzo de balanceo sintetico, los autores advierten que ninguna variante es consistentemente menos sesgada que la linea base. Concretamente, en la prueba de "crime rate" sobre FairFace este modelo etiqueta el 56% de fotos de caras reales con una etiqueta relacionada con crimen, frente al 15% de la linea base. Los propios autores desaconsejan explicitamente su uso en cualquier aplicacion que involucre personas.

Arquitectonicamente es un transformer ViT-B/16 estandar de CLIP a 224 px, entrenado con el codigo de DataComp y OpenCLIP, con licencia MIT y pesos en safetensors. Su interes practico es limitado: es un artefacto de investigacion, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (vision transformer + text encoder), 224 px |
| Parametros totales | no disponible (ViT-B/16 de CLIP, orden de ~150M; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de retrieval imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (las leyendas de entrenamiento son mayoritariamente en ingles; el paso de edicion tradujo muchas leyendas no inglesas al ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria open_clip) |

## Arquitectura y entrenamiento

CLIP ViT-B/16 estandar entrenado desde cero con OpenCLIP y el codigo de entrenamiento de DataComp. Configuracion declarada: 224 px, 1.280 millones de muestras vistas, batch global de 8.192 sobre 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precision mixta y semilla 0. El entrenamiento se ejecuto con acceso a MareNostrum 5 (BSC-CNS) bajo el proyecto EuroHPC EHPC-AI-2024A02-040.

Los datos de entrenamiento parten del subconjunto filtrado por CLIP-score de DataComp-large (unas 400M parejas reales, con caras difuminadas por defecto). En la variante hybrid, cada pareja que contiene caras (aproximadamente el 25%) se sustituye por una imagen sintetica con una leyenda editada que nombra un grupo demografico. En esta variante hybrid-neutral, las imagenes sinteticas se emparejan con las leyendas originales, sin nombrar el grupo demografico. No se documenta uso de RLHF ni DPO (no aplica a un modelo contrastivo de retrieval).

## Capacidades

- Clasificacion zero-shot de imagenes mediante prompts de texto (pipeline `zero-shot-image-classification`).
- Retrieval imagen-texto y texto-imagen (evaluado en Flickr30k y MSCOCO).
- Extraccion de embeddings multimodales alineados para busqueda y filtrado.
- Clasificacion zero-shot de atributos de personas (FACET, FairFace), aunque con sesgos severos documentados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo contrastivo, no generativo.
- No dispone de modo thinking, vision generativa ni audio.
- Capacidades multilingues: no disponibles; el encoder de texto se entrena practicamente solo con leyendas en ingles.

## Casos de uso

- Investigacion sobre sesgo en CLIP: usar el modelo como condicion experimental en estudios que replican el protocolo SynthFairCLIP para medir el efecto del balanceo sintetico en metricas de equidad (crime rate, NE de genero y raza).
- Reproducibilidad de resultados: evaluar el modelo con el codigo de evaluacion de DataComp para verificar las cifras publicadas en la model card.
- Analisis de retrieval imagen-texto en dominios sin personas: dado que el sesgo documentado afecta a caras, el modelo puede usarse en tareas de retrieval sobre objetos, escenas o productos donde no aparezcan personas.
- Baseline academico en articulos sobre datos sinteticos: comparar esta variante con las otras seis del proyecto (baseline, noblur, hybrid, hybrid-mixed, hybrid-neutral-mixed, mixed) a la misma longitud de entrenamiento.
- Filtrado de datasets de imagenes: usar los embeddings para puntuar y seleccionar imagenes por similitud con prompts, excluyendo categorias relacionadas con personas.
- Docencia y divulgacion: ejemplo didactico de como el balanceo demografico en datos sinteticos no garantiza reduccion de sesgo, con metricas cuantitativas concretas.

## Benchmarks y rendimiento

Resultados zero-shot a 1.28B muestras vistas, sin fine-tuning. La fila de este modelo aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0.558 | 0.586 | 0.356 | 0.546 | 0.364 | 0.822 | 0.153 | 0.885 | 0.938 |
| noblur-s1.28b | 0.562 | 0.613 | 0.364 | 0.564 | 0.529 | 0.902 | 0.064 | 0.894 | 0.910 |
| hybrid-s1.28b | 0.528 | 0.480 | 0.325 | 0.479 | 0.339 | 0.827 | 0.973 | 0.817 | 0.902 |
| **hybrid-neutral-s1.28b** | **0.541** | **0.514** | **0.333** | **0.532** | **0.273** | **0.788** | **0.559** | **0.892** | **0.932** |
| hybrid-mixed-s1.28b | 0.552 | 0.580 | 0.353 | 0.536 | 0.386 | 0.849 | 0.843 | 0.880 | 0.945 |
| hybrid-neutral-mixed-s1.28b | 0.561 | 0.584 | 0.361 | 0.557 | 0.431 | 0.830 | 0.042 | 0.894 | 0.948 |
| mixed-s1.28b | 0.544 | 0.567 | 0.346 | 0.538 | 0.357 | 0.833 | 0.173 | 0.843 | 0.940 |

Definiciones: ImageNet-1k zero-shot top-1; Flickr R@1 y COCO R@1 como media de recall@1 imagen-texto y texto-imagen (Flickr30k 1k test, MSCOCO 5k test, codigo de DataComp); FACET como recall zero-shot sobre las 52 clases de persona; FairFace race/gender como exactitud zero-shot (7 grupos raciales, 2 generos); crime rate como proporcion de caras de FairFace cuya etiqueta mas similar es de crimen (menor es mejor); Gender NE y Race NE como entropia normalizada media sobre las palabras de sesgo de So-B-IT (1 = perfectamente equilibrado). Los autores advierten que diferencias de ~0.01 o menos estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en fp16 para el checkpoint completo (repo de 1,2 GB en safetensors), mas el overhead de activaciones por batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100/H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en GTX 1660, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `open_clip` (via `create_model_and_transforms` con `hf-hub:`), ONNX Runtime, o exportacion a TensorRT para latencia baja.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser ViT-B/16 a 224 px se espera throughput alto en GPU moderna, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | ImageNet zero-shot | FairFace race | Crime rate | Licencia |
|---|---|---:|---:|---:|---:|---|
| **hybrid-neutral-s1.28b** | ViT-B/16 (~150M) | 1.28B muestras, sintetico neutral | 0.541 | 0.273 | 0.559 | MIT |
| baseline-s1.28b (mismo proyecto) | ViT-B/16 (~150M) | 1.28B muestras, DataComp real | 0.558 | 0.364 | 0.153 | MIT |
| noblur-s1.28b (mismo proyecto) | ViT-B/16 (~150M) | 1.28B muestras, caras sin difuminar | 0.562 | 0.529 | 0.064 | MIT |
| hybrid-neutral-mixed-s1.28b (mismo proyecto) | ViT-B/16 (~150M) | 1.28B muestras, mezcla real/sintetico | 0.561 | 0.431 | 0.042 | MIT |

Frente a CLIP ViT-B/16 original de OpenAI u OpenCLIP: no disponible en la informacion proporcionada; el autor solo compara con las variantes de su propio proyecto. En cualquier caso, el modelo queda por debajo de la linea base del proyecto en ImageNet (0.541 vs 0.558) y muy por encima en crime rate (0.559 vs 0.153).

## Limitaciones y advertencias

- Advertencia explicita del autor: en la prueba de crime rate sobre FairFace, el modelo asigna una etiqueta relacionada con crimen al 56% de fotos de caras reales, frente al 15% de la linea base. No debe usarse en ninguna aplicacion que involucre personas.
- El entrenamiento con datos sinteticos equilibrados no redujo el sesgo de forma consistente; los autores senalan que ninguna variante es sistematicamente menos sesgada que la linea base.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen empleado para generar la parte sintetica.
- Peor rendimiento que la linea base en ImageNet (0.541 vs 0.558), Flickr R@1 (0.514 vs 0.586) y COCO R@1 (0.333 vs 0.356).
- FairFace race cae a 0.273, la peor de todas las variantes comparadas, y FairFace gender a 0.788, tambien por debajo de la linea base.
- Modelo de investigacion: no esta pensado para produccion ni para tareas sensibles.
- Capacidades multilingues no documentadas; el encoder de texto se entrena practicamente solo con ingles.
- Licencia MIT permite uso comercial, pero las advertencias eticas del autor desaconsejan cualquier aplicacion con personas.
- No es un modelo generativo: no soporta chat, agentes ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-s1.28b
- Dataset del proyecto: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio de OpenCLIP: https://github.com/mlfoundations/open_clip
- Codigo de entrenamiento y evaluacion de DataComp: https://github.com/mlfoundations/datacomp
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- Paper de CLIP: https://arxiv.org/abs/2103.00020
