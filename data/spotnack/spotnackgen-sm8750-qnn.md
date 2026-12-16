# spotnack/spotnackgen-sm8750-qnn

## Resumen

SpotnackGen SM8750 QNN es una conversión optimizada de TripoSG (VAST-AI/TripoSG), un modelo de generación de mallas 3D a partir de una única imagen, empaquetada para ejecutarse íntegramente en la NPU Hexagon V79 del Qualcomm Snapdragon 8 Elite (SM8750). El autor es spotnack, desarrollador de la app homónima, y el objetivo es permitir la conversión foto-a-malla 3D de forma totalmente offline en un teléfono, sin servidor ni conexión.

La arquitectura subyacente es un transformer de difusión (DiT) de 1,44 mil millones de parámetros que opera sobre un espacio latente de triplanos, acompañado de un decodificador VAE, un codificador de imagen DINOv2 ViT-Large y un eliminador de fondo (BiRefNet o u2net). El paquete distribuye 30 ficheros (5,2 GB en la versión v3) con binarios de contexto QNN compilados desde ONNX FP32, que el compilador de Qualcomm convierte internamente a FP16.

Es relevante porque demuestra que un pipeline generativo 3D de más de mil millones de parámetros puede caber y ejecutarse en la NPU de un móvil de gama alta, con calidad de malla comparable al pipeline FP32 oficial en GPU cloud (Chamfer/diagonal 4,0–5,5e-3, F-score 0,917–0,987, IoU 0,958–0,974) en unos 170 segundos con 50 pasos de muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) sobre latentes de triplanos + VAE decoder + DINOv2 ViT-Large (encoder de imagen) + BiRefNet/u2net (segmentación) |
| Parametros totales | 1,44 B (transformer); el resto de componentes no se cuantifica en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera con 50 pasos de muestreo por defecto, 2049 tokens en el transformer y 257 en DINOv2 antes del padding) |
| Tipos de cuantizacion | FP16 en NPU (compilado desde ONNX FP32); FP32 en CPU para DINOv2 y BiRefNet |
| Idiomas soportados | No disponible (modelo de imagen a 3D, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX y binarios de contexto QNN (`.onnx`, directorios `head/`, `blk00/`…`blk20/`, `tail/`, `vae_post/`, `vae_query/`) |

## Arquitectura y entrenamiento

El modelo base es TripoSG de VAST-AI-Research, un transformer de difusión que genera representaciones 3D (mallas) a partir de una imagen de entrada. En esta conversión, el transformer de 1,44 B de parámetros se ha dividido en 23 partes fusionadas en una única sesión QNN (`dit_chain.onnx`, `head/`, `blk00/` a `blk20/`, `tail/`), lo que permite ejecutarlo en la NPU. El decodificador VAE se separa en dos fases (`vae_post/` y `vae_query/`), también en NPU. El codificador de imagen DINOv2 ViT-Large (1,1 GB) y el eliminador de fondo BiRefNet (0,88 GB) se ejecutan en CPU en ONNX FP32.

Los detalles técnicos de la conversión incluyen: los tokens se rellenan (padding) a múltiplos de 32 (de 2049 a 2080 en el transformer, de 257 a 288 en DINOv2) para evitar que el compilador almacene cada peso dos veces; el compilador de Qualcomm convierte los pesos FP32 a FP16 en la NPU. El número de pasos de muestreo por defecto es 50, con guía (guidance) 7,0 y texturizado desactivado en las pruebas. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si hubo ajuste fino con RLHF/DPO, ya que la model card no lo detalla.

## Capacidades

- Generación de mallas 3D a partir de una única imagen (pipeline image-to-3d).
- Eliminación automática de fondo de la imagen de entrada mediante BiRefNet (512 px) o u2net (solo en la versión v2).
- Ejecución completamente offline en la NPU del Snapdragon 8 Elite, sin servidor.
- Control del número de pasos de muestreo (50 pasos por defecto; 25 pasos como alternativa más rápida pero menos fiel).
- Control del parámetro de guía (guidance 7,0 en las pruebas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No incluye modo de pensamiento (thinking) ni capacidades de visión más allá del codificador de imagen de entrada.

## Casos de uso

- **Captura de objetos para impresión 3D desde el móvil**: el usuario fotografía un objeto con el teléfono, la app elimina el fondo con BiRefNet y el transformer genera una malla en unos 170 segundos con 50 pasos, sin necesidad de conexión ni servidor.
- **Prototipado rápido de assets 3D en movilidad**: diseñadores que necesitan una malla base de un objeto físico para retocar después en Blender o similar, usando la conversión offline como primer borrador.
- **Aplicaciones de realidad aumentada**: generación de mallas de objetos del entorno para superponerlas en escenas AR, aprovechando que todo el pipeline corre en el dispositivo y no depende de latencia de red.
- **Catalogación de inventario físico**: digitalización de productos en almacén o tienda mediante foto, generando mallas 3D para catálogos o visores web, con la ventaja de que la conversión no requiere subir imágenes a la nube.
- **Educación y demostraciones técnicas**: mostrar en un dispositivo móvil cómo un pipeline de difusión 3D de 1,44 B de parámetros se ejecuta en una NPU Hexagon, útil para formación en IA en el borde.
- **Generación de mallas para videojuegos o escenas 3D en el campo**: creación de props 3D a partir de fotos tomadas in situ, sin infraestructura de servidor, cuando el objeto está aislado y sobre fondo plano.
- **Integración en la app Spotnack**: es el conjunto de modelos que la app descarga (5,2 GB en v3) para ofrecer la función de foto a malla 3D por defecto.

## Benchmarks y rendimiento

La model card reporta métricas de calidad frente al pipeline FP32 oficial en GPU cloud, sobre 5 imágenes de prueba:

| Metrica | Umbral de coincidencia | Resultado medido (50 pasos) |
|---|---|---|
| Chamfer / diagonal | ≤ 1e-2 | 4,0–5,5e-3 |
| F-score | ≥ 0,90 | 0,917–0,987 |
| IoU | ≥ 0,95 | 0,958–0,974 |

Rendimiento temporal en Xiaomi 15 Ultra (Snapdragon 8 Elite):

| Configuracion | Tiempo | Notas |
|---|---|---|
| 50 pasos, guidance 7,0, sin textura | 170 s | Pasa los umbrales en 5/5 imágenes |
| 25 pasos, guidance 7,0, sin textura | 98 s | Pasa los umbrales en 2/5 imágenes; las otras 3 se desvían de la forma de referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje. No se dispone de datos de latencia por componente ni de throughput en otras configuraciones.

## Requisitos de hardware

- **Chip**: exclusivamente Snapdragon 8 Elite (SM8750, Hexagon V79). Los binarios QNN compilados no cargan en otros chips.
- **RAM**: 16 GB. La conversión con el conjunto v3 reserva unos 5,3 GB de RAM para la NPU (6,8 GB con v2). Los teléfonos con 12 GB no están probados.
- **Almacenamiento**: 5,2 GB libres para los ficheros del modelo (v3); 6,9 GB para v2 (incluye u2net).
- **GPU recomendadas**: no aplica; el modelo está pensado para NPU Hexagon V79. No se documenta ejecución en GPU de escritorio (A100, H100, RTX 4090) en esta conversión.
- **¿Cabe en GPU consumer?**: no es el objetivo de este paquete; el transformer de 1,44 B en FP16 ocuparía unos 2,9 GB de pesos, pero los binarios QNN son específicos de la NPU del SM8750.
- **Opciones de despliegue**: la app Spotnack (descarga los ficheros según `models_manifest.json` con tamaños y SHA-256); ejecución directa de los binarios QNN en el Snapdragon 8 Elite. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de imagen a 3D).
- **Latencia y throughput**: 170 s por conversión con 50 pasos y 98 s con 25 pasos en Xiaomi 15 Ultra, totalmente offline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpotnackGen SM8750 QNN (este) | 1,44 B (transformer) | 50 pasos por defecto (25 opcional) | Chamfer/diagonal 4,0–5,5e-3, F-score 0,917–0,987, IoU 0,958–0,974 en 5 imágenes | MIT | Hugging Face (spotnack/spotnackgen-sm8750-qnn), solo SM8750 |
| TripoSG (VAST-AI/TripoSG) | 1,44 B (transformer) | No disponible en la información proporcionada | Pipeline FP32 de referencia en GPU cloud | MIT | Hugging Face / GitHub (VAST-AI-Research/TripoSG) |
| BiRefNet (componente de segmentación) | No disponible | 512 px | No disponible | MIT | Release v1 en GitHub (ZhengPeng7/BiRefNet) |
| u2net (componente de segmentación, v2) | No disponible | No disponible | No disponible | Apache-2.0 | Release de rembg (danielgatis/rembg) |

No se dispone de datos de otros modelos image-to-3D comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a los componentes incluidos.

## Limitaciones y advertencias

- **Exclusividad de hardware**: solo funciona en Snapdragon 8 Elite (SM8750, Hexagon V79). Los binarios QNN no cargan en otros chips, lo que impide su uso en otros dispositivos.
- **Requisitos de memoria**: 16 GB de RAM; los teléfonos con 12 GB no están probados y podrían no soportar la conversión.
- **Calidad dependiente de la entrada**: funciona mejor con un único objeto, completamente dentro del encuadre y sobre un fondo plano. Objetos múltiples, parcialmente fuera de cuadro o con fondos complejos degradan el resultado.
- **Fidelidad con pocos pasos**: con 25 pasos la malla se aleja de la forma de referencia en 3 de 5 imágenes de prueba, aunque sigue representando el mismo objeto. Para calidad máxima se recomienda 50 pasos.
- **Riesgo de alucinación geométrica**: como modelo generativo, puede producir geometría plausible pero incorrecta en zonas ocluidas o poco visibles de la imagen de entrada.
- **Sin componente textual**: no soporta prompts de texto, tool calling, agentes ni capacidades multilingües; no es un modelo de lenguaje.
- **Licencias**: el modelo base TripoSG y el encoder DINOv2 son MIT (Copyright 2025 VAST-AI-Research); BiRefNet es MIT (Copyright 2024 ZhengPeng); u2net es Apache-2.0; los binarios de contexto QNN fueron compilados por Qualcomm AI Hub a partir del modelo MIT. El uso comercial está permitido por las licencias, pero conviene verificar los términos de Qualcomm AI Hub para la redistribución de binarios compilados.
- **Texturizado desactivado**: las pruebas de calidad y velocidad se hicieron con textura desactivada; no se documenta el rendimiento con texturizado activado.
- **Tamaño del repositorio**: 11,3 GB en total (incluye v2 y v3); la app descarga solo los 30 ficheros de 5,2 GB de la versión v3 según el manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/spotnack/spotnackgen-sm8750-qnn
- Repositorio de la app Spotnack: https://github.com/spotnack
- TripoSG (modelo base): https://github.com/VAST-AI-Research/TripoSG
- Modelo base en Hugging Face: https://huggingface.co/VAST-AI/TripoSG
- BiRefNet (release v1): https://github.com/ZhengPeng7/BiRefNet/releases/tag/v1
- u2net / rembg: https://github.com/danielgatis/rembg
