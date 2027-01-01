# rootonchair/MAGI-2-nunchaku-lite-int4

## Resumen

MAGI-2-nunchaku-lite-int4 es una version cuantizada en INT4 del transformer de video y audio MAGI-2 de Sand AI, un modelo de mezcla de expertos (MoE) de 482.000 millones de parametros destinado a generacion texto-a-video con audio. La modificacion la firma el usuario rootonchair y aplica cuantizacion W4A4 (pesos y activaciones en 4 bits) en las capas de expertos mediante Nunchaku Lite y SVDQuant, reduciendo el peso en disco del transformer de 965 GB en BF16 a 262,5 GB y permitiendo la inferencia en una unica GPU de 80 GB.

El modelo incluye un codificador de texto Qwen3.5 27B cuantizado en NF4 y una variante adicional con transformada de Hadamard que mejora la nitidez y la estabilidad temporal del video. Su relevancia practica es clara: about ya permite ejecutar localmente un generador de video de escala muy superior a la habitual en un solo acelerador, a costa de requerir una unidad SSD rapida de unos 300 GB y leer capas de expertos desde disco en cada paso.

Se distribuye en tres carpetas: pesos INT4 estandar, pesos INT4 con Hadamard y el codificador de texto NF4. Solo carga con el codigo del repositorio y la biblioteca nunchaku-lite; Diffusers, ComfyUI y el codigo original de MAGI-2 no son compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de video y audio (modelo base MAGI-2, revision b2622a9) |
| Parametros totales | 482.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A4 (expertos en grupos de 64), SVDQuant INT4 W4A4, pesos de 8 bits en atencion y capas sin expertos, NF4 en el codificador de texto |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License (uso no comercial, con restricciones de entrenamiento y politica de uso aceptable) |
| Formato de pesos | safetensors |
| Pipeline | text-to-video |
| Tamano del repositorio | 542,2 GB |
| Codificador de texto | Qwen3.5 27B en NF4 (17 GB en disco) |

## Arquitectura y entrenamiento

El modelo base MAGI-2 es un transformer de mezcla de expertos multimodal de 482.000 millones de parametros que genera video y audio de forma conjunta. En esta version cuantizada, las 36 capas de expertos (la mayor parte de los pesos) se almacenan en INT4 W4A4 con grupos de cuantizacion de 64 elementos; 324 de las 480 capas lineales ordinarias usan SVDQuant INT4 W4A4; las capas de atencion, la `split_linear` y las cuatro capas sin expertos (0, 1, 38 y 39) se guardan en 8 bits y se computan en BF16; los enrutadores, normas y el resto mantienen la precision original.

La cuantizacion se realizo sin datos de calibracion. La decision de mantener atencion, `split_linear` y capas sin expertos en 8 bits es deliberada: en W4A4 estas partes provocaban parpadeo en el video. La variante con Hadamard aplica una transformacion ortogonal antes de cuantizar, lo que en la comparativa visual del autor produce imagenes claramente mas nitidas y estables que el INT4 sin Hadamard. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de video a partir de texto con resolucion 540p y duracion de hasta 10 segundos a 25 fps (unico modo probado).
- Generacion de audio sincronizado con el video, con modelos de VAEs especificos para audio (EAR_VAE, TurboVAE y Wan2.2 VAE).
- Decodificacion relativamente rapida: 16 pasos para un clip de 10 segundos, aproximadamente 39 minutos en total en una A100 80 GB.
- Ejecucion en una unica GPU NVIDIA de 80 GB o mas, con carga de capas de expertos desde disco bajo demanda.
- Codificacion de prompts mediante Qwen3.5 27B en NF4.
- No se documentan soporte de tool calling, modos de razonamiento ni capacidades multilingues especificas.

## Casos de uso

- Generacion de videos cortos de 10 segundos a 540p en investigación sobre modelos de video MoE, ejecutables localmente en una sola A100 80 GB gracias a la reduccion de 965 GB a 262,5 GB en disco.
- Prototipado de pipelines texto-a-video con audio integrado, usando el codificador Qwen3.5 NF4 y los VAEs de audio para obtener clips completos en 39 minutos.
- Evaluacion comparativa de tecnicas de cuantizacion W4A4 frente a NF4 o Hadamard, ya que el repositorio incluye clips de comparacion con el mismo prompt y semilla.
- Investigacion sobre compresion de modelos MoE de gran escala: la reduccion de 8 GPUs a 1 GPU con lectura desde disco permite estudiar el equilibrio entre throughput, ancho de banda de memoria y calidad visual.
- Generacion de material audiovisual no comercial (demostraciones, prototipos academicos) bajo la licencia comunitaria, con la limitacion explicita de no uso comercial.
- Benchmarking de infraestructura de almacenamiento: el rendimiento por paso (137-138 s) depende directamente de la velocidad del SSD, por lo que sirve para evaluar discos NVMe en cargas de inferencia.
- Integracion en pipelines de investigacion sobre generacion conjunta de video y audio mediante el codigo del repositorio y nunchaku-lite, ya que los formatos no son compatibles con Diffusers ni ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente aporta datos de tiempo y memoria: 137 s por paso en INT4 y 138 s por paso en INT4 + Hadamard en una A100 80 GB, con una comparativa visual cualitativa entre NVFP4, INT4 y INT4 + Hadamard sobre un prompt y una semilla. No hay comparacion cuantitativa con el modelo original.

## Requisitos de hardware

- VRAM: 29,8 GB de pesos siempre residentes en VRAM; hasta 67,0 GB para el clip de 540p, 10 s y 16 pasos. En la ejecucion de referencia el monitor mostro 73,9 GB al aprovechar el codigo el VRAM libre para capas de expertos.
- GPU recomendadas: NVIDIA A100 80 GB (configuracion probada); se menciona una variante NVFP4 para GPUs RTX 50 de 96 GB avec `rootonchair/MAGI-2-nunchaku-lite-nvfp4`.
- No cabe en GPUs de consumo de 24-32 GB: el requisito minimo documentado es una GPU NVIDIA de 80 GB o mas.
- Almacenamiento: unos 300 GB en SSD local rapido; los expertos se leen desde disco en cada paso, por lo que un disco lento degrada el tiempo por paso.
- Memoria de sistema: 125 GB de RAM probados; con menos memoria se incrementa la lectura desde disco.
- Software: Linux y PyTorch con CUDA 12.6 o superior; los kernels CUDA se descargan automaticamente.
- Opciones de despliegue: solo el codigo del repositorio y la biblioteca nunchaku-lite (repositorio GitHub `rootonchair/nunchaku-lite`). Diffusers, ComfyUI y el codigo original de MAGI-2 no pueden cargar estos pesos.
- Latencia y throughput: aproximadamente 39 minutos por clip de 540p y 10 s con 16 pasos (incluyendo carga, codificacion de texto y decodificacion).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | VRAM / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-nunchaku-lite-int4 | 482B MoE (base) | INT4 W4A4 + safetensors | 1 GPU de 80 GB (67-74 GB) | MAGI Model Community License | repositorio de rootonchair |
| MAGI-2-nunchaku-lite-nvfp4 | 482B MoE (base) | NVFP4 | 1 GPU RTX 50 de 96 GB | MAGI Model Community License | repositorio de rootonchair |
| MAGI-2 original (sand-ai/MAGI-2) | 482B MoE | BF16 | 8 GPUs, unos 195 GB por GPU | MAGI Model Community License | Hugging Face |
| Wan2.2-TI2V-5B (VAE usado como dependencia) | 5B (modelo distinto, solo como referencia de tamano) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de otras versiones alternativas directas de MAGI-2 para comparar cuantitativamente.

## Limitaciones y advertencias

- Solo se probo un prompt y una semilla; no hay comparacion lado a lado con el modelo original.
- En la version INT4 sin Hadamard las hojas finas parpadean ligeramente; el autor recomienda empezar por la carpeta `hadamard/`.
- 720p, image-to-video y entradas de referencia no se probaron.
- Licencia: uso no comercial unicamente, con restricciones para entrenar otros modelos con los pesos o sus salidas, y politica de uso aceptable (Anexo 1 de la MAGI Model Community License).
- No es una version oficial: Sand AI no ha respaldado esta modificacion.
- El reparto de pesos exige leer expertos desde disco en cada paso, por lo que la latencia depende criticamente del SSD y de la memoria RAM disponible (125 GB probados).
- Los kernels CUDA se descargan automaticamente, una dependencia de red a tener en cuenta en entornos aislados.
- No hay informacion sobre sesgos, idiomas ni evaluaciones de seguridad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-int4
- Variante NVFP4: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-nvfp4
- Biblioteca nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Codigo original MAGI-2: https://github.com/SandAI-org/MAGI-2 (commit 7d76568)
- Licencia: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-int4/blob/main/LICENSE
- VAEs y dependencias: sand-ai/MAGI-2-TurboVAED, Wan-AI/Wan2.2-TI2V-5B y earlab/EAR_VAE en Hugging Face
- Video comparativo: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-int4/resolve/main/examples/comparison.mp4
