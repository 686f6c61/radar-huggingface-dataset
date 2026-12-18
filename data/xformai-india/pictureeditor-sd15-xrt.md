# XformAI-india/PictureEditor-SD15-xrt

## Resumen

PictureEditor-SD15-xrt es un paquete de pesos empaquetados para el runtime XRT que implementa edicion de imagenes por instrucciones en lenguaje natural (image-to-image) sobre Stable Diffusion 1.5. Lo publica la organizacion XformAI-india en Hugging Face y combina el denoiser de timbrooks/instruct-pix2pix con el adaptador de pocos pasos latent-consistency/lcm-lora-sdv1-5, el lector de prompt de stable-diffusion-v1-5 y el codificador/decodificador ligero madebyollin/taesd.

El modelo resuelve el problema de editar una fotografia existente siguiendo una orden textual ("make it winter") en solo 4 pasos de muestreo, con un diseno orientado a ejecucion en movil y CPU: cada archivo `.xrt` agrupa en un unico contenedor las cinco partes del pipeline (prompt, denoiser, decoder, encoder y sampler) y se ofrece en anchos de 16, 8, 6, 5, 4 y 3 bits, desde 1,97 GB hasta 589 MB.

Su relevancia actual es practica: demuestra que un pipeline de edicion por instrucciones basado en SD 1.5 puede ejecutarse en un telefono de gama media (Dimensity 1200, CPU) en torno a 13-18 segundos por edicion con 1,2-2,0 GB de memoria pico, lo que lo hace apto para aplicaciones de edicion fotografica en dispositivo sin depender de la nube. No obstante, la licencia de los modelos de origen no ha sido revisada por el autor y cada componente conserva la licencia de su publicador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet denoiser + CLIP text encoder + VAE/TAESD autoencoder), con adaptador LCM LoRA integrado en los pesos del denoiser para muestreo en 4 pasos |
| Parametros totales | No disponible (el denoiser de 3 bits ocupa 467.892.672 bytes; no se indica el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; no hay ventana de contexto textual) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (en 3 bits los bloques de atencion se mantienen a 4 bits) |
| Idiomas soportados | No disponible (las instrucciones se procesan con el codificador de texto de SD 1.5, orientado a ingles) |
| Licencia | other (cada modelo de origen conserva la licencia de su publicador; no revisada por el autor) |
| Formato de pesos | `.xrt` (contenedor propio del runtime XRT con partes `prompt`, `denoiser`, `decoder`, `encoder`, `sampler`) |

Tabla de anchos publicados:

| Archivo | Tamano | Denoiser | Prompt reader, decoder y encoder |
|---|---|---|---|
| `PictureEditor-SD15-q16.xrt` | 1,97 GB | 16 bits | 16 bits |
| `PictureEditor-SD15-q8.xrt` | 1,12 GB | 8 bits | 16 bits |
| `PictureEditor-SD15-q6.xrt` | 910 MB | 6 bits | 6 bits |
| `PictureEditor-SD15-q5.xrt` | 792 MB | 5 bits | 5 bits |
| `PictureEditor-SD15-q4.xrt` | 674 MB | 4 bits | 4 bits |
| `PictureEditor-SD15-q3.xrt` | 589 MB | 3 bits (atencion a 4 bits) | 3 bits |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion de tipo Stable Diffusion 1.5 para edicion de imagenes condicionada por instruccion. La parte de generacion (denoiser) proviene de `timbrooks/instruct-pix2pix`, al que se ha fusionado el adaptador `latent-consistency/lcm-lora-sdv1-5` dentro de los pesos antes del redondeo, de modo que la inferencia se realiza en 4 pasos. El lector de prompt es el codificador de texto de `stable-diffusion-v1-5/stable-diffusion-v1-5`, y el codificador y decodificador de imagenes son los autoencoders ligeros de `madebyollin/taesd`.

No se proporcionan datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. La innovacion tecnica destacable es el empaquetado: el script `tools/pack_set_join.py` del runtime une las cinco partes en un unico archivo por ancho de bits, de forma que el runtime abre porciones como `PictureEditor-SD15-q8.xrt#denoiser`. Los packs de 16 y 8 bits se generan directamente desde los checkpoints (el denoiser desde el de precision completa, con el adaptador ya integrado antes del redondeo); los de 6, 5, 4 y 3 bits se redondean a partir de los valores de 16 bits. El pack de 3 bits se rehizo el 2026-12-07 manteniendo los bloques de atencion a 4 bits (`requantize_pack.py --wider attentions=4`), 33 MB mas que la version anterior.

## Capacidades

- Edicion de imagenes por instruccion en lenguaje natural (image-to-image), con un unico paso de inferencia de 4 pasos de muestreo.
- Generacion de variaciones controladas de una fotografia de entrada manteniendo la estructura general (segun la model card, una manzana con la instruccion "make it winter" conserva forma y mesa en anchos de 4 bits o mas).
- Ejecucion en CPU de telefono movil y en portatil, sin GPU dedicada obligatoria.
- Empaquetado en un unico archivo descargable por ancho de bits, con partes direccionables por nombre.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no disponible; el codificador de texto es el de SD 1.5, orientado a ingles.

## Casos de uso

- Edicion fotografica en dispositivo movil: la app puede aplicar instrucciones como "make it winter" sobre una foto del usuario en 8,2 s con GPU activada en un Dimensity 1200 (2,9 GB de memoria pico) usando el pack de 8 bits, sin enviar la imagen a un servidor.
- Filtros y retoques guiados por texto en aplicaciones de galeria: el modelo permite sustituir presets fijos por ordenes en lenguaje natural, con 4 pasos de muestreo y un unico archivo de 1,12 GB para el pack recomendado.
- Prototipado de pipelines de edicion por instruccion en portatil: los packs de 6, 5 y 4 bits (674-910 MB) permiten probar el flujo completo en CPU con memoria pico de 1,7-2,0 GB, util para validar casos de uso antes de portar a movil.
- Demos educativas de difusion de pocos pasos: el adaptador LCM integrado en los pesos hace que la inferencia en 4 pasos sea el modo por defecto, lo que simplifica explicar y reproducir el pipeline completo (prompt, denoiser, decoder, encoder, sampler) en un solo archivo.
- Distribucion de bajo ancho de banda: el pack de 3 bits (589 MB) o el de 4 bits (674 MB) permiten ofrecer edicion por instruccion en entornos con descargas limitadas, aceptando la perdida de calidad documentada.
- Evaluacion comparativa de cuantizacion: la tabla de fidelidad (PSNR frente al resultado de 16 bits) y los tiempos por ancho de bits permiten usar el modelo como banco de pruebas de esquemas de cuantizacion post-entrenamiento en un runtime concreto.
- Integracion en pipelines de procesado por lotes en CPU: al no requerir GPU y caber en 1,2-2,0 GB de memoria pico, puede ejecutarse en servidores sin acelerador para tareas de edicion masiva de baja prioridad.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score, etc.). Los unicos datos de rendimiento son mediciones internas de fidelidad y tiempo de ejecucion. Se transcriben a continuacion tal como aparecen en la informacion proporcionada: una foto de una manzana con la instruccion "make it winter", 4 pasos, imagen de trabajo a 320 pixeles; la fidelidad es el PSNR frente al resultado de 16 bits en la misma maquina; telefono Dimensity 1200 por linea de comandos en CPU a 38-42 C.

| Bits | Portatil, fidelidad | Telefono, fidelidad | Tiempo en telefono | Memoria pico en telefono | Valoracion visual (telefono) |
|---|---|---|---|---|---|
| 16 | - | - | 16,6 s | 2,0 GB | referencia: manzana nevada sobre madera escarchada |
| 8 | 30 dB | 30 dB | 13,6 s | 1,2 GB | igual |
| 6 | 25 dB | 28 dB | 17,1 s | 2,0 GB | igual, nieve mas suave |
| 5 | 29 dB | 28 dB | 17,3 s | 1,9 GB | igual, nieve mas suave |
| 4 | 25 dB | 20 dB | 17,0 s | 1,7 GB | madera escarchada, pero la manzana se vuelve marron en lugar de nevada |
| 3 | 15 dB | 17 dB | 18,5 s | 1,6 GB | la manzana se convierte en una mancha moteada |

Datos adicionales de rendimiento:

- En la app (Dimensity 1200, con GPU activada), el denoiser de 8 bits convirtio una foto de costa en invierno en 8,2 s con 2,9 GB de memoria pico.
- En el portatil, la misma instruccion cambio la imagen mucho menos que en el telefono en todos los anchos, incluido el de 16 bits.
- El denoiser de 3 bits rehecho (atencion a 4 bits) conserva la forma de la manzana y la mesa en portatil, pero la imagen adquiere un tinte rosa y violeta que los packs de 4 bits o mas no producen; solo se ha probado en portatil, no en telefono ni en la app.

## Requisitos de hardware

- Memoria pico medida en telefono (Dimensity 1200, CPU): 2,0 GB con 16 bits, 1,2 GB con 8 bits, 2,0 GB con 6 bits, 1,9 GB con 5 bits, 1,7 GB con 4 bits y 1,6 GB con 3 bits.
- Memoria pico en la app con GPU activada y denoiser de 8 bits: 2,9 GB.
- Tamano de descarga por ancho de bits: de 1,97 GB (16 bits) a 589 MB (3 bits); el pack que descarga la app es el de 8 bits (1,12 GB).
- GPU recomendadas: no disponibles; la model card solo documenta ejecucion en CPU de telefono y en portatil, y una prueba con GPU en el telefono.
- Cabe en GPU de consumo: no disponible (no se han publicado requisitos de VRAM para GPU de escritorio).
- Opciones de despliegue: unicamente el runtime XRT con sus archivos `.xrt` (partes `prompt`, `denoiser`, `decoder`, `encoder`, `sampler`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: 13,6-18,5 s por edicion en telefono por linea de comandos a 320 pixeles y 4 pasos; 8,2 s en la app con GPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PictureEditor-SD15-xrt | No disponible (denoiser de 3 bits: 467.892.672 bytes) | Edicion image-to-image en 4 pasos; sin contexto textual | PSNR 30 dB en 8 bits frente a 16 bits; 13,6 s en telefono | other (licencias de origen sin revisar) | Hugging Face, formato `.xrt` |
| timbrooks/instruct-pix2pix | No disponible | Edicion image-to-image de SD 1.5 | No disponible | No disponible en la informacion proporcionada | Hugging Face (modelo de origen del denoiser) |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | No disponible | Texto a imagen de SD 1.5 | No disponible | No disponible en la informacion proporcionada | Hugging Face (modelo de origen del prompt reader) |
| madebyollin/taesd | No disponible | Autoencoder ligero de SD | No disponible | No disponible en la informacion proporcionada | Hugging Face (origen de decoder y encoder) |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento, contexto o licencia de los modelos de origen frente a este empaquetado.

## Limitaciones y advertencias

- Licencia: el campo es `other` y la model card advierte explicitamente de que la licencia de cada modelo de origen no ha sido revisada; cada publicador conserva su licencia, por lo que el uso comercial exige verificar las condiciones de instruct-pix2pix, SD 1.5, LCM LoRA y TAESD por separado.
- Calidad en baja precision: el pack de 3 bits produce resultados pobres (manzana convertida en mancha moteada, PSNR de 15-17 dB); incluso el denoiser de 3 bits rehecho con atencion a 4 bits introduce un tinte rosa y violeta. La recomendacion de la propia model card es usar 4 bits o mas cuando haya espacio.
- El pack de 4 bits degrada el contenido: en la prueba de referencia la manzana se vuelve marron en lugar de nevada (PSNR de 20 dB en telefono).
- Consistencia entre plataformas: en portatil la misma instruccion cambio la imagen mucho menos que en telefono en todos los anchos, incluido el de 16 bits, lo que indica un comportamiento dependiente del entorno de ejecucion.
- El denoiser de 3 bits rehecho solo se ha probado en portatil, no en telefono ni en la app.
- Cobertura de pruebas muy limitada: las mediciones se basan en una unica foto (una manzana) con una unica instruccion ("make it winter") a 320 pixeles y 4 pasos.
- Idioma: no hay informacion sobre soporte multilingue; el codificador de texto es el de SD 1.5, orientado a ingles.
- Riesgo de alucinacion visual y de deriva semantica: como todo modelo de difusion, puede alterar contenido no solicitado de la imagen; no se documentan salvaguardas de contenido.
- Formato propietario: los pesos solo son utilizables con el runtime XRT; no hay conversion publicada a safetensors ni a GGUF.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y varios archivos por partes eliminados el 2026-12-08 (solo quedan los `.xrt` unidos).

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/PictureEditor-SD15-xrt
- Modelo de origen del denoiser: https://huggingface.co/timbrooks/instruct-pix2pix
- Adaptador de pocos pasos: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Modelo de origen del lector de prompt: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Modelo de origen de decoder y encoder: https://huggingface.co/madebyollin/taesd
