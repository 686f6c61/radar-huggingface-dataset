# Zenseact/j3pa-1b

## Resumen

J3PA-1B es un codificador auto-supervisado de nubes de puntos LiDAR desarrollado por Zenseact (Suecia), orientado a conduccion autonoma. Forma parte de la familia J3PA, de la que es el modelo de mayor tamano (1.015 millones de parametros) y del cual se destilan las variantes Tiny (9,8 M), Small (42,4 M) y Large (134,6 M). El modelo genera caracteristicas de proposito general para cada punto de un escaneo LiDAR, que despues se emplean en tareas downstream como segmentacion semantica o panoptica y deteccion de objetos 3D, ya sea en modo congelado (linear probing) o con fine-tuning.

A diferencia de los modelos destilados, J3PA-1B se entreno exclusivamente con un tamano de voxel de 5 cm y no recibe el tamano de voxel como entrada, lo que lo convierte en la referencia de maxima calidad de la familia. La arquitectura procesa las nubes en cinco etapas jerarquicas con voxeles que duplican su tamano en cada nivel, y produce un vector de 4.992 canales por punto al concatenar las caracteristicas de las cinco etapas.

Es relevante para investigadores y equipos de percepcion que necesitan representaciones 3D reutilizables sin reentrenar desde cero, con licencia Apache 2.0 y pesos en safetensors compatibles con `transformers` (requiere `trust_remote_code=True` por los kernels CUDA personalizados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador jerarquico de nubes de puntos LiDAR (5 etapas, voxelizacion multi-escala) |
| Parametros totales | 1.015.068.931 (1,01 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de texto); entrada de N puntos por nube, sin limite fijo documentado |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No aplica (modelo de vision 3D / nubes de puntos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con codigo personalizado y kernels CUDA) |

## Arquitectura y entrenamiento

J3PA-1B es un codificador que voxeliza la nube de puntos y la procesa en cinco etapas, donde los voxeles de la etapa s tienen 2^s veces el tamano de voxel base (5 cm). La salida por punto concatena las caracteristicas de las cinco etapas en orden de la mas profunda a la mas superficial: 1664 + 1536 + 1024 + 512 + 256 = 4.992 canales. Tambien expone caracteristicas por voxel de la primera etapa, mas economicas para tareas densas, y por etapa (`features[s]`, `positions[s]`, `batch_indices[s]`, `up_indices[s]`).

El entrenamiento es auto-supervisado (self-supervised learning) con un enfoque predictivo, segun el titulo del paper "J3PA: A Predictive Approach to Self-Supervised 3D Representation Learning on Point Clouds". El modelo agrupa puntos mediante curvas de relleno del espacio (space-filling curves) para construir los grupos de atencion; en modo entrenamiento randomiza el orden de dichas curvas, replicando el regimen de preentrenamiento. No se documentan en la informacion disponible el numero de tokens/puntos de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF/DPO (no aplicable a este tipo de modelo). J3PA-1B sirve como modelo profesor para destilar las variantes Tiny, Small y Large.

## Capacidades

- Extraccion de caracteristicas por punto para nubes de puntos LiDAR (feature extraction), con 4.992 canales por punto por defecto.
- Salida configurable por etapas: `point_features(0)` devuelve solo la etapa mas fina (256 canales); `point_features([0, -1])` permite elegir etapas concretas.
- Caracteristicas por voxel (`voxel_features`) para tareas densas con menor coste.
- Procesamiento por lotes: acepta una lista de nubes y permite dividir las caracteristicas por nube.
- Soporte de multiples barridos apilados mediante el canal `age` (segundos desde el barrido del punto hasta el mas reciente).
- Entrada con 5 columnas: `age`, `x`, `y`, `z`, `intensity` (intensidad 0-255).
- Uso en modo congelado (linear probing) o con fine-tuning como cualquier modulo de PyTorch.
- No soporta tool calling, agentes, texto, vision 2D ni audio: es un codificador 3D puro.

## Casos de uso

- Segmentacion semantica de escenas LiDAR: usar las caracteristicas por punto congeladas y entrenar una cabeza lineal encima, aprovechando los 4.992 canales para separar clases como carretera, vehiculos, peatones o vegetacion.
- Segmentacion panoptica 3D: combinar caracteristicas por voxel (mas economicas) con un decodificador para instancias y semantica en pipelines de etiquetado automatico de datos.
- Deteccion de objetos 3D: emplear las caracteristicas como backbone congelado de un detector (tipo center-based o anchor-based) para reducir el coste de entrenamiento sobre nuScenes u otros datasets.
- Preetiquetado y anotacion asistida: generar caracteristicas de alta calidad para clustering o clasificacion previa, acelerando la revision humana de grandes volubmenes de escaneos.
- Destilacion y transferencia: usar J3PA-1B como profesor para entrenar variantes mas ligeras (Tiny, Small, Large) o modelos propios con menos recursos.
- Investigacion en representaciones 3D: evaluacion de linear probing con las cinco etapas concatenadas como referencia reproducible en estudios de self-supervised learning.
- Procesamiento de nubes multi-barrido: apilar varios sweeps con su `age` para tareas que se benefician de informacion temporal agregada, como la deteccion en condiciones de oclusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion de linear probing con las caracteristicas de las cinco etapas concatenadas, pero no incluye cifras numericas (mIoU, NDS, etc.) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,1 GB en safetensors; en fp32 los 1,01 B de parametros requieren aproximadamente 4 GB solo para pesos, mas activaciones y kernels CUDA. En fp16/bf16 se reduce a unos 2 GB de pesos.
- GPU recomendadas: tarjetas con soporte CUDA y memoria suficiente; se requiere GPU (el ejemplo oficial usa `.cuda()`). Para inferencia comoda, una RTX 4090 (24 GB) o superiores (A100, H100) dejan margen para lotes grandes.
- Cabe en GPU de consumo: si, en principio, dado el tamano de pesos; no se documentan requisitos minimos exactos ni pruebas en GPUs de gama baja.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por los kernels CUDA incluidos). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J3PA-1B | 1,01 B | Codificador LiDAR auto-supervisado | Nubes de puntos, 5 etapas, voxel 5 cm | Apache 2.0 | Hugging Face |
| J3PA-Large | 134,6 M | Codificador LiDAR (destilado) | Nubes de puntos, voxel como entrada | Apache 2.0 | Hugging Face |
| J3PA-Small | 42,4 M | Codificador LiDAR (destilado) | Nubes de puntos, voxel como entrada | Apache 2.0 | Hugging Face |
| J3PA-Tiny | 9,8 M | Codificador LiDAR (destilado) | Nubes de puntos, voxel como entrada | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con codificadores LiDAR de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- J3PA-1B se entreno solo con voxel de 5 cm; otros tamanos de voxel funcionan pero constituyen extrapolacion y pueden degradar la calidad de las caracteristicas.
- Requiere `trust_remote_code=True` y ejecucion en GPU con kernels CUDA propios; no es un modelo estandar de `transformers` sin codigo personalizado.
- La entrada debe ser un tensor float32 en CUDA con las cinco columnas en el orden especificado (`age`, `x`, `y`, `z`, `intensity`); un formato incorrecto produce resultados invalidos.
- La intensidad debe estar en escala 0-255 (multiplicar por 255 las intensidades 0-1 de algunos sensores).
- Es un extractor de caracteristicas, no un modelo generativo: no produce texto, codigo ni respuestas, y no soporta tool calling ni agentes.
- Riesgo de sesgo ligado a los datos de entrenamiento (no documentados en la informacion disponible): el rendimiento puede degradarse en sensores, densidades o entornos distintos a los vistos en preentrenamiento.
- No se documentan limites de numero de puntos por nube ni comportamiento en escenas extremas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las dependencias de los kernels incluidos.
- Descargas muy bajas (98) y sin likes en el momento de la consulta: ecosistema pequeno, menos validacion externa y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenseact/j3pa-1b
- Paper (arXiv): https://arxiv.org/abs/2611.35165
- Codigo: https://github.com/PaulineNasslander/J3PA
- J3PA-Tiny: https://huggingface.co/Zenseact/j3pa-tiny
- J3PA-Small: https://huggingface.co/Zenseact/j3pa-small
- J3PA-Large: https://huggingface.co/Zenseact/j3pa-large
