# nononamnam/silmeLCharLora

## Resumen

SlimeL es un LoRA de personaje para el modelo de generación de imágenes MOSS-Image, desarrollado por el usuario nononamnam y publicado en Hugging Face. Se trata de un adaptador de bajo rango que especializa el modelo base en la representación consistente de un personaje anime original llamado SlimeL, activado mediante la palabra clave `slmel`. No es un modelo autónomo: requiere cargar el UNet y el codificador de texto de MOSS-Image junto con el adaptador para funcionar.

El adaptador está pensado para el ecosistema ComfyUI y se distribuye en formato safetensors con las claves de atención Q/K/V separadas, lo que obliga a usar un nodo específico (`MOSSLoraSplitQKV`) que las recombina al cargar. El autor documenta una receta de inferencia validada localmente sobre una RTX 5060 Ti de 16 GB con cuantización INT8 tanto del UNet como del codificador de texto Qwen3.5-9B, sin necesidad de encoder en BF16.

El modelo es relevante para quienes trabajan con MOSS-Image y necesitan generar un personaje concreto de forma reproducible, con rasgos definidos (ojos rojos, delineado marcado, pasador de pelo rojo, tocado blanco con volantes y goteo negro en las puntas del cabello). Se publican tres checkpoints (1000, 1500 y 2000 pasos) y el autor recomienda empezar por el de 1500 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el transformer de difusion MOSS-Image |
| Parametros totales | no disponible (el repo pesa 0,8 GB; el adaptador no declara recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | INT8 validado en el modelo base (UNet y encoder); el LoRA se distribuye en safetensors, presumiblemente BF16/FP16 (no confirmado) |
| Idiomas soportados | no disponible (las prompts de ejemplo estan en ingles; el texto del modelo base no se detalla) |
| Licencia | no disponible como licencia formal; la model card indica uso para creacion personal y secundaria con atribucion |
| Formato de pesos | safetensors (claves con punto, Q/K/V separadas) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre MOSS-Image, un modelo de difusion de tipo transformer (DiT) para text-to-image. El entrenamiento se realizo con el modelo base `moss_image_base_bf16`, con el codificador de texto congelado, sobre un conjunto de 66 imagenes anotadas del personaje, usando el entrenador KohakuMossTrainer. Se publican tres checkpoints a 1000, 1500 y 2000 pasos de entrenamiento.

La particularidad tecnica mas relevante es el formato de las claves: el LoRA conserva las proyecciones Q, K y V separadas, de modo que al cargarlo con un cargador LoRA convencional parte de los pesos puede quedar sin aplicar. El autor documenta que el nodo `MOSSLoraSplitQKV` recombina las claves (756 claves originales, 504 adaptadas, 168 parches efectivos). Tambien se incluye un script de conversion para adaptar exportaciones originales de KohakuMoss con claves separadas por guion bajo.

## Capacidades

- Generacion de imagenes de un personaje anime original con identidad consistente mediante la palabra clave `slmel`.
- Reproduccion de rasgos concretos del personaje: ojos rojos, delineado marcado, pasador rojo, tocado blanco con volantes y goteo negro en las puntas del cabello.
- Control de escena y composicion anadiendo acciones, encuadres y localizaciones tras la cadena base `slmel, woman,anime`.
- Compatibilidad con el pipeline de ComfyUI mediante nodos especificos de MOSS-Image (carga de UNet, CLIP, VAE y muestreo SD3).
- Funcionamiento con cuantizacion INT8 del modelo base, lo que reduce los requisitos de memoria.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un adaptador de generacion de imagen).
- Capacidades multilingues: no documentadas; los ejemplos de prompt estan en ingles.

## Casos de uso

- Ilustracion de personaje para proyectos personales: cargando el LoRA de 1500 pasos con fuerza 1.0 y el prompt `slmel, woman,anime` se obtiene una representacion reconocible del personaje para fan art o narrativa propia.
- Generacion de variaciones de escena: manteniendo la cadena base y anadiendo descripciones como `waist-up portrait in a warmly lit cafe` o `full-body view, standing on a rainy city street at night`, se producen ilustraciones contextualizadas sin perder la identidad.
- Creacion de hojas de personaje: combinando distintos encuadres y poses con el mismo seed se pueden generar vistas coherentes del personaje para documentacion de proyecto.
- Prototipado visual en ComfyUI: el flujo validado (UNet INT8, CLIP Qwen3.5-9B INT8, VAE flux2) permite iterar rapidamente en una GPU de consumo de 16 GB como la RTX 5060 Ti.
- Integracion en pipelines de generacion por lotes: al ser un safetensors compatible con ComfyUI, puede encadenarse en flujos automatizados que generen multiples imagenes del personaje con variaciones controladas.
- Comparativa de checkpoints: los tres pesos publicados (1000, 1500, 2000 pasos) permiten evaluar el equilibrio entre fidelidad al personaje y flexibilidad creativa segun la fuerza aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente documenta una validacion cualitativa local sobre RTX 5060 Ti 16 GB con INT8 y una tabla de prompts comparando la fidelidad del personaje segun la cadena de texto empleada.

## Requisitos de hardware

- VRAM estimada: el autor valida el flujo completo en una RTX 5060 Ti de 16 GB con UNet INT8 y encoder Qwen3.5-9B INT8, sin encoder en BF16.
- GPU recomendadas: RTX 5060 Ti 16 GB (validada por el autor); previsiblemente cualquier GPU consumer con 16 GB o mas y soporte para INT8.
- Cabe en GPU consumer: si, segun la validacion del autor en 16 GB.
- Opciones de despliegue: ComfyUI 0.36.0 con los nodos `MOSSImageUNETLoader`, `MOSSImageCLIPLoader`, `MOSSLoraSplitQKV`, `ModelSamplingSD3`, `SkipLayerGuidanceDiTSimple`, `EmptyFlux2LatentImage`, `KSampler`, `VAEDecode` y `VAELoader`. No se documentan otros runners (vLLM, llama.cpp, TGI no aplican a difusion).
- Latencia y throughput: no disponibles. La receta validada usa 50 pasos, CFG 3.0, sampler euler y scheduler simple a 1024x1024.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimeL (este) | LoRA de personaje sobre MOSS-Image | no disponible (repo 0,8 GB) | no aplica | no disponible (uso personal/secundario con atribucion) | Hugging Face, 0 descargas |
| MOSS-Image (base) | DiT text-to-image | no disponible en la informacion | no aplica | no disponible | Hugging Face (OpenMOSS-Team) y Comfy-Org |
| Otros LoRA de personaje para MOSS-Image | Adaptadores de bajo rango | variable | no aplica | variable | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta formalmente declarada; la model card solo indica uso para creacion personal y secundaria con atribucion, lo que genera incertidumbre para uso comercial.
- El LoRA no funciona con un cargador LoRA estandar: requiere `MOSSLoraSplitQKV`, y un montaje incompleto puede pasar desapercibido sin errores.
- La validacion se limita a un unico seed (20261204), una configuracion concreta y una GPU; el autor advierte que no representa todos los seeds, formatos ni combinaciones de modelos.
- El prompt `slmel` por si solo puede generar el logotipo del personaje sin figura humana; no se recomienda como unica entrada de validacion.
- El tocado de doncella puede aparecer sin pedirlo, especialmente al cambiar de vestuario; la identidad y el control de la ropa son independientes.
- El checkpoint de 2000 pasos no fue validado con el flujo de prompt corto documentado.
- Riesgo de sesgos y alucinacion visual propio de los modelos de difusion: no hay evaluacion publicada al respecto.
- No se documentan capacidades multilingues ni soporte de idiomas distintos del usado en los ejemplos (ingles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nononamnam/silmeLCharLora
- Modelo base MOSS-Image: https://huggingface.co/OpenMOSS-Team/MOSS-Image
- Repositorio de archivos de MOSS-Image para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
