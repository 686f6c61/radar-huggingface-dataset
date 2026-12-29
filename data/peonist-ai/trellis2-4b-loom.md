# peonist-ai/trellis2-4b-loom

## Resumen

TRELLIS.2-4B Loom es una variante afinada (finetune) del modelo de generacion de malla tridimensional a partir de imagenes microsoft/TRELLIS.2-4B, publicada por el usuario peonist-ai en Hugging Face el 28 de diciembre de 2026. El modelo mantiene el pipeline `image-to-3d` del original y se distribuye con la libreria `trellis2`, en formato safetensors, con un repositorio de 17,1 GB. La variante se asocia en sus etiquetas al ecosistema "loom" y al hardware Strix Halo de AMD, lo que sugiere un ajuste orientado a su ejecucion en iGPUs de gran ancho de banda de memoria.

Su relevancia reside en que ofrece una alternativa afinada sobre una base abierta de generacion 3D (TRELLIS.2-4B), pensada para flujos de reconstruccion de activos 3D desde una sola imagen, un caso de uso creciente en videojuegos, diseno industrial y gemelos digitales. No obstante, la cantidad de informacion disponible es muy limitada: no se publican resultados de benchmarks, idiomas soportados ni detalles del dataset de afinado, y el acceso al repositorio esta restringido y requiere aceptar las condiciones de Hugging Face.

Al tratarse de un finetune de pocas horas tras su publicacion (creado y actualizado el mismo dia) y con cero descargas y cero likes, debe considerarse un modelo experimental temprano, no validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion 3D derivado de microsoft/TRELLIS.2-4B; detalles de la arquitectura del original no figuran en la informacion) |
| Parametros totales | 4B (deducible del identificador `trellis2-4b-loom`; no confirmado explicitamente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se indica safetensors como formato de pesos) |
| Idiomas soportados | no disponibles |
| Licencia | dinov3-license (etiqueta `license:other`, con acceso restringido/gated) |
| Formato de pesos | safetensors |
| Pipeline | image-to-3d |
| Libreria | trellis2 |
| Modelo base | microsoft/TRELLIS.2-4B |
| Tamano del repositorio | 17,1 GB |
| Acceso | restringido (requiere aceptar condiciones en Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de esta variante ni del original en los datos proporcionados. Por el pipeline declarado (`image-to-3d`) y la libreria (`trellis2`), se trata de un modelo de generacion de 3D a partir de imagen, y sus etiquetas (`base_model:finetune:microsoft/TRELLIS.2-4B`, `loom`, `strix-halo`) indican que deriva de un ajuste fino del modelo base de Microsoft sobre el que se ha aplicado un entrenamiento adicional orientado al ecosistema Loom y a la plataforma Strix Halo.

No se documentan el numero de tokens, la composicion del dataset de afinado, ni si se aplico RLHF, DPO u otra tecnica de alineacion. Tampoco aparecen innovaciones tecnicas anunciadas en la informacion disponible. Cualquier afirmacion a este respecto seria especulativa; estos datos deben consultarse en la model card del repositorio original de Microsoft (TRELLIS.2-4B).

## Capacidades

- Generacion de mallas 3D a partir de imagenes (pipeline image-to-3d).
- Orientacion a ejecucion sobre hardware Strix Halo (según la etiqueta `strix-halo`), presumiblemente con requisitos ajustados de memoria.
- Uso como base para nuevos finetunes (etiqueta `base_model`).
- No hay informacion disponible sobre capacidades de generacion de texto, razonamiento, codigo, matematicas, soporte de tool calling, uso de agentes, capacidades multilingues, modo de razonamiento o modalidades adicionales como audio o video. Dado que el pipeline es exclusivamente image-to-3d, estas capacidades no se esperan y no estan documentadas.

## Casos de uso

- Reconstruccion de activos 3D para videojuegos: a partir de una captura o concept art en 2D, generar una malla 3D preliminar que despues puede retocarse en Blender o Unity; el modelo aporta un punto de partida rapido y el ajuste Loom/Strix Halo favorece su ejecucion en equipos de escritorio.
- Gemelos digitales de objetos fisicos: fotografiar una pieza de maquinaria o mobiliario y obtener una malla 3D para visualizacion o simulacion; el pipeline image-to-3d reduce el coste frente a la fotogrametria tradicional cuando solo se dispone de una vista.
- Diseno de producto y prototipado rapido: convertir bocetos de producto en modelos 3D iniciales para evaluar proporciones antes de pasar al CAD; util en iteraciones tempranas de diseno.
- Creacion de contenido para e-commerce: generar vistas 3D de productos a partir de una imagen de catalogo para visores interactivos o configuradores 3D; el modelo proporciona la malla base que luego se texturiza y optimiza.
- Educacion y demostraciones en local: ejecutar el modelo en equipos con Strix Halo para sesiones didacticas de modelado 3D por IA sin depender de servicios en la nube, gracias a la orientacion de esta variante a esa plataforma.
- Reconstruccion en entornos con recursos limitados: dado que la variante esta etiquetada para Strix Halo, puede emplearse en portatiles o mini-PC con iGPU de gran ancho de banda para generar mallas 3D sin GPU dedicada, por ejemplo en estudios pequenos o despliegues en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 17,1 GB en safetensors; a titulo orientativo y sin cifra confirmada, un modelo de 4B en precision completa ronda los 15-20 GB, y las cuantizaciones reduciran ese consumo, pero no hay datos publicados para esta variante.
- GPU recomendadas: no disponibles. La etiqueta `strix-halo` indica que el finetune esta orientado a las APU AMD Strix Halo (Ryzen AI Max), con memoria unificada de hasta ~128 GB en algunas configuraciones, lo que permitiria cargar el modelo en un portatil o mini-PC.
- Cabe en GPU de consumo: no confirmado; si la variante esta pensada para Strix Halo, la via natural es la memoria unificada de esa plataforma mas que una GPU dedicada concreta (RTX 4090, etc.).
- Opciones de despliegue: la libreria indicada es `trellis2`, que sería el punto de entrada principal; no se documentan otros backends (vLLM, llama.cpp, Ollama, TGI) en los datos proporcionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables (como el propio microsoft/TRELLIS.2-4B o variantes 3D de otros autores) en la informacion proporcionada. La unica comparacion objetiva posible con los datos disponibles es:

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| peonist-ai/trellis2-4b-loom | 4B (deducible) | no disponible | dinov3-license (`license:other`) | Restringido (gated) | Finetune de TRELLIS.2-4B, etiquetas `loom` y `strix-halo`, repo 17,1 GB |
| microsoft/TRELLIS.2-4B | 4B (deducible) | no disponible | no confirmada en la informacion disponible | no disponible | Modelo base; sus specs detalladas deben consultarse en su model card |
| Otras alternativas image-to-3d | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un finetune orientado a hardware concreto, puede haberse ajustado con datos especificos no documentados que introduzcan sesgos.
- Riesgo de alucinacion en la reconstruccion 3D: no hay informacion sobre tasa de error, artefactos o coherencia de las mallas generadas.
- Limitaciones de contexto o idioma: no se publican idiomas soportados ni ventana de contexto; la tarea es de imagen a 3D y, en principio, no depende de idioma, pero no esta documentado.
- Restricciones de licencia: la licencia `dinov3-license` (etiqueta `license:other`) debe revisarse antes de cualquier uso comercial; ademas, el acceso es restringido y exige aceptar las condiciones en Hugging Face, lo que puede impedir la redistribucion directa.
- Estado experimental: publicado y actualizado el mismo dia, con cero descargas y cero likes, sin benchmarks ni model card publicados en la informacion disponible; no debe usarse en produccion sin validacion propia.
- Repositorio de 17,1 GB: requiere almacenamiento y ancho de banda considerables para descarga e inferencia.
- Dependencia de la libreria `trellis2`: no se documentan cuantizaciones ni backends alternativos, lo que limita las opciones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peonist-ai/trellis2-4b-loom
- Modelo base: microsoft/TRELLIS.2-4B (referenciado en las etiquetas del repositorio; acceso en Hugging Face)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
