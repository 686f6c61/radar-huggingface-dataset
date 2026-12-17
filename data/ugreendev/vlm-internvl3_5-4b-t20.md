# UGREENDEV/VLM-InternVL3_5-4B-T20

## Resumen

VLM-InternVL3_5-4B-T20 es una conversión cuantizada a RKNN del modelo multimodal OpenGVLab/InternVL3_5-4B, publicada por UGREENDEV. El objetivo no es ofrecer una versión genérica del modelo, sino un artefacto listo para ejecutarse en el acelerador NPU RK1828 de Rockchip, con pesos cuantizados en formato w4a16 (4 bits de peso, 16 bits de activación) tanto para la torre de visión como para el LLM.

El modelo resuelve el problema de desplegar un VLM de 4B parámetros en hardware embebido con NPU, donde no se puede usar directamente un checkpoint en safetensors ni vLLM. La conversión fija la resolución de entrada de visión en 448x448, usa 8 núcleos NPU para visión y 8 para el LLM, y limita la longitud de contexto del LLM a 10.752 tokens con KVCache en fp16.

Es relevante porque muestra el patrón de publicación de modelos para edge AI: un repositorio que no contiene pesos estándar de Hugging Face, sino un directorio de configuración específico para el runtime RKNN v1.1.0, con manifiesto `config.json`, sumas SHA-256 y requisitos de versión de driver. El repo ocupa 3,5 GB, coherente con un modelo de 4B en 4 bits más la torre de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM derivado de InternVL3_5-4B (torre de visión + LLM transformer); detalles internos de la arquitectura base no disponibles en la información proporcionada |
| Parametros totales | 4B (según el nombre del modelo base; desglose visión/LLM no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 10.752 tokens (LLM, KVCache en fp16) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) en visión y LLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo fuente); se aplican además los términos de licencia de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); no se distribuyen safetensors ni GGUF en este repo, aunque el tag `gguf` aparece en los metadatos |

Especificaciones adicionales del despliegue:

| Parametro | Valor |
|---|---|
| Chip soportado | RK1828 (único) |
| Resolución de visión | 448x448 |
| Núcleos NPU | 8 (visión) + 8 (LLM) |
| Versión de runtime RKNN | v1.1.0 |
| Directorio de configuración | `InternVL3_5-4B-448x448-w4a16-8-10752` |
| Verificación de integridad | `SHA256SUMS` en el directorio de configuración |
| Tamaño del repo | 3,5 GB |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada del checkpoint OpenGVLab/InternVL3_5-4B. La model card de este repositorio no describe la arquitectura interna del modelo base (número de capas, dimensión oculta, tipo de atención, mecanismo de fusión visión-lenguaje) ni los datos de entrenamiento, el número de tokens vistos o si hubo fases de RLHF o DPO. Toda esa información corresponde al modelo fuente y no se reproduce aquí.

Lo que sí documenta esta ficha es el proceso de conversión: los pesos se han transformado a formato RKNN para el chip RK1828, con cuantización w4a16 en ambas torres y una resolución de visión fijada en 448x448. La configuración concreta se identifica como `InternVL3_5-4B-448x448-w4a16-8-10752`, donde los sufijos indican resolución, esquema de cuantización, número de núcleos NPU y longitud de contexto. El KVCache del LLM se mantiene en fp16, lo que sugiere que la cuantización se aplica a pesos y activaciones de las capas, no a la caché de atención.

No se mencionan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícito en la información disponible.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`), es decir, descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Conversación multi-turno, según el tag `conversational`.
- Razonamiento visual básico y comprensión de escenas a resolución 448x448.
- Compatibilidad con endpoints estándar de inferencia (tag `endpoints_compatible`), lo que facilita integrarlo detrás de una API compatible con OpenAI.
- Capacidades de tool calling, function calling, agentes o razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.
- Capacidades de audio o modo de pensamiento explícito: no disponibles.

## Casos de uso

- Inspección visual en dispositivos embebidos: el modelo se ejecuta en la NPU RK1828 con cuantización w4a16, lo que permite clasificar o describir imágenes capturadas por una cámara local sin enviar datos a la nube. Es adecuado porque el artefacto está optimizado para ese chip y no requiere GPU.
- Asistente de accesibilidad en hardware de bajo consumo: descripción de escenas o lectura de documentos en un dispositivo portátil con RK1828, usando la ventana de 10.752 tokens para mantener el contexto de la conversación.
- Control de calidad industrial con visión: análisis de imágenes de producto a 448x448 para detectar defectos o verificar etiquetas, integrado en una línea de producción con NPU dedicada.
- Automatización de atención al cliente con soporte visual: el modelo puede recibir una captura o foto del usuario y responder en un diálogo multi-turno, aprovechando el tag `endpoints_compatible` para exponerlo como API.
- Extracción de información de documentos escaneados: preguntas y respuestas sobre formularios o recibos en un flujo local, con verificación de integridad de los pesos mediante `SHA256SUMS` antes del despliegue.
- Prototipado de aplicaciones VLM en edge: usar el repo como base para validar pipelines de imagen-a-texto en RK1828 antes de portar a otros chips o de escalar a un modelo mayor.
- Kioscos o terminales interactivos: diálogo multimodal en un dispositivo con NPU, con la ventana de contexto de 10,5k tokens suficiente para sesiones de atención al público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, DocVQA, MMMU ni de latencia o throughput en RK1828.

## Requisitos de hardware

- Hardware objetivo: chip RK1828 con NPU; no está pensado para GPU convencional.
- VRAM estimada: no aplica en el sentido de GPU; el modelo ocupa 3,5 GB en disco y se ejecuta en la NPU del RK1828 con cuantización w4a16.
- GPU recomendadas: no disponibles; el artefacto es específico de RKNN y no se distribuyen pesos en safetensors ni GGUF utilizables en GPU.
- Compatibilidad con GPU de consumo: no; el formato RKNN no es cargable por llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: runtime RKNN v1.1.0 con el driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar. Descarga mediante `hf download` o `snapshot_download` con la revisión `v1.1.0`.
- Latencia y throughput estimados: no disponibles.
- Requisito de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración y desplegar solo si todas las entradas devuelven `OK`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLM-InternVL3_5-4B-T20 (este) | 4B | 10.752 tokens | RKNN (w4a16) | Apache 2.0 | Solo RK1828, runtime v1.1.0 |
| OpenGVLab/InternVL3_5-4B | 4B | no disponible en esta ficha | safetensors (modelo fuente) | Apache 2.0 | GPU/CPU con frameworks estándar |
| Otros VLM de ~4B para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo fuente: este repositorio no añade capacidades nuevas, sino que restringe el despliegue a RK1828 y a una configuración fija (448x448, w4a16, 10.752 tokens). Frente al checkpoint original, se pierde portabilidad y se gana ejecución en NPU embebida. No se dispone de datos de rendimiento para comparar calidad de salida entre ambos.

## Limitaciones y advertencias

- El modelo solo funciona en el chip RK1828; no es portable a GPU, CPU genérica ni a otros aceleradores sin reconversión.
- Requiere el runtime RKNN v1.1.0 y el driver correspondiente; una versión distinta puede provocar fallos de carga. Comprobar con `rknn-smi -v`.
- La resolución de visión está fijada en 448x448; imágenes de mayor resolución se reescalan y pierden detalle fino.
- La cuantización w4a16 introduce pérdida de precisión frente al modelo fuente en fp16/bf16; no se han publicado evaluaciones de esa degradación.
- La ventana de contexto del LLM es de 10.752 tokens, inferior a la de muchos modelos de 4B en GPU; no apta para documentos muy largos.
- No se declaran idiomas soportados; el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación inherente a los VLM de 4B, especialmente en preguntas visuales ambiguas o texto pequeño en la imagen; no hay benchmarks publicados que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 para el modelo fuente, pero se aplican además los términos del RKNN Toolkit y del RKNN Runtime; revisar `LICENSE` y `Notice` antes de uso comercial.
- Los archivos del directorio de configuración deben usarse conjuntamente; mezclar versiones o configuraciones puede invalidar el despliegue.
- El tag `gguf` aparece en los metadatos, pero el repositorio no distribuye pesos GGUF; no debe asumirse compatibilidad con llama.cpp u Ollama.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/VLM-InternVL3_5-4B-T20
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-4B
- Directorio de configuración: `InternVL3_5-4B-448x448-w4a16-8-10752/` dentro del repositorio
- Documentación de configuración (inglés): `InternVL3_5-4B-448x448-w4a16-8-10752/README.md`
- Documentación de configuración (chino): `InternVL3_5-4B-448x448-w4a16-8-10752/README_CN.md`
- Licencia: `LICENSE` en la raíz del repositorio
- Aviso de atribución y requisitos de uso: `Notice` en la raíz del repositorio
- Sumas de verificación: `InternVL3_5-4B-448x448-w4a16-8-10752/SHA256SUMS`
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
