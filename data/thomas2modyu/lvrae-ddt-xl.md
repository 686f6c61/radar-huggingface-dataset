# thomas2modyu/LVRAE-DDT-XL

## Resumen

LVRAE-DDT-XL es un modelo de difusion condicional por clase para generacion de imagenes de 256x256, entrenado sobre latentes del autoencoder LV-RAE. Lo desarrolla el autor thomas2modyu (Siyu Liu y colaboradores, segun la cita del paper) y se publica como parte del trabajo "Improving Reconstruction of Representation Autoencoder" (arXiv:2602.08620). El modelo corresponde a la variante `Light-DDT-XL/1` del codigo de referencia: un DiT-XL con una cabeza DDT de 2 capas y 2048 dimensiones, con 839 millones de parametros.

El modelo no genera imagenes directamente: muestrea latentes de dimension 16x16x768 que despues deben decodificarse con LVRAE-XL o LVRAE-B para obtener la imagen final. Esta disenado para el benchmark ImageNet 256x256 con condicionamiento por clase, por lo que su uso practico se limita a investigacion en generacion condicional y a la evaluacion de la calidad de los latentes del autoencoder LV-RAE. Su relevancia radica en que forma parte de una familia de checkpoints (DDT, DiT-DH) que exploran cabezas de prediccion alternativas sobre representaciones latentes de autoencoders.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT-XL (Diffusion Transformer) con cabeza DDT de 2 capas y 2048 dimensiones |
| Parametros totales | 839M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de latentes 16x16x768) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 3.4 GB; descarga automatica via codigo de inferencia) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT-XL) modificado con una cabeza DDT (`DDT head`) de 2 capas y dimension 2048, que predice sobre latentes de 16x16x768 producidos por el autoencoder LV-RAE. La generacion es condicional por clase sobre ImageNet 256x256. El checkpoint se identifica en el codigo como `Light-DDT-XL/1`.

El entrenamiento se realiza sobre latentes LV-RAE, y la decodificacion a pixeles corre a cargo de LVRAE-XL o LVRAE-B. La inferencia admite classifier-free guidance (`--cfg_scale`) y autoguidance usando el modelo pequeno `Light-DDT-S/1` como modelo de guia, tal como se emplea en los resultados guiados del paper. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO (en un modelo de difusion de imagenes no seria el mecanismo habitual). La generacion no requiere DINOv3.

## Capacidades

- Generacion de imagenes condicional por clase (ImageNet 256x256) a partir de latentes LV-RAE.
- Muestreo con classifier-free guidance configurable mediante `cfg_scale`.
- Autoguidance empleando el modelo auxiliar `Light-DDT-S/1` como guia.
- Produccion de latentes 16x16x768 que se decodifican con LVRAE-XL o LVRAE-B.
- No se documentan capacidades de texto, codigo, matematicas, vision por comprension, tool calling, agentes ni multilingues; es un modelo exclusivamente de generacion de imagenes.

## Casos de uso

- Investigacion en autoencoders de representacion: el modelo permite evaluar la calidad de los latentes LV-RAE generando muestras y decodificandolas con LVRAE-XL o LVRAE-B, lo que sirve para medir como afecta la reconstruccion del autoencoder a la generacion final.
- Reproduccion de resultados del paper: con los comandos de `infer_dit.py` y los `class_labels` indicados se pueden regenerar las muestras condicionales por clase empleadas en la evaluacion de ImageNet 256x256.
- Comparativa de cabezas de prediccion: al existir variantes DDT y DiT-DH en la misma coleccion de checkpoints, el modelo sirve para comparar arquitecturas de cabeza sobre el mismo espacio latente.
- Estudio de estrategias de guia: el soporte de classifier-free guidance y de autoguidance con `Light-DDT-S/1` permite analizar el compromiso entre fidelidad y diversidad en generacion condicional.
- Generacion sintetica de imagenes de clases concretas de ImageNet: util para aumentar datasets de clases especificas en experimentos controlados, siempre que la licencia lo permita (no disponible).
- Banco de pruebas para pipelines de difusion sobre latentes: integrable en el repositorio LVRAE para validar el flujo completo latente-decoder antes de escalar a otros modelos de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 839M parametros en precision completa (fp32) serian aproximadamente 3,4 GB solo de pesos, y en fp16/bf16 alrededor de 1,7 GB, mas el decodificador LVRAE-XL o LVRAE-B y los latentes intermedios.
- GPU recomendadas: no disponibles en la informacion; por tamano, cabria en GPUs de consumo con suficiente VRAM para pesos y decoder.
- Cabe en consumer GPU: previsiblemente si, aunque no se especifica el modelo concreto ni la VRAM total requerida incluyendo el decoder.
- Opciones de despliegue: el flujo documentado es el script `infer_dit.py` del repositorio https://github.com/modyu-liu/LVRAE, con descarga automatica de pesos en el primer uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LVRAE-DDT-XL (este) | 839M | Latentes 16x16x768, imagenes 256x256 | no disponible | Hugging Face (thomas2modyu/LVRAE-DDT-XL) |
| LVRAE-DDT-S (`Light-DDT-S/1`) | no disponible | Latentes LV-RAE, 256x256 | no disponible | Coleccion LVRAE en Hugging Face |
| LVRAE-XL / LVRAE-B (decoders) | no disponible | Decodifican latentes LV-RAE a imagen | no disponible | Hugging Face (thomas2modyu) |
| DiT-XL/2 (referencia clasica) | ~675M | 256x256, condicional por clase | no disponible en esta ficha | Publico en repositorios de investigacion |

La comparativa se limita a los checkpoints de la misma familia LVRAE y a la referencia habitual DiT-XL; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar el repositorio y la coleccion antes de usarlo en produccion.
- Modelo de investigacion condicional por clase sobre ImageNet 256x256: no admite prompts de texto ni generacion abierta fuera de las clases de ImageNet.
- Requiere un decoder externo (LVRAE-XL o LVRAE-B) para obtener imagenes; el modelo solo produce latentes.
- Riesgo de sesgos heredados del dataset ImageNet y de las clases disponibles, no evaluado en la informacion disponible.
- No se documentan cuantizaciones ni formatos de pesos alternativos, lo que limita el despliegue en entornos con restricciones de memoria.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que no se puede verificar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thomas2modyu/LVRAE-DDT-XL
- Coleccion de checkpoints LVRAE: https://huggingface.co/collections/thomas2modyu/lvrae
- Decoder LVRAE-XL: https://huggingface.co/thomas2modyu/LVRAE-XL
- Decoder LVRAE-B: https://huggingface.co/thomas2modyu/LVRAE-B
- Paper (arXiv:2602.08620): https://arxiv.org/abs/2602.08620
- Codigo e guia de inferencia: https://github.com/modyu-liu/LVRAE
