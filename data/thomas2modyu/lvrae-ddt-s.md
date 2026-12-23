# thomas2modyu/LVRAE-DDT-S

## Resumen

LVRAE-DDT-S es un modelo de difusion condicional por clase para generacion de imagenes de 256x256 sobre el conjunto ImageNet, entrenado sobre latentes de LV-RAE (una variante mejorada del Representation Autoencoder propuesta en el paper arXiv:2602.08620). Lo desarrolla el autor thomas2modyu (Siyu Liu y colaboradores, segun la citacion del paper) y se publica como checkpoint de 196 millones de parametros bajo la denominacion interna `Light-DDT-S/1`.

Su proposito principal no es la generacion autonoma de alta calidad, sino servir como modelo guia (*guidance model*) para autoguidance: se pasa como `--guidance_model` al modelo mayor LVRAE-DDT-XL o LVRAE-DiT-XL durante la inferencia, tal como se describe en el paper. La relevancia actual radica en que forma parte de una coleccion de checkpoints que exploran la mejora de la reconstruccion de autoencoders de representacion aplicados a difusion, un area activa en 2026 para reducir el coste computacional de la generacion de imagenes.

El modelo es pequeno (196M parametros, repo de 0,8 GB) y esta orientado a investigacion en generacion de imagenes condicional por clase, no a aplicaciones generalistas de texto o vision-lision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT<sup>DH</sup>-S (Diffusion Transformer, variante DDT, sobre latentes LV-RAE) |
| Parametros totales | 196M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de generacion de imagenes condicional por clase) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo pesa 0,8 GB; descarga automatica via codigo del repo) |

## Arquitectura y entrenamiento

LVRAE-DDT-S es un Diffusion Transformer (DiT) de la familia DDT, en su variante pequena `Light-DDT-S/1`, con 196 millones de parametros. Opera sobre latentes producidos por LV-RAE, un Representation Autoencoder mejorado que sustituye al VAE clasico en el pipeline de difusion. La generacion es condicional por clase (class-conditional) sobre ImageNet a resolucion 256x256, es decir, recibe un identificador de clase (por ejemplo, `--class_labels 207 360 387 974`) y produce una imagen de esa clase.

El entrenamiento se describe en el paper "Improving Reconstruction of Representation Autoencoder" (arXiv:2602.08620, 2026). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de ImageNet 256x256), ni si se emplearon tecnicas de RLHF/DPO (poco habituales en modelos de difusion). La innovacion tecnica destacable es el uso de latentes LV-RAE y el papel del modelo como guia en autoguidance: el modelo pequeno guia al modelo grande (LVRAE-DDT-XL o LVRAE-DiT-XL) para producir los resultados reportados en el paper. La inferencia no requiere DINOv3, segun la model card.

## Capacidades

- Generacion de imagenes condicional por clase a 256x256 sobre clases de ImageNet.
- Actua como modelo guia (*guidance model*) en autoguidance para modelos mayores de la misma familia (LVRAE-DDT-XL, LVRAE-DiT-XL).
- Inferencia mediante el script `infer_dit.py` del repositorio LVRAE, con parametros `--cfg_scale` y `--guidance_model`.
- Descarga automatica de pesos en el primer uso.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues (es un modelo de difusion de imagenes).
- No dispone de modo thinking, vision por entrada ni audio.
- No se documentan capacidades de edicion de imagen, inpainting ni control adicional (pose, depth, etc.).

## Casos de uso

- Investigacion en autoguidance para difusion: usar LVRAE-DDT-S como `--guidance_model` junto a LVRAE-DDT-XL o LVRAE-DiT-XL para reproducir los resultados del paper sobre ImageNet 256x256.
- Experimentos de ablacion sobre Representation Autoencoders: comparar la calidad de reconstruccion y generacion cuando se sustituye el VAE clasico por latentes LV-RAE, empleando este checkpoint pequeno como baseline.
- Generacion condicional por clase en entornos academicos: producir imagenes de clases especificas de ImageNet (por ejemplo, clases 207, 360, 387, 974) para estudiar el comportamiento de la difusion condicional.
- Validacion de pipelines de inferencia: al ser un modelo de 196M parametros y 0,8 GB, sirve para probar el flujo `infer_dit.py`, la descarga de pesos y la integracion con el repositorio LVRAE antes de escalar a modelos XL.
- Docencia y formacion: ilustrar el funcionamiento de un Diffusion Transformer pequeno con condicionamiento por clase y guia externa en cursos de generacion generativa.
- Evaluacion comparativa de checkpoints: medir metricas de calidad (FID, etc., si el paper las reporta) entre LVRAE-DDT-S y otras variantes de la coleccion LVRAE.
- Reproducibilidad de resultados cientificos: al ser el checkpoint citado explicitamente en el paper como guia, permite replicar las cifras publicadas sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de FID, IS, precision/recall ni comparativas numericas; solo remite al paper arXiv:2602.08620 para los resultados guiados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 196M parametros en precision completa (fp32) serian aproximadamente 0,8 GB solo de pesos; en fp16/bf16 alrededor de 0,4 GB, mas activaciones y buffers de difusion. No se documenta la cuantizacion soportada.
- GPU recomendadas: no disponibles en la informacion. Por tamano, el modelo cabe en GPUs de consumo (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema de memoria, aunque no hay cifras oficiales.
- Cabe en consumer GPU: si, por el tamano del checkpoint (0,8 GB en repo), aunque no se especifican modelos concretos ni requisitos minimos.
- Opciones de despliegue: el flujo documentado es el script `infer_dit.py` del repositorio https://github.com/modyu-liu/LVRAE con `pip install -r requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LVRAE-DDT-S (este) | 196M | 256x256, condicional por clase | Modelo guia en autoguidance | no disponible | Hugging Face (thomas2modyu) |
| LVRAE-DDT-XL | no disponible | 256x256, condicional por clase | Modelo principal guiado | no disponible | Hugging Face (thomas2modyu) |
| LVRAE-DiT-XL | no disponible | 256x256, condicional por clase | Modelo principal guiado | no disponible | Hugging Face (thomas2modyu) |

Los tres pertenecen a la misma coleccion LVRAE y comparten el paper arXiv:2602.08620. La diferencia principal documentada es el tamano (S frente a XL) y el rol: LVRAE-DDT-S actua como guia de los modelos XL. No se dispone de datos de parametros, licencia ni benchmarks de los modelos XL en la informacion proporcionada. No se identifican alternativas externas comparables en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion: orientado a ImageNet 256x256 condicional por clase, no a generacion de imagenes generalista ni a texto.
- No es un modelo autonomo de alta calidad: su funcion documentada es servir de guia en autoguidance; usarlo solo puede dar resultados inferiores a los modelos XL.
- Sesgos conocidos: no se documentan, pero al entrenarse sobre ImageNet hereda los sesgos de ese dataset (clases limitadas, sesgos de representacion).
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la generacion condicional por clase puede producir imagenes que no coincidan fielmente con la clase solicitada; no se reportan tasas.
- Limitaciones de idioma: no aplica (modelo de imagenes); no hay soporte multilingue ni de texto.
- Caveats de produccion: no hay informacion sobre cuantizacion, latencia, throughput ni requisitos minimos de hardware; el flujo de inferencia depende del repositorio LVRAE y de la descarga automatica de pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validacion comunitaria.
- La model card menciona etiquetas think solo en el contexto de la plantilla de la ficha; no se documenta ningun modo de razonamiento en este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/thomas2modyu/LVRAE-DDT-S
- Coleccion de checkpoints LVRAE: https://huggingface.co/collections/thomas2modyu/lvrae
- Repositorio de codigo e inferencia: https://github.com/modyu-liu/LVRAE
- Paper: https://arxiv.org/abs/2602.08620
- Modelo guiado LVRAE-DDT-XL: https://huggingface.co/thomas2modyu/LVRAE-DDT-XL
- Modelo guiado LVRAE-DiT-XL: https://huggingface.co/thomas2modyu/LVRAE-DiT-XL
