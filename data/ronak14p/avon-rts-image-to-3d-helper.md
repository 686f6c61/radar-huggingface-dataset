# ronak14p/avon-rts-image-to-3d-helper

## Resumen

Avon RTS Image-to-3D Helper es un script envoltorio (helper) publicado por Avon Labs (bajo el usuario de Hugging Face ronak14p) que convierte una imagen PNG con fondo transparente de una unidad o edificio en una malla 3D sin texturar en formato GLB o PLY. No se trata de un modelo propio: el helper ejecuta Tencent Hunyuan3D-2 con los pesos completos de forma DiT v2.0, verificando los hashes SHA-256 de los pesos y la configuracion upstream antes de cargarlos en local.

El repositorio no contiene pesos, ficheros de configuracion, codigo de terceros ni arte. La licencia MIT declarada cubre unicamente el helper y su documentacion; los pesos deben obtenerse directamente de Tencent bajo su propia licencia, cuya cobertura territorial excluye la Union Europea, el Reino Unido y Corea del Sur, y que ademas impone restricciones sobre las salidas generadas.

Su relevancia es acotada: se trata de un prototipo interno de Avon Labs para explorar siluetas y proporciones de assets de estrategia en tiempo real (RTS), compartido para experimentacion, sin benchmark de calidad publicado ni descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de generacion 3D: codificador de imagen DINOv2, transformer DiT con flow matching (Hunyuan3D-2 DiT v2.0) y VAE de forma |
| Parametros totales | No disponible (el helper no declara el numero de parametros de los pesos upstream de Hunyuan3D-2) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos upstream en fp16 (`model.fp16.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (entrada multimodal basada en imagen, no en texto) |
| Licencia | MIT para el helper y la documentacion; pesos de Tencent Hunyuan3D-2 bajo licencia propia de Tencent |
| Formato de pesos | Safetensors (`hunyuan3d-dit-v2-0/model.fp16.safetensors` y `config.yaml`), descargados desde `tencent/Hunyuan3D-2` en la revision `9cd649ba6913f7a852e3286bad86bfa9a2d83dcf` |
| Formatos de salida | GLB (malla sin texturar) y PLY |
| Resolucion de malla | 128 (ejemplo probado) y 512 (valor por defecto); resoluciones mayores exigen mas memoria |
| Pasos de inferencia | 40 pasos, guidance 5.5, semilla configurable con `--seed` |
| Entorno probado | Linux, Python 3.11, PyTorch 2.8.0 (CUDA 12.8), torchvision 0.23.0, hy3dgen 2.0.2, diffusers 0.32.2, transformers 4.46.3 |
| Pipeline declarado | image-to-3d |

## Arquitectura y entrenamiento

El helper no entrena ningun modelo: orquesta la inferencia de Tencent Hunyuan3D-2 en su variante de forma, con los pesos completos de DiT v2.0. Un codificador de imagen DINOv2 extrae la representacion de la imagen de entrada y condiciona un transformer DiT entrenado con flow matching; a continuacion, un VAE de forma decodifica el resultado en una malla 3D. El script comprueba los hashes SHA-256 de los pesos y la configuracion upstream antes de cargarlos desde disco, de modo que la ejecucion depende de haber descargado previamente `model.fp16.safetensors` y `config.yaml`.

No se publica informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO ni innovaciones tecnicas adicionales por parte del helper. El unico detalle operativo destacable es la fijacion de la revision del repositorio upstream (`9cd649ba6913f7a852e3286bad86bfa9a2d83dcf`) y la verificacion de integridad de los ficheros descargados. El autor senala que planea entrenar un modelo v2 propio de mayor tamano para su linea de arte "Field Realism", pero ese modelo no esta disponible.

## Capacidades

- Generacion de malla 3D sin texturar (GLB o PLY) a partir de una unica imagen PNG con fondo transparente (cutout).
- Segmentacion implicita por transparencia: espera un recorte limpio de una unica unidad o edificio; no se documenta soporte para escenas con varios objetos.
- Control de resolucion de malla (128, 512 por defecto y valores superiores con mayor consumo de memoria).
- Control de semilla para explorar variantes de forma.
- Verificacion de integridad criptografica (SHA-256) de los pesos y la configuracion upstream antes de la carga.
- Exportacion en dos formatos: GLB y PLY.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, texturizado, reparacion de mallas, retopologia ni rigging; el propio autor indica que son pasos separados.

## Casos de uso

- Exploracion rapida de siluetas para assets RTS: un disenador parte de un cutout 2D de una unidad o edificio y obtiene una malla base en segundos para evaluar proporciones antes de modelar en detalle; es el proposito declarado por Avon Labs.
- Bloqueo de conceptos en preproduccion: generar varias mallas con distintas `--seed` a resolucion 128 para comparar variantes de forma de un mismo concepto sin comprometer presupuesto de modelado.
- Prototipado de props para escenarios de estrategia: convertir iconos o sprites de edificios en mallas GLB sin texturar que sirvan como placeholders en el motor de juego.
- Generacion de activos base para pipelines de arte: usar el PLY/GLB resultante como entrada en herramientas de escultura o retopologia, dado que el helper no cubre texturizado, reparacion ni rigging.
- Pruebas de concepto de IA generativa 3D en estudios pequenos: el script fija revision y hashes, lo que facilita reproducir el mismo resultado en distintas maquinas con un entorno Python 3.11 y CUDA.
- Evaluacion tecnica de Hunyuan3D-2 DiT v2.0: investigadores que quieran medir el comportamiento del modelo de forma de Tencent sobre cutouts propios sin integrar el runtime completo de `hy3dgen`.
- Docencia y demostraciones: ejemplo autocontenido de un pipeline image-to-3D con flow matching y VAE de forma, siempre que la licencia de Tencent lo permita en la jurisdiccion del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no dispone de benchmark de calidad con conjunto de evaluacion reservado (held-out) y que las dos mallas crudas de sus ejemplos de desarrollo necesitaron limpieza.

## Requisitos de hardware

- GPU con CUDA: el entorno probado usa PyTorch 2.8.0 con CUDA 12.8; no se documenta ejecucion en CPU.
- VRAM estimada: no disponible de forma numerica. El autor solo indica que resoluciones mayores que 512 requieren mas memoria. El ejemplo probado a 128 se ejecuto en Linux con el stack indicado.
- GPU recomendadas: no disponibles en la documentacion. No se mencionan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado; no se aportan datos de VRAM que permitan afirmarlo.
- Opciones de despliegue: ejecucion local con el script `infer.py` y el runtime de forma de Hunyuan3D-2 (`hy3dgen 2.0.2`); descarga de pesos con la CLI de Hugging Face. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conocen los hiperparametros (40 pasos, guidance 5.5) pero no tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avon RTS Image-to-3D Helper | Helper sobre Hunyuan3D-2 (forma, sin textura) | No disponible | No aplica | MIT (helper); pesos con licencia de Tencent | Hugging Face, revision fija de pesos upstream |
| Tencent Hunyuan3D-2 | Image-to-3D (forma y textura) | No disponible en esta ficha | No aplica | Licencia propia de Tencent, excluye UE, Reino Unido y Corea del Sur | `tencent/Hunyuan3D-2` en Hugging Face |
| Otras alternativas image-to-3D | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento del helper ni de modelos comparables dentro de la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Una sola vista deja ambiguas las superficies ocultas: hay que revisar partes finas, agujeros y piezas desconectadas antes de usar la malla. Las dos mallas crudas de los ejemplos de desarrollo del autor necesitaron limpieza.
- No hay benchmark de calidad ni conjunto de evaluacion reservado; el rendimiento cualitativo no esta cuantificado.
- No genera texturas: el resultado es una malla sin texturar. Texturizado, reparacion de mallas, retopologia y rigging son pasos separados que el usuario debe resolver.
- Restriccion de licencia critica: la licencia de Tencent Hunyuan3D-2 excluye la Union Europea, el Reino Unido y Corea del Sur, e impone restricciones adicionales sobre las salidas. La MIT del helper no cubre los pesos ni el runtime de terceros. Verificar elegibilidad antes de descargar o ejecutar.
- El repositorio no contiene pesos, configuracion, codigo de terceros ni arte; sin la descarga upstream el helper no funciona.
- El runtime `Hunyuan3D-2`, sus dependencias (`hy3dgen`, PyTorch, diffusers, transformers) tienen sus propios terminos de licencia.
- Requiere un cutout limpio con fondo transparente; no se documenta comportamiento con imagenes sin transparencia o con multiples objetos.
- El autor declara que se trata de un prototipo y que Tencent no patrocina ni respalda el proyecto; no hay garantia de mantenimiento.
- Estado del repositorio en el momento de la consulta: 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Riesgo de alucinacion geometrica: al inferir una unica vista, el modelo puede inventar geometria no visible; conviene validar manualmente.
- Idiomas soportados no disponibles, aunque la entrada es una imagen y la salida geometria, no texto.

## Enlaces

- Repositorio del helper: https://huggingface.co/ronak14p/avon-rts-image-to-3d-helper
- Licencia del helper (MIT): https://huggingface.co/ronak14p/avon-rts-image-to-3d-helper/blob/main/LICENSE
- Pesos y configuracion upstream (Tencent Hunyuan3D-2): https://huggingface.co/tencent/Hunyuan3D-2
- Licencia upstream de Tencent: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE
- Runtime de forma Hunyuan3D-2: https://github.com/Tencent-Hunyuan/Hunyuan3D-2
- Avon Labs: https://avonlabs.com
