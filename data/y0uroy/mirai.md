# y0urOy/Mirai

## Resumen

Mirai es una familia de modelos generativos de imagen autorregresivos desarrollada por el autor y0urOy, presentada en un articulo aceptado en CVPR 2026 (referencia arXiv:2601.14671). El modelo genera imagenes de 256x256 pixeles condicionadas por un identificador de clase de ImageNet (0-999), es decir, produce una imagen realista de la categoria solicitada. Tecnicamente reutiliza el generador LlamaGen y el tokenizador VQ-16 para convertir tokens visuales en pixeles, combinando un transformer autorregresivo con un decodificador vectorial-cuantizado.

La propuesta se enmarca en la linea de investigacion que sostiene que la generacion visual autorregresiva necesita "prevision" (foresight) para competir con los modelos de difusion. Mirai se distribuye en seis checkpoints: dos variantes (Mirai-I y Mirai-E) y tres tamanos cada una (B, L y XL) con 111M, 343M y 775M parametros respectivamente. El repositorio ocupa 9,8 GB en formato safetensors y se publica bajo licencia MIT, lo que facilita su reutilizacion tanto en investigacion como en productos comerciales.

Es relevante ahora porque ofrece resultados competitivos en FID sobre ImageNet 256x256 (hasta 2,59 en la variante XL) con un modelo de menos de mil millones de parametros, y porque su licencia permisiva y su integracion con el ecosistema LlamaGen lo hacen accesible para experimentacion sin las restricciones habituales de otros modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (generador LlamaGen) con tokenizador VQ-16 |
| Parametros totales | 111M (B), 343M (L), 775M (XL) segun tamano |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de tokens de imagen, no texto) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para inferencia) |
| Idiomas soportados | no disponible (modelo de generacion de imagen, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints de inferencia); tokenizador en .pt |

## Arquitectura y entrenamiento

Mirai emplea un transformer autorregresivo que predice tokens visuales de forma secuencial, siguiendo el paradigma de LlamaGen. La imagen se representa mediante el tokenizador VQ-16 (codigo de cuantizacion vectorial con factor de reduccion 16), que discretiza la imagen en una rejilla de tokens; el generador autorregresivo modela la distribucion de esos tokens condicionada por la clase de ImageNet, y el decodificador VQ reconstruye la imagen final de 256x256. El condicionamiento es por clase (class-conditional), no por texto, por lo que no existe prompt en lenguaje natural sino un identificador numerico de clase.

El entrenamiento se realiza sobre ImageNet 256x256. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de ImageNet ni si se aplicaron etapas de RLHF o DPO (no aplicables en generacion de imagen condicionada por clase). La innovacion tecnica destacada por el paper es el uso de "foresight" en la generacion visual autorregresiva, que segun los resultados de la Tabla 6 mejora la calidad frente a enfoques previos. La inferencia utiliza muestreo con temperature 1.0, top-k 0 y top-p 1.0, y classifier-free guidance con escala 2.0 para GPT-B y 1.75 para GPT-L y GPT-XL.

## Capacidades

- Generacion de imagenes de 256x256 pixeles condicionadas por un identificador de clase de ImageNet (0-999).
- Produccion de imagenes fotorrealistas dentro de las 1000 categorias de ImageNet.
- Dos variantes de modelo (Mirai-I y Mirai-E) con tres tamanos cada una, permitiendo ajustar el equilibrio calidad/coste.
- Muestreo configurable mediante classifier-free guidance (cfg-scale), temperatura, top-k y top-p.
- Generacion por lotes (num-samples) para producir multiples imagenes por clase.
- Evaluacion reproducible con el evaluador ADM sobre 50.000 imagenes generadas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta entrada de texto ni dialogo; el condicionamiento es exclusivamente por clase.
- Capacidades multilingues no aplicables (sin interfaz de lenguaje).

## Casos de uso

- Generacion de datasets sinteticos para aumento de datos: el modelo puede producir imagenes etiquetadas por clase de ImageNet para entrenar o aumentar clasificadores, ya que el condicionamiento por class ID garantiza la etiqueta de forma nativa.
- Investigacion en generacion autorregresiva: sirve como linea base reproducible (checkpoints B, L y XL con FID publicado) para comparar nuevas tecnicas de muestreo o arquitecturas frente a modelos de difusion.
- Pruebas de estres de clasificadores: generar imagenes de clases concretas permite evaluar la robustez de modelos de vision ante distribuciones sinteticas con etiqueta conocida.
- Prototipado rapido de pipelines de imagen: al pesar entre 111M y 775M parametros y usar safetensors, se puede integrar en scripts de PyTorch para validar flujos de generacion antes de escalar a modelos mayores.
- Educacion y demostraciones: la licencia MIT y la simplicidad del sampler permiten usar el modelo en cursos y talleres sobre modelos generativos sin restricciones de uso comercial.
- Benchmarking de hardware: los tres tamanos permiten medir throughput y latencia en distintas GPU con un mismo codigo de inferencia, util para dimensionar infraestructura.
- Generacion de imagenes para pruebas de UI o contenido de relleno en entornos controlados donde se requiere una categoria concreta y no texto libre.

## Benchmarks y rendimiento

Resultados publicados en la Tabla 6 del paper sobre ImageNet 256x256 (FID y sFID menor es mejor; IS, Precision y Recall mayor es mejor).

Mirai-I:

| Tamano | FID | sFID | IS | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| B (111M) | 4,34 | 7,13 | 226,8 | 0,84 | 0,47 |
| L (343M) | 3,07 | 6,72 | 263,7 | 0,83 | 0,53 |
| XL (775M) | 2,59 | 6,60 | 286,9 | 0,82 | 0,56 |

Mirai-E:

| Tamano | FID | sFID | IS | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| B (111M) | 4,49 | 6,78 | 225,7 | 0,84 | 0,47 |
| L (343M) | 3,29 | 6,64 | 262,3 | 0,84 | 0,52 |
| XL (775M) | 2,76 | 6,48 | 296,7 | 0,84 | 0,55 |

No se han publicado en la informacion disponible resultados comparativos directos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano, los checkpoints van de 111M a 775M parametros, lo que en bfloat16 supone aproximadamente 0,2 GB (B), 0,7 GB (L) y 1,5 GB (XL) solo para pesos, mas el tokenizador VQ-16 y las activaciones.
- GPU recomendadas: el ejemplo oficial usa una GPU CUDA con soporte bfloat16; por tamano, cualquier GPU consumer moderna con bf16 (por ejemplo RTX 30/40 series) deberia poder ejecutar los tres tamanos.
- Cabe en GPU consumer: si, previsiblemente en todas las variantes; los pesos XL en bf16 rondan 1,5 GB, muy por debajo de la VRAM tipica de tarjetas consumer.
- Opciones de despliegue: el codigo oficial es un sampler de PyTorch (sample_c2i.py) que carga safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; dependen del numero de tokens generados de forma autorregresiva y del tamano del modelo.
- Requisitos de software: PyTorch 2.6, torchvision 0.21, safetensors y huggingface_hub >= 0.34.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | FID (ImageNet 256) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirai-I-XL | 775M | 256x256 | 2,59 | MIT | Hugging Face |
| Mirai-E-XL | 775M | 256x256 | 2,76 | MIT | Hugging Face |
| LlamaGen (familia base) | hasta ~775M | 256x256 | no disponible en esta ficha | no disponible | Hugging Face (FoundationVision) |

No se dispone en la informacion proporcionada de datos de benchmarks de otros modelos comparables (por ejemplo, modelos de difusion como DiT o LDM) para establecer una comparativa numerica rigurosa; se indica "no disponible" para esas filas.

## Limitaciones y advertencias

- El condicionamiento es exclusivamente por clase de ImageNet (0-999); no acepta prompts de texto ni instrucciones en lenguaje natural.
- La resolucion esta fijada en 256x256; no se documenta soporte para otras resoluciones.
- Sesgos conocidos: al entrenarse sobre ImageNet, hereda los sesgos de representacion y las desequilibrios de dicha base de datos (categorias sobrerrepresentadas, estereotipos visuales).
- Riesgo de artefactos y alucinacion visual: al ser autorregresivo, puede generar imagenes incoherentes o con detalles incorrectos, especialmente en clases poco frecuentes.
- Recall limitado (0,47-0,56), lo que indica que la cobertura de la distribucion real es parcial; puede faltar diversidad frente a la referencia.
- No apto para tareas de lenguaje, dialogo, codigo ni agentes; no dispone de tool calling.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- La fecha de creacion indicada (2026-12-04) es posterior a la redaccion habitual de fichas; conviene verificar la vigencia de los enlaces y del paper.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye "tal cual".
- Para produccion, es necesario validar la calidad por clase concreta y monitorizar artefactos, dado que los benchmarks agregados no reflejan el rendimiento en cada categoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y0urOy/Mirai
- Paper CVPR 2026: https://openaccess.thecvf.com/content/CVPR2026/html/Yu_Mirai_Autoregressive_Visual_Generation_Needs_Foresight_CVPR_2026_paper.html
- Codigo oficial: https://github.com/y0urOy/Mirai
- Pagina del proyecto: https://y0uroy.github.io/Mirai/
- Instrucciones de evaluacion: https://github.com/y0urOy/Mirai/blob/main/evaluations/README.md
- Tokenizador VQ-16 (LlamaGen): https://huggingface.co/FoundationVision/LlamaGen/blob/81e41139272c038412e4fe8f1c52a51ebbf95b8b/vq_ds16_c2i.pt
- Referencia arXiv: arXiv:2601.14671 (segun tags de la model card)
