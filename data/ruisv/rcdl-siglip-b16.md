# ruisv/rcdl-siglip-b16

## Resumen

`ruisv/rcdl-siglip-b16` es un paquete de pesos compilados del codificador de imagen de SigLIP base/16 (patch 16, 224×224) preparado para ejecutarse en la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv dentro del proyecto RCDL, una librería C++17/Python que orquesta NPU, RGA y VPU en un pipeline sin copias. No es un modelo nuevo: es el tower de imagen de `google/siglip-base-patch16-224` convertido a fp16 y compilado en dos formatos, `.rknn` (para el runtime librknnrt de Rockchip) y `.rnpu` (para el runtime NPU propio de RCDL).

Su relevancia práctica es que elimina todo el trabajo de conversión en el borde: el repositorio incluye el encoder compilado, una tabla de embeddings de texto para las 80 etiquetas COCO y el fichero de etiquetas, de modo que la clasificación zero-shot funciona nada más descargar, sin ONNX ni rknn-toolkit2 en la placa. El encoder produce un vector unitario de 768 dimensiones a partir de una imagen RGB de 224×224 y la clasificación se resuelve con un producto escalar por etiqueta.

El paquete ocupa unos 0,4 GB e incluye ambos builds, la tabla de texto y las etiquetas. La licencia es Apache-2.0, heredada de SigLIP, por lo que es redistribuible, incluso comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (SigLIP base, patch 16, 224×224), solo el tower de imagen |
| Parametros totales | no disponible (modelo base: SigLIP base, ~93 M en el encoder de imagen según el checkpoint original; el autor no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224 RGB) |
| Tipos de cuantizacion | fp16 únicamente; el autor advierte que int8 colapsa el espacio de embeddings |
| Idiomas soportados | no disponible (el prompt de texto usa inglés: `a photo of a {label}.`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rknn` (182,9 MB) y `.rnpu` (198,4 MB), más tabla `.npy` `[80, 768]` y `.txt` de etiquetas |
| Dimension de embedding | 768 (vector unitario) |
| Entrada | imagen RGB 224×224; soporta recorte por bounding box (`box=...`) |
| Runtime | librknnrt 2.3.2 (para `.rknn`) o runtime NPU de RCDL ≥ 0.3.0 (para `.rnpu`) |
| Hardware objetivo | Rockchip RK3588 / RK3588S (NPU) |

## Arquitectura y entrenamiento

El modelo es el tower de imagen de SigLIP base/16 de Google, un Vision Transformer con parches de 16×16 sobre entradas de 224×224 que devuelve un embedding de 768 dimensiones. SigLIP se entrenó con una función de pérdida sigmoide sobre pares imagen-texto, en lugar del contraste softmax de CLIP, lo que permite clasificación zero-shot comparando el embedding de imagen con embeddings de texto precalculados. El autor no documenta el entrenamiento original ni datos adicionales; el modelo base es `google/siglip-base-patch16-224`.

La aportación de este repositorio es la compilación para NPU: el encoder se exporta y compila en fp16 con rknn-toolkit2 2.3.2 para el runtime de Rockchip, y también con el compilador propio de RCDL para su runtime NPU, que solo requiere el driver del kernel rknpu de la imagen de placa. El lado de texto no se ejecuta en la placa: se precalcula en el host de conversión con el prompt `a photo of a {label}.` y se guarda como tabla `[80, 768]`. La inferencia zero-shot es un producto escalar por etiqueta. El autor señala que la cuantización int8 destruye el modelo: compila y devuelve vectores unitarios bien formados, pero el espacio de embeddings colapsa (por ejemplo, `bus.jpg` se clasifica como `skateboard +0.005`), un comportamiento típico de ViT bajo cuantización post-entrenamiento.

## Capacidades

- Generación de embeddings de imagen de 768 dimensiones (vectores unitarios) a partir de imágenes RGB de 224×224.
- Clasificación zero-shot de imágenes contra un conjunto de etiquetas arbitrario mediante similitud coseno con embeddings de texto precalculados.
- Clasificación zero-shot lista para usar con las 80 etiquetas COCO incluidas en el repositorio.
- Extracción de embeddings de recortes mediante bounding box (`rcdl.embed(emb, img, box=...)`).
- Cambio de vocabulario sin reconversión: basta recalcular la tabla de texto con el tower de texto del mismo checkpoint y el mismo formato de prompt.
- Ejecución en NPU de RK3588/RK3588S mediante dos runtimes alternativos (librknnrt o el runtime NPU de RCDL).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni entrada de audio; es exclusivamente un encoder de imagen.

## Casos de uso

- Clasificación de imágenes en el borde sin conexión: en una placa RK3588 se descarga el `.rknn` y se clasifican fotogramas contra las 80 etiquetas COCO con un producto escalar, sin necesidad de exportar ONNX ni de instalar rknn-toolkit2.
- Detección zero-shot con vocabulario propio: para un caso concreto (por ejemplo, distinguir tipos de vehículos o productos en una línea de montaje), se precalcula la tabla de texto con las etiquetas del dominio en el host y se sustituye la tabla COCO sin recompilar el modelo.
- Búsqueda y recuperación visual: los embeddings de 768 dimensiones permiten indexar imágenes y recuperar las más similares por similitud coseno en un sistema de búsqueda local en el dispositivo.
- Filtrado previo en pipelines de visión: usar el embedding como etapa de criba (por ejemplo, descartar fotogramas sin objetos de interés) antes de ejecutar un detector más costoso, aprovechando los 96 ms por fotograma en una NPU.
- Clasificación por recortes: combinado con un detector que aporte bounding boxes, `rcdl.embed(..., box=...)` clasifica cada recorte de forma individual, útil en conteo o inventario.
- Prototipado en placas Rockchip: el paquete sirve como referencia de integración del pipeline NPU + RGA de RCDL, con API de tarea común para `.rknn` y `.rnpu` y conmutación mediante la variable `RCDL_OPEN_NPU=1`.

## Benchmarks y rendimiento

El autor publica resultados cualitativos de clasificación zero-shot medidos en un RK3588S (librknnrt 2.3.2, driver NPU 0.9.8, un núcleo NPU):

| Imagen | Etiqueta top-1 (coseno) | Top-2 | Top-3 |
|---|---|---|---|
| `bus.jpg` | bus +0,092 | car +0,040 | train +0,031 |
| `bird.jpg` | bird +0,080 | kite +0,016 | elephant +0,010 |
| `space_shuttle_224.jpg` | airplane +0,055 | boat +0,034 | car +0,021 |

Rendimiento medido: 96 ms por fotograma a embedding con `.rknn` en un núcleo NPU; 90,9 ms con `.rnpu` en el runtime de RCDL a relojes fijos, con similitud coseno de 0,999951 frente al modelo en coma flotante. El autor advierte que los cosenos absolutos son pequeños en esta familia de modelos y que lo relevante es el margen sobre el segundo candidato. No se han publicado resultados de benchmarks estándar (MMLU, ImageNet, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3588 o RK3588S (Linux aarch64). No está pensado para GPU ni CPU de escritorio.
- Memoria: los ficheros compilados ocupan 182,9 MB (`.rknn`) y 198,4 MB (`.rnpu`); el autor no detalla el consumo de memoria en ejecución.
- No cabe en GPU de consumo en el sentido habitual: el formato `.rknn`/`.rnpu` solo lo carga el runtime NPU de Rockchip o el de RCDL. Para usar el modelo base en GPU habría que recurrir al checkpoint original `google/siglip-base-patch16-224`.
- Despliegue: runtime librknnrt 2.3.2 (driver NPU 0.9.8) para `.rknn`, o RCDL ≥ 0.3.0 para `.rnpu` (sin librknnrt, solo el driver rknpu del kernel). Instalación vía conda desde el canal de RCDL (`rcdl`) y descarga con `hf download` o `curl`.
- Latencia medida: 96 ms por imagen (`.rknn`, un núcleo NPU) y 90,9 ms (`.rnpu`, relojes fijos). No se indica throughput con varios núcleos.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; no aplica a este formato.

## Comparativa con modelos similares

| Modelo | Parametros (encoder imagen) | Entrada | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| `ruisv/rcdl-siglip-b16` | no disponible (base SigLIP) | 224×224 RGB, embedding 768-d | Apache-2.0 | `.rknn` / `.rnpu` para NPU RK3588 | Incluye tabla de texto COCO-80; fp16 obligatorio |
| `google/siglip-base-patch16-224` | no disponible | 224×224 RGB, embedding 768-d | Apache-2.0 | safetensors/PyTorch | Modelo base original; requiere exportación y compilación para NPU |
| CLIP ViT-B/16 (OpenAI) | no disponible | 224×224 RGB, embedding 512-d | MIT (según checkpoint) | PyTorch/ONNX | Alternativa clásica de zero-shot; no incluye build NPU |
| MobileCLIP / SigLIP pequeño | no disponible | variable | según checkpoint | PyTorch/ONNX | Opciones más ligeras para borde, sin paquete listo para RK3588 en esta información |

La ventaja diferencial de este repositorio no es la precisión, sino el empaquetado: build compilado para RK3588, tabla de texto incluida y runtime sin dependencias de rknn-toolkit2. Los datos de parámetros y benchmarks de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int8 colapsa el espacio de embeddings: el modelo debe usarse en fp16. Un build int8 compila y devuelve vectores unitarios, pero la clasificación deja de ser fiable.
- Los cosenos absolutos son bajos (0,05–0,09 en los ejemplos); la decisión debe basarse en el margen sobre el segundo candidato, no en un umbral absoluto.
- La tabla de texto incluida cubre solo las 80 etiquetas COCO y está en inglés; para otro vocabulario o idioma hay que recalcular la tabla con el tower de texto del checkpoint original.
- Solo se ejecuta el tower de imagen en la placa; no hay codificador de texto en el dispositivo.
- El modelo está restringido a hardware Rockchip RK3588/RK3588S; no es portable a GPU o CPU sin volver al checkpoint original.
- El margen de error en la clasificación zero-shot depende del prompt de texto (`a photo of a {label}.` rinde mejor que un sustantivo aislado, según el autor).
- Riesgo de sesgo y alucinación heredado del modelo base SigLIP, no evaluado en esta ficha; no hay datos de sesgo disponibles.
- Uso comercial permitido por Apache-2.0, tanto para los pesos como para los ficheros compilados y la tabla de texto; la licencia de RCDL es independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ruisv/rcdl-siglip-b16
- Modelo base: https://huggingface.co/google/siglip-base-patch16-224
- Proyecto RCDL: https://github.com/ruisv/rcdl
- Documentación del runtime NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Documentación de modelos e input contract: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Documentación del compilador NPU: https://github.com/ruisv/rcdl/blob/main/docs/NPU_COMPILER.md
- Model zoo de RCDL: https://github.com/ruisv/rcdl/tree/main/model_zoo
