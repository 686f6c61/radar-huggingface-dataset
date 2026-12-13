# open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls

## Resumen

llava-v1.6-mistral-7b-hf-int4-ov-dls es una exportación a OpenVINO en INT4 del modelo LLaVA-v1.6-Mistral-7B, un modelo de visión-lenguaje desarrollado originalmente por el equipo LLaVA a partir de Mistral-7B. La versión publicada por open-edge-platform (Intel) está optimizada para inferencia en CPU y GPU mediante OpenVINO GenAI y el plugin DLStreamer, y está orientada específicamente a la descripción automática de vídeo en escenarios de ciudad inteligente (tráfico urbano, peatones, flujo de vehículos).

El modelo resuelve el problema de generar descripciones en lenguaje natural de secuencias de vídeo de cámaras de tráfico, con capacidad de razonamiento zero-shot. Combina un codificador visual con el backbone de lenguaje Mistral-7B, manteniendo la ventana de contexto de 4K tokens característica de LLaVA-v1.6, y se distribuye cuantizado a 4 bits para reducir el coste de despliegue en hardware Intel.

Es relevante ahora porque permite ejecutar un VLM multimodal de 7B parámetros en hardware de borde y servidores sin GPU de gran formato, integrándose en pipelines de videovigilancia mediante DLStreamer. La licencia MIT facilita su uso comercial, aunque el modelo solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + LLM Mistral-7B), exportado a OpenVINO IR |
| Parámetros totales | 7B (backbone de lenguaje Mistral-7B; total multimodal no especificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (LLaVA-v1.6 base: 4K tokens) |
| Tipos de cuantización | INT4 (compresión de pesos) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (exportado desde safetensors de PyTorch vía Optimum Intel y NNCF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA-v1.6 (LLaVA-NeXT), que acopla un codificador visual a un LLM de texto. En este caso el backbone de lenguaje es Mistral-7B, un transformer decoder-only con atención de ventana deslizante y atención global combinadas. La exportación a OpenVINO convierte los pesos originales de PyTorch a representación intermedia (IR) y aplica compresión de pesos INT4 mediante NNCF, sin reentrenamiento adicional.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo fases de RLHF o DPO. El modelo base LLaVA-v1.6-Mistral-7B es un modelo multimodal de referencia con capacidad de razonamiento zero-shot; esta versión se limita a reproducir dichas capacidades en el runtime de OpenVINO. La innovación técnica destacable es la propia cadena de exportación y cuantización (Optimum Intel + NNCF) que permite ejecutar el VLM en CPU y GPU Intel con OpenVINO GenAI y DLStreamer.

## Capacidades

- Generación de descripciones en lenguaje natural de contenido visual (imágenes y fotogramas de vídeo).
- Respuesta a preguntas visuales (visual question answering) sobre escenas urbanas.
- Descripción continua de secuencias de vídeo con prompts en lenguaje natural.
- Razonamiento zero-shot sobre escenas de tráfico: vehículos, peatones, flujo de tráfico.
- Procesamiento de flujo de vídeo en tiempo real mediante el plugin DLStreamer.
- Capacidades multilingües limitadas al inglés (único idioma declarado).
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo procesa fotogramas de cámaras de tráfico y genera subtítulos descriptivos superpuestos al vídeo, permitiendo monitorizar intersecciones urbanas en tiempo real con hardware Intel.
- Triaje y monitorización de incidentes: descripción automática de eventos anómalos en la vía pública (accidentes, aglomeraciones), útil para priorizar la revisión humana en centros de control.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, integrable en sistemas de analítica urbana.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de cámara en directo, con contexto multi-turno limitado por la ventana del modelo.
- Despliegue en el borde: al ejecutarse en CPU y GPU con OpenVINO GenAI, puede instalarse en equipos sin aceleradores dedicados de gran formato para videovigilancia distribuida.
- Pipelines de vídeo con DLStreamer: integración del VLM como etapa de descripción dentro de pipelines GStreamer/DLStreamer ya existentes en despliegos metropolitanos.
- Prototipado de aplicaciones imagen-texto: uso como base para experimentar con VQA y captioning en entornos Intel antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU y GPU; el NPU no está soportado según la model card.
- VRAM estimada: no disponible de forma explícita; al tratarse de pesos INT4 de un modelo de 7B, la huella de pesos ronda los 4 GB, más overhead de activaciones y caché.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica compatibilidad con GPU (probado con OpenVINO 2026.5.0).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Despliegue: OpenVINO GenAI (VLMPipeline) y plugin DLStreamer; también exportación vía Optimum Intel y NNCF.
- El export inicial descarga aproximadamente 15,1 GB de pesos originales y requiere espacio en disco y memoria adicionales.
- Latencia y throughput: no disponibles. El ejemplo usa max_new_tokens = 40 y un stride de 15 fotogramas para generar descripciones periódicas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| llava-v1.6-mistral-7b-hf-int4-ov-dls | 7B | no disponible | MIT | OpenVINO IR INT4 | Optimizado para CPU/GPU Intel y DLStreamer |
| llava-v1.6-mistral-7b-hf (base) | 7B | 4K (según LLaVA-v1.6) | no disponible en esta ficha | safetensors (PyTorch) | Modelo original sin cuantizar |
| Otros VLM de 7B (p. ej. variantes Qwen-VL) | ~7B | variable | variable | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara cobertura multilingüe.
- No soporta NPU; el despliegue queda restringido a CPU y GPU.
- Riesgo de alucinación inherente a los VLM: puede describir objetos o eventos no presentes en la escena.
- La cuantización INT4 puede degradar la calidad de las descripciones frente al modelo original en FP16/BF16.
- La model card advierte de que las pruebas se hicieron con OpenVINO y OpenVINO GenAI 2026.5.0 y un plugin DLStreamer que reporta 2026.2.0; el paquete instalado reportaba 2026.3.0, sin establecer compatibilidad con la build oficial 2026.3.0 del plugin.
- Sesgos conocidos: no documentados en la información disponible; hereda los posibles sesgos del dataset de entrenamiento de LLaVA-v1.6.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio reporta 0.0 GB de tamaño, lo que sugiere que los pesos deben generarse mediante el script de exportación incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Documentación de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Optimum Intel: no disponible enlace directo en la información proporcionada
- NNCF: no disponible enlace directo en la información proporcionada
- DLStreamer: no disponible enlace directo en la información proporcionada
