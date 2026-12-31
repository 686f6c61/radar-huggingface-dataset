# p66134161/EJDIR-Net-Models

## Resumen

EJDIR-Net-Models es un repositorio de seis checkpoints en PyTorch para la restauracion de imagenes de teledeteccion adquiridas por sensores pushbroom, con compensacion del jitter (jitter compensation) de la plataforma. El proposito de la model card es proporcionar pesos para la arquitectura EJDIR-Net y la arquitectura JARNet, junto con redes de comparacion adaptadas al benchmark, concretamente IJCNN/IJC-Net, RestoreGAN, ResUNet-A, DeepVibes y la variante combinada DeepVibes + JARNet.

El problema que aborda es el desplazamiento angular de roll y pitch (incrementos en radianes) y la degradacion de la imagen por el sensado pushbroom; el modelo estima los incrementos y devuelve una imagen restaurada. El repositorio pesa 0.5 GB y contiene seis ficheros `.pth`, unos 80-90 MB cada uno. La model card indica que los checkpoints fueron seleccionados en el split de validacion del dataset emparejado ray_trac y que la geometria y el preprocesado siguen el benchmark Formosat-8.

La relevancia actual es acotada: proyecto de autor individual (p66134161), sin pipeline declarado, sin licencia, sin idiomas declarados y sin descargas registradas. Es una pieza de investigacion/academica reciente (creada en diciembre de 2026) con utilidad practica limitada a tareas de restauracion de imagenes de satelite, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EJDIR-Net (red para restauracion de imagenes pushbroom con estimacion de jitter), con variantes JARNet, DeepVibes, IJC-Net, RestoreGAN, ResUNet-A |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija 512 x 512) |
| Tipos de cuantizacion | no disponible (pesos en precision nativa de PyTorch, sin cuantizacion documentada) |
| Idiomas soportados | no disponibles (no aplica: modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dictionaries (`.pth`); no se publican safetensors ni GGUF |
| Entrada | Imagen pancromatica unica de 512 x 512 |
| Salida | Incrementos de roll y pitch en radianes (un par por linea) y/o imagen restaurada, segun checkpoint |
| Tamano del repositorio | 0.5 GB (6 checkpoints) |
| Libreria / framework | PyTorch |

## Arquitectura y entrenamiento

Los seis checkpoints cubren tareas relacionadas: `ejdir_net.pth` (epoca 7, etapa conjunta) devuelve incrementos y la imagen restaurada; `ijc_net.pth` (epoca 10), `restore_gan.pth` (epoca 9) y `resunet_a.pth` (epoca 25) devuelven imagen restaurada (ResUNet-A solo imagen); `deepvibes.pth` (epoca 16) estima incrementos; y `jarnet.pth` (epoca 9) ofrece la restauracion con el prior de movimiento de DeepVibes. La model card no describe la arquitectura interna en detalle, pero detalla un esquema concreto de estimacion: DeepVibes calcula incrementos de roll y pitch sobre la imagen completa; luego, para cada eje, se resta la media en las lineas 2-512, se integran los incrementos y se centra la trayectoria. JARNet usa ese prior de movimiento para restaurar la imagen.

El dataset de entrenamiento y seleccion de checkpoints es ray_trac (emparejado) y la geometria/preprocesado siguen Formosat-8. No se indica numero de tokens/patches procesados en el texto disponible, pero se mencionan 19.080 parches de test y 19.080 parches usados para la comparativa (29,68 dB PSNR, 0,8523 SSIM y 0,0228 MAE). El original de JARNet se atribuye a Zhang et al., IEEE TGRS 2025 (10.1109/TGRS.2025.3529671). No se documenta uso de RLHF, DPO ni tecnicas de alineacion, por lo que se trata en rigor como un modelo supervisado de regresion/restauracion de imagen, no de lenguaje.

## Capacidades

- Restauracion de imagenes pancromaticas pushbroom de 512 x 512 px.
- Estimacion de incrementos de roll y pitch en radianes (linea a linea).
- Compensacion de jitter mediante el prior de movimiento DeepVibes.
- Generacion de imagen restaurada a partir del prior de jitter (variante JARNet).
- El repositorio incluye checkpoints de comparacion (IJC-Net, RestoreGAN, ResUNet-A y DeepVibes) adaptados al benchmark.
- No es un modelo de lenguaje: no tiene generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No hay capacidades multilingues ni modos de pensamiento (no aplica).

## Casos de uso

- Preprocesado de imagenes de satelite Formosat-8/Pleiades: aplicar EJDIR-Net o DeepVibes + JARNet a tiras pancromaticas de 512 x 512 para obtener incrementos angulares y/o la imagen restaurada antes de la ortorrectificacion o el mosaico.
- Evaluacion de calidad de imagenes en estudios de teledeteccion: usar la salida de `ejdir_net.pth` como estimador de jitter y comprobar si los residuos se correlacionan con errores geolocalizacion, tal como propone el benchmark ray_trac.
- Reproduccion de resultados academicos: el repositorio incluye la tabla de evaluacion y los SHA-256 de los checkpoints, por lo que se puede replicar la comparativa de 19.080 parches de test (29,68 dB PSNR, 0,8523 SSIM, 0,0228 MAE) en entornos de investigacion.
- Benchmarking interno de modelos de restauracion: cargar los seis checkpoints y comparar PSNR/SSIM en nuevos sensores antes de decidir el pipeline de restauracion.
- Integracion en un pipeline de descarga y preparacion de imagenes (Command: `python inference.py --model ejdir_net --repo-id p66134161/EJDIR-Net-Models --input patch.tif`), usando `jarnet` cuando se requiera restauracion con prior de jitter.
- Prototipo docencia/investigacion sobre compensacion de jitter en sensores pushbroom: utilizar `deepvibes.pth` y `jarnet.pth` por separado para explicar el efecto del prior angular sobre la restauracion.
- Estudio comparativo de arquitecturas de restauracion (ResUNet-A, RestoreGAN, IJC-Net) sobre el mismo dataset fragmentado, con el objetivo de elegir la mejor relacion calidad/coste.

## Benchmarks y rendimiento

| Metrica | Valor | Comentario |
|---|---|---|
| PSNR | 29,68 dB | DeepVibes + JARNet, 19.080 parches de test |
| SSIM | 0,8523 | DeepVibes + JARNet, 19.080 parches de test |
| MAE de imagen | 0,0228 | DeepVibes + JARNet, 19.080 parches de test |

Los datos proceden de la model card, que remite a la tabla de evaluacion del repositorio de GitHub. No se publican resultados comparativos por checkpoint (EJDIR-Net, IJC-Net, RestoreGAN, ResUNet-A) en la informacion disponibles; por tanto, no se pueden comparar cifras por modelo. Tampoco hay benchmarks estandar (MMLU, HumanEval, GSM8K), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; los ficheros `.pth` individuales parecen de 80-100 MB, pero la model card no detalla el consumo en inferencia.
- Se espera que la inferencia a 512 x 512 pancromatico quepa en GPUs consumer (RTX 3060 12 GB o superior) si el modelo es de escala imagen, pero esto es una inferencia propia, no confirmada por el autor.
- GPU recomendadas: no disponibles; las GPUs de datacenter (A100, H100) y consumer (RTX 4090) son compatibles siempre que el codigo de inference.py use PyTorch CUDA.
- Opciones de despliegue: PyTorch (`inference.py` del repositorio). No se mencionan vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota importante: la ejecucion de `jarnet` y `all` requiere descargar la definicion de red de naturaleza externa (GitHub, nafcoafftflownet_arch.py), por lo que conviene preparar el cache de PyTorch Hub para uso offline. El loader verifica un SHA-256 de los checkpoints.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/Entrada | Comparativa de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EJDIR-Net | Restauracion de imagen pushbroom | no disponible | 512x512 px | 29,68 dB PSNR / 0,8523 SSIM (DeepVibes+JARNet) | no disponible | Hugging Face (p66134161/EJDIR-Net-Models) |
| JARNet original (Zhang et al., 2025) | Restauracion de imagen | no disponible | no disponible | referencia bibliografica TGRS 2025 | no disponible | publicacion IEEE |
| DeepVibes | Estimacion de incrementos | no disponible | imagen completa | sin datos comparativos | no disponible | incluido en el repo |
| ResUNet-A | Restauracion (comparativa) | no disponible | 512x512 px | sin datos comparativos | no disponible | incluido en el repo |

No se dispone de datos fiables sobre pesos, licencias o metricas de las alternativas dentro de la informacion proporcionada. La model card indica que las redes de comparacion son adaptaciones especificas para este benchmark, no modelos publicados de forma independiente.

## Limitaciones y advertencias

- Modelo muy especializado: solo entradas de imagen pancromatica 512 x 512 de sensores pushbroom; no es un modelo de texto, vision general, ni multimodal.
- La precision en otros sensores puede variar; la model card lo advierte explicitamente: geometria y preprocesado siguen Formosat-8, y "accuracy on other sensors may differ".
- Sin licencia declarada en Hugging Face: no se puede asumir uso comercial; hay que consultar al autor antes de reutilizar pesos en produccion.
- Riesgo de sobreajuste al benchmark ray_trac: la seleccion de checkpoints se hizo en validacion de ray_trac, por lo que las metricas pueden no generalizar a otros datasets.
- Dependencia externa: JARNet usa una definicion de red de terceros (GitHub) con verificacion por SHA-256; si el repositorio externo desaparece o cambia, la inferencia puede fallar. Conviene cachear la definicion de red y los checkpoints.
- El checkpoint `resunet_a.pth` solo devuelve la imagen restaurada (no incrementos), lo que limita su uso si se necesita el jitter estimado.
- No hay informacion sobre recursos de GPU ni latencia; para produccion es necesario medir a mano.
- Repositorio con 0 descargas y un solo like: poca validacion comunitaria, sin issues ni PR publicos en la informacion disponible.
- No se documentan sesgos porque no procesa texto ni personas; el principal riesgo es de generalizacion a otros satelites y a otras condiciones de adquisicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p66134161/EJDIR-Net-Models
- Dataset: https://huggingface.co/datasets/p66134161/EJDIR-Net-Dataset
- Repositorio de codigo: https://github.com/P66134161/EJDIR-Net
- Definicion de red JARNet (referencia pinneada): https://github.com/naturezhanghn/EJM/blob/84a4f51663ee24499b565298f96488bfc9086cf3/basicsr/models/archs/nafcoafftflownet_arch.py
- Paper original: https://doi.org/10.1109/TGRS.2025.3529671
