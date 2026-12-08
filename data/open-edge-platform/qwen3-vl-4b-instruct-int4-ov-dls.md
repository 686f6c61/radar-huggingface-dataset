# open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls

## Resumen

Qwen3-VL-4B-Instruct INT4 (OpenVINO) es una distribucion pre-cuantizada y pre-exportada del modelo vision-lenguaje Qwen3-VL-4B-Instruct desarrollado por Alibaba, empaquetada por el equipo open-edge-platform de Intel para su ejecucion con OpenVINO GenAI y DLStreamer. El artefacto incluye los pesos en formato OpenVINO IR con cuantizacion INT4, lo que elimina la necesidad de exportar o cuantizar localmente y permite desplegar el modelo directamente sobre CPU, GPU y NPU de Intel.

El caso de uso principal documentado es la descripcion automatica de video en entornos de ciudad inteligente: dado un flujo de camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos describiendo vehiculos, peatones y flujo de trafico. Se trata de una arquitectura vision-first ajustada para grounding visual denso, seguimiento de instrucciones y chat conversacional, sobre una base de 4.000 millones de parametros.

La relevancia actual radica en que ofrece capacidades de vision-lenguaje de ultima generacion en un paquete optimizado para hardware de borde y servidores Intel, con dos variantes: una para CPU/GPU (artefacto por defecto) y otra optimizada para NPU con cuantizacion de grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (vision-first), basada en Qwen3-VL-4B-Instruct |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos); variante NPU con cuantizacion de grupo (int4-gq) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado); no requiere exportacion local |
| Motor de inferencia | OpenVINO GenAI; DLStreamer (solo CPU/GPU) |
| Hardware soportado | OpenVINO GenAI: GPU, CPU, NPU; DLStreamer: GPU, CPU |
| Tarea | image-text-to-text; descripcion de video en texto libre |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-VL-4B-Instruct, es un transformer vision-lenguaje de Alibaba disenado con una arquitectura vision-first y ajustado especificamente para grounding visual denso, seguimiento de instrucciones y chat conversacional. El artefacto distribuido aqui no reentrena el modelo: parte de la build pre-cuantizada OpenVINO/Qwen3-VL-4B-Instruct-int4-ov (para CPU/GPU) y OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov (optimizada para NPU), ambas exportadas a OpenVINO IR sin necesidad de conversion local.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este empaquetado es la cuantizacion INT4 con compresion de pesos y la doble variante (CPU/GPU y NPU con cuantizacion de grupo), que permite ejecutar un VLM de 4B en hardware Intel de borde sin reexportar el modelo.

## Capacidades

- Generacion de descripciones de video en texto libre a partir de un prompt en lenguaje natural.
- Comprension de imagenes y video (image-text-to-text, video-description).
- Grounding visual denso: identificacion de vehiculos, peatones, flujo de trafico y actividad en escenas urbanas.
- Seguimiento de instrucciones y chat conversacional multimodal.
- Generacion de subtitulos continuos superpuestos sobre fotogramas de video (en el sample de DLStreamer).
- Procesamiento por stride de fotogramas configurable (por ejemplo, FRAME_STRIDE = 15) para controlar la carga computacional.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo procesa el flujo de una camara de trafico urbana y genera descripciones en lenguaje natural de intersecciones y trafico en tiempo real, aprovechando su arquitectura vision-first y su despliegue optimizado en GPU/CPU Intel.
- Triaje y monitorizacion de incidentes: ante escenas callejeras anomalas, el modelo produce descripciones automaticas que permiten a los operadores priorizar la revision, al ejecutarse sobre OpenVINO GenAI con latencia adecuada para flujos continuos.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, generando texto estructurado a partir del video con prompts especificos.
- Asistencia a operadores:问答 visual conversacional sobre feeds de camara en directo, donde el operador formula preguntas en lenguaje natural y el modelo responde describiendo lo observado.
- Despliegue en hardware de borde: gracias a la cuantizacion INT4 y a la variante NPU, el modelo puede ejecutarse en dispositivos Intel sin GPU dedicada, habilitando analitica de video en el propio nodo de captura.
- Integracion en pipelines de video con DLStreamer: el sample de DLStreamer procesa el mismo video de calle y superpone subtitulos sobre los fotogramas, lo que permite encadenar el VLM con etapas de vision clasicas en CPU/GPU.
- Prototipado rapido de aplicaciones VLM: al ser un artefacto pre-exportado y pre-cuantizado, se puede cargar directamente con openvino_genai.VLMPipeline sin pasos de conversion, acelerando la validacion de ideas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de 4B en INT4, la huella de pesos ronda los 2-3 GB, aunque la memoria adicional para activaciones y cache KV no se especifica.
- GPU recomendadas: no se listan modelos concretos; el artefacto soporta GPU Intel via OpenVINO GenAI y DLStreamer.
- Soporte en NPU: existe una variante especifica (int4-gq) para NPU con OpenVINO GenAI; el sample de DLStreamer no soporta NPU (solo CPU/GPU).
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; el soporte declarado es CPU, GPU y NPU de Intel.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline) y DLStreamer; requiere Python 3.11+ y FFmpeg para transcodificar el video de ejemplo.
- Latencia y throughput: no disponibles; el sample usa max_new_tokens = 40 y FRAME_STRIDE = 15, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct INT4 (OpenVINO) | 4B | no disponible | MIT | OpenVINO IR (INT4), OpenVINO GenAI / DLStreamer |
| Qwen3-VL-4B-Instruct (original, Alibaba) | 4B | no disponible | no disponible en la informacion | PyTorch / Transformers |
| OpenVINO/Qwen3-VL-4B-Instruct-int4-ov | 4B | no disponible | no disponible en la informacion | OpenVINO IR (INT4) para CPU/GPU |
| OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov | 4B | no disponible | no disponible en la informacion | OpenVINO IR (INT4 con cuantizacion de grupo) para NPU |

## Limitaciones y advertencias

- Idiomas: el modelo declara soporte unicamente para ingles; las descripciones y prompts en otros idiomas pueden degradarse.
- Sesgos: no se documentan sesgos especificos, pero al tratarse de un modelo entrenado sobre datos web y de vigilancia urbana, puede reflejar sesgos presentes en dichos datos.
- Riesgo de alucinacion: como todo VLM generativo, puede describir objetos o eventos no presentes en la escena; en contextos de vigilancia o triaje de incidentes esto requiere validacion humana.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3-VL-4B-Instruct y de los artefactos OpenVINO de origen.
- Dependencia de hardware Intel: el artefacto esta optimizado para OpenVINO y hardware Intel; no es directamente portable a otras pilas de inferencia sin conversion.
- Soporte NPU limitado en DLStreamer: la variante NPU solo funciona con OpenVINO GenAI; el sample de DLStreamer es exclusivamente CPU/GPU, y el smoke test NPU no paso con la imagen oficial DLStreamer 2026.2.0.
- Contexto: no se especifica la longitud de ventana de contexto, lo que impide planificar conversaciones o videos de larga duracion.
- Madurez: el repositorio tiene muy pocas descargas (51) y ningun like, lo que sugiere una adopcion temprana y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Artefacto INT4 para CPU/GPU: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-ov
- Artefacto INT4 con cuantizacion de grupo para NPU: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
