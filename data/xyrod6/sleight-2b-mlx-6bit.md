# xyrod6/Sleight-2B-MLX-6bit

## Resumen

Sleight-2B-MLX-6bit es la variante cuantizada a 6 bits en formato MLX de Sleight-2B, un modelo de 2.000 millones de parámetros desarrollado por xyrod6 para automatización de interfaces gráficas (computer use) en macOS y Windows. El modelo recibe una captura de pantalla junto con la lista de controles de accesibilidad de la aplicación activa (botones, filas, menús, campos de texto) y decide el siguiente paso: qué control pulsar, dónde escribir o qué atajo de teclado usar.

La relevancia de esta versión concreta radica en su orientación a Apple silicon: los pesos están empaquetados con la librería `mlx` en cuantización de 6 bits (2,2 GB), lo que permite ejecutar un agente de GUI en un Mac con chips M sin depender de la nube. Según la model card, la versión de 6 bits acierta 664 de 700 pasos en la prueba propia del autor, con una mediana de 67 ms por paso en un Apple M5 Max sobre pantallas reales de aplicación con unos 50 controles.

El modelo se apoya en el pipeline `image-text-to-text` y en la librería `hand.py` del propio autor para orquestar la interacción. La model card no detalla la arquitectura interna más allá del tag `qwen3_5`, por lo que los detalles de entrenamiento y de datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); tag de familia `qwen3_5`; detalles internos no disponibles |
| Parametros totales | 2B (según el nombre del modelo; no verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (esta versión, MLX); el proyecto ofrece también 4 bits y 8 bits en MLX, y una versión GGUF para llama.cpp |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (fichero único `model-00001-of-00001.safetensors`, 2,2 GB en 6 bits) |
| Librería | mlx (requiere `mlx-vlm` y `mlx-lm`) |
| Tamaño del repositorio | 13,2 GB (incluye las tres cuantizaciones) |
| Modelo base | xyrod6/Sleight-2B (relación: quantized) |
| Versión | 0.3 |
| Descargas / likes | 81 descargas, 2 likes (a fecha de actualización) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna más allá de que se trata de un modelo multimodal de tipo imagen-texto (pipeline `image-text-to-text`) y que la familia de arquitectura está etiquetada como `qwen3_5`. El modelo consume dos entradas: la imagen de la pantalla y una lista estructurada de controles de accesibilidad (con `role` y `name`), y produce como salida un paso de acción (tipo de paso y control objetivo) mediante la librería auxiliar `hand.py`, que acompaña al modelo.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se detalla el proceso de cuantización a 6 bits más allá de que se ha realizado con MLX.

## Capacidades

- Comprensión de capturas de pantalla de aplicaciones de escritorio (macOS y Windows) junto con el árbol de accesibilidad de la aplicación.
- Predicción del siguiente paso de interacción: seleccionar un control, escribir texto o ejecutar un atajo de teclado.
- Agentes de GUI multi paso: encadena acciones guiadas por un objetivo en lenguaje natural (por ejemplo, "open my groceries note").
- Integración con controles de accesibilidad (`AXButton`, `AXRow`, etc.), lo que reduce la dependencia de coordenadas de píxel.
- Conversacional en modalidad imagen-texto.
- Capacidad multilingüe limitada al inglés, según el campo `language`.
- Versión 0.3 compatible con la nueva `hand.py`; la versión anterior sigue funcionando.

## Casos de uso

- Automatización de escritorio en macOS: ejecutar tareas guiadas por objetivos ("abre la nota X", "pulsa guardar") leyendo la pantalla y el árbol de accesibilidad. Su tamaño de 2B y cuantización de 6 bits permiten inferencia local en Apple silicon sin conexión.
- Testing de aplicaciones de escritorio: usar el modelo como agente que recorre flujos de interfaz y comprueba que los controles existen y responden, aprovechando la lista de controles de accesibilidad como oráculo.
- Asistencia de accesibilidad: interpretar la pantalla para personas con dificultades motoras y proponer o ejecutar el siguiente paso de interacción, dado que el modelo trabaja directamente con roles y nombres de controles accesibles.
- Onboarding y tutoriales interactivos: dado un objetivo del usuario, generar el siguiente paso concreto sobre la interfaz real de la aplicación.
- Agentes locales en flujos de trabajo personales: enlazar notas, correo o gestores de archivos en un Mac con chip M, con latencias de decenas de milisegundos por paso.
- Automatización de flujos en Windows: la model card etiqueta el modelo para macOS y Windows, aunque la versión concreta es MLX (orientada a Apple silicon); para Windows habría que usar la variante GGUF con llama.cpp.

## Benchmarks y rendimiento

La model card incluye una prueba propia del autor sobre 700 pasos individuales en pantallas reales de aplicaciones con unos 50 controles y comandos, medida en un Apple M5 Max:

| Versión | Tamaño | Pasos correctos (de 700) | Tiempo por paso (mediana) |
|---|---|---|---|
| 8 bits (MLX) | 2,7 GB | 665 | 64 ms |
| 6 bits (MLX, esta versión) | 2,2 GB | 664 | 67 ms |
| 4 bits (MLX) | 1,7 GB | 662 | 64 ms |

La model card indica además que en pantallas pequeñas el tiempo por paso baja a unos 23 ms. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas oficiales con modelos similares.

## Requisitos de hardware

- Inferencia por MLX: requiere Apple silicon (la medición del autor se hizo en un Apple M5 Max). Los pesos de 6 bits ocupan 2,2 GB, por lo que caben en cualquier Mac con chip M con memoria unificada modesta.
- La model card no publica cifras de VRAM ni de GPU dedicadas; solo la versión GGUF está pensada para despliegue con llama.cpp en otras plataformas, incluido Windows.
- Latencias estimadas según el autor: mediana de 67 ms por paso en 6 bits con ~50 controles (Apple M5 Max), y ~23 ms en pantallas pequeñas.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` con `hand.py` para MLX; `llama.cpp` mediante la variante GGUF publicada en `xyrod6/Sleight-2B-GGUF`.
- No se dispone de datos de throughput ni de requisitos para GPUs NVIDIA/AMD en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sleight-2B-MLX-6bit | 2B (no verificado) | No disponible | 664/700 pasos propios; 67 ms/paso en M5 Max | Apache 2.0 | Hugging Face (MLX, 6 bits) |
| Sleight-2B-MLX (4 bits) | 2B | No disponible | 662/700 pasos; 64 ms/paso | Apache 2.0 | Hugging Face |
| Sleight-2B-MLX (8 bits) | 2B | No disponible | 665/700 pasos; 64 ms/paso | Apache 2.0 | Hugging Face |
| Sleight-2B-GGUF | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face (para llama.cpp) |

No se dispone en la información proporcionada de modelos comparables de otras familias (por ejemplo, otros agentes de GUI de tamaño similar), por lo que no se incluye comparación frente a terceros.

## Limitaciones y advertencias

- Los datos de parámetros (2B) proceden del nombre del modelo y no están verificados; el recuento de parámetros de Hugging Face no es fiable.
- El modelo solo declara soporte de inglés; el uso en otros idiomas no está garantizado.
- La longitud de contexto no está publicada, lo que impide planificar tareas con historiales largos de pasos.
- Las métricas de 664/700 pasos proceden de la evaluación propia del autor, sin conjunto público ni protocolo reproducible externo.
- El modelo depende de la calidad del árbol de accesibilidad de la aplicación; interfaces sin controles accesibles expuestos pueden degradar su precisión.
- El pipeline está etiquetado como image-text-to-text, pero el uso previsto requiere `hand.py` y la lista de controles; no se garantiza un comportamiento correcto fuera de ese flujo.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no se han declarado restricciones adicionales.
- Riesgo de alucinación en la elección de controles inexistentes o en la interpretación de pantallas no vistas durante el entrenamiento.
- El tamaño del repositorio (13,2 GB) incluye las tres cuantizaciones; conviene descargar solo la revisión necesaria.

## Enlaces

- Hugging Face (versión 6 bits): https://huggingface.co/xyrod6/Sleight-2B-MLX-6bit
- Repositorio MLX con las tres cuantizaciones: https://huggingface.co/xyrod6/Sleight-2B-MLX
- Versión 8 bits: https://huggingface.co/xyrod6/Sleight-2B-MLX/tree/8-bit
- Versión 4 bits: https://huggingface.co/xyrod6/Sleight-2B-MLX/tree/4-bit
- Versión GGUF para llama.cpp: https://huggingface.co/xyrod6/Sleight-2B-GGUF
- Página principal del modelo base: https://huggingface.co/xyrod6/Sleight-2B
- Descarga directa de pesos (6 bits): https://huggingface.co/xyrod6/Sleight-2B-MLX/resolve/main/model-00001-of-00001.safetensors?download=true
