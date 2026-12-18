# sy000/MDA

## Resumen

MDA (Modeling Depth Ambiguity) es un conjunto de checkpoints de investigación para estimación de profundidad multi-vista y reconstrucción geométrica 3D, desarrollado por Siyuan Bian, Congrong Xu y Jun Gao. Su aportación principal es una representación de profundidad basada en mezcla de densidades (mixture-density): en lugar de forzar una única profundidad por píxel, el modelo predice varias hipótesis de profundidad con sus probabilidades asociadas, lo que reduce drásticamente los artefactos de tipo *flying-point* en los bordes de los objetos, habituales en los estimadores de profundidad feed-forward.

El repositorio incluye dos checkpoints entrenados con una cabeza de profundidad Mixture-of-Gaussians (MoG) y una función de pérdida `logl2`: uno sobre el backbone DA3 Giant (~1,36 B de parámetros) y otro sobre VGGT-1B (~1,16 B de parámetros). Ambos están orientados a la predicción de profundidad espacialmente consistente y pose de cámara a partir de un conjunto de imágenes de entrada.

Es relevante ahora porque aborda un problema abierto en pipelines de reconstrucción 3D feed-forward (artefactos en fronteras y ambigüedad de profundidad) y porque se apoya en backbones recientes de la familia Depth-Anything-3 y VGGT, muy utilizados en investigación de geometría multi-vista y Gaussian Splatting.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer de estimación de profundidad multi-vista (DA3 Giant o VGGT-1B) con cabeza Mixture-of-Gaussians (MoG) |
| Parámetros totales | ~1,36 B (DA3_MOG_Sky_LogL2.ckpt) / ~1,16 B (VGGT_MOG_LogL2.ckpt) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; depende del número de vistas de entrada) |
| Tipos de cuantización | No disponible (checkpoints PyTorch en precisión de entrenamiento) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch Lightning (`save_weights_only=True`, Lightning 2.5.6), claves con prefijo `net.net.*` |

## Arquitectura y entrenamiento

MDA no es un modelo de lenguaje sino un modelo de visión para geometría multi-vista. Se construye sobre dos backbones distintos: DA3 Giant (familia Depth-Anything-3) y VGGT-1B. Sobre cada backbone se añade una cabeza de profundidad Mixture-of-Gaussians que, por píxel, predice un conjunto de hipótesis de profundidad con sus probabilidades, en lugar de una única estimación puntual. El entrenamiento emplea una función de pérdida `logl2` sobre esa representación de mezcla.

El objetivo declarado es eliminar los artefactos *flying-point* en los bordes de los objetos, que aparecen cuando un estimador feed-forward debe comprometerse con una sola profundidad en zonas ambiguas (fronteras entre objetos y fondo). Al modelar explícitamente la ambigüedad mediante una mezcla de densidades, el modelo puede representar varias profundidades plausibles y reducir esos artefactos. Los checkpoints son de investigación: no son cargables mediante la API estándar `DepthAnything3.from_pretrained` de Hugging Face, y las claves del state-dict llevan el prefijo `net.net.*` porque la red está envuelta en un módulo de Lightning (hay que eliminar el prefijo para cargarla en la red base).

## Capacidades

- Estimación de profundidad multi-vista espacialmente consistente a partir de un conjunto de imágenes.
- Predicción de pose de cámara junto con la profundidad.
- Representación de profundidad por mezcla de densidades: múltiples hipótesis de profundidad con probabilidades por píxel.
- Reducción de artefactos *flying-point* en bordes de objetos.
- Reconstrucción geométrica 3D feed-forward, compatible con pipelines de Gaussian Splatting.
- Dos variantes de backbone intercambiables (DA3 Giant y VGGT-1B) mediante wrappers (`DA3Wrapper`, `VGGTWrapper`).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D a partir de fotos: dado un conjunto de imágenes de una escena, el modelo predice profundidad consistente y poses de cámara, sirviendo como paso previo a la generación de nubes de puntos o mallas.
- Inicialización para Gaussian Splatting: las profundidades multi-vista y las poses estimadas alimentan pipelines de entrenamiento de Gaussian Splatting, reduciendo artefactos en los bordes gracias a la representación MoG.
- Escaneo de interiores con móvil: con varias capturas de una habitación, el modelo estima geometría y pose de cámara sin necesidad de calibración manual, útil en aplicaciones de realidad aumentada.
- Robótica y navegación: percepción de profundidad multi-vista para planificación de movimiento y evitación de obstáculos, aprovechando la consistencia espacial entre vistas.
- Efectos visuales y postproducción: extracción de profundidad y cámara para composición, rotoscopia asistida o inserción de elementos virtuales en vídeo.
- Investigación en geometría multi-vista: banco de pruebas para comparar backbones (DA3 vs VGGT) y estudiar el efecto de la cabeza MoG frente a estimadores de profundidad puntual.
- Evaluación de ambigüedad de profundidad: la salida probabilística por píxel permite analizar zonas ambiguas de una escena, útil en investigación sobre incertidumbre en visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1,16–1,36 B de parámetros en precisión de entrenamiento (FP32), el peso ronda los 4,6–5,4 GB, más activaciones que dependen del número de vistas y la resolución de entrada.
- GPU recomendadas: no disponible; por tamaño, GPUs de gama alta con 24 GB o más (RTX 4090, A100, H100) son las candidatas razonables para inferencia multi-vista.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 16–24 GB para pocas vistas y resolución moderada, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: carga manual en PyTorch (eliminando el prefijo `net.net.*` del state-dict); no es compatible con `DepthAnything3.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDA (DA3 Giant) | ~1,36 B | Multi-vista (nº de vistas no especificado) | Profundidad + pose + geometría | Apache 2.0 | Checkpoints en HF (carga manual) |
| MDA (VGGT-1B) | ~1,16 B | Multi-vista | Profundidad + pose + geometría | Apache 2.0 | Checkpoints en HF (carga manual) |
| Depth-Anything-3 (backbone base) | No disponible | Imagen / multi-vista | Estimación de profundidad | No disponible | API `from_pretrained` en HF |
| VGGT-1B (backbone base) | ~1 B | Multi-vista | Geometría multi-vista | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre MDA y sus backbones base en la información proporcionada.

## Limitaciones y advertencias

- Son checkpoints de investigación: no son cargables mediante la API estándar `DepthAnything3.from_pretrained` y requieren manipular el state-dict (eliminar el prefijo `net.net.*`).
- No hay benchmarks publicados en la información disponible, por lo que el rendimiento cuantitativo frente a alternativas no está verificado.
- Modelo puramente visual: no procesa lenguaje, no tiene capacidades multilingües ni de texto.
- El tamaño del repo (15,5 GB) y los parámetros (~1,16–1,36 B) implican requisitos de VRAM considerables para inferencia multi-vista.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de checkpoints de investigación conviene validar la estabilidad y el soporte antes de llevarlos a producción.
- Riesgo de alucinación geométrica en escenas con superficies especulares, transparentes o texturas repetitivas, como es habitual en estimadores de profundidad feed-forward; la representación MoG mitiga la ambigüedad pero no la elimina.
- No se documentan sesgos conocidos ni limitaciones específicas de idioma (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/sy000/MDA
- arXiv (paper): https://arxiv.org/abs/2606.02552
- Project page: https://biansy000.github.io/mda-site/
