# ruisv/rcdl-pe-core

## Resumen

PE-Core-S16-384 para RK3588 es una compilación del torreón de imagen del modelo Perception Encoder PE-Core-S16-384 de Meta, empaquetada como archivo `.rnpu` listo para cargar en la NPU de las placas Rockchip RK3588 y RK3588S. No requiere exportación a ONNX ni conversión previa: se ejecuta directamente sobre el runtime NPU propio de RCDL, una biblioteca C++17/Python que controla la NPU, la RGA y la VPU de estas placas como un pipeline de copia cero.

El modelo resuelve un problema muy concreto: llevar embeddings de imagen y clasificación zero-shot a hardware de borde con NPU Rockchip sin depender de la cadena librknnrt/rknn-toolkit2. Incluye una tabla de embeddings de texto precalculada para las 80 etiquetas de COCO, de modo que la clasificación zero-shot funciona sin ejecutar el torreón de texto en la placa: basta un producto escalar por etiqueta.

La relevancia actual está en el despliegue de percepción visual en dispositivos de bajo consumo: el modelo ocupa 69,1 MB en fp16 y completa una inferencia en torno a 167 ms en RK3588 (una NPU) o 143 ms con tres núcleos, con una fidelidad de embeddings de coseno 0,99991 frente al modelo float original. La licencia Apache-2.0 permite redistribución, incluido uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (torreón de imagen de Perception Encoder PE-Core-S16-384), posiciones rotatorias 2D y attention pooling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384×384) |
| Tipos de cuantizacion | fp16 (build compilado `.rnpu`) |
| Idiomas soportados | no disponible (modelo de imagen; etiquetas de texto en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rnpu` (build propietario de RCDL), tabla de texto `.npy`, etiquetas `.txt` |
| Entrada | uint8 RGB, 384×384, normalización `(x − 127.5) / 127.5` interna |
| Salida | vector unitario de 512 dimensiones |
| Dimension del embedding | 512 |
| Tamano del artefacto | 69,1 MB (encoder de imagen) + 160 KB (tabla de texto) + 1 KB (etiquetas) |
| Hardware objetivo | Rockchip RK3588 / RK3588S (NPU) |
| Runtime | RCDL 0.3.1 o superior, linux-aarch64 |

## Arquitectura y entrenamiento

El modelo es el torreón visual de Perception Encoder PE-Core-S16-384 de Meta: un Vision Transformer pequeño con parche de 16×16 (ViT-S/16), resolución de entrada 384, posiciones rotatorias bidimensionales y attention pooling para producir el embedding global. El checkpoint original se exportó desde la biblioteca `perception_models` (`CLIP.from_config("PE-Core-S16-384")`, su atributo `.visual`) en opset 17 de ONNX, y posteriormente se compiló a fp16 con el compilador NPU de RCDL.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos pertenecen al modelo original de Meta y no se detallan en la model card. La innovación técnica destacable no está en el entrenamiento sino en el despliegue: RCDL compila y ejecuta el grafo directamente sobre el driver `rknpu` del kernel, sin librknnrt ni rknn-toolkit2, y gestiona el pipeline NPU/RGA/VPU con copia cero. Parte del modelo (las posiciones rotatorias y los splits por cabeza alrededor de ellas) se ejecuta en CPU, lo que genera 90 conversiones de ida y vuelta entre NPU y CPU y limita la ganancia de usar varios núcleos NPU.

## Capacidades

- Generación de embeddings de imagen: convierte una imagen RGB de 384×384 en un vector unitario de 512 dimensiones.
- Clasificación zero-shot sobre las 80 etiquetas de COCO mediante producto escalar contra una tabla de texto precalculada.
- Embedding de recortes: la función `rcdl.embed(emb, img, box=(x1, y1, x2, y2))` permite embeber una región concreta en lugar del fotograma completo.
- Sustitución de vocabulario sin recompilar: se puede generar una nueva tabla de texto ejecutando el torreón de texto del mismo checkpoint sobre las etiquetas propias, con el mismo formato de prompt (`a photo of a <name>.`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas, visión generativa ni audio.
- Capacidades multilingües: no disponibles; las etiquetas incluidas están en inglés.

## Casos de uso

- Clasificación de imágenes en tiempo real en placas RK3588: el modelo procesa un fotograma en unos 167 ms con una NPU y devuelve la etiqueta COCO más probable; adecuado para sistemas de vigilancia o conteo de objetos con categorías predefinidas.
- Búsqueda visual por similitud: almacenar los embeddings de 512 dimensiones de un catálogo de imágenes y recuperar las más parecidas a una consulta mediante similitud coseno, aprovechando la fidelidad de 0,99991 frente al modelo float.
- Filtrado previo en pipelines de detección: usar el embedding como señal barata para descartar fotogramas irrelevantes antes de ejecutar un detector más costoso, reduciendo el consumo energético del dispositivo.
- Moderación de contenido visual en el borde: clasificar imágenes contra un vocabulario propio (sustituyendo la tabla de texto) para bloquear categorías no deseadas sin enviar datos a la nube.
- Indexación de archivos multimedia en dispositivos sin conectividad: generar embeddings localmente para organizar fotos o vídeos por contenido semántico.
- Robótica y vehículos autónomos de bajo coste: alimentar módulos de percepción con descriptores visuales compactos que caben en memoria y se ejecutan en la NPU integrada.
- Control de calidad industrial: comparar el embedding de un producto en la línea de montaje con el de una referencia para detectar defectos o desviaciones.

## Benchmarks y rendimiento

| Modelo | Inferencia RK3588S | Tarea completa RK3588S | Inferencia RK3588 | Tarea completa RK3588 | Resultado |
|---|---|---|---|---|---|
| PE-Core-S16-384 | 169,59 ms | 170,9 ms | 166,79 ms | 168,1 ms | `bus.jpg` → bus, `bird.jpg` → bird, transbordador espacial → airplane |

Mediciones realizadas con RCDL 0.3.0, driver NPU 0.9.8, un núcleo NPU, gobernador de CPU `performance` y proceso fijado a los núcleos A76; mediana de nueve ejecuciones tras al menos un segundo de calentamiento. El RK3588S ejecutó kernel BSP 6.1.118 y el RK3588 el 6.1.141. En RK3588, la inferencia tarda 167 ms con un núcleo y 143 ms con tres.

Fidelidad frente al modelo float en 23 imágenes (20 de COCO, más bus, bird y transbordador): coseno medio de 0,99991 y mínimo de 0,99981; la mejor etiqueta COCO coincide en todas las imágenes. En `bus.jpg` la etiqueta `bus` obtiene +0,30 y la segunda +0,23.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet top-1) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en la NPU integrada de la placa, no en GPU.
- Hardware objetivo: Rockchip RK3588 o RK3588S con driver NPU 0.9.8.
- Memoria: el artefacto de imagen ocupa 69,1 MB; la tabla de texto, 160 KB; las etiquetas, 1 KB.
- No cabe ni se ejecuta en GPU de consumo (RTX 4090, etc.) con este formato; el `.rnpu` es específico de la NPU Rockchip.
- Despliegue: RCDL 0.3.1 o superior en linux-aarch64, instalable vía conda desde el canal `mirrors.ruis.ai/conda`. No se soportan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 169,59 ms de inferencia en RK3588S y 166,79 ms en RK3588 con un núcleo; 143 ms en RK3588 con tres núcleos.
- Gobernador de CPU: debe fijarse en `performance`; con el valor por defecto `schedutil` las mediciones pueden multiplicarse hasta por cuatro y variar entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-Core-S16-384 (este) | no disponible (ViT-S/16) | imagen 384×384 | 512 d | Apache-2.0 | `.rnpu` para RK3588 |
| RCDL SigLIP base/16 | no disponible | imagen (base/16) | 768 d | no disponible | `.rnpu` para RK3588 |
| PE-Core-S16-384 original (Meta) | no disponible (ViT-S/16) | imagen 384×384 | 512 d | Apache-2.0 | pesos PyTorch vía `perception_models` |

El modelo SigLIP base/16 de RCDL usa las mismas 80 etiquetas COCO en el mismo orden, pero las tablas de texto no son intercambiables entre ambos torreones de imagen. No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se ejecuta en NPU Rockchip RK3588/RK3588S; no hay build `.rknn` ni versión para GPU.
- Parte del modelo corre en CPU (posiciones rotatorias y splits por cabeza), lo que provoca 90 conversiones NPU-CPU y limita la escalabilidad a varios núcleos: 167 ms con uno frente a 143 ms con tres.
- Las similitudes entre etiquetas son próximas (en `bus.jpg`, +0,30 frente a +0,23); conviene decidir por el margen respecto a la siguiente etiqueta y no por un umbral absoluto de coseno.
- La tabla de texto solo es válida para el modelo que la generó; una tabla de otro checkpoint no funciona con este torreón de imagen.
- Las etiquetas incluidas están en inglés y limitadas a las 80 categorías de COCO; para otro vocabulario hay que recalcular la tabla con el torreón de texto del mismo checkpoint.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede asignar una etiqueta incorrecta cuando la imagen no encaja en ninguna categoría; el margen entre etiquetas es la señal para detectarlo.
- Sesgos: no disponibles en la información proporcionada; dependen del dataset de entrenamiento original de Meta.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución, pero el formato `.rnpu` y el runtime RCDL son específicos del ecosistema del autor.
- En producción, fijar el gobernador de CPU en `performance`; de lo contrario la latencia puede multiplicarse hasta por cuatro y volverse impredecible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-pe-core
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Modelo SigLIP base/16 de RCDL: https://huggingface.co/ruisv/rcdl-siglip-b16
- Repositorio Perception Encoder de Meta: https://github.com/facebookresearch/perception_models
