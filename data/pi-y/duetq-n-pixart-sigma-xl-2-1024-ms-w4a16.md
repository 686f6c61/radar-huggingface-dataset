# Pi-y/DuetQ-N-PixArt-Sigma-XL-2-1024-MS-W4A16

## Resumen

DuetQ-N PixArt-Sigma XL/2 W4A16 es un checkpoint cuantizado del modelo de generacion de imagenes PixArt-Sigma XL/2 de PixArt-alpha, publicado por el usuario Pi-y. Aplica una cuantizacion de pesos en 4 bits con activaciones en 16 bits (W4A16) sobre las 280 matrices de proyeccion de atencion y feedforward del transformer, sustituyendo la cuantizacion afin estandar por un codebook no uniforme de 16 niveles por canal de salida combinado con escalado con signo y una transformada de Hadamard normalizada.

El objetivo es reducir el almacenamiento del transformer sin degradar en exceso la fidelidad respecto al modelo original en FP16: el payload del transformer pasa de 1,138 GiB a 0,321 GiB (ratio de compresion 3,54x, reduccion del 71,8%). Es relevante para desarrolladores que quieran desplegar generacion text-to-image de 1024x1024 en GPUs con VRAM limitada manteniendo la fidelidad de la salida respecto al modelo base.

El repositorio es un checkpoint parcial de 0,3 GB que no incluye el text encoder, el VAE, el scheduler ni el tokenizador: estos se descargan del snapshot oficial de PixArt-Sigma XL/2 en Hugging Face. La integracion requiere el script `generate.py` incluido, ya que `DiffusionPipeline.from_pretrained()` no puede cargar directamente el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (PixArt-Sigma XL/2) con proyecciones cuantizadas DuetQ |
| Parametros totales | 594.542.592 pesos cuantizados en las 280 proyecciones; el transformer original tiene 1.221.712.192 bytes en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16: pesos en 4 bits por indice, codebook no uniforme de 16 niveles por canal de salida, escalas de entrada con signo y factor Hadamard compartido |
| Idiomas soportados | No disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint cuantiza 280 matrices de proyeccion (atencion y feedforward) del transformer de PixArt-Sigma XL/2. Cada byte almacena dos indices de 4 bits (nibble bajo primero), y cada canal de salida dispone de 16 valores FP16 de reconstruccion. La reconstruccion aplica un escalado de canal con signo y una transformada de Hadamard normalizada sobre la base de entrada transformada; cargar la matriz reconstruida en una capa lineal estandar sin esa transformada altera la salida. La calibracion se realizo con 16 prompts de calibracion, y se conservan los sesgos originales de cada capa.

No se trata de un modelo entrenado desde cero: es una adaptacion post-entrenamiento del checkpoint oficial PixArt-Sigma XL/2 en la revision `e102b3591cc82e97071b8b4cb90d834d0c487207`. En la model card no se detallan el dataset de entrenamiento del modelo base, el numero de tokens ni procesos de RLHF o DPO. La evaluacion de fidelidad se realizo generando una imagen por modelo para cada una de las 10.000 captions de validacion de COCO 2014, con embeddings de prompt y semillas identicos, resolucion 1024x1024, 20 pasos de denoising y guidance scale 4,5 sobre GPUs NVIDIA A800.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 a partir de prompts en lenguaje natural.
- Reproduccion de la fidelidad del modelo base en FP16 en terminos de distribucion de caracteristicas de Inception (FID 3,404 respecto a FP16) y similitud coseno emparejada (0,9011).
- Semillas reproducibles dentro de un mismo entorno de ejecucion; cambios de hardware o de versiones de librerias pueden alterar pixeles individuales.
- Verificacion en CPU con `--verify`: comprueba el digest SHA-256 y decodifica los 594.542.592 pesos cuantizados sin descargar el pipeline base.
- No soporta tool calling, agentes ni capacidades multilingues declaradas (no disponible).

## Casos de uso

- Generacion de imagenes en entornos con VRAM limitada: el payload del transformer se reduce a 0,321 GiB, lo que permite cargar la parte del transformer cuantizado junto al resto del pipeline en GPUs donde el modelo FP16 completo queda justo, manteniendo la fidelidad al modelo base.
- Prototipado creativo y generacion de assets visuales: el pipeline genera imagenes 1024x1024 con 20 pasos de denoising y guidance 4,5, util para maquetas y pruebas de concepto.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el unpacker de referencia y las metricas FID y similitud coseno frente a FP16, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan metodos de cuantizacion W4A16.
- Investigacion en mefodos de cuantizacion con codebook no uniforme: la combinacion de codebook por canal con Hadamard y escalas con signo es un ejemplo concreto para comparar frente a cuantizacion afin (como la adaptacion ViDiT-Q incluida en la comparativa).
- Despliegue offline con el snapshot oficial: con `--offline --base` se puede usar un snapshot local ya descargado, util en entornos sin acceso a red o con control de versiones estricto.
- Generacion reproducible en pipelines de evaluacion: al fijar semillas y usar los mismos embeddings, el modelo sirve para comparar sistematicamente configuraciones de denoising o de prompts.

## Benchmarks y rendimiento

Competencia en fidelidad respecto a FP16 (10.000 captions de COCO 2014, 1024x1024, 20 pasos, guidance 4,5, GPUs NVIDIA A800):

| Metodo | Pesos / activaciones | FID a FP16 (menor mejor) | Similitud coseno emparejada (mayor mejor) |
|---|---|---|---|
| ViDiT-Q (adaptacion de una ronda) | W4A16 | 10,318 | 0,8124 |
| DuetQ-N | W4A16 | 3,404 | 0,9011 |

DuetQ-N redujo el FID a FP16 en un 67,0 % y obtuvo mayor similitud coseno que la adaptacion ViDiT-Q en 9.382 de los 10.000 prompts. Ambas usan las mismas 280 proyecciones, 16 prompts de calibracion, escalado por canal y rotaciones de Hadamard con signo; ViDiT-Q aplica cuantizacion afin de 4 bits una sola vez, mientras que DuetQ-N ajusta un codebook no uniforme de 16 niveles por canal de salida.

Almacenamiento del transformer:

| Transformer | Payload de pesos (GiB) | Compresion |
|---|---|---|
| FP16 original | 1,138 | 1,00x |
| DuetQ-N W4A16 | 0,321 | 3,54x |

El payload se reduce un 71,8 %; las cifras excluyen cabeceras de serializacion, text encoder, VAE y snapshot base descargado.

## Requisitos de hardware

- GPU NVIDIA con soporte CUDA; el repositorio indica un entorno Python 3.11 con PyTorch CUDA (las instrucciones usan wheels CUDA 12.4 en Linux).
- El payload del transformer cuantizado ocupa 0,321 GiB, pero la memoria pico en GPU depende del pipeline completo (text encoder, VAE, scheduler y parametros del transformer no cuantizados), cuyo requisito exacto no se cuantifica en la model card.
- Recomendadas: GPUs NVIDIA A800/H100 para evaluacion a gran escala; no se indican modelos consumer concretos, aunque el tamano del transformer cuantizado (0,321 GiB) es compatible con GPUs consumer, siempre que la memoria pico del pipeline completo lo permita.
- Despliegue: el repositorio solo incluye el unpacker de referencia y el generador `generate.py`; no hay soporte directo para vLLM, llama.cpp, Ollama ni TGI (difusion, no LLM).
- Kernels CUDA compatibles: un kernel con lookup-table puede leer los indices de 4 bits y la tabla por fila sin materializar la matriz FP16 completa; los kernels que esperan INT4 afin o activaciones INT8 requieren cambios, y la ruta ViDiT-Q W4A8 no puede consumir este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuetQ-N PixArt-Sigma XL/2 W4A16 | 594,5 M de pesos cuantizados en 280 proyecciones (transformer original: 1,22 GB en FP16) | No disponible | FID a FP16 3,404; coseno 0,9011 | openrail++ | Hugging Face, 45 descargas |
| ViDiT-Q PixArt-Sigma XL/2 W4A16 (adaptacion de una ronda) | Mismas 280 proyecciones | No disponible | FID a FP16 10,318; coseno 0,8124 | No especificada en la informacion disponible | Implementacion en repositorio thu-nics/ViDiT-Q |
| PixArt-Sigma XL/2 FP16 (modelo base) | 1.221.712.192 bytes en FP16 | No disponible | Referencia FP16 | openrail++ | Hugging Face, revision e102b3591cc82e97071b8b4cb90d834d0c487207 |

## Limitaciones y advertencias

- El repositorio es un checkpoint parcial: no incluye text encoder, VAE, scheduler, tokenizador ni el resto de parametros del transformer, que se descargan del snapshot base; `DiffusionPipeline.from_pretrained()` falla si se apunta directamente al repositorio.
- La reconstruccion requiere el unpacker y la transformada de Hadamard con escalado de canal con signo; cargar las matrices en una capa lineal estandar sin esa transformada produce salidas incorrectas.
- Las metricas FID y similitud coseno miden fidelidad respecto a FP16, no alineacion con la caption ni preferencia humana.
- Riesgo de alucinacion visual inherente a los modelos de difusion; no se reportan datos especificos sobre sesgos del modelo base en la model card.
- El rendimiento no es determinista entre entornos: cambios de hardware o de versiones de librerias pueden modificar pixeles individuales.
- Restricciones de licencia: CreativeML Open RAIL++-M, con las restricciones de uso del parrafo 5 y el anexo A, que se aplican a esta derivada y deben acompanar su redistribucion.
- Compatibilidad de kernels limitada: no puede consumirse directamente con rutas ViDiT-Q W4A8 ni con kernels que esperan INT4 afin o INT8.
- Idiomas soportados no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Pi-y/DuetQ-N-PixArt-Sigma-XL-2-1024-MS-W4A16
- Modelo base (snapshot oficial PixArt-Sigma XL/2): https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-1024-MS/tree/e102b3591cc82e97071b8b4cb90d834d0c487207
- Repositorio ViDiT-Q (metodo de comparacion): https://github.com/thu-nics/ViDiT-Q
