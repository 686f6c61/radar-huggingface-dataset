# Solimatics/trellis2-gguf-q8

## Resumen

TRELLIS.2-4B Full-Q8 GGUF Mirror es una conversión a formato GGUF con cuantización Q8 de los pesos del modelo TRELLIS.2-4B de Microsoft, orientado a la tarea de image-to-3D (generación de mallas 3D texturizadas a partir de una imagen). El repositorio lo publica Solimatics como espejo de producción fijado ("pinned") para su runtime `trellis.cpp`, un fork de `pwilkin/trellis.cpp`, lo que permite ejecutar el pipeline de reconstrucción 3D sin depender de PyTorch ni del stack original.

El paquete agrupa varios submodelos: los pesos principales de TRELLIS.2-4B (prefijos `ss_*`, `shape_*`, `tex_*`), el modelo de segmentación de primer plano BiRefNet (`birefnet.gguf`) y el extractor de características DINOv3 (`dinov3.gguf`). El dato de parámetros reportado en safetensors (220.674.162) corresponde a los tensores incluidos en el repo, no al total nominal del modelo TRELLIS.2-4B completo, cuyo nombre indica 4B.

Es relevante porque facilita el despliegue de un pipeline image-to-3D en C++ con pesos cuantizados a 8 bits, reduciendo requisitos de memoria frente a los pesos originales en precisión completa, y porque aclara la cadena de licencias (MIT para TRELLIS.2-4B y BiRefNet, licencia propia de Meta para DINOv3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline image-to-3D TRELLIS.2 (submodelos `ss_*`, `shape_*`, `tex_*`) + BiRefNet + DINOv3 |
| Parametros totales | 220.674.162 en safetensors del repo; el modelo upstream se denomina TRELLIS.2-4B (4B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | mit-and-dinov3 (TRELLIS.2-4B y BiRefNet bajo MIT; DINOv3 bajo Meta DINOv3 License) |
| Formato de pesos | GGUF (safetensors como dato de parámetros del repo) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo. Por la nomenclatura de los submodelos y la tarea declarada (image-to-3d), se trata de un pipeline de reconstrucción/generación 3D estructurado en etapas: extracción de características de la imagen con DINOv3, segmentación del objeto con BiRefNet y generación de forma y textura mediante los módulos `shape_*` y `tex_*` de TRELLIS.2-4B. Los detalles sobre tipo de transformer, mecanismos de atención o representación 3D (mallas, campos de radiancia, etc.) no están disponibles en la información proporcionada.

Tampoco se dispone de datos sobre volumen de entrenamiento, composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La única información técnica del repo es la conversión a GGUF y la cuantización Q8, atribuidas a `pwilkin/trellis.cpp` e `ilintar/trellis2-gguf`. No se documentan innovaciones de decodificación ni optimizaciones de inferencia más allá del propio formato GGUF.

## Capacidades

- Generación de mallas 3D texturizadas a partir de una única imagen de entrada (image-to-3D).
- Segmentación automática del objeto de primer plano mediante BiRefNet, lo que permite aislar el sujeto antes de la reconstrucción.
- Extracción de características visuales con DINOv3 como etapa de codificación de la imagen.
- Ejecución en un runtime C++ (`trellis.cpp`), sin dependencia de PyTorch.
- Pesos en GGUF Q8 para reducir huella de memoria frente a precisión completa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (la tarea no es textual).
- Modo thinking, visión general o audio: no disponible.

## Casos de uso

- Digitalización de productos para e-commerce: a partir de una foto del artículo, el pipeline genera una malla 3D texturizada utilizable en visores web o configuradores, aprovechando la segmentación de BiRefNet para recortar el fondo automáticamente.
- Creación de assets para videojuegos y realidad aumentada: artistas técnicos pueden convertir referencias 2D en mallas base que luego se retocan en Blender, reduciendo el tiempo de modelado inicial.
- Catalogación y archivo patrimonial: fotografiar piezas de museo y obtener representaciones 3D preliminares para catálogos digitales, con la ventaja de ejecutar el pipeline en C++ sobre infraestructura sin GPU de alto rendimiento.
- Prototipado rápido en impresión 3D: generar un borrador de malla a partir de una imagen de referencia antes de pasar al modelado CAD definitivo.
- Integración en pipelines de producción C++: al distribuirse como GGUF y ejecutarse con `trellis.cpp`, puede embeberse en servicios backend existentes sin introducir un stack Python/PyTorch.
- Investigación en reconstrucción 3D: servir como baseline reproducible y cuantizado para comparar frente a los pesos originales de TRELLIS.2-4B en experiments de fidelidad geométrica y texturizado.
- Generación de contenido para configuradores de muebles o decoración: convertir fotos de catálogo en modelos 3D navegables para tiendas online.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 10,0 GB, por lo que se necesita al menos esa cifra de memoria (o memoria unificada) para cargar todos los pesos Q8, más el overhead del runtime.
- GPU recomendadas: no disponible. Por el tamaño del paquete, se requiere una GPU con 12-16 GB de VRAM como mínimo razonable; una RTX 4090 (24 GB) o A100/H100 ofrecerían margen holgado, pero el autor no publica requisitos oficiales.
- ¿Cabe en consumer GPU?: probablemente sí en tarjetas de gama alta con 16 GB o más (RTX 4080, 4090, etc.), aunque no está confirmado por el autor.
- Opciones de despliegue: `trellis.cpp` (runtime C++ específico del proyecto, fork de `pwilkin/trellis.cpp`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un pipeline image-to-3D.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Solimatics/trellis2-gguf-q8 | 220,7 M en safetensors del repo (4B nominales upstream) | no disponible | image-to-3D | mit-and-dinov3 | GGUF Q8 |
| microsoft/TRELLIS.2-4B | 4B nominales | no disponible | image-to-3D | MIT | safetensors (original) |
| ilintar/trellis2-gguf | no disponible | no disponible | image-to-3D | no disponible | GGUF |
| pwilkin/trellis.cpp (repo) | no aplica (runtime) | no disponible | inferencia del pipeline | MIT | código C++ |

La comparación directa con modelos image-to-3D alternativos (por ejemplo, variantes de TripoSR o InstantMesh) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia compuesta: aunque TRELLIS.2-4B y BiRefNet son MIT, DINOv3 se rige por la Meta DINOv3 License, que permite uso comercial pero impone restricciones en contextos militar, nuclear y de espionaje. Es imprescindible revisar esa licencia antes de un despliegue comercial.
- El dato de parámetros en safetensors (220,7 M) no coincide con el nombre "4B" del modelo upstream; conviene verificar qué tensores incluye realmente el repo antes de asumir el tamaño completo.
- Al ser una cuantización Q8, puede haber una pérdida de fidelidad geométrica o de textura frente a los pesos originales en precisión completa; el autor no publica métricas comparativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- Dependencia de un runtime específico (`trellis.cpp`); no hay soporte documentado en frameworks estándar de inferencia.
- No se documentan sesgos, tasas de alucinación geométrica ni limitaciones de idioma (la tarea no es textual).
- Sin información sobre latencia, throughput ni requisitos mínimos de hardware oficiales, lo que dificulta el dimensionamiento de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Solimatics/trellis2-gguf-q8
- Modelo upstream TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- Runtime trellis.cpp (Solimatics): https://github.com/solimatics-inc/trellis.cpp
- Runtime trellis.cpp (upstream): https://github.com/pwilkin/trellis.cpp
- Conversión GGUF de referencia: https://huggingface.co/ilintar/trellis2-gguf
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- DINOv3 (código): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Licencia MIT: https://opensource.org/license/mit
