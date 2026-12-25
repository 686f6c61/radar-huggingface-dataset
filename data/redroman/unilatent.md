# RedRoman/UniLatent

## Resumen

UniLatent es un modelo de adaptadores y sustrato compartido desarrollado por Zihao He y Songhua Liu (School of Artificial Intelligence, Shanghai Jiao Tong University) que implementa un "hub" de espacio latente canonico de coste lineal para interoperar entre VAEs heterogeneos de imagen 2D y video 3D. El problema que resuelve es la incompatibilidad entre espacios latentes de distintos codecs: un latente producido por FLUX.1 no es directamente consumible por el decoder de SDXL, Wan o HunyuanVideo, lo que obliga a decodificar a pixeles y volver a codificar, con la perdida de informacion y el coste computacional que ello implica.

La propuesta tecnica se apoya en un sustrato espaciotemporal congelado de 53,98 M de parametros, sobre el que se injertan adaptadores por codec (con LoRA fusionable DW-LoRA, rangos r=48 y r=64) que llevan cualquier latente de entrada a un espacio canonico comun y de ahi al latente objetivo. Segun la model card, cubre 13 VAEs (6 preentrenados como "conocidos" y 7 no vistos), con 144 rutas dirigidas componibles y 116 evaluadas, lo que habilita rutas de conversion directas sin pasar por el dominio de pixeles.

Su relevancia ahora es de infraestructura mas que de generacion: no es un modelo generativo de texto ni de imagen, sino una capa de interoperabilidad para pipelines de difusion que mezclan modelos (Flux, SDXL, SD 2.1, Wan, CogVideoX, HunyuanVideo, LTX-Video, Mochi-1, MiniMax-H3, DC-AE), permitiendo reutilizar latentes, LoRAs y etapas intermedias entre ecosistemas distintos. El repositorio ocupa 2,8 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sustrato espaciotemporal congelado con doble mitad encoder/decoder, mas adaptadores por codec con LoRA fusionable (DW-LoRA) |
| Parametros totales | 53,98 M (sustrato congelado) + 38,72 M (plugins conocidos ancla Wan 2.1) + adaptadores por codec de 18,39 M a 51,37 M (parametros de E/S) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; trabaja sobre latentes con perfiles temporales T=17/31/33/49/65/81) |
| Tipos de cuantizacion | No disponible; los checkpoints se publican en FP32 (EMA puro, sin estado del optimizador) |
| Idiomas soportados | No disponible (modelo de espacio latente, sin capacidades linguisticas declaradas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (substrato y adaptadores) y `.npz` (27 perfiles de soporte temporal causal); incluye `SHA256SUMS.txt` y `manifest.json` |

Detalle de adaptadores por codec (parametros de E/S y LoRA):

| Codec | Modalidad / rejilla | Split | Parametros E/S | LoRA (r) | Modo de injerto |
|---|---|---|---|---|---|
| MiniMax-H3 | 3D ViT, 17f, 32ch | No visto | 48,16 M | 15,51 M (r=64) | ViT-18 / 4x-t2 |
| Wan 2.2 | 3D/2D, 4f, 48ch | Conocido | 31,33 M | 11,76 M (r=48) | 4x-t2 / 8x |
| CogVideoX | 3D, 4f, 16ch | Conocido | 31,42 M | 11,76 M (r=48) | 2x-t2 / 4x |
| HunyuanVideo | 3D, 4f, 16ch | No visto | 31,30 M | 11,76 M (r=48) | 2x-t2 / 4x |
| LTX-2.3 | 3D, 8f, 32x, 128ch | No visto | 37,87 M | 15,51 M (r=64) | 4x-t2 / 4x Wide |
| LTX-2 | 3D, 8f, 32x, 128ch | No visto | 26,73 M | 11,76 M (r=48) | 4x-t2 / 4x |
| LTX-Video | 3D, 8f, 32x, 128ch | No visto | 26,73 M | 11,76 M (r=48) | 4x-t2 / 4x |
| Mochi-1 | 3D, 6f, 12ch | No visto | 18,39 M | 11,52 M (r=48) | Pure-IO (solo encoder) |
| FLUX.1 | 2D, 8x, 16ch | No visto | 51,37 M | 11,76 M (r=48) | 4x / 2x Wide |
| SD 2.1 | 2D, 8x, 4ch | Conocido | 51,37 M | 11,76 M (r=48) | 4x / 2x Wide |
| SDXL 1.0 | 2D, 8x, 4ch | Conocido | 41,25 M | 11,76 M (r=48) | 4x / 2x |
| DC-AE 32x | 2D, 32x, 32ch | Conocido | 49,52 M | 15,51 M (r=64) | 2x / 4x |

## Arquitectura y entrenamiento

UniLatent no es un transformer generativo ni un modelo de lenguaje: es un sistema de alineamiento de espacios latentes. El nucleo es un sustrato espaciotemporal congelado de 53,98 M de parametros en FP32, con estructura de doble mitad (`f_enc`, `f_dec`), que actua como espacio canonico compartido. Sobre el se injertan adaptadores especificos por codec que proyectan el latente de cada VAE hacia el espacio canonico y desde el hacia el latente del VAE destino. El injerto usa LoRA fusionable (DW-LoRA) con rangos r=48 o r=64 segun la rejilla del codec; la model card declara 0,0 ms de sobrecoste por capa cuando el adaptador esta fusionado.

El diseno de escalado es lo mas relevante tecnicamente: la model card describe una incorporacion de nuevos codecs "anchor-only" de coste O(N), es decir, anadir un VAE nuevo no requiere reentrenar el sustrato ni el resto de adaptadores, sino solo ajustar el adaptador del nuevo codec frente a un ancla (identidad Wan 2.1). El estado `fm_known_plugins_ema.pt` (38,72 M) contiene esa ancla y la interfaz base de los 6 codecs conocidos. Ademas, se distribuyen 27 perfiles `.npz` de soporte temporal causal (T=17/31/33/49/65/81) que sirven de nucleo a una base de fase continua analitica para reconciliar strides temporales heterogeneos (4f, 6f, 8f, 17f) entre modelos de video.

No se han proporcionado datos sobre el volumen o composicion del dataset de entrenamiento, ni sobre el uso de RLHF o DPO (no tiene sentido en este tipo de modelo). Los pesos son checkpoints EMA puros, sin redistribuir pesos base de VAEs de terceros ("zero third-party base VAE weights redistributed"), lo que es relevante de cara a la licencia. La model card referencia el paper arXiv:2612.40750 y el repositorio GitHub RedRoman/unilatent.

## Capacidades

- Traduccion entre espacios latentes de 13 VAEs distintos: imagen 2D (FLUX.1, SDXL 1.0, SD 2.1, DC-AE 32x) y video 3D (Wan 2.2, CogVideoX, HunyuanVideo, LTX-2, LTX-2.3, LTX-Video, Mochi-1, MiniMax-H3).
- 144 rutas dirigidas componibles entre codecs, con 116 evaluadas segun la model card.
- Incorporacion de codecs no vistos ("unseen") solo con el adaptador correspondiente, sin reentrenar el sustrato.
- Fusión de LoRAs concretos por codec (DW-LoRA, r=48/64) con sobrecoste declarado nulo tras fusionar.
- Soporte de strides temporales heterogeneos (4f, 6f, 8f, 17f) mediante perfiles de soporte temporal causal.
- Interoperabilidad de latentes 2D y 3D en un mismo espacio canonico, lo que permite puentes imagen-video.
- No es un modelo de lenguaje: no tiene tool calling, agentes, modo de razonamiento, multilingueismo ni comprension de audio declarados.

## Casos de uso

- Reutilizacion de latentes entre pipelines de imagen: convertir latentes de FLUX.1 (16 canales, 8x) a los 4 canales y 8x de SDXL o SD 2.1 sin decodificar a pixeles, evitando una vuelta completa de VAE y la perdida asociada a la recompresion.
- Sugerencia de imagen a video: latente inicial de un modelo 2D (por ejemplo SDXL) proyectado al espacio de un modelo de video (Wan 2.2, CogVideoX o HunyuanVideo) para arrancar la difusion temporal desde una representacion ya establecida, ahorrando pasos de condicionamiento.
- Reutilizacion de adaptadores y estilos entre familias de difusion: al operar en un espacio canonico comun, un LoRA ajustado en una familia puede trasladarse a otra mediante la composicion de adaptadores, algo util para equipos que mantienen estilos propietarios en varios modelos.
- Mezcla de modelos en un mismo pipeline de generacion: encadenar VAE de distinta factorizacion (por ejemplo DC-AE 32x con SD 2.1 8x) como etapas de un pipeline de superresolucion o de refino, sin pasar por el dominio de pixeles.
- Investigacion en alineamiento de representaciones: comparar y transferir rasgos latentes entre 13 codecs de forma controlada, con el ancla Wan 2.1 y el sustrato congelado como referencia comun, lo que facilita estudios reproducibles de geometria latente.
- Evaluacion de codecs generativos: usar las 144 rutas componibles como banco de pruebas para medir la consistencia de reconstruccion de un VAE frente a los demas, aislando el efecto del codec del efecto del generador.
- Reaprovechamiento de latentes en pipelines de video largos: con los perfiles temporales (T=17 a 81) se pueden encadenar tramos generados por codecs con strides distintos (Mochi-1 a 6f, LTX a 8f, MiniMax-H3 a 17f) manteniendo coherencia temporal en el espacio canonico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara cifras estructurales (144 rutas componibles, 116 evaluadas, 13 VAEs, 53,98 M de parametros de sustrato) sin metricas numericas de calidad (PSNR, LPIPS, FID o similares) ni comparaciones con metodos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: el sustrato congelado de 53,98 M parametros en FP32 ocupa unos 206,2 MiB; los plugins conocidos, unos 148,0 MiB. Cada adaptador ocupa entre 114,5 MiB (Mochi-1) y 248,5 MiB (DC-AE 32x). Con un adaptador cargado conjuntamente, la huella de pesos ronda los 0,5-0,6 GB, mas el coste de los VAEs originales que se interconectan, que dominan el consumo real.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB de VRAM para el sustrato y adaptadores; en la practica el limite lo ponen los VAEs de imagen y video del pipeline (modelos de video como HunyuanVideo o Wan requieren GPU de 24-80 GB segun precision y resolucion).
- Cabe en GPU de consumo: si, el sustrato y los adaptadores caben en cualquier RTX con 8 GB o mas; el codigo de ejemplo declara soporte para `cuda:0` y `npu:0` (Ascend).
- Opciones de despliegue: el repositorio se publica como libreria PyTorch (`library_name: pytorch`) con codigo oficial en GitHub; no se mencionan conversiones a GGUF, vLLM, Ollama ni TGI, y no aplica, porque no es un modelo autoregresivo.
- Latencia y throughput estimados: no disponible; la model card solo afirma 0,0 ms de sobrecoste por capa con adaptadores fusionados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniLatent | Hub de interoperabilidad entre espacios latentes (adaptadores + sustrato congelado) | 53,98 M sustrato + 18,39-51,37 M por adaptador | 13 VAEs, 144 rutas, perfiles temporales hasta T=81 | MIT | Hugging Face y GitHub |
| Otros metodos de alineamiento entre VAEs | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |
| VAE individual (FLUX.1, SDXL, Wan, etc.) | Codec de un solo modelo, sin interoperabilidad | No disponible en la informacion proporcionada | Un unico espacio latente | Variable por modelo | Hugging Face, distintos repos |

No se identifican en la informacion disponible alternativas publicas equivalentes al planteamiento de hub canonico multi-VAE, por lo que la comparativa con modelos de la misma categoria queda incompleta.

## Limitaciones y advertencias

- Es un modelo de infraestructura: no genera texto, imagenes ni video por si mismo; su calidad final depende por completo de los VAEs que se conectan.
- La model card no publica metricas cuantitativas de fidelidad de las traducciones latentes (PSNR, LPIPS u otras), por lo que no hay evidencia numerica verificable de la calidad de las 116 rutas evaluadas.
- Existe riesgo de deriva acumulada en rutas componibles de varios saltos (A a B a C): cada proyeccion introduce error y no se documenta la degradacion por longitud de ruta.
- No se proporcionan datos de idiomas, sesgos ni evaluacion cualitativa; la ausencia de sesgos no puede asumirse.
- Los checkpoints son FP32 exclusivamente, sin versiones cuantizadas publicadas; el despliegue en entornos con VRAM ajustada exige cuantizar por cuenta propia o recurrir a los VAEs externos en precision reducida.
- Los pesos se publican sin incluir los VAEs base de terceros: el usuario debe descargar y respetar por separado las licencias de FLUX.1, SDXL, Wan, HunyuanVideo, LTX, Mochi, MiniMax-H3 y DC-AE, algunas de ellas restrictivas para uso comercial.
- La licencia MIT cubre los pesos y el codigo publicados, pero no exime de las condiciones de los modelos conectados.
- El soporte de la comunidad es practicamente inexistente en el momento de la consulta: 0 descargas y 0 likes, lo que implica ausencia de validacion independiente y de issues resueltas.
- El codigo de ejemplo importa funciones internas de entrenamiento (`scripts.train_fm_gate`, `load_fm_foundation`, `_load_merged_adapter_bundle`), una API no estabilizada sujeta a cambios.
- La model card describe destinos de ejecucion CUDA y NPU, pero no hay soporte declarado para Apple Silicon ni CPU, y no se documenta FlashAttention ni aceleracion especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedRoman/UniLatent
- Paper (arXiv:2612.40750): https://arxiv.org/abs/2612.40750
- Repositorio GitHub: https://github.com/RedRoman/unilatent
- Licencia: https://huggingface.co/RedRoman/UniLatent/blob/main/LICENSE
- Checksums: https://huggingface.co/RedRoman/UniLatent/blob/main/SHA256SUMS.txt
- Manifiesto: https://huggingface.co/RedRoman/UniLatent/blob/main/manifest.json
