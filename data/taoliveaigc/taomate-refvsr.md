# TaoLiveAIGC/TaoMate-RefVSR

## Resumen

TaoMate-RefVSR es un adaptador LoRA de superresolucion de video guiada por referencias, desarrollado por el equipo TaoLiveAIGC (Taobao & Tmall Group) sobre el modelo base MiniMaxAI/MiniMax-H3, en su variante H3-Ref2VA. Su proposito es realizar un upscaling en dos pasos de video hasta resolucion 2K (1708x960 en los ejemplos publicados) manteniendo la coherencia de detalles finos como texto pequeno, bordados o numeros de serie, apoyandose en imagenes de referencia.

El adaptador se distribuye como pesos safetensors de 3,9 GB que se anaden sobre la carpeta Ref2VA del modelo base, sin necesidad de descargar de nuevo los aproximadamente 144 GB del modelo completo. La propuesta es relevante porque permite restaurar video generado o de baja resolucion (480p) a 2K con fidelidad de detalle superior a metodos de superresolucion generica, y con un flujo de trabajo integrado en ComfyUI y en un Space de Hugging Face con ZeroGPU.

No se trata de un modelo de lenguaje sino de un modelo de video-to-video; no hay informacion disponible sobre parametros, contexto o capacidades linguisticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA sobre MiniMax-H3 (variante Ref2VA), pipeline video-to-video |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community (licencia "other", enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (adaptador LoRA); tamano del repo 3,9 GB |

## Arquitectura y entrenamiento

TaoMate-RefVSR es un adaptador LoRA disenado para el modelo base MiniMaxAI/MiniMax-H3, concretamente para la variante H3-Ref2VA (reference-to-video-variation). El flujo descrito en la model card es una superresolucion de video en dos pasos guiada por referencias: el modelo recibe un video de entrada de baja resolucion (en los ejemplos, 854x480) junto con una o dos imagenes de referencia y un prompt, y produce un video restaurado a 2K (1708x960) manteniendo detalles concretos que la referencia especifica, como numeros de reloj, etiquetas de productos o bordados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card destaca que el adaptador se puede aplicar sobre la carpeta Ref2VA original del modelo base, anadiendo unicamente los dos pesos y la configuracion (3,86 GB) sin redescargar el modelo completo.

## Capacidades

- Superresolucion de video guiada por referencias: upscaling de video de baja resolucion a 2K (1708x960 en los ejemplos publicados).
- Restauracion de detalle fino: preservacion de texto pequeno, numeros y bordados cuando se proporcionan imagenes de referencia.
- Generacion de video a partir de referencias (Ref2VA): el adaptador hereda la capacidad reference-to-video del modelo base.
- Flujo de trabajo en dos pasos: upscaling progresivo (2x o 3x segun el ejemplo).
- Integracion con ComfyUI mediante un nodo single-GPU y un workflow JSON publicado.
- Disponible en un Space de Hugging Face con ZeroGPU (hasta 3 segundos a 2x en el preview online).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Restauracion de video generado por IA a 2K: el modelo toma un clip de 480p generado por un modelo de video y lo eleva a 1708x960 manteniendo el detalle de etiquetas o texto cuando se aportan fotos de referencia. Es adecuado porque el ejemplo publicado demuestra que conserva numeros de reloj y texto de etiquetas que otros upscalers degradan.
- Upscaling de material de producto para e-commerce: clips de relojes, te, ropa o botellas pueden restaurarse a 2K con la foto del producto como referencia, garantizando que el texto y los bordados sean legibles en el resultado final.
- Postproduccion en pipelines de video generativo: el adaptador se integra en ComfyUI con un nodo single-GPU, lo que permite encadenarlo tras un modelo text-to-video o image-to-video para obtener la resolucion final.
- Restauracion de video de archivo o de baja calidad: con una o dos fotos de referencia del sujeto se puede recuperar detalle en planos donde la compresion o la baja resolucion han destruido la informacion.
- Prototipado rapido en navegador: el Space con ZeroGPU permite probar clips de hasta 3 segundos a 2x subiendo un video y dos imagenes de referencia, util para validar prompts y referencias antes de ejecutar el flujo local completo.
- Generacion de video con variacion controlada a partir de referencias: al heredar la capacidad Ref2VA del modelo base, el adaptador permite generar variaciones de video condicionadas por imagenes de referencia, no solo superresolver.
- Comparacion de metodos de upscaling: los ejemplos publicados incluyen comparativas frente a NVIDIA Open-H3 IC y la API MiniMax H3 2K, utiles para decidir que metodo emplear en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye comparativas visuales cualitativas frente a NVIDIA Open-H3 IC y la API MiniMax H3 2K en cinco clips de 480p, en las que se observa que RefVSR 1550-raw preserva el numero de reloj `T-08 / 036` (igual que la API) mientras NVIDIA Open-H3 IC lo lee como `035`. No se aportan metricas cuantitativas como PSNR, SSIM o LPIPS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 3,9 GB en disco y se suma al modelo base MiniMax-H3 (descarga completa de unos 144 GB), por lo que la inferencia requiere una GPU de gama alta.
- GPU recomendadas: no se especifican modelos concretos; el flujo de ComfyUI esta marcado como single-GPU, y el Space online usa ZeroGPU de Hugging Face.
- Cabe en consumer GPU: no disponible; el tamano del modelo base hace improbable que quepa en GPUs de consumo.
- Opciones de despliegue: ComfyUI (nodo single-GPU con workflow JSON y ejemplo de API), Space de Hugging Face con ZeroGPU, y ejecucion local sobre la carpeta Ref2VA del modelo base.
- Latencia y throughput: no disponibles; la model card solo indica que el preview en navegador admite hasta 3 segundos a 2x y que el ejemplo completo de 3x requiere el flujo local.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion de salida | Referencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TaoMate-RefVSR | LoRA sobre MiniMax-H3 Ref2VA | 2K (1708x960) | Si (1-2 imagenes) | minimax-h3-community | Hugging Face, ComfyUI, Space |
| NVIDIA Open-H3 IC | Metodo de upscaling sobre H3 | no disponible | No (solo video y prompt) | no disponible | comparativa publicada |
| MiniMax H3 2K API | API propietaria | 2K | Si | propietaria | API de MiniMax |

En las comparativas cualitativas publicadas, RefVSR se acerca a la API MiniMax H3 2K en preservacion de texto pequeno y supera a NVIDIA Open-H3 IC en ese aspecto, aunque la API resuelve mejor fibras finas de fieltro. No hay datos cuantitativos que permitan una comparacion numerica.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere descargar el modelo base MiniMax-H3 (unos 144 GB) o reutilizar la carpeta Ref2VA ya descargada.
- Los caracteres pequenos pueden cambiar durante el movimiento del video, segun advierte la propia model card.
- La calidad depende de las imagenes de referencia y del prompt; sin referencia o sin texto en el prompt, los detalles pueden degradarse.
- La licencia minimax-h3-community es "other": hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones cuantitativas de rendimiento.
- El Space online tiene limite diario de ZeroGPU y solo admite clips de hasta 3 segundos a 2x; el ejemplo completo de 3x requiere ejecucion local.
- No se dispone de datos sobre requisitos minimos de VRAM, latencia o throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR
- Pagina del proyecto y demos: https://taoliveaigc.github.io/TaoMate-RefVSR/
- Codigo en GitHub: https://github.com/TaoLiveAIGC/TaoMate-RefVSR
- Space online (ZeroGPU): https://huggingface.co/spaces/hugging-apps/taomate-refvsr
- Comparativa NVIDIA IC vs MiniMax vs 1550: https://taoliveaigc.github.io/TaoMate-RefVSR/#compare-1550
- Nodo ComfyUI: https://github.com/TaoLiveAIGC/TaoMate-RefVSR/tree/comfyui#comfyui
- Workflow JSON de ComfyUI: https://raw.githubusercontent.com/TaoLiveAIGC/TaoMate-RefVSR/comfyui/workflows/taomate_refvsr.json
- Ejemplo de te (guia y comparativa): https://taoliveaigc.github.io/TaoMate-RefVSR/examples/tea-1550/
- Ejemplo ZeroGPU: https://taoliveaigc.github.io/TaoMate-RefVSR/examples/zerogpu/
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
