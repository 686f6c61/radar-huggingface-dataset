# softandsweet/depth-anything-depth-anything-v2-small-hf-rngd-fxbx

## Resumen

Este repositorio contiene un paquete de ejecución optimizado para el acelerador NPU Furiosa RNGD del modelo Depth Anything V2 Small, un estimador de profundidad monocular desarrollado originalmente por el equipo de Depth Anything (ByteDance y universidad asociada) y publicado en Hugging Face bajo licencia Apache-2.0. El paquete, creado por el usuario softandsweet, no incluye los pesos del modelo: contiene únicamente un plan de ejecución compilado (`.fxbx`) que enlaza cada tensor del checkpoint original con su nombre y verifica su integridad mediante SHA-256.

El modelo base es un transformer de visión de tipo DINOv2 pequeño adaptado a estimación de profundidad relativa, que recibe una imagen RGB normalizada de 518×518 píxeles y devuelve un mapa de profundidad de la misma resolución. La adaptación al hardware Furiosa RNGD convierte las operaciones de atención, convolución y redimensionado bilineal en multiplicaciones de matrices BF16 ejecutadas íntegramente en la NPU, sin fallbacks a CPU.

La relevancia de este artefacto es fundamentalmente de despliegue: demuestra cómo ejecutar un modelo de visión densa en un acelerador no convencional con latencias de 32 ms por imagen y un error relativo L2 de 0,0043 frente a la referencia en CPU. Es un caso práctico de portabilidad de modelos de Hugging Face a NPUs especializadas mediante planes de ejecución fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (DINOv2 Small) con cabecera de estimación de profundidad densa |
| Parametros totales | no disponible (modelo base Depth Anything V2 Small; el repo no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 518×518) |
| Tipos de cuantizacion | BF16 en NPU (los pesos originales son FP32 y se convierten a BF16 al cargar) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Plan de ejecución `.fxbx` (no contiene pesos); pesos originales en `model.safetensors` del checkpoint base |
| Entrada | Imagen RGB normalizada, tensor `[1,3,518,518]` en BF16 |
| Salida | Mapa de profundidad relativa `[1,518,518]` |
| Tamano del repo | 0,2 GB |
| Hardware objetivo | Furiosa RNGD (NPU) |
| SDK requerido | Furiosa Torch/TCC 2026.4.0, PyTorch 2.10.0+cpu, fxbx ≥ 0.9.3 |

## Arquitectura y entrenamiento

El modelo base Depth Anything V2 Small emplea un backbone DINOv2 de tamaño pequeño (ViT-S) preentrenado de forma auto-supervisada, sobre el que se añade una cabecera de predicción de profundidad densa que produce un mapa de profundidad relativa a resolución completa. El entrenamiento del modelo original combina datos sintéticos etiquetados con datos reales no etiquetados y utiliza pérdidas de consistencia y destilación para mejorar la generalización en escenas diversas.

Este repositorio no entrena ni modifica el modelo: es un artefacto de compilación. El plan `.fxbx` describe cómo mapear cada tensor FP32 del checkpoint original (`depth-anything/Depth-Anything-V2-Small-hf`, revisión `5426e4f0`, `model.safetensors` con SHA-256 verificado) a operaciones BF16 en la NPU. La innovación técnica reside en la fusión de operaciones: el archivo `.fxbx.merged` agrupa 108 grupos fusionados más 26 pasos individuales, reduciendo el número de lanzamientos en la NPU de 246.669 (paquete anterior por pasos en FP32) a 268, lo que se traduce en una latencia de 32 ms frente a 55,9 s del enfoque previo. La anchura de fusión de cada bloque se eligió empíricamente midiendo en la NPU, y se verificó que ningún grupo sobrescribe sus entradas.

## Capacidades

- Estimación de profundidad relativa monocular a partir de una única imagen RGB de 518×518 píxeles.
- Inferencia completamente en NPU: atención, convoluciones y redimensionados bilineales como matmuls BF16, sin fallbacks a CPU.
- Verificación de integridad de pesos mediante SHA-256 en tiempo de carga.
- Ejecución determinista con error relativo L2 controlado (0,0041–0,0043 frente a referencia CPU).
- Fallback automático a ejecución por pasos si no coinciden el hash del plan, la versión de Furiosa Torch, la versión de TCC o el dataflow.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es un modelo puramente visual.
- No dispone de modo thinking ni capacidades multimodales más allá de imagen a profundidad.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el mapa de profundidad de 518×518 permite generar nubes de puntos o mallas a partir de imágenes individuales en pipelines de captura, con 32 ms por fotograma en RNGD.
- Robótica móvil y navegación: la estimación de profundidad monocular en tiempo real (32 ms) es adecuada para percepción de obstáculos en robots con NPU Furiosa, evitando depender de sensores LiDAR.
- Realidad aumentada y efectos de desenfoque: la profundidad relativa permite segmentar primer plano y fondo para aplicar bokeh sintético o superponer objetos virtuales con oclusión correcta.
- Automoción y ADAS de bajo coste: estimación de distancia relativa a peatones y vehículos a partir de una única cámara, como componente de un sistema de alerta que se ejecuta en hardware dedicado de bajo consumo.
- Procesamiento por lotes de imágenes aéreas o satelitales: generación de mapas de elevación relativa a partir de ortofotos, aprovechando el throughput del paquete fusionado.
- Validación de pipelines de compilación: el propio repositorio sirve como test de referencia para verificar que un plan `.fxbx` reproduce fielmente la salida del modelo original en CPU (criterio de error L2 ≤ 1e-2).
- Investigación en aceleradores: banco de pruebas para comparar estrategias de fusión de operadores en NPUs especializadas frente a GPUs convencionales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error relativo L2 frente a referencia CPU | 0,0041–0,0043 (criterio de aceptación ≤ 1e-2) |
| Latencia por imagen (paquete fusionado) | 32 ms |
| Latencia por imagen (paquete por pasos BF16) | 63 ms |
| Latencia por imagen (paquete anterior FP32) | 55,9 s |
| Lanzamientos en NPU (fusión) | 268 |
| Lanzamientos en NPU (por pasos) | 1.404 |
| Lanzamientos en NPU (FP32 anterior) | 246.669 |
| Grupos fusionados en `.fxbx.merged` | 108 grupos + 26 pasos individuales |

No se han publicado resultados de benchmarks estándar de estimación de profundidad (por ejemplo, métricas AbsRel o δ1 sobre NYUv2 o KITTI) en la información disponible.

## Requisitos de hardware

- NPU Furiosa RNGD obligatoria para la ejecución del plan `.fxbx`; no está pensado para GPU ni CPU como destino principal.
- SDK Furiosa Torch/TCC 2026.4.0 y PyTorch 2.10.0+cpu.
- Paquete `fxbx` versión 0.9.3 o superior con extra `[weights]` (`pip install --upgrade "fxbx[weights]"`).
- Espacio en disco: 0,2 GB para el repositorio más el checkpoint original `model.safetensors` que se descarga en la caché de Hugging Face.
- No cabe en GPU de consumo: el artefacto depende de la NPU RNGD y de su compilador; no se distribuyen pesos en formato GGUF ni safetensors ejecutables directamente con llama.cpp, Ollama, vLLM o TGI.
- Throughput estimado: aproximadamente 31 imágenes por segundo en una sola RNGD con el paquete fusionado (1/0,032 s), sin considerar el coste de preprocesado en CPU.
- Para inferencia en GPU convencional debe usarse el checkpoint original `depth-anything/Depth-Anything-V2-Small-hf` con PyTorch o transformers, no este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Hardware | Latencia |
|---|---|---|---|---|---|
| Depth Anything V2 Small (este paquete) | no disponible (ViT-S) | 518×518 RGB | Apache-2.0 | Furiosa RNGD | 32 ms |
| Depth Anything V2 Small (original HF) | no disponible (ViT-S) | 518×518 RGB | Apache-2.0 | GPU/CPU (PyTorch) | no disponible |
| Depth Anything V2 Base | no disponible (ViT-B) | 518×518 RGB | Apache-2.0 | GPU/CPU | no disponible |
| MiDaS Small | no disponible | variable | MIT | GPU/CPU | no disponible |

La comparación relevante es frente al checkpoint original: misma arquitectura y precisión de salida (error L2 0,0043), pero este paquete solo se ejecuta en NPU Furiosa RNGD. Para GPU, el modelo original es la opción adecuada. No se dispone de datos de latencia del modelo original en GPU en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: requiere descargar el checkpoint original desde Hugging Face, lo que implica conectividad y espacio en caché.
- Dependencia estricta de versiones: el archivo fusionado solo se usa si coinciden el hash del plan, la versión de Furiosa Torch, la versión de TCC y el dataflow; en caso contrario se degrada a ejecución por pasos (63 ms).
- Solo produce profundidad relativa, no métrica absoluta; para distancias reales hace falta calibración externa.
- Entrada fija de 518×518 píxeles: imágenes de otra resolución deben redimensionarse, lo que puede alterar la escala de profundidad percibida.
- Modelo puramente visual: no procesa texto, no soporta instrucciones ni agentes, y no tiene capacidades multilingües.
- Riesgo de alucinación en regiones ambiguas: como todo estimador monocular, puede producir profundidades inconsistentes en superficies reflectantes, transparentes o con texturas repetitivas.
- Sesgos heredados del dataset de entrenamiento del modelo original (escenas urbanas y naturales mayoritariamente occidentales); no se documentan evaluaciones de equidad en este repositorio.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar también las condiciones del checkpoint base y del SDK de Furiosa.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- El autor del paquete no es el desarrollador original del modelo; la responsabilidad sobre la fidelidad de la compilación recae en el publicador del `.fxbx`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/softandsweet/depth-anything-depth-anything-v2-small-hf-rngd-fxbx
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Revisión del checkpoint base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf/tree/5426e4f0f36572d16453bbda7a8389317b1bef99
- Paper Depth Anything V2: no disponible en la información proporcionada
- Repositorio del modelo original: no disponible en la información proporcionada
- Documentación de Furiosa RNGD y fxbx: no disponible en la información proporcionada
