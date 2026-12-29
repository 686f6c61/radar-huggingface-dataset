# netprojects/Muse-Glimmer-1.5-30B-Vision-MLX

## Resumen

Muse-Glimmer-1.5-30B-Vision-MLX es el codificador visual independiente ("add-on") de Muse Glimmer 1.5 30B, empaquetado en formato MLX para Apple Silicon por NetProjects a partir del release INT4 de Meta Superintelligence Labs. Se trata de la parte del modelo multimodal que convierte una imagen en representaciones que el modelo de texto puede leer; por sí solo no genera respuestas, sino que se combina con los builds de texto de NetProjects (LayerFit TCQ 2-bit y 2.5-bit) para habilitar entrada de imágenes.

El repositorio ocupa 1,7 GB y se descarga y carga únicamente cuando el usuario envía la primera imagen dentro de MLX-VLM. Según el autor, el pico de memoria para un chat corto es de unos 10,5 GB con el build de texto 2-bit y una imagen (frente a 8,5 GB solo texto), medido en un MacBook Pro M5 Max con 128 GB el 21 de diciembre de 2026. Está pensado para desarrolladores que quieran capacidades de visión local en Mac sin cargar un modelo completo de visión.

Su relevancia actual es doble: demuestra el patrón de "add-on opcional" para modelos multimodales en lugar de pesos monolíticos, y permite ejecutar un modelo de 30B (INT4) con visión en memoria unificada de Apple Silicon. La licencia es Apache 2.0 con la Usage Policy de Meta, y el proyecto no está afiliado a Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de visión (componente multimodal de Muse Glimmer 1.5); el modelo de texto asociado no es de tipo transformer estándar descrito en la ficha |
| Parámetros totales | No disponible (el repo contiene solo el encoder de visión, 1,7 GB en INT4; el build base se denomina "30B") |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos INT4 originales de Meta con códigos de 4 y 8 bits sin cambios, reempaquetados para MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 + Usage Policy de Meta |
| Formato de pesos | MLX (repositorio de 1,7 GB; safetensors/GGUF no indicados) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el encoder de visión de Muse Glimmer 1.5, extraído del release oficial INT4 de Meta Superintelligence Labs. Los pesos conservan sin modificar los códigos de 4 y 8 bits del release original y se han reempaquetado para el formato MLX de Apple Silicon. El encoder es el mismo que incorporan los builds LayerFit de NetProjects, que sí incluyen visión de serie.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, las técnicas de alineación (RLHF/DPO) ni innovaciones concretas del encoder. Lo que sí está documentado es el proceso de empaquetado ("LayerFit™", marca de NetProjects, receta disponible en GitHub) y el diseño de carga bajo demanda: el add-on no se descarga ni se carga hasta que se envía la primera imagen, y permanece en memoria hasta cerrar el modelo. La integración se hace vía MLX-VLM 0.8.6 o superior; los chats solo texto no necesitan este repositorio.

## Capacidades

- Entrada de imágenes: codifica una imagen en representaciones consumibles por el modelo de texto Muse Glimmer 1.5 30B.
- Habilitación de QA visual y chats multimodal: funciona en modo CLI y servidor de MLX-VLM (puerto 8000) con peticiones con y sin imagen.
- Carga opcional y bajo demanda: el add-on se obtiene en la primera imagen y queda residente en memoria.
- Descarga anticipada para uso offline mediante `hf download`.
- Compatibilidad con los builds de texto LayerFit TCQ 2-bit y 2.5-bit de NetProjects.
- Pipeline declarado en Hub: `image-feature-extraction`.
- Generación de texto, razonamiento, código, matemáticas, tool calling, agentes y multilingüismo: no documentado para este add-on (depende del build de texto, no cubierto en la información disponible).

## Casos de uso

- Chat multimodal local en Mac: usar `mlx_vlm server` con un build de texto de NetProjects y añadir este add-on para responder preguntas sobre fotos en un asistente de escritorio, con un pico de ~10,5 GB en 2-bit.
- Análisis de documentos con imagen: enviar capturas, diagramas o PDFs escaneados como imagen a un pipeline de preguntas y respuestas ejecutado íntegramente en Apple Silicon, sin depender de API externas.
- Clasificación y recuperación de imágenes: aprovechar el pipeline `image-feature-extraction` para extraer características y alimentar un buscador o sistema de etiquetado.
- Prototipado de agentes con visión: conectar el modelo en modo servidor a un orquestador que envíe imágenes en pasos intermedios; el add-on se carga solo cuando aparece el primer paso visual.
- Aplicaciones offline en entornos sin conexión: descargar el add-on una vez y ejecutar chats con imagen en un Mac sin red, útil en investigación de campo o entornos aislados.
- Evaluación de modelos multimodales: comparar el build 2-bit (9,2 GB totales) y el 2.5-bit (10,8 GB) con la misma entrada de imagen para medir el intercambio calidad/memoria.
- Automatización de accesibilidad: describir imágenes automáticamente en flujos de publicación o archivo, generando texto alternativo de forma local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Diseñado específicamente para Apple Silicon con MLX (el autor midió en MacBook Pro M5 Max con 128 GB).
- Memoria pico documentada: 8,5 GB solo texto + add-on = 10,5 GB con una imagen en el build 2-bit; 9,9 GB solo texto + add-on = 12,0 GB en el build 2.5-bit.
- Tamaño de descarga del add-on: 1,7 GB; builds de texto asociados: 7,5 GB (2-bit) y 9,1 GB (2.5-bit).
- GPU CUDA (A100, H100, RTX 4090) no son compatibles con este repositorio: los pesos están en MLX.
- Despliegue: MLX-VLM >= 0.8.6 (`python -m mlx_vlm generate` y `python -m mlx_vlm server`); los builds de texto también funcionan en mlx-lm estándar para solo texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Visión | Licencia | Plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Vision-MLX (este) | Add-on de encoder visual | 1,7 GB | Sí, como complemento | Apache 2.0 + Usage Policy de Meta | MLX / Apple Silicon |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text | Build de texto | 7,5 GB | No (requiere add-on) | Apache 2.0 + Usage Policy de Meta | MLX / Apple Silicon |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text | Build de texto | 9,1 GB | No (requiere add-on) | Apache 2.0 + Usage Policy de Meta | MLX / Apple Silicon |
| Builds MLX de NetProjects con encoder incluido | Builds completos | No disponible | Sí, integrada | Apache 2.0 + Usage Policy de Meta | MLX / Apple Silicon |

No se dispone de información sobre modelos comparables de otros autores; todos los alternativos citados son del mismo repositorio de NetProjects.

## Limitaciones y advertencias

- No es un modelo autónomo: solo codifica imágenes; necesita un build de texto compatible para responder.
- Exclusivo de Apple Silicon/MLX: no se puede ejecutar en GPU CUDA con este paquete.
- Idiomas soportados no documentados.
- Sesgos, tasa de alucinación y calidad del encoder no documentados en la ficha.
- Longitud de contexto y resolución máxima de imagen no disponibles.
- Licencia Apache 2.0 sujeta a la Usage Policy de Meta, incluida en el repositorio; revisar antes de usos comerciales o sensibles.
- El modelo base del que deriva es el release INT4 de Meta; el reempaquetado por NetProjects puede introducir diferencias numéricas no cuantificadas.
- Memoria unificada de Apple Silicon: los builds de texto 2-bit y 2.5-bit exigen unos 8,5-9,9 GB solo texto, lo que descarta equipos con menos memoria.
- Requiere MLX-VLM >= 0.8.6 y `--trust-remote-code`, con la implicación de seguridad que ello conlleva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Build de texto 2-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build de texto 2.5-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Web de NetProjects: https://netprojects.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentos de licencia en el repo: LICENSE, USAGE_POLICY.md y NOTICE
