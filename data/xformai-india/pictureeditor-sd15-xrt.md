# XformAI-india/PictureEditor-SD15-xrt

## Resumen

PictureEditor-SD15-xrt es un paquete de pesos para edición de imágenes por instrucción en lenguaje natural, derivado de InstructPix2Pix sobre Stable Diffusion 1.5 y acelerado con el adaptador de pocos pasos LCM-LoRA. Lo publica XformAI-india como material de prueba interno para su runtime XRT, un formato propietario (`.xrt`) que empaqueta el modelo como una carpeta de ficheros: lector de prompt, denoiser, decoder, encoder y un fichero de sampler.

El modelo no es una arquitectura nueva: reutiliza el denoiser de `timbrooks/instruct-pix2pix`, el text encoder de Stable Diffusion 1.5 y el autoencoder ligero TAESD de madebyollin, e integra LCM-LoRA en los pesos del denoiser para permitir edición en 4 pasos. Su interés práctico está en la cuantización agresiva (de 16 hasta 3 bits) y en el objetivo declarado de ejecución en dispositivos móviles de gama media, con medidas sobre un SoC Dimensity 1200.

La model card lo marca explícitamente como privado y no apto para publicación hasta revisar las licencias de todos los modelos fuente. El repositorio ocupa 1,1 GB y no registra descargas ni interacciones. No se documentan idiomas soportados ni pipeline en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet denoiser de InstructPix2Pix sobre SD 1.5) + text encoder CLIP de SD 1.5 + autoencoder TAESD; adaptador LCM-LoRA integrado en el denoiser |
| Parametros totales | no disponible (no se declara el recuento; el denoiser en f16 ocupa 1,72 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el prompt de texto se trunca segun el text encoder CLIP de SD 1.5) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits en formato `.xrt` propietario |
| Idiomas soportados | no disponible |
| Licencia | other (cada modelo fuente conserva su licencia; pendiente de revision por el autor) |
| Formato de pesos | `.xrt` (packs propietarios del runtime XRT); no se publican safetensors ni GGUF |

Tabla de tamanos por anchura (segun la model card):

| Bits | Denoiser | Prompt reader | Decoder | Encoder |
|---|---|---|---|---|
| 16 | 1,72 GB | 247 MB | 2,5 MB | 2,5 MB |
| 8 | 864 MB | 162 MB | 1,2 MB | 1,2 MB |
| 6 | 756 MB | 151 MB | 1,1 MB | 1,1 MB |
| 5 | 649 MB | 141 MB | 0,9 MB | 0,9 MB |
| 4 | 542 MB | 130 MB | 0,8 MB | 0,8 MB |
| 3 | 435 MB | 120 MB | 0,6 MB | 0,6 MB |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion latente para edicion de imagenes condicionada por instruccion textual. El denoiser procede de InstructPix2Pix, un UNet de SD 1.5 entrenado para recibir la imagen de entrada y una instruccion de edicion y producir la imagen modificada. Sobre ese denoiser se ha anadido LCM-LoRA (`latent-consistency/lcm-lora-sdv1-5`), un adaptador de consistencia latente que reduce el muestreo a 4 pasos; segun la model card, el adaptador se fusiona en los pesos del denoiser antes del redondeo a 16 bits. El lector de prompt es el text encoder de Stable Diffusion 1.5 y el par decoder/encoder es TAESD, un autoencoder destilado de muy baja capacidad (2,5 MB en 16 bits).

No se aportan datos sobre el entrenamiento original: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO (no aplica en un modelo de difusion de este tipo). La innovacion tecnica declarada es el empaquetado en el runtime XRT y la cadena de cuantizacion: los packs de 16 y 8 bits se generan directamente desde los checkpoints (el denoiser de 8 bits desde el checkpoint en precision completa, con LCM-LoRA ya fusionado), mientras que los de 6, 5, 4 y 3 bits se redondean a partir de los valores de 16 bits. Los packs de una misma anchura pueden combinarse entre si.

## Capacidades

- Edicion de imagenes por instruccion en lenguaje natural: el modelo recibe una foto y una orden textual (por ejemplo, "make it winter") y devuelve la imagen modificada.
- Muestreo en 4 pasos gracias al adaptador LCM-LoRA, lo que reduce el coste computacional frente a los 20-50 pasos habituales de SD 1.5.
- Generacion de imagenes a partir de un prompt, ya que el lector de prompt y el denoiser proceden de un pipeline de difusion completo.
- Ejecucion en CPU y en GPU movil: la model card reporta pruebas en un Dimensity 1200 tanto por linea de comandos (CPU) como en la aplicacion con conmutador de GPU.
- Cuantizacion seleccionable por componente, permitiendo mezclar anchuras (por ejemplo, denoiser a 8 bits con el resto a 16 bits).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision mas alla de la propia edicion de imagen, audio ni modo de pensamiento.

## Casos de uso

- Edicion fotografica en movil sin conexion: el pack de 8 bits ocupa 864 MB en el denoiser y la model card reporta 8,2 s y 2,9 GB de pico de memoria en un Dimensity 1200 con GPU activada, lo que lo hace viable para apps de retoque en dispositivo.
- Prototipado de funciones de edicion por instruccion: util para validar flujos de "cambia el fondo", "hazlo de invierno" o "convierte a acuarela" antes de invertir en un modelo mayor.
- Procesado por lotes en CPU: el pack de 8 bits tarda 13,6 s por imagen en el Dimensity 1200 en CPU, un orden de magnitud asumible para pipelines offline de baja frecuencia.
- Evaluacion comparativa de cuantizacion: los packs de 3 a 16 bits permiten medir el degradado de calidad (PSNR de 30 dB a 8 bits frente a 15 dB a 3 bits) y elegir el compromiso tamano/calidad para un dispositivo concreto.
- Integracion en el runtime XRT: sirve como referencia de formato para desarrolladores que implementen el cargador de packs `.xrt` (prompt, denoiser, decoder, encoder y sampler como ficheros separados).
- Demostraciones de edicion interactiva de baja latencia: con 4 pasos y muestreo en GPU movil, encaja en interfaces donde el usuario espera respuesta en segundos.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K no aplican). Si incluye una evaluacion interna de fidelidad por anchura, medida como PSNR contra el resultado de 16 bits sobre una foto de una manzana con la instruccion "make it winter", 4 pasos y 320 pixeles, en un portatil y en un Dimensity 1200:

| Bits | PSNR portatil | PSNR movil | Tiempo movil | Memoria pico movil | Valoracion visual (movil) |
|---|---|---|---|---|---|
| 16 | referencia | referencia | 16,6 s | 2,0 GB | manzana nevada sobre madera escarchada |
| 8 | 30 dB | 30 dB | 13,6 s | 1,2 GB | identico |
| 6 | 25 dB | 28 dB | 17,1 s | 2,0 GB | identico, nieve mas suave |
| 5 | 29 dB | 28 dB | 17,3 s | 1,9 GB | identico, nieve mas suave |
| 4 | 25 dB | 20 dB | 17,0 s | 1,7 GB | madera escarchada, pero la manzana se vuelve marron |
| 3 | 15 dB | 17 dB | 18,5 s | 1,6 GB | la manzana se convierte en una mancha moteada |

En la aplicacion con GPU activada, el denoiser de 8 bits tardo 8,2 s en convertir una foto de costa en invierno, con 2,9 GB de pico de memoria. La model card senala que en el portatil la instruccion cambio la imagen mucho menos que en el movil en todas las anchuras, incluida la de 16 bits.

## Requisitos de hardware

- VRAM/RAM estimada: el pack de 16 bits completo ronda 2,0 GB de pico en movil; el de 8 bits baja a 1,2 GB en CPU y 2,9 GB en GPU movil. En escritorio, con los cuatro componentes a 16 bits, el pico declarado es de 2,0 GB.
- GPU recomendadas: no se especifican modelos de escritorio. Las pruebas publicadas son sobre CPU y GPU integrada de un MediaTek Dimensity 1200.
- GPU de consumo: por tamano, cualquier GPU con 4 GB o mas deberia alojar los packs de 8 bits o inferiores; no hay mediciones publicadas en RTX 4090, A100 o H100.
- Opciones de despliegue: exclusivamente el runtime XRT del autor (formato `.xrt`). No hay pesos en safetensors, GGUF ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI, que ademas no estan orientados a difusion.
- Latencia y throughput: 13,6 s por imagen a 8 bits en CPU movil y 8,2 s en GPU movil, a 320 pixeles y 4 pasos. No se publican cifras de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PictureEditor-SD15-xrt | no disponible (denoiser 1,72 GB en f16) | 320 px en las pruebas; contexto de prompt de SD 1.5 | PSNR 30 dB a 8 bits frente a 16 bits; 8,2 s en GPU movil | other (pendiente de revision) | repo de 1,1 GB, 0 descargas, marcado como privado |
| timbrooks/instruct-pix2pix | UNet de SD 1.5 | 512 px tipico | modelo base de edicion por instruccion, muestreo de 20-50 pasos | licencia propia del autor | publico en Hugging Face |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | UNet de SD 1.5 | 512 px tipico | generacion texto-imagen, sin edicion por instruccion nativa | CreativeML OpenRAIL-M | publico en Hugging Face |
| latent-consistency/lcm-lora-sdv1-5 | adaptador LoRA | no aplica | reduce el muestreo a 4-8 pasos sobre SD 1.5 | licencia propia del autor | publico en Hugging Face |

No se dispone de comparaciones directas de calidad (FID, CLIP score) frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como interno y no apto para publicacion hasta que el autor revise las licencias de todos los modelos fuente; cada componente conserva la licencia de su editor original.
- La licencia es "other" y no se detalla el texto, por lo que el uso comercial no esta claro y requiere consulta directa al autor.
- El pack de 3 bits produce resultados pobres segun la propia model card (PSNR de 15-17 dB, la manzana se convierte en una mancha); no es apto para produccion.
- El pack de 4 bits degrada el contenido: la manzana se vuelve marron en lugar de nevada, con PSNR de 20 dB en movil.
- La evaluacion se limita a una sola imagen, una sola instruccion y 320 pixeles; no hay evidencia sobre otras resoluciones, dominios o instrucciones.
- En el portatil la instruccion cambio la imagen mucho menos que en el movil en todas las anchuras, lo que sugiere un comportamiento dependiente de la plataforma.
- No se documentan idiomas soportados; el text encoder es el CLIP de SD 1.5, con las limitaciones de comprension multilingue de ese modelo.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede introducir elementos no presentes en la imagen original o ignorar partes de la instruccion.
- El formato `.xrt` es propietario y solo lo carga el runtime XRT; no hay interoperabilidad con el ecosistema estandar de difusion.
- No hay datos de sesgos, evaluaciones de seguridad ni filtros de contenido documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/PictureEditor-SD15-xrt
- Denoiser base: https://huggingface.co/timbrooks/instruct-pix2pix
- Adaptador de pocos pasos: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Lector de prompt: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Autoencoder ligero: https://huggingface.co/madebyollin/taesd
