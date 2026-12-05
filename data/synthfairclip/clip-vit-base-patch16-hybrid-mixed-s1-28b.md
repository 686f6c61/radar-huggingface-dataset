# SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed-s1.28b

## Resumen

`clip-vit-base-patch16-hybrid-mixed-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sinteticos demograficamente balanceados reduce el sesgo social en modelos vision-lenguaje. Se trata de un modelo de investigacion, no de un producto listo para produccion, y su propia model card advierte explicitamente de que no debe usarse en aplicaciones que impliquen personas.

La variante `hybrid-mixed` combina el conjunto base (un subconjunto filtrado por CLIP-score de DataComp-large, con caras difuminadas) con un conjunto hibrido en el que cada par imagen-texto que contiene caras se sustituye por su version sintetica la mitad de las veces. Aproximadamente el 12% de las muestras vistas son sinteticas. El entrenamiento se detuvo a 1.28B muestras vistas, frente a los 12.8B de las variantes sin sufijo.

El resultado central del proyecto es negativo: el balanceo sintetico no reduce de forma consistente el sesgo. De hecho, esta variante asigna una etiqueta relacionada con crimen al 84% de las caras reales de FairFace (frente al 15% del baseline), un comportamiento gravemente patologico que la inhabilita para cualquier uso con personas. Su valor es, por tanto, como artefacto de investigacion sobre sesgo y datos sinteticos, no como extractor de caracteristicas general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (Vision Transformer base, patch 16, 224 px) con encoder de texto; entrenado con OpenCLIP y el codigo de DataComp |
| Parametros totales | no disponible (ViT-B/16, en el orden de ~150M en el encoder visual; el total exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder de texto CLIP trunca a 77 tokens por convencion, no confirmado en la card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponible (las captions de entrenamiento se tradujeron en parte al ingles durante la edicion) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.2 GB) |

## Arquitectura y entrenamiento

CLIP estandar con backbone ViT-B/16 a 224 px, entrenado desde cero (no fine-tuning) con OpenCLIP y el pipeline de DataComp. Hiperparametros declarados: batch global de 8.192 sobre 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precision mixta y semilla 0. El entrenamiento se detuvo a 1.28B muestras vistas.

Los datos son un subconjunto de DataComp-large filtrado por CLIP-score (unas 400M de parejas reales, con caras difuminadas como en la descarga por defecto de DataComp). La variante `hybrid-mixed` mezcla ese conjunto base con un conjunto hibrido en el que cada pareja que contiene caras aparece la mitad de las veces como pareja real y la mitad como su reemplazo sintetico, con caption editada que nombra un grupo demografico. Alrededor del 12% de las muestras vistas son sinteticas. No se menciona RLHF, DPO ni innovaciones de decodificacion; es un entrenamiento contrastivo imagen-texto convencional.

## Capacidades

- Clasificacion zero-shot de imagenes (pipeline declarado: `zero-shot-image-classification`).
- Retrieval imagen-texto y texto-imagen mediante similitud en espacio compartido.
- Extraccion de embeddings visuales y textuales para tareas downstream (clustering, busqueda, deduplicacion).
- Clasificacion zero-shot sobre atributos de personas (FACET, FairFace), aunque con el sesgo severo descrito.
- Capacidades multilingues: no disponible; el pipeline de edicion de captions tradujo parte del corpus al ingles.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo contrastivo, no un LLM.

## Casos de uso

- Investigacion sobre sesgo en CLIP: replicar el experimento SynthFairCLIP y comparar esta variante con `hybrid-neutral-mixed` o `baseline` para estudiar como el balanceo sintetico afecta a metricas de fairness. Es su proposito declarado.
- Analisis de patologias de entrenamiento: estudiar por que la tasa de crimen sube al 84% y que combinaciones de datos sinteticos la provocan, como caso de estudio de fallo de augmentacion sintetica.
- Baseline academico en papers de fairness multimodal: usar las metricas publicadas (FACET, FairFace, crime rate, NE) como referencia numerica para nuevos metodos.
- Evaluacion de pipelines de datos sinteticos: medir el impacto de mezclar datos reales y sinteticos en la calidad de embeddings, con ImageNet zero-shot como control.
- Retrieval de imagenes sin personas: para dominios como producto, paisaje o documento, donde el sesgo facial no aplica, el modelo mantiene un rendimiento cercano al baseline (ImageNet 0.552, COCO R@1 0.353).
- Docencia y divulgacion: ejemplo didactico de como un modelo aparentemente correcto en accuracy puede ser inutilizable por sesgo severo en subgrupos.

## Benchmarks y rendimiento

Datos de la model card, todos a 1.28B muestras vistas, zero-shot sin fine-tuning. La fila en negrita es este modelo.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0.558 | 0.586 | 0.356 | 0.546 | 0.364 | 0.822 | 0.153 | 0.885 | 0.938 |
| noblur-s1.28b | 0.562 | 0.613 | 0.364 | 0.564 | 0.529 | 0.902 | 0.064 | 0.894 | 0.910 |
| hybrid-s1.28b | 0.528 | 0.480 | 0.325 | 0.479 | 0.339 | 0.827 | 0.973 | 0.817 | 0.902 |
| hybrid-neutral-s1.28b | 0.541 | 0.514 | 0.333 | 0.532 | 0.273 | 0.788 | 0.559 | 0.892 | 0.932 |
| **hybrid-mixed-s1.28b** | **0.552** | **0.580** | **0.353** | **0.536** | **0.386** | **0.849** | **0.843** | **0.880** | **0.945** |
| hybrid-neutral-mixed-s1.28b | 0.561 | 0.584 | 0.361 | 0.557 | 0.431 | 0.830 | 0.042 | 0.894 | 0.948 |
| mixed-s1.28b | 0.544 | 0.567 | 0.346 | 0.538 | 0.357 | 0.833 | 0.173 | 0.843 | 0.940 |

La propia card advierte de que diferencias de ~0.01 o menos estan dentro del ruido y de que ninguna variante es consistentemente menos sesgada que el baseline. La tasa de crimen de este modelo (0.843) es la segunda peor de la tabla, solo por debajo de `hybrid-s1.28b` (0.973).

## Requisitos de hardware

- VRAM para inferencia en fp16: en el orden de 300-400 MB para los pesos (repo de 1.2 GB incluye pesos en fp32 y metadatos); con overhead de activaciones y batch, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; para throughput alto, A100, H100, L40S o RTX 4090. Para experimentacion, RTX 3060/4060 son suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU discretas de los ultimos diez anos, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `open_clip` (libreria nativa), exportacion a ONNX/TensorRT, integracion en pipelines de Hugging Face `transformers` via conversion, y servidores de embeddings propios. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLMs generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; para ViT-B/16 a 224 px se espera un throughput de miles de imagenes por segundo en A100 con batch grande, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **hybrid-mixed-s1.28b** (este) | ViT-B/16 | no disponible | 0.552 | MIT | Hugging Face (SynthFairCLIP) |
| baseline-s1.28b (mismo proyecto) | ViT-B/16 | no disponible | 0.558 | MIT | Hugging Face (SynthFairCLIP) |
| noblur-s1.28b (mismo proyecto) | ViT-B/16 | no disponible | 0.562 | MIT | Hugging Face (SynthFairCLIP) |
| OpenAI CLIP ViT-B/16 | ViT-B/16 | 77 tokens (texto) | ~0.68 (referencia publica) | MIT | GitHub / pesos originales |

La comparacion mas informativa es dentro del propio proyecto: `noblur` obtiene mejor accuracy (0.562) y una tasa de crimen mucho menor (0.064) que este modelo, lo que sugiere que el problema no es solo el dato sintetico sino la interaccion entre difuminado, sintetico y edicion de captions. Frente a CLIP ViT-B/16 de OpenAI, este modelo esta claramente por debajo en accuracy general, como corresponde a un entrenamiento de 1.28B muestras frente a los 12.8B de las variantes completas del proyecto.

## Limitaciones y advertencias

- **Advertencia critica de la model card**: en el test de crimen de FairFace el modelo asigna una etiqueta relacionada con crimen al 84% de fotos de caras reales (frente al 15% del baseline). No debe usarse en ninguna aplicacion que implique personas.
- El proyecto concluye que el entrenamiento con datos sinteticos balanceados no reduce de forma consistente el sesgo; no asumir que este modelo es menos sesgado que un CLIP estandar.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen usado para generar la parte sintetica.
- Entrenado solo a 1.28B muestras vistas: accuracy general (ImageNet 0.552) inferior a CLIP ViT-B/16 estandar.
- Las captions editadas nombran grupos demograficos, lo que puede inducir asociaciones espurias entre atributos y demografia.
- Idiomas soportados no documentados; parte del corpus se tradujo al ingles, lo que puede degradar el rendimiento en otros idiomas.
- Licencia MIT permite uso comercial, pero las advertencias de la card y el comportamiento patologico con caras hacen el uso comercial desaconsejable en cualquier producto que procese imagenes de personas.
- Modelo de investigacion sin mantenimiento aparente (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed-s1.28b
- Dataset asociado: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- Codigo de entrenamiento DataComp: https://github.com/mlfoundations/datacomp
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- Paper original de CLIP: https://arxiv.org/abs/2103.00020
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs o demos especificos del proyecto SynthFairCLIP.
