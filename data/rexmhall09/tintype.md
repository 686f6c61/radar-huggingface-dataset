# rexmhall09/tintype

## Resumen

Tintype es un modelo de difusion de texto enmascarada (masked diffusion) de 31,47 millones de parametros, desarrollado por rexmhall09 y publicado en Hugging Face bajo licencia Apache-2.0. A diferencia de los modelos autorregresivos habituales, Tintype no predice tokens de izquierda a derecha, sino que genera pasajes completos en paralelo mediante oleadas de denoising sobre un lienzo con posiciones enmascaradas.

El modelo esta orientado a escritura creativa, poesia y prosa tecnica, con soporte nativo para infilling y reescritura de tramos concretos manteniendo el contexto a ambos lados. Su arquitectura es un transformer bidireccional de 8 capas, 8 cabezas y ancho 512, con vocabulario de 8.192 tokens Byte-Level BPE y una ventana de contexto de 256 tokens.

Su relevancia actual radica en que ejemplifica una alternativa ligera y eficiente al paradigma autorregresivo: al caber en un repositorio de 0,2 GB (126 MB en FP32 safetensors y 36 MB en ONNX INT8) y ejecutarse incluso en el navegador, resulta util para experimentar con difusion de texto, edicion controlada y relleno de huecos sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de difusion enmascarada (masked diffusion) |
| Parametros totales | 31.467.008 (31,47 M) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | FP32 (safetensors) e INT8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32, ~126 MB) y ONNX (INT8, ~36 MB) |

## Arquitectura y entrenamiento

Tintype emplea un transformer bidireccional de 8 capas, 8 cabezas de atencion y dimension de modelo `d_model = 512`, con capas FFN de tipo SwiGLU (`d_ff = 1536`). El tokenizador cuenta con un vocabulario de 8.192 tokens Byte-Level BPE, con el token especial `<|mask|>` identificado como ID 3 y BOS como ID 1. En lugar de la decodificacion autorregresiva, el modelo aplica difusion enmascarada: el lienzo se inicializa con tokens enmascarados y se desenmascara en oleadas paralelas (por ejemplo, 18 pasos con temperatura 0,75 y top-p 0,92), permitiendo fijar palabras en cualquier posicion, puentear huecos o reescribir tramos conservando el contexto circundante.

No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens, composicion del corpus ni procesos de RLHF/DPO en la model card. El modelo exporta tambien una variante ONNX cuantizada a INT8 (~36 MB) que, segun el autor, permite ejecucion local en el navegador a traves de la interfaz web tintype.rexmhall.com.

## Capacidades

- Generacion de texto paralela mediante difusion enmascarada, con control sobre posiciones fijadas en cualquier punto del lienzo.
- Infilling y puentado de huecos (`bridge`): rellena espacios entre dos fragmentos dados manteniendo el contexto bilateral.
- Reescritura de tramos ("dissolve and rewrite") conservando el texto anterior y posterior.
- Escritura creativa, poesia y prosa tecnica, segun el proposito declarado por el autor.
- Control de la generacion mediante parametros de muestreo (`steps`, `temperature`, `top_p`).
- Funcion `develop_ids` que devuelve los tokens generados junto con el mapa de oleadas (`wave_map`) para inspeccionar el proceso de difusion.
- Ejecucion local via PyTorch/Transformers, paquete `tintype` y ONNX en navegador.
- Modelo unicamente en ingles; sin soporte declarado de tool calling, agentes, vision ni audio.

## Casos de uso

- Rellenado de huecos en textos creativos: el metodo `bridge` permite fijar un inicio y un final de parrafo y generar el fragmento intermedio de hasta 32 tokens (u otro tamano de hueco) manteniendo coherencia con ambos lados.
- Reescritura controlada de fragmentos: "disolver y reescribir" un tramo concreto de un texto sin alterar el resto del pasaje, util para edicion asistida de prosa.
- Poesia interactiva y co-creacion: fijar palabras clave en cualquier posicion del lienzo y dejar que el modelo desarrolle en paralelo el resto del verso.
- Prototipado en navegador: gracias al ONNX INT8 (~36 MB) y a la web UI local, permite probar generacion de texto sin servidor ni GPU, util para demos educativas de difusion de texto.
- Generacion de prosa tecnica con vocabulario restringido: el vocabulario de 8.192 tokens y los 256 tokens de contexto encajan en fragmentos cortos como descripciones de parches, notas de version o documentacion concisa.
- Investigacion sobre difusion de texto: la salida `wave_map` y los parametros de pasos/temperatura/top-p permiten estudiar el proceso de denoising enmascarado con un modelo pequeno entrenable en hardware modesto.
- Filtrado y completado en pipelines de texto corto: completar plantillas o campos largos definidos con prefijo y sufijo en tareas de generacion estructurada de menos de 256 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP32: los pesos ocupan ~126 MB, por lo que la VRAM necesaria es inferior a 1 GB y cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- Inferencia ONNX INT8: ~36 MB de pesos; ejecutable en CPU y en navegador via ONNX, sin GPU dedicada.
- GPUs recomendadas: no se requiere ninguna GPU de datacenter; el modelo cabe con holgura en RTX 3060, RTX 4090 o superiores, y en placas integradas.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, paquete companion `tintype` desde GitHub, ejecucion ONNX en navegador (web UI local).
- No se ha publicado informacion sobre latencia o throughput; no disponible.
- No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, dado que la decodificacion por difusion enmascarada no encaja en los motores de inferencia autorregresivos habituales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Dispositivo |
|---|---|---|---|---|---|
| Tintype (rexmhall09) | 31,47 M | 256 tokens | Difusion enmascarada paralela | Apache-2.0 | PyTorch, ONNX INT8 |
| Modelos de difusion de texto comparables | no disponible | no disponible | no disponible | no disponible | no disponible |
| LLM autorregresivos pequenos (~30M) | no disponible | no disponible | Autorregresivo | no disponible | no disponible |

No se dispone de datos para comparar con modelos concretos de la misma categoria o del mismo tamano; la informacion disponible solo describe Tintype.

## Limitaciones y advertencias

- Solo soporta ingles; no hay declaracion de capacidades multilingues.
- Ventana de contexto muy corta (256 tokens), lo que limita tareas de razonamiento largo o documentos extensos.
- Al ser un modelo pequeno (31,47 M) con vocabulario reducido (8.192 tokens), es esperable una calidad inferior a modelos autorregresivos de mayor tamano; no hay benchmarks que lo cuantifiquen.
- Riesgo de alucinacion y de texto incoherente, especialmente en tramos generados largos o con parametros de muestreo agresivos; no existen tasas de evaluacion publicadas.
- El contenido de la model card esta fechado el mismo dia de su publicacion (2026-12-30) con 0 descargas y 0 likes, por lo que el modelo no cuenta con validacion comunitaria.
- No se ha detallado el proceso de entrenamiento ni la composicion del dataset, por lo que no se pueden evaluar sesgos de origen conocidos.
- Licencia Apache-2.0 permite uso comercial sin restricciones indexadas por el autor, pero se recomienda revisar el codigo `trust_remote_code` del repo antes de desplegarlo, ya que requiere ejecutar codigo remoto.
- El modelo no es compatible con pipelines estandar de generacion (`pipeline: no disponible`) y exige un flujo de inferencia especifico basado en el lienzo enmascarado.
- No dispone de soporte de tool calling ni capacidades multimodales, por lo que no sirve para agentes o tareas de vision/audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rexmhall09/tintype
- Web UI local: https://tintype.rexmhall.com
- Repositorio en GitHub: https://github.com/rexmhall09/tintype
