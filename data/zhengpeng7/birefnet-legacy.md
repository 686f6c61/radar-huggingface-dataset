# ZhengPeng7/BiRefNet-legacy

## Resumen

BiRefNet-legacy es una variante de pesos del modelo BiRefNet (Bilateral Reference for High-Resolution Dichotomous Image Segmentation), una red de segmentacion de imagenes de alta resolucion desarrollada por Peng Zheng y colaboradores de la Universidad de Nankai, la Universidad Politecnica del Noroeste, la Universidad Nacional de Defensa de China, la Universidad de Aalto, el Shanghai AI Laboratory y la Universidad de Trento. El modelo resuelve el problema de la segmentacion dicotomica de imagenes (DIS), es decir, separar un objeto de primer plano de su fondo con mascaras de alta precision, lo que lo hace directamente aplicable a tareas de eliminacion de fondo (background removal) y generacion de mascaras.

Arquitectura y tamano: se trata de una red de segmentacion con backbone de vision (no es un modelo de lenguaje), con 220.700.242 parametros en sus pesos completos y un repositorio de 1,8 GB en formato safetensors. Este checkpoint concreto ("legacy") fue entrenado sobre los conjuntos DIS5K-TR, DIS-TEs, DUTS-TR_TE, HRSOD-TR_TE, UHRSD-TR_TE y HRS10K-TR_TE, sin datos de segmentacion de retratos, y se distribuye bajo licencia MIT.

Su relevancia practica radica en que ofrece una alternativa open source, de licencia permisiva y ejecutable localmente, para pipelines de recorte y segmentacion de alta resolucion, con un peso de 220 M de parametros que lo hace viable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentacion de imagenes con backbone de vision y modulo de referencia bilateral (BiRefNet); detalles de capas no disponibles en la informacion proporcionada |
| Parametros totales | 220.700.242 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada no disponible |
| Tipos de cuantizacion | No disponible; la model card exige mantener los pesos en float32 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,8 GB) |
| Libreria / pipeline | birefnet / image-segmentation |
| Fecha de creacion | 2024-05-13 |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentacion disenada para segmentacion dicotomica de imagenes de alta resolucion. El articulo asociado (arXiv:2401.03407, publicado en CAAI Artificial Intelligence Research, volumen 3, 2024) propone el mecanismo de "referencia bilateral", que combina referencias de alto nivel (semanticas) y de bajo nivel (detalles espaciales) para refinar las mascaras en imagenes de alta resolucion. La informacion proporcionada no detalla el backbone concreto, el numero de capas ni la resolucion de entrenamiento.

El entrenamiento de este checkpoint "legacy" se realizo sobre los conjuntos DIS5K-TR, DIS-TEs, DUTS-TR_TE, HRSOD-TR_TE, UHRSD-TR_TE y HRS10K-TR_TE, excluyendo datos de segmentacion de retratos. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni sobre el uso de tecnicas de ajuste fino adicionales. La model card advierte explicitamente que estos pesos deben mantenerse en float32: el ejemplo del repositorio principal llama a `birefnet.half()`, lo que produce mascaras incorrectas con estos pesos, por lo que deben omitirse ambas llamadas a `.half()`.

## Capacidades

- Segmentacion dicotomica de imagenes de alta resolucion: genera una mascara de primer plano y fondo para una imagen de entrada.
- Eliminacion de fondo (background removal) y generacion de mascaras (mask generation).
- Pipeline de Hugging Face `image-segmentation`, con soporte de `pytorch_model_hub_mixin` y `model_hub_mixin`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni multilingues, al ser un modelo puramente de vision para segmentacion.
- No se ha documentado en la informacion proporcionada ningun modo especial (thinking, audio, etc.).

## Casos de uso

- Eliminacion de fondo en comercio electronico: el modelo genera mascaras de alta resolucion que permiten recortar productos de fotografias de catalogo y sustituir el fondo por blanco o transparente, manteniendo bordes finos gracias a su diseno para imagenes de alta resolucion.
- Edicion fotografica automatizada: integrado en un pipeline de procesado por lotes, permite separar sujetos de primer plano para composicion, retoque o cambio de fondo sin intervencion manual.
- Generacion de mascaras para modelos generativos: las mascaras de segmentacion pueden alimentar modelos de difusion para inpainting o outpainting, delimitando la region a regenerar.
- Segmentacion de imagenes aereas o de satelite: el entrenamiento sobre conjuntos de alta resolucion (HRSOD, UHRSD, HRS10K) lo hace adecuado para separar objetos destacados en imagenes de deteccion remota.
- Preprocesado para vision por computador: generar mascaras de primer plano como paso previo a clasificacion, deteccion o analisis de objetos en pipelines de investigacion.
- Prototipado e investigacion en segmentacion dicotomica: al ser un checkpoint publico con licencia MIT y 220 M de parametros, sirve como linea base reproducible para comparar metodos de segmentacion en entornos academicos.
- Servicio de recorte de imagenes en una API: desplegado detras de un endpoint compatible con Hugging Face, puede atender solicitudes de recorte de imagenes de usuarios con un coste de computo moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (por ejemplo, mIoU, S-measure, F-measure o MAE) para este checkpoint concreto; solo remite al articulo y al repositorio principal para mas informacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 220,7 M de parametros en float32, los pesos ocupan aproximadamente 883 MB; sumando activaciones y buffers para imagenes de alta resolucion, se estima un consumo en torno a 2-4 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutar el modelo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se respete la restriccion de float32.
- Opciones de despliegue: libreria `birefnet` (repositorio GitHub de BiRefNet), integracion con Hugging Face (pipeline `image-segmentation` y endpoints compatibles), y ejecucion en Python con PyTorch. No se documentan soportes especificos de vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.
- Nota critica: no aplicar `.half()` ni convertir a float16; la model card indica que estos pesos producen mascaras incorrectas en precision reducida.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables (por ejemplo, otras variantes de BiRefNet o modelos de segmentacion como SAM, U2-Net o IS-Net). La unica comparacion posible es con el repositorio principal BiRefNet, del mismo autor:

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet-legacy (este) | 220,7 M | No disponible | MIT | Hugging Face: ZhengPeng7/BiRefNet-legacy |
| BiRefNet (principal) | No disponible en la informacion | No disponible | MIT | Hugging Face: ZhengPeng7/BiRefNet |

La diferencia documentada entre ambos es el conjunto de entrenamiento: este checkpoint "legacy" se entreno sin datos de segmentacion de retratos, mientras que el repositorio principal es la referencia general del proyecto. No se dispone de datos de benchmarks para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Restriccion de precision: los pesos deben mantenerse en float32; usar float16 (`.half()`) produce mascaras incorrectas, segun advierte la model card.
- Sesgo de dominio: este checkpoint se entreno sin datos de segmentacion de retratos, por lo que su rendimiento en imagenes de personas puede ser inferior al de otros checkpoints del proyecto.
- Riesgo de mascaras imprecisas en escenarios fuera de distribucion (imagenes muy distintas a los conjuntos DIS, DUTS, HRSOD, UHRSD y HRS10K), aunque no se documentan tasas de error concretas.
- Modelo puramente de vision: no soporta texto, idiomas ni dialogos; no debe usarse para tareas de lenguaje.
- Licencia MIT: permisiva para uso comercial, pero se recomienda conservar el aviso de copyright y la atribucion correspondiente.
- Requiere codigo personalizado (`custom_code` y `trust_remote_code` en Hugging Face), lo que implica revisar el codigo del repositorio antes de ejecutarlo en produccion.
- No se dispone de informacion sobre resolucion maxima de entrada, latencia ni requisitos minimos oficiales de hardware.
- El checkpoint se etiqueta como "legacy"; el autor recomienda consultar el repositorio principal BiRefNet para informacion actualizada y casos de uso.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-legacy
- Repositorio principal en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-legacy
- Repositorio GitHub principal: https://github.com/ZhengPeng7/BiRefNet
- Articulo en arXiv: https://arxiv.org/pdf/2401.03407
- Articulo en revista (CAAI Artificial Intelligence Research): https://www.sciopen.com/article/pdf/10.26599/AIR.2024.9150038.pdf
- Pagina del proyecto: https://www.birefnet.top
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Colab de inferencia de una imagen: https://colab.research.google.com/drive/14Dqg7oeBkFEtchaHLNpig2BcdkZEogba?usp=drive_link
- Colab de inferencia y evaluacion: https://colab.research.google.com/drive/1MaEiBfJ4xIaZZn0DqKrhydHB8X97hNXl#scrollTo=DJ4meUYjia6S
- Version en chino del articulo: https://drive.google.com/file/d/1aBnJ_R9lbnC2dm8dqD0-pzP2Cu-U1Xpt/view?usp=drive_link
- Carpeta de recursos en Google Drive: https://drive.google.com/drive/folders/1s2Xe0cjq-2ctnJBR24563yMSCOu4CcxM
