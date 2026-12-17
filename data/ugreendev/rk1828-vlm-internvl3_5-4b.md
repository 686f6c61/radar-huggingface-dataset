# UGREENDEV/RK1828-VLM-InternVL3_5-4B

## Resumen

RK1828-VLM-InternVL3_5-4B es una conversión cuantizada del modelo de visión-lenguaje InternVL3_5-4B de OpenGVLab, publicada por UGREENDEV para su ejecución en el acelerador NPU Rockchip RK1828 mediante el formato RKNN (runtime v1.1.0). El repositorio distribuye pesos en formato GGUF/RKNN con cuantización w4a16 tanto para el codificador de visión como para el LLM, con una resolución de entrada de 448x448 y una longitud de contexto de 10.752 tokens.

El modelo resuelve la necesidad de desplegar un VLM de 4.000 millones de parámetros en hardware embebido con NPU, algo que no es posible con los pesos originales en fp16/bf16. La conversión mantiene la licencia Apache 2.0 del modelo base y se acompaña de manifiestos de configuración, sumas SHA-256 y documentación de despliegue.

Es relevante ahora porque los VLM cuantizados para NPUs de bajo consumo permiten llevar tareas de imagen-texto (OCR, descripción de escenas, inspección visual) a dispositivos de borde sin GPU dedicada, un nicho en crecimiento para robótica, electrónica de consumo y cámaras inteligentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM derivado de InternVL3_5-4B (codificador de visión + LLM transformer); detalles internos no disponibles en la model card |
| Parámetros totales | 4B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 10.752 tokens (LLM) |
| Tipos de cuantización | w4a16 (visión y LLM); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base; aplican además los términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | GGUF / RKNN (tags: gguf, rknn) |
| Resolución de visión | 448x448 |
| Cores NPU | 8 (visión) + 8 (LLM) |
| Runtime RKNN | v1.1.0 |
| Chip soportado | RK1828 |
| Tamaño del repo | 3,5 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del VLM OpenGVLab/InternVL3_5-4B, que combina un codificador de visión con un modelo de lenguaje transformer para tareas image-text-to-text. La model card de esta conversión no detalla la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información pertenece a la documentación del modelo original.

La innovación técnica de esta publicación es la conversión a RKNN con cuantización w4a16 en ambas ramas (visión y LLM), pensada para ejecutar en el NPU RK1828 con 8 cores asignados por rama, resolución de visión fija de 448x448 y KVCache en fp16. El repositorio incluye un directorio de configuración (`InternVL3_5-4B-448x448-w4a16-8-10752`) con `config.json`, manifiesto de ficheros y `SHA256SUMS` para verificación de integridad.

## Capacidades

- Generación de texto a partir de imágenes (image-text-to-text): descripción de escenas, respuesta a preguntas visuales y OCR.
- Razonamiento multimodal básico sobre la imagen de entrada a resolución 448x448.
- Conversación multi-turno con ventana de contexto de 10.752 tokens.
- Despliegue en NPU RK1828 mediante RKNN Runtime v1.1.0.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Inspección visual en dispositivos de borde: ejecutar el VLM en un RK1828 para clasificar o describir imágenes de cámaras industriales sin enviar datos a la nube, aprovechando la cuantización w4a16 y los 8 cores NPU.
- OCR embebido en electrónica de consumo: extraer texto de documentos o etiquetas a 448x448 en dispositivos con NPU Rockchip, con un contexto de 10.752 tokens suficiente para transcribir páginas completas.
- Asistente visual para robótica: integrar el modelo en un robot con RK1828 para interpretar la escena y responder preguntas de navegación o manipulación en tiempo real.
- Moderación de contenido visual en cámaras inteligentes: analizar fotogramas y generar descripciones o etiquetas en el propio dispositivo, reduciendo el ancho de banda y la latencia frente a soluciones en cloud.
- Accesibilidad en dispositivos portátiles: describir imágenes capturadas por la cámara de un dispositivo de bajo consumo para usuarios con discapacidad visual, con inferencia local.
- Automatización documental en kioscos o terminales: responder preguntas sobre formularios o recibos escaneados usando la ventana de contexto de 10.752 tokens para incluir instrucciones y transcripciones.
- Prototipado de pipelines VLM en hardware Rockchip: validar flujos image-text-to-text antes de portar a producción, verificando los pesos con `SHA256SUMS` y el runtime con `rknn-smi -v`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (NPU Rockchip). No se indica soporte para GPU, CPU o otros aceleradores.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; comprobar la versión en el dispositivo con `rknn-smi -v`.
- Cores NPU: 8 para visión y 8 para LLM.
- Memoria: el repositorio ocupa 3,5 GB; el consumo en ejecución con cuantización w4a16 y KVCache fp16 no está detallado en la model card.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPU RK1828.
- Compatibilidad con GPU de consumo: no disponible (los pesos RKNN no son ejecutables en CUDA).
- Opciones de despliegue: RKNN Runtime v1.1.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK1828-VLM-InternVL3_5-4B (este) | 4B | 10.752 tokens | GGUF / RKNN (w4a16) | Apache 2.0 | NPU RK1828 |
| OpenGVLab/InternVL3_5-4B | 4B | no disponible | safetensors (modelo original) | Apache 2.0 | GPU / CPU |
| Otros VLM de ~4B (p. ej. Qwen2.5-VL-3B, Llama-3.2-11B-Vision) | 3B-11B | variable | safetensors / GGUF | variable | GPU / CPU |

La comparativa se limita a la información disponible: el modelo original de OpenGVLab sirve como referencia de precisión, mientras que esta conversión prioriza despliegue en NPU RK1828 con cuantización w4a16. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo funciona en el chip RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a GPU o CPU sin reconversión.
- La resolución de visión está fijada en 448x448, lo que limita la lectura de texto pequeño o detalles finos.
- La cuantización w4a16 introduce pérdida de precisión frente al modelo base en fp16/bf16; no se han publicado evaluaciones de esa degradación.
- Los ficheros de un directorio de configuración deben usarse conjuntamente; mezclar versiones puede provocar fallos.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes del despliegue.
- La licencia Apache 2.0 del modelo base se complementa con los términos de RKNN Toolkit y RKNN Runtime; revisar `LICENSE` y `Notice` antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la model card; son heredados del modelo base InternVL3_5-4B.
- Idiomas soportados no especificados; no asumir cobertura multilingüe sin validación.
- No se documentan capacidades de tool calling, agentes ni modo thinking.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK1828-VLM-InternVL3_5-4B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-4B
- Documentación de configuración en el repo: `InternVL3_5-4B-448x448-w4a16-8-10752/README.md` y `README_CN.md`
- Licencia y avisos: `LICENSE` y `Notice` en la raíz del repositorio
