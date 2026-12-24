# shiwano/depth-anything-gguf

## Resumen

`shiwano/depth-anything-gguf` es un repositorio de pesos cuantizados en formato GGUF para modelos de estimación de profundidad monocular de la familia Depth Anything, preparados para ejecutarse con el motor [imaging.cpp](https://github.com/shiwano/imaging.cpp). Lo publica el usuario shiwano (no es un lanzamiento oficial de Depth Anything) y agrupa tres conversiones: Depth Anything V2 Small (ViT-S), Depth Anything 3 Small y Depth Anything 3 Base, todas derivadas de checkpoints oficiales bajo licencia Apache 2.0.

El problema que resuelve es llevar estos modelos de visión a un runtime C++ ligero sin dependencias de PyTorch, lo que permite inferencia local sobre CPU o GPU con ficheros de entre 48 y 199 MiB. Depth Anything V2 Small predice profundidad inversa relativa (valores mayores = superficies más cercanas); Depth Anything 3 Small y Base predicen profundidad Z relativa, confianza, nubes de puntos en espacio de cámara e intrínsecos de cámara (valores Z mayores = superficies más lejanas).

Es relevante porque facilita integrar estimación de profundidad en pipelines de imagen, vídeo o robótica con un binario CLI (`imaging-cli`) y pesos autocontenidos, y porque Depth Anything 3 es una arquitectura reciente (arXiv:2511.10647) que unifica profundidad y recuperación de espacio visual desde múltiples vistas. El repositorio tiene 853 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Depth Anything V2 ViT-S y Depth Anything 3 en variantes Small y Base); detalles internos de DA3 no disponibles en la información proporcionada |
| Parámetros totales | 103.012.196 (metadatos del Hub para el checkpoint base DA3-BASE); DA3-Small y V2-Small no especificados |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión sobre imagen única; no hay ventana de contexto textual) |
| Tipos de cuantización | F16 únicamente (pesos lineales y convolucionales en F16; biases, normalización y embeddings posicionales en F32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / GGML |

Ficheros incluidos:

| Fichero | Tamaño | Arquitectura |
|---|---:|---|
| `depth-anything-v2-vits-f16.gguf` | 48,4 MiB | `depth-anything-v2-vits` |
| `depth-anything-3-small-f16.gguf` | 51,1 MiB | `depth-anything-3-small` |
| `depth-anything-3-base-f16.gguf` | 198,8 MiB | `depth-anything-3-base` |

## Arquitectura y entrenamiento

Depth Anything V2 Small se basa en un Vision Transformer ViT-S (checkpoint `depth_anything_v2_vits.pth`) y estima profundidad inversa relativa a partir de una sola imagen. Depth Anything 3 (Small y Base) amplía el planteamiento para recuperar el espacio visual desde cualquier número de vistas: además de profundidad Z relativa, produce mapas de confianza, puntos en espacio de cámara e intrínsecos de cámara. Las conversiones a GGUF omiten el codificador de cámara, la cabeza de rayos ("ray head") y las proyecciones de traslación y rotación de cámara, por lo que esas salidas no están disponibles en estos ficheros.

Las conversiones se generaron con scripts del proyecto imaging.cpp (`depth_anything2.py` y `depth_anything3.py`) a partir de checkpoints oficiales con hashes SHA-256 verificados en la model card. Los pesos lineales y convolucionales se almacenan en F16 y el resto (biases, parámetros de normalización, embeddings posicionales) en F32, sin cuantización de baja precisión adicional como Q4 o Q8. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que se trata de un repositorio de conversión y no de un trabajo de entrenamiento propio.

## Capacidades

- Estimación de profundidad monocular sobre una sola imagen (Depth Anything V2 Small, profundidad inversa relativa).
- Estimación de profundidad Z relativa (Depth Anything 3 Small y Base).
- Predicción de mapas de confianza y nubes de puntos en espacio de cámara con Depth Anything 3.
- Predicción de intrínsecos de cámara con Depth Anything 3 (salvo lo omitido en la conversión: codificador de cámara, cabeza de rayos y proyecciones de traslación/rotación).
- Ejecución mediante CLI de imaging.cpp sobre ficheros de imagen individuales (`-i input.png -o output`).
- Soporte en runtime C++ (imaging.cpp) con pesos GGUF/GGML, sin dependencia de frameworks Python en inferencia.
- No tiene capacidades de generación de texto, razonamiento lingüístico, código, tool calling ni agentes.
- No se documenta soporte multilingüe ni procesamiento de audio o vídeo multi-frame en la información proporcionada.

## Casos de uso

- Estimación de profundidad en preprocesado de imagen local: usar Depth Anything V2 Small vía `imaging-cli` para generar mapas de profundidad en aplicaciones de retoque con desenfoque sintético por profundidad (efecto bokeh) sin levantar un entorno PyTorch.
- Reconstrucción de escena ligera: Depth Anything 3 Base puede generar nubes de puntos en espacio de cámara a partir de una imagen para prototipos de realidad aumentada o mediciones aproximadas de distancia relativa.
- Pipelines de robótica o navegación embebida: el tamaño de 48-51 MiB de las variantes Small permite desplegar estimación de profundidad en dispositivos con poca memoria, usando el binario C++ de imaging.cpp sobre un flujo de imágenes.
- Análisis de vídeo fotograma a fotograma: procesar cada fotograma con V2 Small o DA3 Small para obtener cartas de profundidad temporales en tareas de segmentación por profundidad o detección de obstáculos.
- Evaluación y benchmarks offline: usar los pesos F16 como referencia reproducible con hashes SHA-256 publicados para comparar resultados frente a las versiones originales en PyTorch.
- Prototipado en C++: integrar el modelo en una aplicación C++ existente a través de imaging.cpp sin añadir un servidor de inferencia Python, lo que reduce el tamaño de despliegue.
- Filtrado de imágenes por confianza: con DA3 Small/Base, utilizar el mapa de confianza para descartar regiones donde la estimación de profundidad es poco fiable antes de alimentar etapas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros F16 ocupan 48,4 MiB (V2 Small), 51,1 MiB (DA3 Small) y 198,8 MiB (DA3 Base); la memoria adicional en inferencia depende de la resolución de la imagen y de las activaciones intermedias, no documentada en la información proporcionada.
- GPU recomendadas: no se especifican en la información disponible; por tamaño de pesos, cualquier GPU con unos pocos cientos de MiB libres sería suficiente en la práctica, incluidas GPUs de consumo.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño reducido de los ficheros; no hay lista de compatibilidad publicada.
- Opciones de despliegue: runtime `imaging.cpp` (CLI `imaging-cli`); no se documenta soporte en llama.cpp, Ollama, vLLM ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

Comandos de ejemplo de la model card:

```sh
imaging-cli -m depth-anything-v2-vits-f16.gguf -i input.png -o output
```

## Comparativa con modelos similares

| Modelo | Parámetros | Salida | Formato de despliegue | Licencia |
|---|---|---|---|---|
| shiwano/depth-anything-gguf (V2 Small, DA3 Small, DA3 Base) | 103.012.196 en DA3 Base (metadatos); Small no especificado | Profundidad inversa relativa (V2) o profundidad Z + confianza + puntos + intrínsecos (DA3) | GGUF con imaging.cpp | Apache 2.0 |
| depth-anything/Depth-Anything-V2-Small | No disponible | Profundidad inversa relativa | PyTorch (`.pth`) | Apache 2.0 |
| depth-anything/DA3-SMALL | No disponible | Profundidad Z, confianza, puntos, intrínsecos | Safetensors | Apache 2.0 |
| depth-anything/DA3-BASE | No disponible | Profundidad Z, confianza, puntos, intrínsecos | Safetensors | Apache 2.0 |

Las alternativas son los propios checkpoints base: la diferencia es operativa (GGUF + imaging.cpp frente a PyTorch/safetensors) y las conversiones DA3 omiten la codificación de cámara, la cabeza de rayos y las proyecciones de pose. No se documentan otros modelos cuantizados en GGUF comparables en la información disponible.

## Limitaciones y advertencias

- Las salidas de profundidad de V2 son inversas y relativas; las de DA3 son Z relativa con escala desconocida compartida entre profundidad y puntos: no producen distancias métricas absolutas sin calibración.
- Las conversiones de Depth Anything 3 omiten el codificador de cámara, la cabeza de rayos y las proyecciones de traslación y rotación de cámara, por lo que la pose de cámara y las salidas asociadas no están disponibles.
- Solo se ofrecen pesos F16; no hay versiones Q4/Q8 u otras cuantizaciones, lo que limita la reducción de memoria adicional.
- La estimación es monocular sobre imagen individual: puede degradarse en superficies reflectantes, superficies sin textura, oclusiones fuertes y condiciones de iluminación adversas (caveat general de los modelos de profundidad monocular; no documentado empíricamente en el repo).
- Sin datos de sesgos publicados en la información disponible; como modelo de visión, puede heredar sesgos del dataset de entrenamiento original (no detallado).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los checkpoints originales de Depth Anything y de imaging.cpp de forma independiente.
- El repositorio no tiene likes ni documentación de rendimiento; el soporte de DA3 requiere una build de imaging.cpp con soporte DA3 específico, según la model card.
- La model card omite el número de parámetros de las variantes Small y no documenta requisitos de memoria para resoluciones altas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/depth-anything-gguf
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Checkpoint base Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small/tree/03876f8651c73a60fe4c2c48294e09fcb6838fcf
- Checkpoint base DA3 Small: https://huggingface.co/depth-anything/DA3-SMALL/tree/e08cab65ca0ec38e7826075418411ab90cab4da3
- Checkpoint base DA3 Base: https://huggingface.co/depth-anything/DA3-BASE/tree/f4a6c9b3c95e41c82048423d3493a81ec3fa810e
- Construcción de imaging.cpp usada para la conversión V2: https://github.com/shiwano/imaging.cpp/tree/04394cdda748569b0c7faf068f4b644b5ac2e570
- Paper Depth Anything V2: https://arxiv.org/abs/2406.09414
- Paper Depth Anything 3: https://arxiv.org/abs/2511.10647
