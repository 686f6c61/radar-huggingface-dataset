# Tinigon/mc3d-depth-models

## Resumen
MC3D Player depth models es una coleccion de modelos de estimacion de profundidad monocular en un solo fichero, publicada por el desarrollador Tinigon (usuario `Tinigon` en Hugging Face), disenada para alimentar la aplicacion MC3D Player, que convierte video 2D en 3D. El repositorio no contiene pesos originales entrenados desde cero, sino conversiones optimizadas y de tamano fijo de modelos derivados de Depth Anything V2 (version Small) y de los modelos "Ultimate DAV2" afinados por Jokeru1983 sobre datos de videojuegos (Gaming INet).

El valor practico del repositorio esta en el empaquetado multiplataforma: cada modelo se distribuye en ONNX (Windows), TFLite (Android) y Core ML empaquetado en zip (macOS 12, variantes arm64 en fp16 y x64 en fp32), con atencion desarrollada explicitamente y LayerScale plegado en los pesos. Las conversiones se validaron contra los modelos originales con normalizacion min-max, diferencia maxima inferior a 0,02 y correlacion superior a 0,995 (Core ML fp16: diferencia inferior a 0,04, correlacion superior a 0,9999).

Es relevante ahora porque cubre un hueco habitual en pipelines de video 2D-a-3D en cliente: inferencia de profundidad ligera (entre 49 MB y 393 MB por fichero) ejecutable en movil, escritorio y Apple Silicon sin depender de un servidor, aunque con una fragmentacion de licencias importante (Apache-2.0 para los modelos base y CC-BY-NC-4.0, no comercial, para los Ultimate DAV2).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT de Depth Anything V2 (codificador ViT-S o ViT-B segun variante; no se especifica el decodificador en la model card) |
| Parametros totales | no disponible (la model card no publica recuento de parametros; se infiere ViT-S para `dav2s`/`ultimate_dav2_s`/`ultimate_dav2_ul` y ViT-B para `ultimate_dav2_b`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de imagen de tamano fijo; la model card no indica H y W exactos) |
| Tipos de cuantizacion | Sin cuantizacion entera: conversion fp16 (ONNX Windows, TFLite, Core ML arm64) y fp32 (Core ML para Intel x64) |
| Idiomas soportados | no disponible (tarea de vision; no depende de idioma) |
| Licencia | Mixta, "per-model": Apache-2.0 para `dav2s`; CC-BY-NC-4.0 para `ultimate_dav2_b`, `ultimate_dav2_s` y `ultimate_dav2_ul` |
| Formato de pesos | ONNX (Windows), TFLite (Android), Core ML empaquetado en zip (macOS arm64 y macOS x64); `models.json` con tamano y sha256; repositorio de 1,5 GB |

Entradas y salidas por plataforma:

| Plataforma | Entrada | Salida | Precision |
|---|---|---|---|
| Windows (ONNX) | `x` `[1,3,H,W]`, RGB normalizado con estadisticas ImageNet, float32 | `depth` `[1,H,W]` | fp16 |
| Android (TFLite) | `[1,H,W,3]` | `[1,H,W]` | fp16 |
| macOS arm64 (Core ML) | imagen fija (H, W no especificados) | mapa de profundidad | fp16 |
| macOS x64 (Core ML) | imagen fija (H, W no especificados) | mapa de profundidad | fp32 |

Artefactos por modelo y plataforma:

| Modelo | Plataforma | Origen | Licencia | Tamano |
|---|---|---|---|---|
| `dav2s` | windows | Depth Anything V2 Small | Apache-2.0 | 101 MB |
| `ultimate_dav2_b` | windows | Ultimate DAV2 ViT-B Gaming INet Quality (Jokeru1983) | CC-BY-NC-4.0 | 393 MB |
| `ultimate_dav2_s` | windows | Ultimate DAV2 ViT-S Gaming INet Quality (Jokeru1983) | CC-BY-NC-4.0 | 101 MB |
| `ultimate_dav2_ul` | windows | Ultimate DAV2 ViT-S Gaming INet Ultra-Light (Jokeru1983) | CC-BY-NC-4.0 | 87 MB |
| `dav2s` | android | Depth Anything V2 Small | Apache-2.0 | 49 MB |
| `dav2s` | macos-arm64 | Depth Anything V2 Small | Apache-2.0 | 90 MB |
| `ultimate_dav2_s` | macos-arm64 | Ultimate DAV2 ViT-S Gaming INet Quality | CC-BY-NC-4.0 | 90 MB |
| `ultimate_dav2_ul` | macos-arm64 | Ultimate DAV2 ViT-S Gaming INet Ultra-Light | CC-BY-NC-4.0 | 77 MB |
| `dav2s` | macos-x64 | Depth Anything V2 Small | Apache-2.0 | 181 MB |
| `ultimate_dav2_s` | macos-x64 | Ultimate DAV2 ViT-S Gaming INet Quality | CC-BY-NC-4.0 | 181 MB |
| `ultimate_dav2_ul` | macos-x64 | Ultimate DAV2 ViT-S Gaming INet Ultra-Light | CC-BY-NC-4.0 | 155 MB |

## Arquitectura y entrenamiento
Los modelos son conversiones de Depth Anything V2, una familia de estimadores de profundidad monoculares basados en Vision Transformer. Segun la model card, los ficheros proceden de los pesos originales de PyTorch de Depth Anything V2 Small y de los modelos Ultimate DAV2 (ViT-S Gaming INet Quality, ViT-S Gaming INet Ultra-Light y ViT-B Gaming INet Quality) afinados por Jokeru1983 a partir de Depth Anything V2. No se entrenaron pesos nuevos en este repositorio.

Las modificaciones aplicadas durante la conversion son tres: fijar el tamano de entrada, pasar pesos y computo a fp16 (fp32 en Core ML para Intel) y reescribir el mecanismo de atencion de forma explicita plegando LayerScale dentro de los pesos, manteniendo resultados equivalentes. La salida es profundidad inversa relativa normalizada, no distancia metrica. La validacion reportada compara contra los modelos originales tras normalizacion min-max: diferencia maxima por debajo de 0,02 y correlacion superior a 0,995 en ONNX/TFLite, y diferencia por debajo de 0,04 con correlacion superior a 0,9999 en Core ML fp16. No se detallan los datos de entrenamiento de los modelos base ni si hubo RLHF/DPO (no aplica a una tarea de vision).

## Capacidades
- Estimacion de profundidad monocular a partir de un fotograma RGB: genera un mapa `[1,H,W]` de profundidad inversa relativa, util para parallax y desplazamiento en 3D.
- Conversion de video 2D a 3D fotograma a fotograma dentro de MC3D Player, que descarga bajo demanda el modelo adecuado a partir de `models.json`.
- Inferencia en cliente en tres plataformas: Windows via ONNX Runtime, Android via TFLite y macOS via Core ML (Apple Silicon e Intel).
- Ejecucion con pesos en fp16 en todas las variantes salvo Core ML x64, lo que reduce el ancho de banda de memoria y el tamano en disco.
- Variante especializada en contenido de videojuegos (`ultimate_dav2_*`, afinada con Gaming INet) frente a la variante generica (`dav2s`).
- Verificacion de integridad de los ficheros descargados mediante sha256 declarado en `models.json`.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision multimodal conversacional ni soporte multilingue: es un modelo puramente de vision y profundidad.

## Casos de uso
- Video 2D a 3D en escritorio Windows: integrar `dav2s` en ONNX Runtime (101 MB, fp16) para generar mapas de profundidad por fotograma y aplicar parallax o desplazamiento en un reproductor 3D; encaja porque el modelo es ligero y la salida es directamente un mapa de profundidad listo para sintesis.
- Aplicacion movil Android de efecto 3D para video corto: usar la conversion TFLite `dav2s` (49 MB) dentro de un pipeline on-device, evitando subir fotogramas a un servidor y manteniendo la inferencia en GPU/NNAPI del dispositivo.
- Renderizado 3D de grabaciones de videojuegos: emplear `ultimate_dav2_b` (ViT-B Gaming INet Quality, 393 MB) en Windows, o `ultimate_dav2_s` (101 MB) donde haya menos VRAM, porque el afinado sobre contenido de gaming mejora la coherencia de profundidad en escenas de videojuego frente al modelo generico.
- Distribucion en macOS por App Store o macOS 12+: empaquetar la variante Core ML zip (90 MB en arm64 con `dav2s`) para aprovechar la aceleracion nativa y mantener un tamano descargable razonable; la variante `macos-x64` en fp32 (181 MB) cubre Macs Intel.
- Prototipado rapido de pipelines de profundidad en Python: cargar el ONNX de `dav2s` con onnxruntime y entry de entrada `[1,3,H,W]` en RGB normalizado ImageNet, lo que permite validar soluciones 3D escribiendo menos codigo que con el stack original de PyTorch.
- Navegacion por video sin servidor en entornos con conectividad limitada: los modelos se descargan una vez (49-393 MB) y se ejecutan localmente, lo que reduce coste de GPU en la nube y latencia de red en aplicaciones de reproduccion o demostracion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la fidelidad de las conversiones frente a los modelos originales (diferencia maxima inferior a 0,02 y correlacion superior a 0,995 en ONNX/TFLite; inferior a 0,04 y superior a 0,9999 en Core ML fp16), no metricas de profundidad como AbsRel o delta1.

## Requisitos de hardware
- VRAM y memoria: al operar en fp16 y con entrada fija, el uso de memoria es proporcional al peso del fichero. Cifras de referencia por variante: `ultimate_dav2_ul` 77-155 MB, `ultimate_dav2_s` y `dav2s` 49-181 MB segun plataforma, `ultimate_dav2_b` 393 MB. El rango de memoria de trabajo para activaciones y atencion no esta publicado.
- Cabe en consumer GPU y en hardware de gama baja: todas las variantes son lo bastante pequenas para ejecutarse en GPU integradas, telefonos Android y Apple Silicon; `ultimate_dav2_b` (393 MB) sigue siendo viable en una RTX 4090 o una GPU de portatil con 4 GB o mas, aunque no hay requisitos oficiales publicados.
- GPU recomendadas: no disponible. La model card no prescribe GPU; las plataformas objetivo son Windows con ONNX Runtime, Android con TFLite y macOS con Core ML (ANE/GPU Apple).
- Opciones de despliegue: ONNX Runtime (Windows), TFLite (Android), Core ML (macOS arm64 y x64). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un estimador de profundidad.
- Latencia y throughput: no disponibles. La model card no publica tiempos por fotograma.

## Comparativa con modelos similares
No se publican datos de rendimiento para comparar, por lo que la comparativa se limita a disponibilidad, tamano, contexto y licencia:

| Modelo | Formato | Tamano por variante | Licencia | Notas |
|---|---|---|---|---|
| `Tinigon/mc3d-depth-models` (este repo) | ONNX, TFLite, Core ML | 49 MB - 393 MB | Apache-2.0 / CC-BY-NC-4.0 (por modelo) | Conversiones de tamano fijo, entrada fija, salida en profundidad inversa relativa; verificacion sha256 |
| Depth Anything V2 Small (original, DepthAnything/Depth-Anything-V2) | PyTorch | no disponible en la informacion | Apache-2.0 | Modelo base de `dav2s`; requiere stack PyTorch y entrada de tamano variable |
| Ultimate DAV2 ViT-S Gaming INet (Jokeru1983/Ultimate_DAV2_ViT-S_Gaming) | no disponible | no disponible | CC-BY-NC-4.0 | Base de `ultimate_dav2_s` y `ultimate_dav2_ul`; afinado para contenido de gaming |
| Otras librerias de estimacion de profundidad (p. ej. MiDaS/DPT) | no disponible | no disponible | no disponible | No se incluyen en la informacion proporcionada |

## Limitaciones y advertencias
- Licencias no homogeneas: `ultimate_dav2_b`, `ultimate_dav2_s` y `ultimate_dav2_ul` son CC-BY-NC-4.0, es decir, solo uso no comercial. Solo `dav2s` es Apache-2.0. Usar el paquete completo en un producto comercial exige revisar fichero por fichero.
- Atribucion obligatoria cuando aplique CC-BY-NC-4.0, con referencia a Jokeru1983 como autor del afinado y a Depth Anything V2 como base.
- Entrada de tamano fijo: las conversiones fuerzan una resolucion de entrada concreta (H y W no publicados en la model card), por lo que hay que consultar `models.json` y el codigo de MC3D Player antes de integrar, y reescalar los fotogramas en consecuencia.
- Salida de profundidad relativa inversa, no metrica: no sirve para reconstruccion 3D con escala absoluta sin calibracion adicional.
- Riesgo de errores propios del estimador monocular: en superficies reflectantes, texturas repetidas, objetos finos, escenas con poca textura y contenido fuera de la distribucion de entrenamiento la profundidad puede ser incorrecta. No hay metricas de benchmarks publicadas que cuantifiquen este riesgo.
- El afinado de los modelos Ultimate DAV2 se realizo con datos de videojuegos, por lo que puede ser suboptimo en escenas naturales o de fotografia; a la inversa, `dav2s` es el modelo generico de la familia.
- Validacion de la conversion limitada a tolerancia numerica (diferencia maxima inferior a 0,02 y correlacion superior a 0,995); no sustituye a una evaluacion comparativa contra el original con metricas de profundidad.
- Sin datos sobre sesgos de dominio, idioma o la poblacion representada por el 数据集 ("dataset") de los modelos base; no disponible.
- Popularidad y respaldo muy bajos: 24 descargas y 0 likes en el momento de la consulta, repositorio actualizado el 2026-12-25 para un proyecto personal (MC3D Player), lo que implica un riesgo razonable de mantenimiento irregular.
- No se han publicado instrucciones generales de despliegue mas alla de las plataformas de MC3D Player; el uso fuera del reproductor requiere validar las interfaces de entrada y salida por cuenta propia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Tinigon/mc3d-depth-models
- Codigo de MC3D Player: https://github.com/tinigon89/MC3D-Player
- Depth Anything V2 (modelo base): https://github.com/DepthAnything/Depth-Anything-V2
- Modelo Ultimate DAV2 ViT-S Gaming (Jokeru1983): https://huggingface.co/Jokeru1983/Ultimate_DAV2_ViT-S_Gaming
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
