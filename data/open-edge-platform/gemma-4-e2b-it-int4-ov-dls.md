# open-edge-platform/gemma-4-e2b-it-int4-ov-dls

## Resumen

Gemma-4-E2B-it INT4 (OpenVINO) es una distribución pre-cuantizada y pre-exportada del modelo vision-lenguaje Gemma-4-E2B-it de Google, publicada por open-edge-platform (Intel) en formato OpenVINO IR. El artefacto está pensado para ejecutar comprensión imagen-texto y descripción de vídeo en hardware Intel (CPU, GPU y, mediante un build separado, NPU) sin necesidad de exportar ni cuantizar localmente. Se distribuye con un caso de uso de referencia orientado a ciudades inteligentes: descripción en lenguaje natural de flujos de tráfico a partir de secuencias de vídeo de cámaras urbanas.

El modelo base pertenece a la familia Gemma 4 "edge client" de Google, diseñada para razonamiento multimodal eficiente en AI PCs. Esta variante concreta aplica compresión de pesos a INT4 y se integra con OpenVINO GenAI y con Intel DLStreamer, lo que permite construir pipelines de vídeo-analítica con inferencia local. El repositorio incluye scripts de descarga, una muestra en Python y un vídeo de prueba de 10 segundos.

Es relevante ahora porque acerca un VLM multimodal de Google al despliegue en el borde (edge) sobre hardware de consumo y estaciones de trabajo Intel, con licencia MIT para el artefacto y soporte directo en herramientas de streaming de vídeo. La información pública disponible es escasa en cuanto a arquitectura interna, número de parámetros y benchmarks; esta ficha lo indica explícitamente donde corresponde.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en transformer; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresión de pesos); artefactos separados para CPU/GPU y para NPU |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado); tokenizer en formato OpenVINO Tokenizers |

## Arquitectura y entrenamiento

El modelo base es Gemma-4-E2B-it, un vision-language model de Google orientado a razonamiento multimodal en el cliente ("edge client architecture"). La información proporcionada no detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifican innovaciones de atención o decodificación.

Lo que sí está documentado es el proceso de distribución: el artefacto es una conversión pre-cuantizada a INT4 y exportada a OpenVINO IR por el equipo de OpenVINO, de modo que el usuario no necesita ejecutar exportación ni cuantización. Existen dos builds: uno para CPU/GPU (OpenVINO/gemma-4-E2B-it-int4-ov) y otro optimizado para NPU (OpenVINO/gemma-4-E2B-it-int4-cw-ov). El pipeline incluye tokenizer y detokenizer en formato OpenVINO; si el tokenizer incluido es más reciente que el runtime activo, el script lo reconvierte con el paquete OpenVINO Tokenizers para evitar fallos del elemento `gvagenai` al cargarlo.

## Capacidades

- Comprensión imagen-texto: responde a prompts en lenguaje natural sobre el contenido de imágenes y fotogramas de vídeo.
- Descripción de vídeo: genera subtítulos continuos de escenas de tráfico (vehículos, peatones, flujo) a partir de un stream de cámara.
- Respuesta visual a preguntas (VQA) sobre fotogramas, incluyendo conversación multi-turno sobre la escena.
- Procesamiento periódico de fotogramas con superposición de rótulos descriptivos sobre el vídeo (muestra incluida).
- Integración con OpenVINO GenAI para inferencia en CPU, GPU y NPU (esta última con el artefacto específico).
- Integración con Intel DLStreamer para pipelines de vídeo-analítica en CPU y GPU.
- Soporte de prompts en lenguaje natural para controlar el tipo de descripción solicitada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento extendido.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de cámaras de tráfico y genera descripciones en lenguaje natural de intersecciones, vehículos y peatones, adecuado por su naturaleza VLM y su despliegue local en CPU/GPU.
- Triaje y monitorización de incidentes: descripción automática de escenas anómalas en la vía pública, con el texto generado enviado a un sistema de alertas; encaja por la generación de lenguaje libre sobre vídeo.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, usando el modelo como capa de descripción sobre el pipeline de DLStreamer.
- Asistencia a operadores: preguntas y respuestas conversacionales sobre feeds de cámara en directo, aprovechando la capacidad de VQA del modelo base.
- Etiquetado y enriquecimiento de archivos de vídeo: generación de metadatos textuales para bibliotecas de grabaciones urbanas, ejecutable en AI PCs con OpenVINO.
- Prototipado de aplicaciones multimodales en el borde: servir como componente de referencia para validar pipelines OpenVINO GenAI en CPU, GPU o NPU antes de escalar a otro modelo.
- Demostraciones y pruebas de integración: el repositorio incluye vídeo de prueba y scripts listos para ejecutar, útil para validar el stack OpenVINO 2026 en hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser INT4 y un modelo de la gama "edge", se espera que quepa en iGPU y NPU de AI PCs, pero no se publican cifras.
- Hardware soportado oficialmente: CPU, GPU y NPU de Intel mediante OpenVINO GenAI; DLStreamer solo en CPU y GPU.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.); el foco es hardware Intel con soporte OpenVINO.
- Compatibilidad con GPU de consumo: probable en iGPU Intel y GPUs integradas; no confirmado para GPUs discretas de terceros.
- Despliegue: OpenVINO GenAI (`VLMPipeline`) e Intel DLStreamer; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Python 3.11+, FFmpeg, OpenVINO 2026.4.1 para el smoke test de NPU con DLStreamer; la imagen oficial de DLStreamer 2026.2.0 no superó esa prueba.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it INT4 (OpenVINO) | no disponible | no disponible | imagen-texto, vídeo | MIT | Hugging Face (open-edge-platform) |
| Gemma-4-E2B-it (base, Google) | no disponible | no disponible | imagen-texto | según model card de Google | Hugging Face (google) |
| OpenVINO/gemma-4-E2B-it-int4-ov | no disponible | no disponible | imagen-texto | no disponible en la información | Hugging Face (OpenVINO) |
| OpenVINO/gemma-4-E2B-it-int4-cw-ov (NPU) | no disponible | no disponible | imagen-texto | no disponible en la información | Hugging Face (OpenVINO) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de otros fabricantes para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: como VLM generativo, puede describir objetos o eventos inexistentes en la escena; en vigilancia esto es crítico y requiere validación humana.
- Sesgos: no documentados en la información disponible; cabe esperar los sesgos del dataset de entrenamiento del modelo base.
- Licencia: el artefacto se publica bajo MIT, pero conviene verificar los términos del modelo base de Google antes de uso comercial.
- Contexto y parámetros: sin datos públicos de longitud de contexto ni tamaño, lo que dificulta dimensionar despliegues.
- Dependencia de hardware: el artefacto está optimizado para OpenVINO e Intel; no es portable directamente a otros runtimes sin conversión.
- Madurez: repositorio con muy pocas descargas (38) y creado recientemente; el soporte NPU con DLStreamer solo pasó un smoke test con OpenVINO 2026.4.1.
- El tokenizer incluido puede requerir reconversión si el runtime es más antiguo, con riesgo de fallo del elemento `gvagenai`.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos agénticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/gemma-4-E2B-it-int4-ov-dls
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Artefacto CPU/GPU: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-ov
- Artefacto NPU: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-cw-ov
- Documentación OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
