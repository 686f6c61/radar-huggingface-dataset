# wushuang98/Direct3D-V3-1.1

## Resumen

Direct3D-V3-1.1 es un modelo de difusion para generacion de mallas 3D a partir de una imagen de referencia, desarrollado por Shuang Wu y colaboradores de la Universidad de Nanjing, DreamTech, la Universidad de Hong Kong y la Universidad de Oxford. El trabajo se publico en ACM Transactions on Graphics (SIGGRAPH Asia 2026) y la version 1.1 aqui descrita corresponde a una revision de los pesos que mejora el detalle geometrico respecto a la version evaluada en el paper.

La innovacion principal es que el modelo opera directamente sobre rejillas de vóxeles SDF en su dominio nativo, sin un VAE latente intermedio. Esto elimina el cuello de botella de compresion que introduce perdida de detalle en las pipelines de difusion latente convencionales, y permite generar superficies con mayor fidelidad. La generacion se organiza en una cascada de tres etapas (512, 1024 y 1536 de resolucion) que se ejecutan en orden segun la resolucion objetivo.

El modelo se distribuye con licencia MIT, pesa 18,6 GB en el repositorio y se acompaña de codigo de inferencia, una demo en Gradio y el generador de malla gruesa VecShape como etapa previa. Es relevante para flujos de trabajo de image-to-3D que necesiten reconstruir geometria fina (grabados, bordes, estructuras delgadas) sin depender de un decodificador latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer sin latentes (latent-free) sobre rejillas de vóxeles SDF; cascada de tres etapas (512, 1024, 1536) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion 3D, no de texto) |
| Tipos de cuantizacion | pesos almacenados en FP32; inferencia por defecto en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la condicion de entrada es una imagen, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), con config.json y model_index.json |
| Tamano del repositorio | 18,6 GB |
| Condicionamiento | imagen de referencia (mapa de normales o render de arcilla blanca recomendados); features combinadas de cuatro capas de DINOv3 |
| Etapas de la cascada | shape_transformers_512, shape_transformers_1024, shape_transformers_1536 |
| Entorno de referencia | Python 3.12, PyTorch 2.14.1, CUDA 13.0, FlashAttention 2 |

## Arquitectura y entrenamiento

Direct3D-V3 es un diffusion transformer que modela directamente rejillas de vóxeles SDF de alta resolucion, prescindiendo del autoencoder variacional que emplean las pipelines de difusion latente. La generacion se estructura como una cascada de tres denoisers independientes (512, 1024 y 1536) que se invocan en secuencia: a resolucion 1024 se ejecutan las etapas 512 y 1024; para 1536 se añade la etapa final. Cada etapa dispone de su propio directorio con configuracion de arquitectura y muestreo, y se carga mediante `from_pretrained` a partir del `model_index` del config raiz.

La version 1.1 incorpora cambios respecto a la version del paper: se reentrenaron las tres etapas aumentando el numero de bloques transformer de 17 a 22 y reduciendo el tamaño oculto del decodificador de 8 a 4. Tambien se sustituyo el optimizador por Muon, lo que acelero la convergencia y mejoro la calidad de las mallas. Para el condicionamiento por imagen se combinan ahora features de cuatro capas de DINOv3. El modelo se distribuye con pesos en FP32 y usa BF16 en inferencia por defecto. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de mallas 3D de alta fidelidad a partir de una imagen de referencia, con detalle geometrico fino (grabados, bordes definidos, patrones de superficie).
- Generacion directa en el dominio de vóxeles SDF sin decodificador latente, lo que preserva detalle que se perderia en pipelines latentes.
- Cascada multi-resolucion configurable (512, 1024 o 1536) para ajustar el nivel de detalle al coste computacional.
- Refinamiento de mallas propias: acepta una malla alineada en OBJ, GLB o PLY mediante `--coarse-mesh`, saltandose VecShape y Qwen.
- Generacion de malla gruesa integrada mediante VecShape cuando no se aporta malla propia.
- Condicionamiento enriquecido con mapas de normales o renders de arcilla blanca para mejorar el detalle de la geometria generada.
- Soporte de inferencia por linea de comandos (`infer.py`) y demo interactiva en Gradio (`app.py`).
- No soporta tool calling, razonamiento multi-paso ni capacidades de texto, vision general o audio; su ambito es exclusivamente image-to-3D.

## Casos de uso

- Creacion de assets para videojuegos: a partir de un concept art o render de un personaje, el modelo genera una malla con detalle de superficie (por ejemplo, grabados en armaduras) que sirve como base para retopologia y texturizado posterior.
- Prototipado rapido en diseño de producto: dado un render o foto de un objeto, se obtiene una malla 3D en minutos para iterar sobre la forma antes de pasar a CAD, ajustando la resolucion de la cascada segun la fidelidad requerida.
- Refinamiento de escaneos o mallas existentes: usando `--coarse-mesh` con un OBJ, GLB o PLY alineado, el modelo mejora el detalle de una malla gruesa previa, lo que encaja en flujos de fotogrametria o escaneo 3D que necesiten superficies mas limpias.
- Generacion de assets para impresion 3D: la salida en mallas SDF con superficies bien definidas permite obtener geometria imprimible a partir de una unica imagen de referencia, con la etapa 1536 para piezas que requieran detalle fino.
- Contenido para realidad aumentada y virtual: generacion de modelos 3D ligeros a partir de fotos de producto para catalogos de AR, donde la fidelidad de la silueta y los bordes es critica.
- Investigacion en generacion 3D: el modelo sirve como referencia reproducible (licencia MIT, codigo y pesos publicados) para estudiar difusion sin latentes en el dominio de vóxeles y comparar con pipelines latentes.
- Previsualizacion en estudios de arquitectura o interiorismo: convertir una imagen de un mueble o elemento decorativo en una malla 3D para integrarla en escenas de previsualizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 18,6 GB con pesos en FP32; en BF16 la huella de pesos se reduce aproximadamente a la mitad, aunque no se documenta el desglose por etapa.
- Entorno de referencia del autor: Linux, Python 3.12, PyTorch 2.14.1, CUDA 13.0 y FlashAttention 2 compilado con C++20; requiere compilar extensiones GPU (voxelization y fill_holes).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el uso de FlashAttention 2 y BF16 se orienta a GPU con soporte de BF16 (serie A100/H100 o RTX 40xx en adelante).
- Viabilidad en GPU de consumo: no confirmada en la documentacion; la cascada completa a 1536 y los 18,6 GB de pesos sugieren que se necesita una GPU con VRAM alta, pero no se aportan cifras de VRAM.
- Opciones de despliegue: inferencia propia con `infer.py` y demo Gradio (`app.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables (por ejemplo, pipelines de difusion latente para image-to-3D) que permitan una comparacion cuantitativa fiable. La comparativa se limita a la diferencia conceptual que el propio autor destaca: Direct3D-V3 evita el VAE latente y modela voxeles SDF nativos, frente a las pipelines de difusion latente que comprimen la geometria en un espacio latente.

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-V3-1.1 | Difusion transformer sin latentes sobre voxeles SDF, cascada 512/1024/1536 | no disponible | no aplica | MIT | Pesos y codigo publicos |
| Pipelines de difusion latente image-to-3D | Difusion en espacio latente con VAE | no disponible | no aplica | variable | variable |

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo de generacion 3D, los sesgos potenciales vendrian de la distribucion del dataset de entrenamiento, que no se detalla.
- Riesgo de artefactos geometricos y de alucinacion de detalle en zonas ocluidas o poco visibles de la imagen de referencia; la calidad depende fuertemente de la imagen de condicionamiento.
- La recomendacion del autor de preparar mapas de normales o renders de arcilla blanca (incluso usando ChatGPT o Lotus-2) implica un paso de preprocesado adicional que afecta a la calidad final.
- El rendimiento mejora con imagenes que preserven punto de vista, silueta, proporciones y geometria fina; imagenes pobres o con perspectiva inconsistente degradan el resultado.
- La generacion de texturas aun no esta disponible: el modelo cubre solo geometria (la generacion de textura sin latentes figura como pendiente en el roadmap).
- El codigo de entrenamiento no esta publicado, lo que limita la reproducibilidad del entrenamiento y el ajuste fino.
- La licencia MIT permite uso comercial, pero conviene revisar las dependencias (VecShape, FlashAttention, DINOv3) por si tuvieran condiciones propias.
- Requiere un entorno muy especifico (CUDA 13.0, PyTorch 2.14.1, C++20) y compilacion de extensiones, lo que añade complejidad al despliegue en produccion.
- No hay datos publicados de latencia, throughput ni VRAM, por lo que el dimensionamiento de infraestructura debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/wushuang98/Direct3D-V3
- Pagina del proyecto: https://dreamtechai.github.io/Direct3D-V3
- Repositorio GitHub: https://github.com/DreamTechAI/Direct3D-V3
- Paper (ACM DL): https://dl.acm.org/doi/10.1145/3842524
- arXiv: https://arxiv.org/abs/2611.26511
- VecShape (generador de malla gruesa, etapa 1): https://github.com/DreamTechAI/VecShape
- Lotus-2 (prediccion de mapas de normales): https://github.com/EnVision-Research/Lotus-2
