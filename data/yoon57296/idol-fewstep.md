# yoon57296/idol-fewstep

## Resumen

Idol few-step es un conjunto de dos modelos destilados (5 y 10 pasos) del transformer de difusion (DiT) de speridlabs/idol, un sistema que convierte una unica fotografia en una representacion 3D mediante Gaussian Splatting. El autor, yoon57296, aplica destilacion de trayectoria para reducir el coste de inferencia: el modelo original necesita 50 pasos con dos evaluaciones por paso (guidance), mientras que los estudiantes operan en 5 o 10 pasos con una sola evaluacion, ya que la guia esta integrada en los pesos.

La relevancia practica es el ahorro computacional: segun las mediciones del autor en una RTX 5060 Ti de 16 GB, el estudiante de 5 pasos tarda 4,9 s frente a los 66,5 s del original (aceleracion de 13,7x) y el de 10 pasos tarda 8,1 s (8,2x), con una degradacion medida de LPIPS 0,074 y 0,066 respectivamente frente al resultado de 50 pasos del original.

Los ficheros publicados (0,78 GB cada uno en safetensors) sustituyen unicamente el DiT de Idol; el resto de componentes del pipeline se descarga del repositorio original y requiere que cada usuario solicite DINOv3 ViT-H+/16 a Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) destilado sobre Gaussian Splatting; pipeline image-to-3D basado en TripoSplat |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen unica) |
| Tipos de cuantizacion | no disponible en los ficheros publicados; el repositorio del autor incluye una variante INT8 del original |
| Idiomas soportados | no disponible (modelo de imagen a 3D, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (0,78 GB por estudiante: `k5/student.safetensors` y `k10/student.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un DiT de difusion que genera Gaussian Splatting 3D a partir de una imagen, construido sobre TripoSplat (VAST, licencia MIT) y con el modelo base speridlabs/idol. La innovacion principal es la destilacion de trayectoria: se almacenaron una vez las trayectorias de 50 pasos del modelo original y cada estudiante aprendio la velocidad media a lo largo de cada decimo (10 pasos) o quinto (5 pasos) de una trayectoria. El estudiante de 10 pasos partio de los pesos de Idol con 5.000 iteraciones; el de 5 pasos partio del estudiante de 10 pasos con 4.000 iteraciones. Optimizador AdamW, tasa de aprendizaje 1e-5.

El conjunto de entrenamiento consta de 1.053 trayectorias (4 de ellas para validacion), cada una desde su propio ruido inicial, generadas a partir de 999 imagenes sinteticas producidas con FLUX.2 [klein] 4B y 54 imagenes de demostracion del SDK de Idol. Las caracteristicas de imagen se extraen con DINOv3 ViT-H+/16 y el autoencoder de FLUX.2. En inferencia, los estudiantes requieren exactamente 5 o 10 pasos Euler con `rescale_t` 3.0 y `cfg_strength` 0; otros recuentos de pasos no funcionan bien.

## Capacidades

- Conversion de una unica fotografia en una representacion 3D de Gaussian Splatting.
- Generacion rapida: 5 o 10 pasos de muestreo con una evaluacion por paso, sin classifier-free guidance separado.
- Renderizado desde multiples direcciones a partir del resultado 3D generado.
- Compatibilidad con el pipeline completo de Idol (carga del DiT original con los pesos destilados).
- No dispone de capacidades de texto, razonamiento, codigo, audio, tool calling ni agentes; es un modelo estrictamente de imagen a 3D.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Prototipado rapido de activos 3D a partir de fotos de producto: con 4,9 s por imagen en una GPU de gama media, el estudiante de 5 pasos permite iterar sobre disenos y vistas sin esperar el coste de 66,5 s del modelo de 50 pasos.
- Generacion de assets para escenas de realidad aumentada o videojuegos en pipelines por lotes: el estudiante de 10 pasos ofrece un equilibrio entre calidad (LPIPS 0,066, IoU 0,848) y velocidad (8,1 s), adecuado para procesar catalogos de imagenes.
- Reconstruccion 3D en entornos con recursos limitados: la aceleracion de 13,7x permite ejecutar la conversion en una RTX 5060 Ti de 16 GB, hardware de consumo, en lugar de requerir GPU de datacenter.
- Herramientas de comercio electronico que convierten fotos de producto en vistas 3D interactivas: el pipeline acepta imagenes limpias o generadas y produce Gaussian Splatting renderizable desde ocho direcciones.
- Integracion en aplicaciones de escritorio o demos interactivas: el peso de 0,78 GB del estudiante y el resto del pipeline descargable facilitan el despliegue local sin dependencia de servicios en la nube.
- Investigacion en destilacion de modelos de difusion: los dos estudiantes y las mediciones comparativas publicadas sirven como referencia reproducible para estudiar el compromiso entre numero de pasos y fidelidad geometrica.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5060 Ti 16 GB, sobre las 40 imagenes de evaluacion (ninguna usada en entrenamiento), semilla 42. LPIPS e IoU comparan renders desde 8 direcciones con el resultado de 50 pasos del original para la misma semilla; CLIP compara esos renders con la foto de entrada.

| Configuracion | Tiempo | Aceleracion | LPIPS medio / mediana (menor es mejor) | IoU (mayor es mejor) | CLIP a la foto (mayor es mejor) |
|---|---|---|---|---|---|
| Original, 50 pasos | 66,5 s | 1x | 0 | 1 | 0,873 |
| Estudiante 5 pasos | 4,9 s | 13,7x | 0,074 / 0,056 | 0,821 | 0,874 |
| Original, 3 pasos | 5,4 s | 12,2x | 0,121 / 0,111 | 0,787 | 0,753 |
| Estudiante 10 pasos | 8,1 s | 8,2x | 0,066 / 0,053 | 0,848 | 0,875 |
| Original, 5 pasos | 8,1 s | 8,2x | 0,090 / 0,081 | 0,828 | 0,825 |
| Original INT8 + 10 pasos | 11,7 s | 5,7x | 0,060 / 0,041 | 0,858 | 0,862 |

Como referencia, el original difiere de si mismo con LPIPS 0,108 cuando solo cambia la semilla (8 imagenes). El estudiante de 5 pasos supera a los pesos originales a 3 pasos (mismo tiempo aproximado) en 32 de las 40 imagenes; el de 10 pasos supera al original a 5 pasos en 32 de 40. La variante INT8 + 10 pasos, sin entrenamiento, es comparable al estudiante de 10 pasos en fidelidad (mejor en 27 de 40) pero 3,6 s mas lenta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; las mediciones se realizaron en una RTX 5060 Ti de 16 GB, lo que indica que el pipeline completo cabe en 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor); no se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, al menos en la RTX 5060 Ti 16 GB empleada para las pruebas.
- Opciones de despliegue: script `scripts/idol_lite.py` del repositorio Orbit, con configuraciones `configs/distill2_k5.yaml` y `configs/distill2_k10.yaml`; carga manual del safetensors en el DiT de Idol para otro codigo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 4,9 s por imagen con el estudiante de 5 pasos y 8,1 s con el de 10 pasos en RTX 5060 Ti 16 GB; el autor advierte que las mediciones del original se tomaron otro dia y las diferencias entre dias pueden llegar al 5 %, por lo que las aceleraciones podrian estar sobrestimadas en esa proporcion.

## Comparativa con modelos similares

| Modelo | Pasos | Tiempo (RTX 5060 Ti 16 GB) | LPIPS medio frente a original 50 pasos | IoU | Licencia |
|---|---|---|---|---|---|
| Idol original (50 pasos) | 50 | 66,5 s | 0 | 1 | Apache-2.0 |
| Idol few-step 5 pasos | 5 | 4,9 s | 0,074 | 0,821 | Apache-2.0 |
| Idol few-step 10 pasos | 10 | 8,1 s | 0,066 | 0,848 | Apache-2.0 |
| Idol original INT8 + 10 pasos | 10 | 11,7 s | 0,060 | 0,858 | Apache-2.0 |

No se dispone de comparativas con otros modelos de image-to-3D (por ejemplo, otros sistemas de Gaussian Splatting) en la informacion proporcionada.

## Limitaciones y advertencias

- Los estudiantes a veces colocan el objeto girado respecto al original (mas de 45 grados): 4 de 40 objetos con 5 pasos y 3 con 10 pasos; la variante INT8 + 10 pasos tambien gira 3.
- Las mediciones usan una sola semilla y 40 imagenes que son renders limpios o imagenes generadas; no se han evaluado fotografias reales.
- Las diferencias de tiempo entre dias pueden alcanzar el 5 %, por lo que las aceleraciones publicadas podrian estar sobrestimadas en esa magnitud.
- Como en el original, la camara predicha no coincide con el tamano del objeto en la foto; el repositorio incluye un paso que lo corrige.
- Los estudiantes solo funcionan correctamente con 5 o 10 pasos Euler, `rescale_t` 3.0 y `cfg_strength` 0; otros recuentos de pasos no dan buenos resultados.
- Requiere solicitar DINOv3 ViT-H+/16 a Meta (licencia DINOv3) y no se incluyen sus pesos; el uso queda sujeto a esa licencia ademas de la Apache-2.0 del modelo.
- El pipeline depende de componentes externos (resto de Idol, autoencoder de FLUX.2, DINOv3) no incluidos en el repositorio.
- Licencia Apache-2.0 para uso comercial, heredada del modelo original de Speridlabs, con la restriccion adicional de DINOv3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoon57296/idol-fewstep
- Modelo base: https://huggingface.co/speridlabs/idol
- Codigo, mediciones e informe (en coreano): https://github.com/packetways/Orbit
- TripoSplat: https://github.com/VAST-AI-Research/TripoSplat
- DINOv3 (solicitud de pesos): https://ai.meta.com/resources/models-and-libraries/dinov3-downloads/
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Tabla de licencias y fuentes: https://github.com/packetways/Orbit/blob/main/docs/licenses.md
