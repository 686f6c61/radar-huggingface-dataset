# neurarank/neuvy-vision-fusion

## Resumen

Neuvy Vision Fusion es un modelo multimodal de transformación audiovisual en tiempo real desarrollado por neurarank. Se presenta como una arquitectura unificada de audio, vídeo y lenguaje que intercepta flujos de medios en directo para sintetizar transformaciones de apariencia, ropa, entorno y voz con latencias declaradas por debajo de los 30 ms. El modelo se inspira en el diseño tri-híbrido de LFM3-Omni-2B de Liquid AI y se distribuye con licencia Apache 2.0.

El repositorio contiene 47.388.356 parámetros reales según los pesos en safetensors, muy por debajo de los 2.5B que sugiere el nombre comercial del modelo. Esta discrepancia entre la denominación y el recuento efectivo de parámetros es un dato relevante para cualquier evaluación técnica. El tamaño del repositorio es de 0,2 GB y la librería declarada es transformers, con pipeline image-to-image.

El modelo está orientado a casos de uso de vídeo a vídeo en directo sobre WebRTC mediante LiveKit, incluyendo pruebas virtuales de ropa, transformación facial, modulación de voz y publicación de pistas de audio y vídeo transformadas en salas WebRTC. Su relevancia actual radica en la integración de estas capacidades en una sola arquitectura local, sin orquestación de microservicios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: 14 capas de convolución corta con compuertas (k=5), 6 capas de atención de ventana deslizante (W=256) y 6 capas de Grouped-Query Attention con compuertas sigmoideas por cabeza |
| Parametros totales | 47.388.356 (según safetensors); el nombre comercial indica 2.5B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de atención local de 256 tokens en 6 capas) |
| Tipos de cuantizacion | 4-bit AWQ, 8-bit, FP16, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es tri-híbrida y combina tres tipos de capas. Catorce capas de convolución corta con compuertas y kernel de tamaño 5 proporcionan memoria de estado O(1) para el procesamiento de fotogramas de vídeo y audio en streaming, evitando el crecimiento del KV-cache. Seis capas de atención de ventana deslizante con ventana de 256 gestionan el contexto conversacional local y la trayectoria temporal. Seis capas de Grouped-Query Attention con compuertas sigmoideas por cabeza se encargan del razonamiento multimodal de largo alcance y de la supresión de valores atípicos para facilitar la cuantización a 4 bits AWQ.

El codificador visual emplea tomas multiescala de características intermedias en las capas 5, 11 y 17 derivadas del ViT de Qwen3-VL. El módulo de habla continua (VOI) proyecta entrada de audio y sintetiza habla neuronal derivada de Neuvy Voice Fusion. El decodificador de transformación neuronal es de doble flujo, con flujo de deformación aprendido y síntesis de residuo RGB fotorrealista con alpha matting suave. Incluye un enrutador MCP para llamadas a funciones y sincronización de marcas de tiempo de presentación audiovisual con deriva de lipsync declarada inferior a 15 ms.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transformación de vídeo a vídeo en tiempo real condicionada por imágenes de referencia o prompts.
- Transformación de identidad y geometría facial, con superposición de interfaces holográficas.
- Transferencia de prendas y prueba virtual de ropa preservando postura, caída de la tela e iluminación.
- Condicionamiento de peinado y color de pelo con síntesis de hebras.
- Conversión de voz latente con adaptación de formantes y portadora (VOI).
- Integración nativa con LiveKit WebRTC para publicar pistas de vídeo y audio transformadas en salas.
- Enrutador MCP para llamadas a funciones orientadas a cambios de apariencia, ajuste de voz y consultas espaciales.
- Sincronización audiovisual con deriva de lipsync inferior a 15 ms según la model card.

## Casos de uso

- Prueba virtual de ropa en comercio electrónico: el modelo transfiere prendas sobre el flujo de cámara del usuario preservando postura e iluminación, lo que permite probadores virtuales en directo desde el navegador mediante WebRTC.
- Atención al cliente con avatar transformado: un agente puede publicar su pista de vídeo transformada en una sala LiveKit, manteniendo la coherencia de identidad y voz durante conversaciones multi-turno.
- Creación de contenido en directo: streamers pueden aplicar transformaciones de apariencia, peinado y entorno sobre la señal de cámara con latencias declaradas de 20 a 65 ms según el perfil de hardware.
- Demostraciones de producto interactivas: el decodificador de doble flujo y el enrutador MCP permiten cambiar apariencia o voz mediante llamadas a funciones durante una sesión en vivo.
- Investigación en modelos ómnimodales: la combinación de convoluciones cortas, atención deslizante y GQA con compuertas ofrece una base para experimentar con arquitecturas híbridas eficientes en streaming.
- Telepresencia y reuniones virtuales: la sincronización PTS con deriva inferior a 15 ms y la publicación nativa en LiveKit facilitan su uso en videoconferencia con transformación de identidad en tiempo real.
- Prototipado local en Apple Silicon: los perfiles de hardware documentados permiten ejecutar el modelo en equipos M-series con 8 a 24 GB de RAM unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye únicamente perfiles de rendimiento por hardware:

| Perfil | VRAM | Precisión | Hardware principal | FPS objetivo | Latencia P50 |
|---|---|---|---|---|---|
| Ultra-compacto | ≤ 3,8 GB | 4-bit AWQ | RTX 3050 Laptop, Apple M-series (8 GB RAM) | 15–20 FPS | ≤ 65 ms |
| Equilibrado | ≤ 5,6 GB | 4-bit / 8-bit | RTX 3060 / 4050, Apple M4 (16 GB RAM) | 24–30 FPS | ≤ 45 ms |
| Máxima fidelidad | ≤ 7,5 GB | FP16 / BF16 | RTX 4070+, Apple M4 Pro (24 GB RAM) | 30–50 FPS | ≤ 20 ms |

## Requisitos de hardware

- VRAM estimada: entre 3,8 GB en 4-bit AWQ y 7,5 GB en FP16/BF16, según los perfiles declarados por el autor.
- GPU recomendadas: RTX 3050 Laptop, RTX 3060, RTX 4050, RTX 4070 o superiores; también Apple Silicon con backend Metal MPS.
- Cabe en GPU de consumo: sí, en toda la gama RTX 30 y 40 mencionada, así como en equipos Apple M-series con 8 GB o más de memoria unificada.
- Opciones de despliegue: el repositorio incluye un laboratorio local con FastAPI y Gradio, un contenedor Docker de LiveKit, un servicio publicador WebRTC y un visor web. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15–20 FPS con latencia P50 ≤ 65 ms en el perfil ultra-compacto; 24–30 FPS y ≤ 45 ms en el perfil equilibrado; 30–50 FPS y ≤ 20 ms en el perfil de máxima fidelidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuvy Vision Fusion | 47,4 M (según safetensors) | no disponible | Vídeo a vídeo en tiempo real con audio y lenguaje | Apache 2.0 | Hugging Face |
| LFM3-Omni-2B (Liquid AI) | ~2B | no disponible | Ómnimodal de referencia declarada por el autor | no disponible | no disponible |
| Qwen3-VL ViT | no disponible | no disponible | Codificador visual empleado como base | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Neuvy Vision Fusion con alternativas de la misma categoría.

## Limitaciones y advertencias

- El recuento real de parámetros en safetensors es de 47,4 millones, muy inferior a los 2.5B que indica el nombre del modelo; conviene verificar la configuración efectiva antes de dimensionar despliegues.
- No se han publicado resultados de benchmarks, por lo que las cifras de latencia, FPS y deriva de lipsync proceden únicamente de la model card del autor y no han sido verificadas de forma independiente.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento, lo que impide evaluar sesgos lingüísticos o culturales.
- No hay información sobre técnicas de alineación (RLHF, DPO) ni sobre mitigación de sesgos en la generación de caras, voces o prendas.
- El modelo está orientado a la manipulación de identidad facial y voz, lo que plantea riesgos de suplantación y requiere consentimiento explícito y controles de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni cláusulas de uso aceptable más allá de la licencia estándar.
- El despliegue depende de LiveKit y WebRTC para el caso de uso principal; no se documentan integraciones con servidores de inferencia convencionales.
- La longitud de contexto no está especificada; la atención de ventana deslizante de 256 tokens en seis capas limita el alcance temporal del razonamiento local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neurarank/neuvy-vision-fusion
- Demo en vídeo: https://huggingface.co/neurarank/neuvy-vision-fusion/resolve/main/demo.mp4
- Vista previa de la demo: https://huggingface.co/neurarank/neuvy-vision-fusion/resolve/main/demo_preview.gif
- LiveKit: https://livekit.io/
- Liquid AI (referencia arquitectónica LFM3-Omni-2B): no disponible
