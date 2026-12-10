# RhizomeResearch/convnext-zepto-rms-ols

## Resumen

convnext-zepto-rms-ols es un clasificador de imágenes ConvNeXt de escala "zepto" (la variante más pequeña de la familia) publicado por RhizomeResearch como conversión a JAX/Equinox dentro de su librería Meristax. El modelo original procede de timm (PyTorch Image Models) de Ross Wightman, con el identificador `timm/convnext_zepto_rms_ols.ra4_e3600_r224_in1k`, y deriva del trabajo ConvNeXt de Meta AI (Liu et al., CVPR 2022). No es un modelo generativo ni un LLM: es una red convolucional pura para clasificación de imágenes a resolución 224x224 sobre ImageNet-1k.

El modelo resuelve la tarea de clasificación de imágenes en 1000 clases de ImageNet con un coste computacional mínimo: 2.164.232 parámetros totales y un checkpoint de 8,7 MB en safetensors. Su relevancia es fundamentalmente práctica para el ecosistema JAX: permite ejecutar un backbone ConvNeXt preentrenado en Meristax sin depender de PyTorch, con pesos verificados por SHA-256 y una discrepancia máxima frente a la implementación upstream de 1,36e-05 en error absoluto máximo.

La arquitectura es ConvNeXt puro (convoluciones depthwise de kernel grande, bottlenecks invertidos, LayerNorm y GELU), modernizada con decisiones de diseño propias de Vision Transformers. Al ser un modelo de 2,16 M de parámetros, está pensado para prototipado rápido, extracción de features a baja escala y validación de pipelines, no para producción de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño estilo ViT) |
| Parametros totales | 2.164.232 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32; el autor no documenta cuantizaciones) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (heredada de ConvNeXt/timm) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional que adopta decisiones de diseño de los Vision Transformers: convoluciones depthwise con kernels grandes (7x7), estructura de bottlenecks invertidos, normalización LayerNorm en lugar de BatchNorm y activación GELU. El modelo `zepto` es la variante más pequeña de la familia ConvNeXt de timm, con 2,16 M de parámetros, diseñada para experimentación a bajo coste. La entrada es de 224x224 píxeles y la cabeza clasifica en 1000 clases de ImageNet-1k (sufijo `in1k`).

El entrenamiento original corresponde a timm: pesos preentrenados en ImageNet-1k con recetas de aumento y regularización de timm (el sufijo `ra4_e3600` indica RandAugment con 4 operaciones y 3600 épocas de entrenamiento, según la convención de timm). No se dispone de detalles adicionales sobre composición del dataset ni sobre uso de RLHF/DPO (no aplica en visión). La conversión a Meristax transforma los pesos al layout de parámetros JAX/Equinox y los almacena en safetensors; el autor reporta una comparación de salidas frente a la implementación upstream con error absoluto máximo de 1,36e-05 y error absoluto medio de 3,81e-06.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k a resolución 224x224.
- Extracción de features visuales mediante el backbone convolucional (útil como encoder en pipelines propios).
- Ejecución en JAX/Equinox a través de Meristax, con carga directa desde `config.json` y verificación de integridad por SHA-256.
- Soporte de `dtype=` y `device=` en la carga para precisión y acelerador alternativos.
- Entrada de un único ejemplo no batcheado; el batching se realiza con `jax.vmap`.
- No soporta tool calling, agentes, razonamiento multi-step, texto, audio ni capacidades multilingües.

## Casos de uso

- Prototipado de pipelines de visión en JAX: sirve para validar de extremo a extremo un flujo de clasificación (carga, preprocesado, inferencia, postprocesado) antes de escalar a modelos ConvNeXt mayores, gracias a su tamaño de 8,7 MB y carga rápida.
- Extracción de features en entornos con recursos muy limitados: el backbone de 2,16 M de parámetros puede actuar como encoder ligero en dispositivos edge o en tests unitarios de sistemas de visión.
- Pruebas de integración en Meristax: útil como modelo de referencia para verificar la conversión de pesos, el layout de parámetros y la paridad numérica frente a timm.
- Clasificación rápida de imágenes en demos y notebooks: con 224x224 de entrada y un checkpoint mínimo, es adecuado para ejemplos docentes y validaciones rápidas.
- Baseline en experimentos de investigación: punto de partida de bajo coste para comparar recetas de aumento, fine-tuning o destilación sobre ConvNeXt.
- Verificación de pipelines de despliegue JAX: permite comprobar vLLM-equivalentes de visión (servidores de inferencia JAX) sin el coste de un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión top-1/top-5 en ImageNet ni latencias; solo reporta la comparación numérica de la conversión (error absoluto máximo 1,36e-05, medio 3,81e-06).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (2,16 M de parámetros, checkpoint de 8,7 MB); en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con soporte JAX (NVIDIA con CUDA, AMD con ROCm); no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las generaciones recientes (RTX 30/40, GTX 16, integradas con suficiente memoria).
- Opciones de despliegue: Meristax sobre JAX/Equinox; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-zepto-rms-ols (este) | 2,16 M | 224x224 | JAX/Equinox (Meristax) | Apache 2.0 | Hugging Face |
| timm/convnext_zepto_rms_ols.ra4_e3600_r224_in1k | 2,16 M | 224x224 | PyTorch (timm) | Apache 2.0 | Hugging Face |
| ConvNeXt atto (timm) | ~3,7 M | 224x224 | PyTorch (timm) | Apache 2.0 | Hugging Face |
| ConvNeXt femto (timm) | ~5,2 M | 224x224 | PyTorch (timm) | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con el modelo upstream de timm, del que este es una conversión numéricamente equivalente (error máximo 1,36e-05) pero en otro framework. Frente a atto y femto, zepto es la variante más pequeña de la familia y la de menor coste computacional. No se dispone de métricas de precisión comparadas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes exclusivamente; no genera texto, no razona y no soporta instrucciones.
- Precisión limitada por su escala: con 2,16 M de parámetros, su exactitud en ImageNet-1k es previsiblemente baja frente a variantes mayores de ConvNeXt (no se publican cifras).
- Solo 1000 clases de ImageNet-1k; no cubre clases arbitrarias sin fine-tuning.
- Sin datos sobre sesgos del dataset de entrenamiento (ImageNet-1k tiene sesgos demográficos y de anotación conocidos, pero el autor no los documenta).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Licencia Apache 2.0 heredada de ConvNeXt/timm; el autor advierte de que los términos pueden cambiar upstream y recomienda consultar la versión vigente. Es una conversión independiente, no un lanzamiento oficial de los autores originales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- Dependencia de la librería Meristax y del ecosistema JAX/Equinox; no es drop-in con PyTorch.
- Entrada de un solo ejemplo: requiere `jax.vmap` para batching, lo que añade complejidad frente a frameworks que batchean de forma nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-zepto-rms-ols
- Modelo upstream en timm: https://huggingface.co/timm/convnext_zepto_rms_ols.ra4_e3600_r224_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia (timm ConvNeXt atto): https://huggingface.co/timm/convnext_atto.d2_in1k
