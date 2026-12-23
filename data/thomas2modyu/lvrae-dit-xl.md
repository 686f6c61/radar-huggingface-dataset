# thomas2modyu/LVRAE-DiT-XL

## Resumen

LVRAE-DiT-XL es un modelo de difusion condicional por clase para generacion de imagenes de 256x256, desarrollado por el autor de Hugging Face thomas2modyu (Liu et al.) en el contexto del articulo "Improving Reconstruction of Representation Autoencoder" (arXiv:2602.08620). Se trata de un LightningDiT-XL (denominado `Light-DiT-XL/1` en el codigo) de 677 millones de parametros que opera sobre latentes LV-RAE de dimension 16x16x768, en lugar de sobre latentes VAE convencionales.

El modelo no genera imagenes por si solo: produce latentes que deben ser decodificados por un autoencoder complementario, LVRAE-XL o LVRAE-B, publicados por el mismo autor. Esta disenado para el benchmark ImageNet 256x256 con condicionamiento por clase, e incorpora soporte para classifier-free guidance y para autoguidance usando un modelo auxiliar mas pequeno (DiT-DH-S).

Su relevancia radica en que forma parte de una linea de investigacion sobre autoencoders de representacion (RAE) aplicados a difusion, donde se busca mejorar la calidad de reconstruccion de los latentes frente a los VAE tradicionales. El repositorio ocupa 2,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (LightningDiT-XL / Light-DiT-XL/1) |
| Parametros totales | 677M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (latentes de 16x16x768) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagen) |
| Licencia | no disponible |
| Formato de pesos | no disponible (descarga automatica via codigo del repo) |

## Arquitectura y entrenamiento

El modelo sigue la familia LightningDiT-XL, un diffusion transformer condicionado por clase que opera sobre latentes LV-RAE de 16x16x768. La innovacion principal no esta en el DiT en si, sino en el espacio latente sobre el que trabaja: los latentes LV-RAE provienen de un autoencoder de representacion (RAE) mejorado, descrito en el articulo arXiv:2602.08620, cuyo objetivo es mejorar la reconstruccion respecto a los autoencoders de representacion previos. El DiT muestrea latentes en ese espacio y la decodificacion a pixeles se realiza con LVRAE-XL o LVRAE-B.

El entrenamiento es condicional por clase sobre ImageNet 256x256. La inferencia admite dos modos de guiado: classifier-free guidance (con `cfg_scale`, por ejemplo 1.4) y autoguidance, que emplea un modelo auxiliar pequeno (`Light-DDT-S/1`, referido en la model card como DiT-DH-S) para guiar el muestreo, tal como se describe en los resultados guiados del articulo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, que no aplican a un modelo de difusion de este tipo.

## Capacidades

- Generacion de imagenes de 256x256 condicionada por clase de ImageNet.
- Muestreo en espacio latente LV-RAE (16x16x768) con decodificacion posterior mediante LVRAE-XL o LVRAE-B.
- Classifier-free guidance configurable mediante `cfg_scale`.
- Autoguidance con un modelo auxiliar (`Light-DDT-S/1`) para mejorar la calidad de muestreo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imagen, no un modelo de lenguaje.
- No dispone de capacidades multilingues, vision por comprension, audio ni modo de razonamiento.
- La generacion no requiere DINOv3, segun indica la model card.

## Casos de uso

- Generacion de imagenes sinteticas de ImageNet 256x256 para aumento de datos: el modelo permite muestrear imagenes condicionadas por clase, util para equilibrar clases poco representadas en datasets de entrenamiento de clasificadores.
- Investigacion en autoencoders de representacion: sirve como banco de pruebas para evaluar como afecta la calidad del latente LV-RAE a la calidad final de la imagen generada, comparando con DiT sobre latentes VAE.
- Reproduccion de resultados del articulo: el codigo de inferencia (`infer_dit.py`) permite reproducir las configuraciones de classifier-free guidance y autoguidance reportadas en arXiv:2602.08620.
- Evaluacion de tecnicas de guiado en difusion: al soportar tanto CFG como autoguidance con un modelo auxiliar, es adecuado para estudiar el compromiso entre fidelidad y diversidad en el muestreo.
- Generacion de referencias visuales para prototipado: en entornos de investigacion, puede usarse para obtener imagenes de clases concretas de ImageNet sin depender de datasets externos.
- Benchmarking de pipelines de difusion latente: permite medir throughput y latencia de un DiT de 677M parametros sobre latentes de 16x16x768 en distintas GPU, como referencia para comparar arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo tiene 677M parametros y el repo ocupa 2,7 GB, pero no se detalla el consumo de memoria en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: la model card solo documenta inferencia mediante el repositorio de codigo `modyu-liu/LVRAE` con `infer_dit.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas. Como referencias de la misma categoria (diffusion transformers condicionales por clase sobre ImageNet 256x256) podrian considerarse DiT-XL/2 o LightningDiT-XL, pero no se han proporcionado sus especificaciones en la informacion disponible para establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto/latentes | Licencia | Disponibilidad |
|---|---|---|---|---|
| LVRAE-DiT-XL | 677M | latentes 16x16x768 | no disponible | Hugging Face (thomas2modyu) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es condicional por clase y esta entrenado sobre ImageNet 256x256; no es un modelo de texto a imagen ni admite prompts en lenguaje natural.
- Requiere un decoder externo (LVRAE-XL o LVRAE-B) para convertir los latentes en imagenes; sin el, la salida no es utilizable.
- La licencia no esta indicada en la informacion disponible, por lo que no puede asumirse uso comercial sin consultar el repositorio y el articulo.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa de calidad en esta ficha.
- El repositorio no registra descargas ni likes, lo que sugiere un modelo reciente o poco validado por la comunidad.
- Riesgo de sesgos heredados del dataset ImageNet en las clases representadas.
- No hay informacion sobre cuantizacion ni sobre requisitos de hardware, lo que dificulta planificar su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/thomas2modyu/LVRAE-DiT-XL
- Repositorio de codigo e inferencia: https://github.com/modyu-liu/LVRAE
- Articulo: https://arxiv.org/abs/2602.08620
- Coleccion de checkpoints: https://huggingface.co/collections/thomas2modyu/lvrae
- Decoder LVRAE-XL: https://huggingface.co/thomas2modyu/LVRAE-XL
- Decoder LVRAE-B: https://huggingface.co/thomas2modyu/LVRAE-B
