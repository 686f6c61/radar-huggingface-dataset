# pshields/yeufonic-video-models

## Resumen

yeufonic-video-models es un repositorio de Hugging Face publicado por el usuario pshields que contiene copias sin modificar de los cinco ficheros de LTX-2.5 (Lightricks) que utiliza la herramienta Yeufonic para generar vídeos musicales. No es un modelo nuevo ni un fine-tuning: el propio autor indica que no ha cambiado ningún fichero y que cada uno conserva la misma ruta, tamano y SHA-256 que en el repositorio oficial Lightricks/LTX-2.5. La finalidad del repo es servir de espejo estable para los instaladores de Yeufonic, que verifican tamano y hash de cada descarga.

El pipeline declarado es image-to-video, con etiquetas que apuntan tambien a audio-to-video y a su integracion en ComfyUI. El paquete incluye un transformer de difusion de 22 B (versión destilada, cuantizada a int8), un codificador de texto basado en Gemma 4 12B con proyeccion (tambien int8), dos VAE en bf16 (vídeo y audio) y un upscaler espacial latente x2 en bf16. El repositorio ocupa 39,7 GB en total.

Su relevancia es practica: permite reproducir una instalacion funcional de LTX-2.5 en ComfyUI con ficheros verificables por hash. Cualquier uso, atribucion o version nueva debe consultarse en el repositorio oficial de Lightricks, ya que este es un espejo no oficial y Lightricks no lo respalda ni le da soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer de difusion) con codificador de texto Gemma 4 12B y VAE separados de vídeo y audio |
| Parametros totales | 22 B en el transformer de difusion (versión destilada); codificador de texto Gemma 4 12B; el resto de componentes no especificados en detalle |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (formato convrot) en transformer de difusion y codificador de texto; bf16 en VAE de vídeo, VAE de audio y upscaler latente |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (otros, no OSI; incluye restricciones comerciales y obligaciones de divulgacion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete corresponde a la arquitectura LTX-2.5 de Lightricks, un modelo de difusion orientado a generacion de vídeo (con pipeline image-to-video y capacidad de audio-to-video segun las etiquetas). La inferencia se reparte entre cinco componentes: `ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors` (21,5 GB) como red de difusion destilada, `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` (15,4 GB) como codificador de texto construido sobre Gemma 4 12B de Google con proyeccion hacia el espacio de latentes del modelo, `ltx-2.5-video-vae-bf16.safetensors` (1,47 GB) y `ltx-2.5-audio-vae-bf16.safetensors` (365 MB) para codificar y decodificar vídeo y audio respectivamente, y `ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors` (996 MB) para un reescalado espacial x2 en el espacio latente.

La informacion disponible no detalla el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la ventana de contexto del codificador. Tampoco se aportan detalles sobre tecnicas de aceleracion mas alla de la naturaleza destilada del transformer y de las cuantizaciones int8 en formato convrot. Los tres componentes restantes estan en bf16 y no han sido modificados respecto al repositorio oficial.

## Capacidades

- Generacion de vídeo a partir de una imagen (pipeline principal declarado: image-to-video).
- Generacion de vídeo condicionada por audio (audio-to-video, segun las etiquetas del repositorio y la presencia del VAE de audio).
- Generacion de vídeo con sincronizacion de audio, al incluir un VAE de audio propio y un codificador de texto con proyeccion hacia el modelo de difusion.
- Integracion con ComfyUI: los nombres de los ficheros (`comfy-int8-convrot`) y la ruta `models/` sugerida indican que estan preparados para flujos de ComfyUI.
- Reescalado espacial x2 en espacio latente mediante el upscaler incluido, que permite generar a menor coste y ampliar posteriormente.
- Generacion con transformer destilado, que reduce el numero de pasos de difusion necesarios en inferencia.
- Uso como fuente verificable para instaladores automatizados: cada fichero dispone de tamano y SHA-256 publicados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general ni generacion de codigo.

## Casos de uso

- Generacion de vídeos musicales con Yeufonic: el caso de uso para el que existe este repositorio. Los instaladores de Yeufonic descargan estos cinco ficheros y los verifican por tamano y SHA-256 antes de generar vídeos a partir de imagenes y audio. La idoneidad radica en la reproducibilidad de hashes y en que el paquete incluye todos los componentes (transformer, codificador de texto, VAE de vídeo, VAE de audio y upscaler) en un solo lugar.
- Instalaciones reproducibles en ComfyUI: si se copia cada fichero a la carpeta `models` de ComfyUI correspondiente (`diffusion_models`, `text_encoders`, `vae`, `latent_upscale_models`), se obtiene un flujo image-to-video con version fijada por hash. Es util para entornos de produccion donde las actualizaciones silenciosas de un repo oficial romperian la cadena de reproducibilidad.
- Produccion de clips cortos sincronizados con pista musical: al disponer de VAE de audio y de vídeo independientes, el modelo puede condicionar la generacion visual con la pista de audio, lo que encaja en videoclips, visuales para conciertos y piezas promocionales.
- Prototipado rapido de image-to-video en equipos de diseno: el transformer destilado en int8 reduce los pasos de difusion necesarios y el consumo de VRAM frente a una ejecucion en bf16 completa, lo que permite generar iteraciones en GPU de gama alta para consumo.
- Encadenamiento con upscaling latente x2: el upscaler incluido permite generar primero a menor resolucion con el transformer y aplicar despues el reescalado espacial latente x2 para obtener la salida final, optimizando tiempo y memoria.
- Distribucion de un entorno interno con control de licencia: el repositorio incluye el texto de la licencia (LICENSE) y la copia del Acceptable Use Policy, lo que facilita que los instaladores entreguen al usuario final el acuerdo que exige la propia licencia.
- Auditoria de procedencia de artefactos: al publicar tamaños y SHA-256 de cada fichero, permite a equipos de seguridad comprobar que los pesos descargados coinciden con los originales de Lightricks antes de ejecutarlos en infraestructura interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer de difusion en int8 pesa 21,5 GB y el codificador de texto int8 unos 15,4 GB; sumados a los VAE y al upscaler en bf16 (aproximadamente 2,8 GB), el total de pesos ronda los 40 GB. La inferencia completa requiere, por tanto, mas de 40 GB si todos los componentes estan cargados a la vez; con descarga secuencial de componentes (offload a CPU) es posible ajustar la huella a un orden de 22-24 GB de VRAM mas memoria del sistema.
- GPU recomendadas: A100 80 GB o H100 80 GB para mantener todos los componentes en GPU sin offload; A6000 / RTX 6000 Ada (48 GB) podria alojar el transformer y el codificador de texto con gestion cuidadosa.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) de forma holgada; requeriria offload parcial a RAM y una RAM del sistema generosa. En tarjetas de 16 GB o menos no es viable sin cuantizaciones adicionales no publicadas en este repo.
- Opciones de despliegue: la distribucion es especifica para ComfyUI (`comfy-int8-convrot`, rutas `diffusion_models/`, `text_encoders/`, `vae/`, `latent_upscale_models/`). vLLM, llama.cpp o TGI no aplican a este archivo, pues es un modelo de difusion de vídeo, no un LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeufonic-video-models (copia de LTX-2.5) | Transformer 22 B + texto Gemma 4 12B | no disponible | no disponible | LTX-2.x Community License Agreement | Hugging Face (espejo no oficial) |
| Lightricks/LTX-2.5 | Transformer 22 B + texto Gemma 4 12B | no disponible | no disponible | LTX-2.x Community License Agreement | Repositorio oficial de Lightricks en Hugging Face |
| Otros modelos de difusion de vídeo de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no describe modelos comparables de terceros con datos verificables. La unica comparativa razonable es con el repositorio oficial Lightricks/LTX-2.5, del que este es una copia exacta de cinco ficheros.

## Limitaciones y advertencias

- Es un espejo no oficial: Lightricks no respalda ni da soporte a este repositorio. Para documentacion, versiones nuevas y soporte debe acudirse a `Lightricks/LTX-2.5`.
- Licencia restrictiva: el uso esta limitado por la seccion 4 y el anexo A del acuerdo, ademas de por el Acceptable Use Policy referido. Las organizaciones con ingresos anuales de 10.000.000 USD o mas necesitan una licencia de pago de Lightricks para usos distintos de los no comerciales de la seccion 2.2 (contacto: licensing@ltx.io).
- Obligacion de divulgacion: al publicar contenido generado es obligatorio declarar que es generado por maquina (anexo A, punto 5).
- Prohibicion de retirar salvaguardas: no se pueden eliminar o desactivar funciones de seguridad, marca de agua o divulgacion del modelo ni de lo que produce (seccion 6).
- Distribucion en cadena: quien transfiera los ficheros debe entregar al receptor una copia del acuerdo y del Acceptable Use Policy, con los mismos limites.
- Datos de rendimiento ausentes: la informacion disponible no incluye benchmarks, longitudes de contexto, evaluaciones de calidad de vídeo, latencia ni consumo medido, por lo que cualquier valoracion comparativa debe hacerse a partir del repo oficial.
- Ficheros int8: los pesos estan cuantizados a int8 en formato convrot; pueden existir diferencias en fidelidad frente a las versiones bf16 o fp8 del repo oficial que no estan documentadas en esta model card.
- Un solo commit: el repo tiene 0 descargas y 0 likes en el momento de la consulta; su contenido depende del mantenimiento manual por parte del autor para seguir siendo una copia exacta de los ficheros originales.
- No se documentan sesgos ni riesgos de alucinacion especificos de este modelo en la informacion disponible.

## Enlaces

- Repositorio de este modelo en Hugging Face: https://huggingface.co/pshields/yeufonic-video-models
- Modelo base oficial de Lightricks: https://huggingface.co/Lightricks/LTX-2.5
- Proyecto Yeufonic en GitHub: https://github.com/yeufonic/yeufonic
- Sitio de Lightricks (contacto de licencias): licensing@ltx.io
- Acceptable Use Policy (version actual): https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
