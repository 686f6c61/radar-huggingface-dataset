# XformAI-india/Sana-Edit-V2-xrt

## Resumen

Sana Edit V2 xrt es un paquete de pesos en formato `.xrt` para el runtime XRT, derivado del modelo de edicion de imagen Sana Edit V2 publicado por taobao-mnn (MNN). No es un modelo entrenado por XformAI-india: el autor del repositorio empaqueta y recuantiza componentes de terceros (el denoiser de Sana Edit V2 y el autoencoder DC-AE de NVIDIA usado en Sana 1.1) para su ejecucion en el runtime XRT, orientado a dispositivos moviles y de bajos recursos. El repositorio se marca explicitamente como material de prueba interno y no apto para publicacion hasta revisar las licencias de todos los modelos de origen.

El modelo subyacente es un modelo de difusion para edicion de imagen por instruccion, con un denoiser de aproximadamente 600M parametros (fine-tune del Sana 600M 512px de NVIDIA) que trabaja sobre latentes de un autoencoder DC-AE con factor de compresion f32c32. La edicion se realiza en 6 pasos de muestreo y el prompt de instruccion se precalcula con los pesos publicados de Qwen3-0.6B, almacenandose ya resuelto en `prompt.xrt`.

La relevancia de este repositorio es fundamentalmente practica: demuestra la recuantizacion de un pipeline de edicion de imagen completo (encoder, denoiser y decoder) a anchos de 16, 8, 6, 5, 4 y 3 bits, con mediciones de tamano, tiempo de ejecucion, memoria pico y fidelidad (PSNR) tanto en portatil como en un movil con SoC Dimensity 1200. El repo ocupa 5,5 GB e incluye todos los anchos de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagen por instruccion; denoiser tipo Sana (fine-tune de Sana 600M 512px) sobre latentes de autoencoder DC-AE (f32c32) |
| Parametros totales | Aproximadamente 600M en el denoiser; parametros del encoder y decoder DC-AE no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits para encoder y decoder; 8, 6, 5, 4 y 3 bits para el denoiser (no existe version de 16 bits del denoiser) |
| Idiomas soportados | No disponible (la instruccion se procesa con Qwen3-0.6B y queda fijada en `prompt.xrt`) |
| Licencia | other (cada modelo de origen conserva la licencia de su publicador; el repositorio esta marcado como interno y no publicable) |
| Formato de pesos | `.xrt` (packs del runtime XRT); el modelo se organiza como carpeta con `prompt.xrt`, `denoiser.xrt`, `decoder.xrt`, `encoder.xrt` y `sampler.txt` |

## Arquitectura y entrenamiento

El pipeline sigue la estructura de Sana Edit V2: un encoder de imagen DC-AE comprime la imagen de entrada a un espacio latente con factor de compresion f32c32, un denoiser de difusion (fine-tune de Sana 600M a 512px) aplica la edicion condicionada por la instruccion ya codificada en `prompt.xrt`, y un decoder DC-AE reconstruye la imagen final. El muestreo se realiza en 6 pasos, segun indica el titulo del repositorio y el fichero `sampler.txt`.

No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre si hubo RLHF, DPO u otras etapas de alineacion; estos datos no estan disponibles. La innovacion tecnica del repositorio no reside en el entrenamiento sino en el empaquetado y la recuantizacion: el encoder y el decoder se toman directamente del checkpoint de NVIDIA DC-AE para Sana 1.1 (los packs de 16 y 8 bits salen del checkpoint; los de 6, 5, 4 y 3 bits se derivan de los valores de 16 bits, almacenando solo las 72 capas del encoder y 78 del decoder mas grandes a ancho reducido, mientras las pequenas permanecen a 8 bits). El denoiser, en cambio, solo existe en la version ya redondeada publicada por taobao-mnn (8 bits, 891 MB), por lo que no hay denoiser de 16 bits ni versiones mas estrechas derivadas de un original en alta precision.

## Capacidades

- Edicion de imagen por instruccion: modifica una fotografia de entrada segun una instruccion textual fijada en `prompt.xrt`, con estilo cartoon segun el titulo del repositorio.
- Generacion de imagen a 512x512 píxeles (resolucion del denoiser Sana 600M 512px).
- Muestreo en 6 pasos, lo que reduce el coste computacional frente a pipelines de difusion de decenas de pasos.
- Ejecucion en dispositivos moviles y portatiles mediante el runtime XRT, con memoria pico medida de 1,87 a 2,34 GB en un Dimensity 1200.
- Multiples anchos de cuantizacion para ajustar el equilibrio entre tamano, velocidad y fidelidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking; no disponibles.
- Capacidades multilingues: no disponibles (la instruccion se precalcula con Qwen3-0.6B y queda fija).

## Casos de uso

- Edicion de fotos en aplicacion movil: el par encoder/decoder de 8 bits (159 + 165 MB) redibujo una foto en 44,7 s con 6 pasos y 2,9 GB de memoria pico en un Dimensity 1200, lo que lo hace viable para apps de retoque integradas en el dispositivo.
- Filtros y estilizado cartoon: el modelo esta orientado a estilo cartoon y permite aplicar una instruccion fija de transformacion estetica a lotes de imagenes sin depender de la nube.
- Prototipado de pipelines de edicion en portatil: los packs de 16 y 8 bits ofrecen 38-39 dB de PSNR frente a la referencia y tiempos de 125-126 s, adecuados para validar resultados antes de desplegar en movil.
- Despliegue con restricciones severas de almacenamiento: los packs de 3 bits (83 + 86 MB encoder/decoder y 454 MB denoiser) permiten incluir el pipeline en aplicaciones con poco espacio, asumiendo perdida visible de calidad (23 dB, contornos perdidos y color irregular).
- Investigacion sobre recuantizacion de modelos de difusion: las tablas de PSNR, tiempo y memoria por ancho de bits sirven como referencia para estudiar el impacto de la cuantizacion en autoencoders y denoisers.
- Evaluacion comparativa de runtime: permite medir el rendimiento de XRT frente a otros runtimes moviles usando el mismo modelo y semilla, con metricas reproducibles de fidelidad y latencia.
- Pruebas de integracion en apps con un unico conjunto de ficheros: la app lista el modelo como un set fijo de archivos, por lo que sirve para validar el flujo de descarga y ejecucion de packs `.xrt` de principio a fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El repositorio incluye mediciones propias de fidelidad (PSNR), tiempo y memoria:

| Configuracion | Bits | Tamano (encoder + decoder) | Portatil: tiempo, PSNR | Movil (Dimensity 1200): tiempo, memoria pico, PSNR |
|---|---|---|---|---|
| f16 | 16 | 310 + 322 MB | 126 s, 38 dB | 227 s, 2,29 GB, 38 dB |
| 8 bits (por defecto) | 8 | 159 + 165 MB | 125 s, 39 dB | 194 s, 1,87 GB, 36 dB |
| q6 | 6 | 139 + 145 MB | 134 s, 41 dB | 244 s, 2,29 GB, 39 dB |
| q5 | 5 | 121 + 125 MB | 130 s, 39 dB | 193 s, 2,05 GB, 37 dB |
| q4 | 4 | 102 + 106 MB | 111 s, 33 dB | 248 s, 2,34 GB, 28 dB |
| q3 | 3 | 83 + 86 MB | 100 s, 23 dB | 192 s, 2,30 GB, 23 dB |
| Par publicado previamente | 8 | 159 + 165 MB | 113 s | 193 s, 1,72 GB |

| Denoiser | Tamano | PSNR frente al denoiser de 8 bits | Observacion visual |
|---|---|---|---|
| 8 bits (original publicado) | 891 MB | referencia | - |
| q6 | 780 MB | 41 dB | identico |
| q5 | 671 MB | 34 dB | identico |
| q4 | 563 MB | 28 dB | pequenos desplazamientos de contorno y sombreado |
| q3 | 454 MB | 21 dB | misma escena, colores mas apagados y contorno alterado |

Los cuatro denoisers reducidos se probaron solo en portatil, no en movil ni en la app.

## Requisitos de hardware

- VRAM/memoria estimada: en movil, entre 1,87 GB (8 bits) y 2,34 GB (4 bits) de memoria pico para el pipeline completo; en portatil no se reporta memoria pico, solo tiempos de 100-134 s por imagen.
- GPU recomendadas: no se especifican; las pruebas se hicieron en portatil (modelo no indicado) y en un SoC movil Dimensity 1200 con 4 hilos de CPU.
- Cabe en GPU de consumo: no hay datos de ejecucion en GPU de consumo (RTX 4090, etc.); el runtime XRT esta orientado a CPU movil y portatil.
- Opciones de despliegue: runtime XRT exclusivamente (packs `.xrt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de imagen.
- Latencia y throughput: 44,7 s por imagen de 6 pasos en la app sobre Dimensity 1200; 100-134 s por imagen en portatil segun ancho de bits. No se reporta throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sana Edit V2 xrt (este repo) | ~600M (denoiser) | 512x512, 6 pasos | 16 a 3 bits | other (interna, no publicable) | Hugging Face, repo de 5,5 GB |
| Sana Edit V2 (taobao-mnn/MNN-Sana-Edit-V2) | ~600M (denoiser) | 512x512 | pesos ya redondeados (8 bits) | la de su publicador | Hugging Face |
| Sana 1.1 (NVIDIA, via DC-AE) | 600M (denoiser base) | 512px | checkpoint completo en 16 bits para encoder/decoder | la de NVIDIA | Hugging Face (mit-han-lab) |

No se dispone de datos de rendimiento comparativo (PSNR, FID u otras metricas) frente a alternativas de edicion de imagen como InstructPix2Pix o modelos de difusion de mayor tamano; no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio marcado como interno y no publicable: la licencia de cada modelo de origen debe revisarse antes de cualquier distribucion; la licencia `other` no aclara los terminos de uso comercial.
- El denoiser no tiene version de 16 bits: solo existe la version ya redondeada publicada por taobao-mnn, por lo que la fidelidad maxima esta acotada por ese redondeo.
- La instruccion de edicion es fija y esta precalculada en `prompt.xrt`; el modelo no acepta instrucciones arbitrarias en tiempo de ejecucion sin regenerar ese fichero con Qwen3-0.6B.
- Calidad degradada a anchos bajos: el par de 3 bits pierde contornos y presenta color irregular (23 dB); el de 4 bits muestra cierto emborronado en bordes en movil (28 dB).
- Los denoisers de 6, 5, 4 y 3 bits solo se probaron en portatil, no en movil ni en la app, por lo que su comportamiento en produccion movil no esta verificado.
- El modelo esta orientado a estilo cartoon y resolucion 512x512; no se documentan capacidades para otras resoluciones o estilos.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede alterar identidades, texto o detalles de la imagen original; no hay evaluaciones de sesgo publicadas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni limitaciones de contexto textual.
- El repositorio tiene 0 descargas y 0 likes, y las fechas de creacion y actualizacion son futuras (2026), lo que sugiere un estado de prueba o datos inconsistentes en la plataforma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Sana-Edit-V2-xrt
- Modelo de origen del denoiser (taobao-mnn/MNN-Sana-Edit-V2): https://huggingface.co/taobao-mnn/MNN-Sana-Edit-V2
- Autoencoder DC-AE de NVIDIA para Sana 1.1 (mit-han-lab): https://huggingface.co/mit-han-lab/dc-ae-f32c32-sana-1.1-diffusers
