# tsolful/Qwen4-35B-A3B-INT4GPTQ-test

## Resumen

Qwen4-35B-A3B-INT4GPTQ-test es una cuantización experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tsolful. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, al que se suma una torre de visión y una tabla de embeddings n-gram de 20.000 millones de parámetros. El resultado es un modelo multimodal image-text-to-text empaquetado específicamente para su uso dentro de ComfyUI como text encoder y potenciador de prompts.

La aportación principal de esta ficha no es el modelo base, sino la receta de cuantización: los expertos enrutados (prácticamente todos los pesos) se han cuantizado a W4A8 con GPTQ por experto, calibrando cada uno de los 256 expertos de cada capa contra la matriz Hessiana de los tokens que el router le envió realmente. Esto reduce el tamaño de 105,8 GiB en bf16 a 41,4 GiB, un 39 % del original, manteniendo atención, expertos compartidos y capas densas en int8.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B con visión en GPUs de consumo alto o en configuraciones con offloading dinámico de VRAM, algo inviable con los pesos en bf16. No obstante, el autor lo marca explícitamente como experimental y advierte de que el loader de ComfyUI para Qwen4 es una implementación independiente y nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (Gated DeltaNet) y atención dispersa, más torre de visión y embeddings n-gram (PLE) |
| Parametros totales | 35B en el modelo base, más 20B de embeddings n-gram (≈55B efectivos) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (expertos, grupo 16, codebook Lloyd-Max 16 niveles), int8 ConvRot (capas densas y atención), W6A8 (lm_head), int8 (tabla n-gram); bf16 en routers, visión y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (41,4 GiB) con metadatos `comfy_quant` por capa |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención lineal Gated DeltaNet con capas de atención dispersa, sobre un esqueleto MoE con 40 capas y 256 expertos enrutados por capa, además de expertos compartidos. Incorpora mecanismos de hyper-connections (gated-residual mixers), un indexador QSA, una cabeza MTP (multi-token prediction) y una tabla de embeddings n-gram de 20B parámetros. La torre de visión habilita la entrada de imágenes y vídeo. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La cuantización se realizó con ComfyUI-INT8-Fast en su rama `testing`. Los expertos enrutados usan W4A8 con codebook compartido y escalas estáticas por grupo, recalibradas mediante GPTQ por experto (damp 0,01, act-order, Hessianas en base ConvRot, hasta 4096 tokens por experto). La calibración empleó 124 textos (~140k tokens): 96 fragmentos de WikiText-103, un corpus multidisciplinar propio y 16 prompts de imagen/vídeo e instrucciones envueltos en la plantilla de chat. Los expertos con menos de 64 tokens de calibración se dejaron en RTN (≈15 % del total, concentrados en capas profundas).

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable y niveles de esfuerzo de razonamiento.
- Procesamiento de imágenes y vídeo como entrada (image-text-to-text) mediante torre de visión.
- Potenciación de prompts: reescritura de ideas del usuario en prompts detallados de imagen (sujeto, escena, iluminación, cámara, estilo).
- Uso como text encoder en ComfyUI: la salida CLIP devuelve el estado oculto final.
- Soporte de plantilla de chat con system prompt personalizable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Potenciación de prompts en flujos de difusión: dentro de ComfyUI, el modelo reescribe instrucciones breves en prompts de imagen detallados con thinking desactivado, usando temperatura 0,7, top_p 0,8 y top_k 20.
- Text encoder para pipelines de generación de imagen: se conecta la salida CLIP a cualquier nodo que acepte CLIP, aprovechando el estado oculto final del modelo.
- Razonamiento asistido con thinking activado: para tareas que requieren cadenas de razonamiento más largas, se activa el modo thinking en nivel alto.
- Descripción y análisis de imágenes o vídeo: la torre de visión permite conectar entradas visuales al nodo Generate Text para generar descripciones o instrucciones derivadas.
- Prototipado de asistentes multimodales en local: al caber en GPUs de 48–96 GB con offloading dinámico, sirve para experimentar con un MoE de 35B sin infraestructura de datacenter.
- Evaluación de recetas de cuantización: el informe JSON de error por capa y las estadísticas GPTQ permiten comparar calidad frente a bf16 en tareas concretas antes de adoptar la cuantización en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas de error de cuantización:

| Métrica | RTN | GPTQ | Reducción |
|---|---|---|---|
| Error proxy de salida, capas densas (250) | 0,0067 | 0,0037 | −45,5 % |
| Error proxy de salida, expertos con GPTQ (17.504 de 20.480) | 0,0663 | 0,0373 | −43,8 % |
| Error proxy de salida, todos los expertos (sin ponderar) | 0,0663 | ≈0,042 | ≈−37 % |

| Grupo | RMSE relativo vs bf16 |
|---|---|
| Expertos W4A8 (GPTQ) | 0,089 – 0,094 |
| lm_head W6A8 | 0,021 |
| Capas densas int8 | 0,008 – 0,014 |
| Tabla n-gram int8 | 0,0065 |

El autor indica que la perplejidad y las comparaciones de generación end-to-end frente a bf16 aún no se han medido.

## Requisitos de hardware

- Peso total: 41,4 GiB en safetensors; se necesitan aproximadamente 41 GB de pesos.
- GPU de 48–96 GB: el modelo se mantiene completamente residente en VRAM.
- GPUs menores: dependen del offloading dinámico de VRAM de ComfyUI; la tabla n-gram de 20 GB siempre se recolecta fila a fila desde RAM del sistema.
- GPU recomendadas: no disponibles de forma explícita; por tamaño encajan A100 80 GB, H100, RTX 6000 Ada o configuraciones multi-GPU consumer con offloading.
- Despliegue: ComfyUI con comfy-kitchen >= 0.2.42 y el nodo personalizado ComfyUI-INT8-Fast (rama `testing`), que aporta el nodo Load Qwen4 MoE Text Encoder (Experimental).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-INT4GPTQ-test | 35B + 20B n-gram | 3B | no disponible | Apache 2.0 | Hugging Face, experimental |
| Qwen4-35B-A3B (bf16) | 35B + 20B n-gram | 3B | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base en bf16: 105,8 GiB frente a 41,4 GiB (39 %), con la contrapartida de una implementación experimental en ComfyUI y sin mediciones end-to-end publicadas.

## Limitaciones y advertencias

- Carácter experimental: el loader de ComfyUI para Qwen4 es una implementación independiente del código de referencia; el autor recomienda tratar las salidas como calidad de previsualización y comparar con bf16 para cualquier uso importante.
- Sin mediciones end-to-end de perplejidad o generación frente a bf16: el impacto real de la cuantización en calidad no está cuantificado.
- Aproximadamente el 15 % de los expertos quedaron en RTN por falta de tokens de calibración, concentrados en capas profundas (hasta ~75 por capa en las capas 36–39).
- La calibración es limitada (~140k tokens) y mayoritariamente textual con algunos prompts de imagen; puede no representar dominios especializados.
- La tabla n-gram de 20 GB se recolecta siempre desde RAM del sistema, lo que añade latencia y dependencia de memoria anfitriona.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y la falta de validación desaconsejan producción sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsolful/Qwen4-35B-A3B-INT4GPTQ-test
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ComfyUI-INT8-Fast (rama testing): https://github.com/tsolful/ComfyUI-INT8-Fast/tree/testing
- Paper GPTQ referenciado (arXiv:2210.17323): https://arxiv.org/abs/2210.17323
