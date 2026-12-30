# Tanvir0vi/Lost-in-Generation

## Resumen

Lost in Generation es un repositorio de pesos y artefactos de evaluacion asociado a un manuscrito no publicado de Tanvir Hossain Ovi, Murat Simsek y A M Mahmud Chowdhury. No es un modelo generativo en sentido estricto: es un banco de pruebas (benchmark) y una coleccion de encoders EEG que miden cuanto de la imagen vista sobrevive a lo largo de una cadena de decodificacion cerebro-a-imagen. El pipeline parte de senales EEG de 63 canales a 250 Hz, grabadas sobre el conjunto THINGS-EEG2, las proyecta a un espacio latente (CLIP o DINOv2) y utiliza un generador congelado, Stable Diffusion 1.5, para producir imagenes.

El repositorio contiene 240 encoders entrenados (MLP-Cos, MLP-NCE, XAttn-NCE y TSConv, en los espacios CLIP y DINOv2, para 10 sujetos y tres semillas: 7, 42 y 123), junto con los escaladores por sujeto, los priors de difusion, los vectores de test, los vectores de las 50.000 imagenes dibujadas y las tablas de resultados. El tamano total del repositorio es de 14,4 GB en formato safetensors.

Su relevancia radica en que hace medible la perdida de informacion en cada etapa del pipeline (vector EEG, vector que entra al generador, imagen final) con una metrica comun: Top-1 entre 200 imagenes no vistas, donde el azar es del 0,5 %. Los resultados muestran que el mejor encoder (TSConv en espacio CLIP) alcanza un 28,10 % de Top-1 a nivel de vector, pero solo un 12,15 % a nivel de imagen generada con prior de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders EEG (MLP-Cos, MLP-NCE, XAttn-NCE y TSConv) que proyectan a espacios latentes CLIP y DINOv2; generador congelado Stable Diffusion 1.5 y prior de difusion por sujeto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada EEG de 200 muestras, 63 canales, media sobre 80 repeticiones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | en (etiqueta de la model card; no hay capacidades linguisticas mas alla de los prompts de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El componente entrenado son los encoders EEG, que reciben tensor de entrada de forma [200, 63, 250] (200 imagenes, 63 canales, 250 muestras temporales) y producen vectores en el espacio de CLIP o de DINOv2. Se comparan cuatro arquitecturas: dos perceptrones multicapa con perdidas contrastivas (MLP-Cos y MLP-NCE), un encoder con atencion cruzada y perdida InfoNCE (XAttn-NCE) y un encoder convolucional temporal (TSConv). Cada combinacion de espacio, encoder, sujeto y semilla se materializa en un fichero `encoders/<space>/<encoder>/sub-XX_seedYY.safetensors`. El repositorio incluye tambien un prior de difusion por sujeto (`priors/sub-XX.safetensors`) con su escalado y fuerza de guia, y los escaladores de normalizacion calculados sobre el EEG de entrenamiento.

La evaluacion usa las 200 imagenes no vistas de test de THINGS-EEG2 y 16.540 imagenes de entrenamiento. Para cada configuracion se generan 50.000 imagenes (dibujos) con Stable Diffusion 1.5 congelado, variando generador, encoder, estrategia (Direct, Diffusion prior, Retrieval), EEG correcto o erroneo y semilla de ruido. Los datos de EEG y las fotografias no se distribuyen en el repositorio: hay que descargarlos de OSF (THINGS-EEG2) y de la base de datos THINGS. No se indica en la informacion disponible el numero de tokens de texto, la composicion completa del dataset ni si hubo RLHF o DPO; el entrenamiento se basa en objetivos contrastivos (Cosine e InfoNCE) entre vectores EEG y vectores de imagen.

## Capacidades

- Decodificacion de senales EEG hacia espacios latentes de imagen (CLIP y DINOv2) para 10 sujetos.
- Generacion de imagenes condicionada por vectores EEG mediante Stable Diffusion 1.5 congelado, con estrategias directa, de prior de difusion y de recuperacion (retrieval).
- Evaluacion cuantitativa de fidelidad en cada etapa: Top-1 sobre 200 imagenes, similitud coseno CLIP y DINOv2, y FID.
- Control experimental con EEG correcto frente a EEG erroneo para medir si el modelo usa realmente la senal cerebral.
- Reproduccion completa de las tablas del articulo a partir de los ficheros `results/` (CSV y CSV comprimido).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de proposito general.

## Casos de uso

- Investigacion en decodificacion cerebro-a-imagen: reproducir la cadena completa (encoder, prior, generador) sobre THINGS-EEG2 y comparar arquitecturas de encoder con una metrica homogenea.
- Seleccion de encoders para nuevos trabajos: los 240 checkpoints permiten escoger la mejor combinacion de espacio (CLIP frente a DINOv2), sujeto y semilla sin reentrenar, usando las tablas de `results/encoders.csv`.
- Analisis de perdida de informacion: localizar en que etapa (vector EEG, vector de conduccion o imagen dibujada) cae la precision Top-1, gracias a los ficheros `driving_vectors/` y `picture_vectors/`.
- Estudios de robustez y control negativo: comparar el efecto de EEG correcto frente a EEG erroneo para detectar si un pipeline aprovecha la senal o solo el prior del generador.
- Linea base para interfaces neuronales no invasivas: usar TSConv en espacio CLIP (28,10 ± 6,57 % de Top-1 en vector) como referencia cuantitativa en experimentos de BCI.
- Evaluacion de tecnicas de guia (IP-Adapter, prior de difusion, retrieval): los priors por sujeto incluyen escalado y fuerza de guia, utiles para barrer hiperparametros en generacion condicionada.
- Docencia y validacion metodologica: el repositorio separa explicitamente los datos de test, los vectores y las tablas, lo que facilita auditorias de fuga de informacion en benchmarks de decodificacion.

## Benchmarks y rendimiento

Top-1 entre 200 imagenes de test (azar 0,5 %), media ± desviacion estandar sobre 10 sujetos:

| Encoder | Espacio CLIP (%) | Espacio DINOv2 (%) |
|---|:---:|:---:|
| MLP-Cos | 4,50 ± 1,51 | 5,92 ± 1,60 |
| XAttn-NCE | 8,90 ± 4,05 | 2,57 ± 1,23 |
| MLP-NCE | 19,33 ± 5,02 | 8,98 ± 2,10 |
| TSConv | 28,10 ± 6,57 | 13,40 ± 3,38 |

Stable Diffusion 1.5 guiado por TSConv en espacio CLIP:

| Estrategia | Entrada | Top-1 vector (%) | Top-1 imagen (%) | Coseno CLIP | Coseno DINOv2 | FID ↓ |
|---|---|:---:|:---:|:---:|:---:|:---:|
| Sin EEG | vector de imagen real | 100,00 | 99,75 ± 0,26 | 0,785 | 0,611 | 113,73 |
| Sin EEG | solo prompt de texto | no disponible | 0,40 ± 0,32 | 0,283 | 0,009 | 263,89 |
| Direct | EEG correcto | 28,50 ± 7,18 | 6,45 ± 1,57 | 0,304 | 0,036 | 237,75 |
| Direct | EEG erroneo | 0,30 ± 0,26 | 0,85 ± 0,71 | 0,245 | 0,006 | 235,98 |
| Diffusion prior | EEG correcto | 13,30 ± 3,20 | 12,15 ± 3,69 | 0,386 | 0,070 | 170,51 |
| Diffusion prior | EEG erroneo | 0,35 ± 0,63 | 0,55 ± 0,55 | 0,283 | 0,011 | 169,43 |
| Retrieval | EEG correcto | 13,80 ± 2,43 | 12,00 ± 2,78 | 0,413 | 0,071 | 169,02 |
| Retrieval | EEG erroneo | 0,15 ± 0,24 | 0,60 ± 0,39 | 0,302 | 0,011 | 169,52 |

No se han publicado resultados MMLU, HumanEval ni GSM8K: el benchmark es especifico de decodificacion EEG.

## Requisitos de hardware

- El repositorio ocupa 14,4 GB en disco; el peso conjunto de los 240 encoders, priors, vectores y tablas esta dentro de ese total.
- El componente mas costoso es Stable Diffusion 1.5 congelado para generar 50.000 imagenes por configuracion; se recomienda GPU con al menos 16 GB de VRAM para SD 1.5 en FP16.
- Los encoders EEG y los priors son ligeros y pueden ejecutarse en CPU o en GPU consumer (RTX 3060 y superiores) una vez cargados los safetensors.
- Opciones de despliegue: el codigo de referencia usa PyTorch (`pip install -r requirements.txt` y `src/pretrained.py`); no se publican recetas para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un LLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lost in Generation (este repo) | Encoders EEG a CLIP/DINOv2 + SD 1.5 congelado | no disponible | no aplica | MIT | Pesos y tablas en HF, codigo en GitHub |
| Referencia THINGS-EEG2 (base de datos) | Solo datos EEG y fotografias | no aplica | no aplica | no disponible | OSF |
| ATM / EEG_Image_decode (LidongYang) | Decodificacion EEG hacia imagenes, version de 63 canales y 250 Hz | no disponible | no disponible | no disponible | Hugging Face Datasets |
| Stable Diffusion 1.5 | Generacion texto-imagen | no disponible en esta ficha | no disponible | no disponible | no disponible |

La comparativa se limita a esos elementos porque la informacion disponible no incluye otros sistemas de decodificacion EEG-a-imagen con cifras comparables.

## Limitaciones y advertencias

- El manuscrito esta marcado como no publicado y el repositorio tiene 0 descargas y 0 likes; los resultados no cuentan con revision por pares en la informacion disponible.
- La precision de recuperacion imagen generada es baja: el mejor resultado es 12,15 % de Top-1 frente a un 99,75 % cuando se usa el vector de la imagen real como referencia, lo que evidencia una perdida sustancial de informacion.
- Los datos de EEG y las fotografias no se incluyen en el repositorio: hay que obtener THINGS-EEG2 en OSF y la base THINGS por separado, con sus propias condiciones de uso.
- El modelo es especifico de sujeto (un encoder y un prior por sujeto, para 10 sujetos); no se ha validado en la informacion disponible la generalizacion a sujetos nuevos.
- Las entradas EEG erroneas degradan la metrica hasta valores cercanos al azar en algunas configuraciones (0,15 a 0,35 % de Top-1), por lo que cualquier inferencia debe llevar el control negativo.
- El idioma declarado es ingles; no hay capacidades multilingues.
- La licencia MIT cubre los artefactos publicados en el repositorio, pero el uso de Stable Diffusion 1.5 y de los conjuntos de datos de terceros queda sujeto a sus respectivas licencias.
- No se publican datos sobre sesgos, tasa de alucinacion en el sentido habitual ni rendimiento en dominios fuera de THINGS-EEG2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tanvir0vi/Lost-in-Generation
- Codigo: https://github.com/tanvir-ovi/Lost-in-Generation
- THINGS-EEG2 en OSF: https://osf.io/3jk45/
- Base de datos THINGS: https://osf.io/jum2f/
- Dataset EEG_Image_decode (63 canales, 250 Hz): https://huggingface.co/datasets/LidongYang/EEG_Image_decode
