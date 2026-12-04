# ShuhongZheng/squeeze-mllm-subject-gen

## Resumen

Squeeze-MLLM-Subject-Gen es un adaptador de generación de imágenes condicionada por sujeto, publicado por ShuhongZheng, que permite reproducir un sujeto concreto (una persona, un objeto, una mascota) en una escena nueva a partir de una fotografía de referencia y un prompt de texto. No es un modelo independiente: se trata de un adaptador de bajo rango (LoRA) que se acopla al modelo de difusión FLUX.1-dev y utiliza las representaciones internas de InternVL3-8B, un modelo multimodal de lenguaje y visión, como fuente de información sobre el sujeto.

La propuesta técnica del trabajo, descrita en el artículo arXiv:2605.26111, consiste en "exprimir" la capacidad de un MLLM (modelo de lenguaje y visión de gran tamaño) para extraer características identitarias del sujeto, en lugar de depender exclusivamente de codificadores visuales tipo CLIP. El adaptador se denomina "double-LAP" en la model card y se distribuye como un único fichero safetensors de 2,33 GB.

Es relevante porque aborda uno de los problemas abiertos de la generación de imágenes personalizada: preservar la identidad del sujeto sin sacrificar la fidelidad al prompt de texto. El modelo reporta métricas en DreamBench (CLIP-I 0,8443, DINO-I 0,7482, CLIP-T 0,3010), aunque el proyecto es muy reciente, tiene cero descargas y no declara licencia ni idiomas soportados, lo que limita su uso en producción a corto plazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (double-LAP) sobre el transformer de difusion FLUX.1-dev, condicionado por representaciones de InternVL3-8B y del codificador de texto CLIP ViT-L/14 |
| Parametros totales | No disponible (el adaptador ocupa 2,33 GB en safetensors; los modelos base suman varios miles de millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors de precision original) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (fichero `dit_lora.safetensors`, SHA-256 `d4c8d6fccc092fe599523875ce22b8d321c42daff44d452c7ab0eb0135b1bd85`) |

## Arquitectura y entrenamiento

El sistema combina tres componentes: FLUX.1-dev como modelo de difusion generador de imágenes, InternVL3-8B como extractor de características del sujeto de referencia y CLIP ViT-L/14 como codificador del prompt textual. El adaptador entrenado es un LoRA sobre el transformer de difusion (denominado `dit_lora`), que inyecta la información del sujeto en el proceso de generación. La model card menciona un diseño "double-LAP" y un entrenamiento en dos etapas (`2nd_stage`), con un checkpoint final en el paso 54.600 y un learning rate constante.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un adaptador de generación de imágenes. Tampoco se detalla la innovación concreta del mecanismo double-LAP más allá de su nombre y de su función: aprovechar las representaciones del MLLM para preservar la identidad del sujeto. El código de inferencia y evaluación está publicado en el repositorio `zsh2000/mllm_dit`.

## Capacidades

- Generación de imágenes condicionada por sujeto: reproduce un sujeto concreto en escenas nuevas a partir de una foto de referencia y un prompt de texto.
- Transferencia de identidad: mantiene rasgos del sujeto (personas, objetos, animales) en contextos visuales distintos.
- Control mediante lenguaje natural: el prompt de texto define la escena, el estilo y la composición.
- Evaluación estandarizada en DreamBench con métricas CLIP-I, CLIP-T y DINO-I.
- Integración con el ecosistema FLUX.1-dev: reutiliza el VAE y el pipeline de difusión del modelo base.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Creación de contenido publicitario personalizado: generar al mismo modelo o producto en múltiples escenarios (playa, estudio, oficina) a partir de una única foto de referencia, manteniendo coherencia de identidad entre piezas.
- Ilustración editorial y de moda: situar a un personaje recurrente en distintas escenas de una serie o cómic, reduciendo el trabajo manual de retoque.
- Prototipado de productos de consumo: colocar un objeto concreto (una silla, una zapatilla) en ambientes de uso realistas para catálogos y fichas de producto.
- Generación de avatares y contenido para redes sociales: producir variaciones de un mismo personaje con estilos y fondos distintos a partir de una foto.
- Investigación en generación personalizada: servir como referencia reproducible (con métricas DreamBench y comandos de evaluación publicados) para comparar métodos de preservación de identidad.
- Pruebas de concepto en estudios de diseño: iterar rápidamente sobre composiciones con un sujeto fijo sin reentrenar el modelo de difusión completo.
- Docencia y divulgación: demostrar cómo un MLLM puede aportar información semántica a un pipeline de difusión, dado que el código y los pesos están disponibles.

## Benchmarks y rendimiento

Resultados en DreamBench (750 imágenes; scorer CLIP ViT-B/32 y DINO v1 ViT-S/16):

| Ejecución | Imágenes | CLIP-I | CLIP-T | DINO-I |
|---|---:|---:|---:|---:|
| Evaluación original | 750 | 0,8443 | 0,3010 | 0,7482 |
| Reproducción de la release en H100 | 750 | 0,8436 | 0,3010 | 0,7477 |

No se han publicado en la información disponible comparaciones numéricas con otros métodos de generación condicionada por sujeto.

## Requisitos de hardware

- El adaptador pesa 2,33 GB, pero la inferencia requiere cargar FLUX.1-dev, su autoencoder, InternVL3-8B y el codificador CLIP ViT-L/14 de forma simultánea, lo que eleva el consumo de VRAM muy por encima del tamaño del LoRA.
- GPU recomendadas: la reproducción oficial se realizó en una NVIDIA H100; por el tamaño combinado de los modelos base, se recomienda A100 80 GB o H100 para ejecución cómoda.
- En GPUs de consumo (RTX 4090 de 24 GB) es probable que no quepa el pipeline completo sin cuantización u offloading; no se dispone de datos confirmados al respecto.
- Opciones de despliegue: el repositorio oficial (`generate.py` en `zsh2000/mllm_dit`) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un pipeline de difusión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Squeeze-MLLM-Subject-Gen (este) | Adaptador LoRA sobre FLUX.1-dev + InternVL3-8B | No disponible (LoRA de 2,33 GB) | No disponible | No disponible | Hugging Face, 0 descargas |
| FLUX.1-dev (modelo base) | Difusión texto-imagen | No disponible en la información | No disponible | No disponible en la información | Ampliamente disponible |
| InternVL3-8B (modelo base) | MLLM | 8 000 millones (aproximado por nombre) | No disponible en la información | No disponible en la información | Hugging Face (OpenGVLab) |

No se dispone de datos suficientes para comparar rendimiento con alternativas de generación condicionada por sujeto (por ejemplo, métodos basados en IP-Adapter o DreamBooth), ya que la información proporcionada no incluye esas cifras.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; además, al depender de FLUX.1-dev, hereda las restricciones de licencia de ese modelo base.
- Proyecto sin tracción: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado en Hugging Face.
- Idiomas no especificados: se desconoce el comportamiento multilingüe de los prompts.
- Riesgo de alucinación visual y de deriva de identidad: como todo método de generación personalizada, puede alterar rasgos del sujeto o inventar detalles no presentes en la referencia.
- Sesgos: no documentados, pero heredables de los datasets de entrenamiento de FLUX.1-dev, InternVL3-8B y CLIP.
- Dependencia de múltiples modelos base: el despliegue requiere descargar y coordinar cuatro componentes, lo que complica la reproducibilidad y aumenta los requisitos de hardware.
- Descarga del checkpoint desde un repositorio alternativo (`shuhonguoft/ours_1`): conviene verificar el SHA-256 indicado antes de usarlo.
- Sin datos de latencia ni de rendimiento en producción; el uso en entornos reales exige una validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/ShuhongZheng/squeeze-mllm-subject-gen
- Descarga del checkpoint: https://huggingface.co/shuhonguoft/ours_1/resolve/e11eefa82789db501b715b062704d42c07567726/1106_constant_lr_internvl_0_28_double_lap_2nd_stage_uno1m/checkpoint-54600/dit_lora.safetensors?download=true
- Paper: https://arxiv.org/abs/2605.26111
- Página del proyecto: https://zsh2000.github.io/squeeze-mllm-subject-gen/
- Repositorio de código e instrucciones: https://github.com/zsh2000/mllm_dit/tree/code-release-review#environment-setup
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Modelo base InternVL3-8B: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Codificador CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
