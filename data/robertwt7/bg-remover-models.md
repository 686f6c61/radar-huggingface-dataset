# robertwt7/bg-remover-models

## Resumen

`robertwt7/bg-remover-models` no es un modelo unico, sino un repositorio de modelos ONNX que da servicio a bgremovefree.com, una aplicacion web de eliminacion de fondos y borrado de objetos que se ejecuta integramente en el navegador mediante onnxruntime-web (WebGPU con fallback a WASM). El repositorio agrupa varios modelos de segmentacion de imagen y de inpainting, cada uno con su propia licencia y procedencia upstream, empaquetados y, en algunos casos, reescritos a nivel de grafo para que funcionen dentro de las restricciones de WebGPU.

Los modelos cubren dos tareas: eliminacion de fondo (U²-Net small, MODNet, Silueta, BiRefNet_lite y BEN2 Base) y borrado de objetos por inpainting (LaMa cuantizado a int4/int8 y MI-GAN 512). Los tamanos van desde 4,6 MB de `u2netp` hasta 223 MB de `ben2_base`, con el repositorio completo ocupando 4,3 GB debido a los ficheros fp32 conservados pero no usados por el sitio.

La relevancia de este repositorio es practica: demuestra un patron de despliegue de vision por computador en el cliente, sin backend, con modelos optimizados para GPU del navegador. No aporta arquitecturas nuevas, sino una seleccion curada y adaptada de modelos existentes con contratos de entrada/salida documentados y cambios de grafo verificados como bit-identicos en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: U²-Net (encoder-decoder con RSU), MODNet (matting para retratos), BiRefNet (Swin Transformer), BEN2 (segmentacion de alta resolucion), LaMa (inpainting con FFC), MI-GAN (GAN de inpainting) |
| Parametros totales | No disponible (no se publican recuentos por fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision; entrada fija por modelo: 320x320, 512x512, 1024x1024) |
| Tipos de cuantizacion | fp32, fp16, int4/int8 (solo LaMa) |
| Idiomas soportados | No disponible (no procesan texto) |
| Licencia | Por fichero: Apache-2.0, MIT y una licencia no documentada para `silueta.onnx`; tag de repo `other` (per-file-licences) |
| Formato de pesos | ONNX (algunos con pesos fp16 o int4/int8 embebidos) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: redistribuye artefactos ONNX de proyectos upstream. `u2netp` y `silueta` derivan de U²-Net, una red encoder-decoder con bloques RSU (ReSidual U-blocks) entrenada en DUTS-TR para salient object detection. `modnet_fp16` es MODNet, especializado en matting de retratos con una arquitectura de bajo coste pensada para video en tiempo real. `birefnet_lite_fp16` es BiRefNet_lite v1 General con backbone Swin-T, entrenado sobre una mezcla de conjuntos publicos de investigacion (DIS5K, DUTS, HRSOD, UHRSD, P3M-10k). `ben2_base` es BEN2 Base, entrenado segun su model card upstream sobre DIS5K mas un conjunto propietario de 22.000 imagenes.

Para inpainting, `lama_int4_int8_r4` es LaMa (big-lama) con pesos cuantizados a int4/int8 y rango de descomposicion menor o igual a 4, derivado de Carve/LaMa-ONNX y del original advimman/lama, entrenado sobre Places2. `migan.onnx` es MI-GAN 512, un GAN de inpainting tambien entrenado sobre Places2.

La innovacion tecnica del repositorio esta en el script `scripts/webgpu_prep.py`, que aplica cambios solo de grafo sin tocar pesos. En BiRefNet_lite reescribe un `Concat` de 1.024 entradas y 50 nodos `Split` con 32 salidas en arboles de nodos con como maximo 8 entradas o salidas, para no superar el limite de WebGPU de 16 storage buffers por shader stage. En BEN2 Base anade un `Cast(to=float32)` final porque la salida upstream era float16. Ambos resultados se verifican como bit-identicos respecto al origen.

## Capacidades

- Segmentacion de fondos en imagenes: genera una mascara alfa por pixel para separar sujeto y fondo.
- Matting de retratos de alta calidad con MODNet, con salida alfa a resolucion variable (multiplos de 32).
- Segmentacion generalista de alta resolucion con BiRefNet_lite y BEN2 Base a 1024x1024.
- Deteccion de objetos camuflados (BiRefNet-COD, fichero presente pero no usado por el sitio).
- Inpainting y borrado de objetos con LaMa y MI-GAN, a partir de una imagen y una mascara.
- Ejecucion en navegador con onnxruntime-web sobre WebGPU, con fallback a WASM.
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; son modelos puramente de vision.

## Casos de uso

- Eliminacion de fondo en herramientas web sin backend: `u2netp` (4,6 MB) o `silueta` (44 MB) generan la mascara en el cliente, evitando subir imagenes a un servidor y reduciendo coste de infraestructura.
- Matting de retratos para fotografia de producto o avatares: `modnet_fp16` (13 MB) produce alfa de alta calidad en imagenes de personas a 512x512, adecuado para recorte fino de pelo y bordes.
- Segmentacion generalista de alta resolucion en el navegador: `birefnet_lite_fp16` (115 MB) a 1024x1024 ofrece mascaras mas precisas que U²-Net en escenas complejas, con salida en logits que requieren sigmoide.
- Borrado de objetos en fotos de usuario: `lama_int4_int8_r4` (37 MB) rellena la region marcada por el usuario con contenido coherente, con un coste de descarga 5,6 veces menor que el fp32 equivalente.
- Edicion rapida de imagenes en movil o navegador de gama media: `migan.onnx` (30 MB) con entrada uint8 y salida uint8 reduce el coste de conversion y memoria, adecuado para dispositivos con GPU integrada.
- Procesamiento por lotes en el cliente para catalogos de e-commerce: combinar `birefnet_lite_fp16` para la mascara y `lama_int4_int8_r4` para limpiar fondos no deseados, todo dentro de la sesion del navegador.
- Prototipado de pipelines de vision sin servidor: el repositorio sirve como referencia de contratos de entrada/salida y de ajustes de grafo necesarios para WebGPU, reutilizable en otras aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de IoU, S-measure, FPS ni comparativas numericas entre los ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de fichero, `u2netp` y `modnet_fp16` caben en cualquier GPU integrada, mientras que `ben2_base` (223 MB) y `birefnet_lite_fp16` (115 MB) requieren al menos 1-2 GB de memoria de GPU disponible para el navegador.
- GPU recomendadas: no se especifican; el destino es WebGPU en navegador, por lo que se beneficia de GPU dedicadas o integradas modernas con soporte WebGPU.
- Cabe en GPU consumer: si, todos los ficheros activos del sitio (maximo 223 MB) caben en GPU consumer; los ficheros de 973 MB (BiRefNet General, Portrait y COD) se conservan pero no se usan por ser demasiado grandes para descarga en navegador.
- Opciones de despliegue: onnxruntime-web (WebGPU y WASM); los ficheros ONNX son compatibles con onnxruntime nativo, y `lama_int4_int8_r4` requiere onnxruntime(-web) version 1.30 o superior con la opcion de sesion `session.disable_quant_qdq = "1"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo (fichero) | Tamano | Entrada | Salida | Licencia | Uso en el sitio |
|---|---|---|---|---|---|
| `u2netp` | 4,6 MB | 320x320 | alfa [0,1] | Apache-2.0 | Si |
| `modnet_fp16` | 13 MB | HxW multiplo de 32 | alfa [0,1] | Apache-2.0 | Si |
| `silueta` | 44 MB | 320x320 | alfa [0,1] | No documentada | Si |
| `birefnet_lite_fp16` | 115 MB | 1024x1024 | logits (sigmoide) | MIT | Si |
| `ben2_base` | 223 MB | 1024x1024 | alfa [0,1] | MIT | Si |
| `u2net` / `u2net_human_seg` / `u2net_cloth_seg` | 176 MB cada uno | 320x320 | alfa [0,1] | Apache-2.0 | No (sustituidos) |
| `BiRefNet-general-epoch_244` | 973 MB | 1024x1024 | logits | MIT | No (demasiado grande) |

En inpainting, la comparativa interna es `lama_int4_int8_r4` (37 MB, Apache-2.0, requiere onnxruntime 1.30+) frente a `lama_fp32` (208 MB, Apache-2.0, conservado por cache) y `migan` (30 MB, MIT, entrada/salida uint8). No se dispone de comparativas con modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencias heterogeneas: el tag `other` significa "ver tabla por fichero"; `silueta.onnx` no tiene licencia separada documentada por su autor de fine-tune, lo que introduce incertidumbre legal para uso comercial.
- Datos de entrenamiento con terminos no comerciales: BiRefNet_lite, BEN2, LaMa y MI-GAN usan DIS5K o Places2, cuyos terminos son de investigacion no comercial; conviene revisar cada upstream antes de un despliegue comercial.
- Riesgo de mascaras incorrectas en escenas complejas, pelo fino, transparencias o bordes de bajo contraste; la calidad varia notablemente entre `u2netp` y `birefnet_lite_fp16`.
- Contratos de entrada estrictos: resoluciones fijas o multiplos de 32, normalizaciones distintas por modelo (ImageNet mean/std, `(x/255-0.5)/0.5`, `x/255`) y salidas en logits o en [0,1] segun el fichero; un uso incorrecto produce resultados invalidos.
- `lama_int4_int8_r4` exige onnxruntime 1.30 o superior y una opcion de sesion concreta; en versiones anteriores falla o da resultados incorrectos.
- `birefnet_lite_fp16` fue reescrito a nivel de grafo para WebGPU; aunque la salida es bit-identica, el grafo ya no coincide con el export original, lo que puede complicar la depuracion.
- No hay garantia de soporte WebGPU en todos los navegadores ni en GPU antiguas; el fallback WASM es mas lento.
- No se documentan sesgos, evaluaciones de robustez ni metricas de calidad en la model card.
- El repositorio incluye ficheros obsoletos o no usados (973 MB cada uno en varios BiRefNet), lo que infla el tamano de descarga a 4,3 GB si se clona completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robertwt7/bg-remover-models
- Aplicacion que lo usa: https://bgremovefree.com
- U²-Net: https://github.com/xuebinqin/U-2-Net
- Issue de U²-Net sobre Silueta: https://github.com/xuebinqin/U-2-Net/issues/295
- rembg: https://github.com/danielgatis/rembg
- MODNet: https://github.com/ZHKKKe/MODNet
- MODNet ONNX (Xenova): https://huggingface.co/Xenova/modnet
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- BiRefNet_lite ONNX: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- BEN2: https://huggingface.co/PramaLLC/BEN2
- LaMa: https://github.com/advimman/lama
- LaMa ONNX (Carve): https://huggingface.co/Carve/LaMa-ONNX
- LaMa int4/int8: https://huggingface.co/othytenk/lama-int4-int8
- MI-GAN: https://github.com/Picsart-AI-Research/MI-GAN
- MI-GAN pesos: https://huggingface.co/andraniksargsyan/migan
- Paper de referencia (arxiv:2501.06230): https://arxiv.org/abs/2501.06230
