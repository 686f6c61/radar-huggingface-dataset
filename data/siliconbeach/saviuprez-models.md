# SiliconBeach/saviuprez-models

## Resumen

SaviUpRez models es una coleccion de doce modelos de vision por computador convertidos a formato ONNX y empaquetados por Silicon Beach Software, Inc. para su uso en SaviUpRez, una aplicacion web de ampliacion y restauracion de imagenes que se ejecuta integramente en el navegador mediante ONNX Runtime Web. No se trata de un modelo fundacional ni de un LLM: es un conjunto de redes especializadas en superresolucion, eliminacion de ruido, reparacion de artefactos JPEG, deteccion y restauracion de caras, deteccion de arañazos e inpainting.

El repositorio no contiene pesos entrenados por Silicon Beach: cada archivo es una conversion a ONNX de un modelo publicado por terceros, con su autoria y licencia original preservadas. La conversion unicamente envuelve cada red para que acepte y devuelva imagenes RGB con valores entre 0 y 1, incorporando dentro del archivo la normalizacion necesaria. Dos modelos aceptan ademas un parametro escalar adicional (nivel de ruido en `denoise.onnx` y calidad JPEG en `dejpeg.onnx`), y `face_finder.onnx` calcula internamente las cajas de las caras.

La relevancia de este paquete es practica: agrupa en un unico repositorio de 1,7 GB un pipeline completo de restauracion de fotografia antigua (superresolucion, denoising, dejpeg, deteccion de arañazos, inpainting y restauracion facial) listo para inferencia en navegador sin GPU dedicada ni backend Python. Todas las licencias subyacentes permiten uso comercial, aunque con condiciones de atribucion que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN especializadas por tarea (superresolucion, denoising, inpainting, deteccion facial); no es un transformer |
| Parametros totales | no disponible (depende de cada archivo; el repo completo ocupa 1,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en ONNX en precision original |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | mixta permisiva (`mixed-permissive`); cada modelo conserva su licencia original: CC BY 4.0, Apache 2.0, BSD 3-Clause y MIT |
| Formato de pesos | ONNX (un archivo `.onnx` por modelo) |

## Arquitectura y entrenamiento

Cada archivo corresponde a una red neuronal convolucional independiente, entrenada por sus autores originales y unicamente reempaquetada por Silicon Beach. El pipeline cubre las siguientes funciones: ampliacion 4× con cuatro variantes de estilo (`sr_sharp.onnx` derivado de 4xLSDIRplus; `sr_natural.onnx` de BSRGAN; `sr_faithful.onnx` de Real-ESRNet x4plus; `sr_graphic.onnx` de Real-ESRGAN x4plus anime 6B), eliminacion de ruido con DRUNet/DPIR, eliminacion de blockiness JPEG con FBCNN, deteccion de arañazos con el modulo de scratch detection de Bringing Old Photos Back to Life, inpainting con LaMa (version ONNX de Carve), deteccion facial y landmarks con RetinaFace ResNet-50, segmentacion facial con BiSeNet face parsing y restauracion facial con GFPGAN v1.4 y RestoreFormer.

La conversion a ONNX no modifica los pesos: solo anade el envoltorio de entrada/salida en RGB normalizado y, en dos casos, una entrada escalar adicional (nivel de ruido y calidad JPEG). No se dispone de informacion sobre el numero de tokens, composicion del dataset ni procesos de RLHF/DPO, ya que son modelos de vision y esos conceptos no aplican. La innovacion tecnica del paquete es la portabilidad: todos los modelos corren en el navegador con ONNX Runtime Web, lo que permite restauracion de imagen en cliente sin enviar datos a un servidor.

## Capacidades

- Superresolucion 4× de fotografias con cuatro perfiles de estilo: nitido, natural, fiel al original y grafico/ilustracion.
- Eliminacion de ruido configurable mediante nivel de ruido de entrada.
- Eliminacion de artefactos de compresion JPEG con calidad JPEG como parametro.
- Deteccion automatica de arañazos en fotografias antiguas.
- Inpainting para rellenar arañazos y zonas dañadas.
- Deteccion de caras y landmarks faciales (RetinaFace ResNet-50).
- Segmentacion y contorno facial (BiSeNet face parsing).
- Restauracion facial con dos variantes: suavizada (GFPGAN v1.4) y mas fiel a la identidad (RestoreFormer).
- Ejecucion en navegador mediante ONNX Runtime Web.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Restauracion de fotografia familiar antigua: encadenar `scratch_finder.onnx` e `inpaint.onnx` para reparar daños fisicos, seguido de `denoise.onnx` y `sr_faithful.onnx` para recuperar detalle sin alterar la identidad de la escena.
- Digitalizacion de archivos fotograficos: aplicar `dejpeg.onnx` sobre escaneos de baja calidad para eliminar blockiness antes de la ampliacion 4× con `sr_natural.onnx`.
- Mejora de retratos: usar `face_finder.onnx` para localizar caras, `face_outline.onnx` para segmentarlas y `face_gfpgan.onnx` o `face_restoreformer.onnx` para repararlas segun se priorice suavidad o fidelidad.
- Ampliacion de ilustraciones y graficos: `sr_graphic.onnx` esta especializado en dibujos y arte vectorial, adecuado para material editorial o assets de diseno.
- Procesamiento en cliente con privacidad: al ejecutarse en el navegador con ONNX Runtime Web, las imagenes no abandonan el dispositivo, lo que encaja en flujos con datos sensibles o requisitos de cumplimiento.
- Previsualizacion interactiva en aplicaciones web: la inferencia local permite mostrar resultados de restauracion en tiempo real dentro de una app sin infraestructura de servidor GPU.
- Limpieza de lotes de imagenes escaneadas: automatizar un pipeline denoise + dejpeg + superresolucion sobre colecciones completas antes de archivarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas PSNR, SSIM, LPIPS ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ejecutarse en navegador con ONNX Runtime Web, el consumo depende del backend (WebGPU, WebGL o WASM) y del tamano de la imagen de entrada.
- GPU recomendadas: no disponible. El diseno apunta a ejecucion en cliente, por lo que cualquier GPU integrada o dedicada accesible desde el navegador puede utilizarse; en ausencia de aceleracion, el backend WASM permite ejecucion en CPU.
- Cabe en GPU de consumo: si, al estar orientado a navegador; el repo completo ocupa 1,7 GB, pero cada archivo se carga de forma independiente.
- Opciones de despliegue: ONNX Runtime Web en navegador; tambien puede ejecutarse con ONNX Runtime en Python, C++ u otros bindings al ser archivos `.onnx` estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaviUpRez models (este repo) | Coleccion ONNX de vision | no disponible | no aplica | Mixta permisiva (CC BY 4.0, Apache 2.0, BSD 3-Clause, MIT) | Hugging Face, 1,7 GB |
| Real-ESRGAN (original) | Superresolucion | no disponible | no aplica | BSD 3-Clause | GitHub, pesos PyTorch |
| GFPGAN (original) | Restauracion facial | no disponible | no aplica | Apache 2.0 | GitHub, pesos PyTorch |
| LaMa (original) | Inpainting | no disponible | no aplica | Apache 2.0 | GitHub, pesos PyTorch |

La ventaja diferencial de SaviUpRez frente a los originales es el formato ONNX listo para navegador y la integracion de todo el pipeline en un solo repositorio; la desventaja es que no aporta mejoras de calidad sobre los modelos de origen, ya que los pesos son identicos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es erronea.
- La licencia es mixta: cada archivo conserva la licencia de su autor original. `sr_sharp.onnx` exige atribucion bajo CC BY 4.0; el resto son Apache 2.0, BSD 3-Clause o MIT. Es obligatorio revisar `LICENSES/` y mantener la atribucion correspondiente en uso comercial.
- Los modelos se distribuyen "as is", sin garantia, tal como indican sus licencias.
- Riesgo de artefactos en superresolucion: los modelos generativos de ampliacion pueden inventar detalle inexistente, especialmente en texto, rostros pequeños o patrones finos.
- La restauracion facial puede alterar la identidad de la persona; `face_restoreformer.onnx` prioriza fidelidad, pero no la garantiza.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion de robustez en dominios no fotograficos.
- El rendimiento en navegador depende del backend disponible (WebGPU frente a WASM) y del tamano de imagen; no se han publicado cifras de latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SiliconBeach/saviuprez-models
- ONNX Runtime Web: https://github.com/microsoft/onnxruntime
- 4xLSDIRplus (Philip Hofmann): https://github.com/Phhofm/models
- BSRGAN (Kai Zhang et al.): https://github.com/cszn/BSRGAN
- Real-ESRGAN (Xintao Wang et al.): https://github.com/xinntao/Real-ESRGAN
- DPIR / DRUNet (Kai Zhang et al.): https://github.com/cszn/DPIR
- KAIR: https://github.com/cszn/KAIR
- FBCNN (Jiaxi Jiang et al.): https://github.com/jiaxi-jiang/FBCNN
- Bringing Old Photos Back to Life (Microsoft): https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life
- LaMa (Roman Suvorov et al.): https://github.com/advimman/lama
- LaMa ONNX (Carve): https://huggingface.co/Carve/LaMa-ONNX
- RetinaFace (biubug6): https://github.com/biubug6/Pytorch_Retinaface
- facexlib (Xintao Wang): https://github.com/xinntao/facexlib
- BiSeNet face parsing (zllrunning): https://github.com/zllrunning/face-parsing.PyTorch
- GFPGAN (Tencent ARC Lab): https://github.com/TencentARC/GFPGAN
- RestoreFormer (Zhouxia Wang et al.): https://github.com/wzhouxiff/RestoreFormer
