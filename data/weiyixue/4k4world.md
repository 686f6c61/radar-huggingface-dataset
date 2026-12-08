# WEIYIXUE/4K4World

## Resumen

4K4World es un conjunto de pesos preentrenados para reconstruccion de escenas 3D de alta resolucion (4K) mediante gaussian splatting, con un modulo opcional de refinamiento iterativo de errores. Lo desarrolla el autor independiente WEIYIXUE y se distribuye a traves de Hugging Face junto con un repositorio de codigo de inferencia en GitHub. No es un modelo de lenguaje: es un conjunto de checkpoints de modulos de vision por computador orientados a la reconstruccion de escenas a partir de imagenes.

El repositorio contiene 17 diccionarios de estado de modulos (aproximadamente 1,12 GB de pesos propios, sobre un repositorio total de 2,5 GB) mas un checkpoint de refinamiento de error gaussiano (`gaussian_error_voxel_refiner.pt`). El pipeline completo se construye desde el repositorio de codigo; los pesos por si solos no especifican la arquitectura ni el flujo de reconstruccion. La configuracion publicada en `config.json` corresponde a la variante de inferencia a 4K.

La relevancia actual del proyecto radica en su enfoque de reconstruccion a resolucion 4K con licencia MIT para los pesos originales, lo que facilita su uso comercial, aunque depende de modelos de terceros con licencias heterogeneas (MIT, Apache 2.0 y CC BY-NC 4.0) para la estimacion de profundidad y camara. El proyecto sigue el enfoque de licencia permisiva de ReSplat y reutiliza su componente de profundidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconstruccion 3D con gaussian splatting; modulos de estimacion de profundidad y refinamiento de error (arquitectura completa definida en el repositorio de codigo, no en los pesos) |
| Parametros totales | no disponible (17 diccionarios de estado, aproximadamente 1,12 GB de pesos propios) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la configuracion 4K hace referencia a resolucion de imagen, no a ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT para los pesos originales de reconstruccion; componentes de terceros con sus propias licencias (ReSplat MIT, Pi3X CC BY-NC 4.0, DA3 Apache 2.0) |
| Formato de pesos | `.pt` (PyTorch state dicts) y `.pth` para checkpoints de terceros |

## Arquitectura y entrenamiento

Los pesos publicados corresponden a 17 modulos de estado de PyTorch que, junto con el codigo de inferencia, componen un pipeline de reconstruccion de escenas basado en gaussian splatting. El repositorio incluye un refinador de error volumetrico gaussiano (`gaussian_error_voxel_refiner.pt`, SHA256 `d722c725993b83b4c18ce3a53ed82685a71589adbad9b1d707d30dfb47ccd9c2`) que permite un refinamiento iterativo opcional de la reconstruccion. La configuracion `config.json` define la variante de inferencia a 4K y las rutas de los checkpoints.

El pipeline depende de modelos de terceros para la inicializacion de profundidad y la estimacion de camara. Por defecto usa el componente de profundidad de un checkpoint oficial de ReSplat (linaje DepthSplat / UniMatch), replicado byte a byte con nombre local `unimatch-dl3dv-512x960-view8.pth` (896.299.418 bytes, SHA256 `8179ed879d9f1d88abd2f3374af61ca6ccdfe6121c822f87cdf55ba8cbcfff59`); en tiempo de carga solo se selecciona `encoder.depth_predictor.*` del state dict completo. Opcionalmente admite Pi3X (CC BY-NC 4.0) y DA3-LARGE-1.1 (Apache 2.0), este ultimo usado si COLMAP falla. No se incluyen estados de optimizador, datos de entrenamiento ni los pesos opcionales de Pi3X/DA3; no se dispone de informacion sobre el volumen de datos de entrenamiento ni sobre el uso de RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Reconstruccion de escenas 3D de alta resolucion (4K) mediante gaussian splatting.
- Refinamiento iterativo opcional de errores mediante un modulo dedicado.
- Estimacion de profundidad a partir de multiples vistas (a traves del backend por defecto basado en ReSplat/UniMatch).
- Estimacion de camaras y soporte de inicializacion con COLMAP, con respaldo a DA3 si COLMAP falla.
- Soporte de backends alternativos de profundidad (Pi3X, DA3) segun la configuracion.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni capacidades multilingues.

## Casos de uso

- Digitalizacion de espacios arquitectonicos: reconstruccion de interiores y edificios a resolucion 4K a partir de conjuntos de imagenes multi-vista, usando el pipeline de inferencia del repositorio con la configuracion 4K.
- Creacion de activos para videojuegos y realidad virtual: generacion de representaciones gaussianas de escenas reales que pueden importarse en motores de renderizado compatibles con gaussian splatting.
- Inspeccion tecnica y documentacion de obra: captura de estado de infraestructuras con detalle fino gracias a la resolucion 4K y refinamiento opcional de errores en zonas problematicas.
- Patrimonio cultural: escaneo de alta fidelidad de objetos y espacios para archivo digital, con la ventaja de la licencia MIT de los pesos originales para uso institucional y comercial.
- Investigacion en vision por computador: banco de pruebas para comparar backends de profundidad (ReSplat/UniMatch, Pi3X, DA3) y evaluar el modulo de refinamiento de error sobre reconstrucciones gaussianas.
- Pipelines de fotogrametria con respaldo automatico: uso de COLMAP como via principal y DA3 como alternativa cuando la estimacion de camaras falla, integrado en flujos de procesamiento por lotes.
- Prototipado de captura volumetrica en produccion audiovisual: reconstruccion de sets y localizaciones para previsualizacion, con la salvedad de revisar las licencias de los componentes de terceros usados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos propios ocupan aproximadamente 1,12 GB y el checkpoint de profundidad por defecto 896 MB, pero el pico de memoria depende de la resolucion 4K y del numero de vistas, que no se documentan en la informacion disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la resolucion 4K y el procesamiento multi-vista sugieren requisitos de memoria elevados, pero no hay datos confirmados.
- Opciones de despliegue: ejecucion mediante el repositorio de codigo de 4K4World (`support/download_weights.py`, `support/download_pretrained.py`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 4K4World | Reconstruccion 3D con gaussian splatting | no disponible (1,12 GB de pesos propios) | 4K | MIT (pesos propios) | Hugging Face + GitHub |
| ReSplat | Reconstruccion 3D con gaussian splatting | no disponible | no disponible | MIT | Codigo y pesos publicos |
| DepthSplat | Estimacion de profundidad / reconstruccion | no disponible | no disponible | MIT | Codigo y pesos publicos |
| Pi3X | Estimacion de geometria multi-vista | no disponible | no disponible | CC BY-NC 4.0 | Codigo y pesos publicos |

## Limitaciones y advertencias

- Un checkpoint por si solo no define el pipeline: es imprescindible usar el repositorio de codigo para construir las arquitecturas y cargar los diccionarios de estado.
- Los pesos opcionales de Pi3X estan bajo CC BY-NC 4.0, lo que prohibe el uso comercial si se selecciona ese backend; las demas variantes de DA3 pueden tener licencias distintas a la de DA3-LARGE-1.1.
- No se incluyen estados de optimizador ni datos de entrenamiento, lo que limita la reproducibilidad del entrenamiento.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque no es un modelo linguistico; los riesgos se refieren a artefactos de reconstruccion y errores de calibracion no cuantificados.
- La informacion publica no incluye benchmarks, requisitos de hardware ni limites de resolucion o numero de vistas, por lo que la evaluacion de calidad en produccion requiere pruebas propias.
- El proyecto tiene un volumen de adopcion bajo (61 descargas, 2 likes en el momento de la consulta), lo que reduce la validacion comunitaria disponible.
- La licencia MIT de los pesos originales no sobrescribe los terminos de los componentes de terceros; es necesario revisar `THIRD_PARTY_MODELS.md` antes de redistribuir o desplegar comercialmente.

## Enlaces

- Hugging Face: https://huggingface.co/WEIYIXUE/4K4World
- Repositorio de codigo: https://github.com/weiyixue999/4K4World
- ReSplat (codigo): https://github.com/cvg/resplat
- ReSplat (pesos originales): https://huggingface.co/haofeixu/resplat
- DepthSplat: https://github.com/cvg/depthsplat
- UniMatch: https://github.com/autonomousvision/unimatch
- Pi3 (codigo): https://github.com/yyfz/Pi3
- Pi3X (pesos): https://huggingface.co/yyfz233/Pi3X
- Depth Anything 3 (codigo): https://github.com/ByteDance-Seed/Depth-Anything-3
- DA3-LARGE-1.1 (pesos): https://huggingface.co/depth-anything/DA3-LARGE-1.1
