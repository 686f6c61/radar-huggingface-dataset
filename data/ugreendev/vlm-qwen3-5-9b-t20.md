# UGREENDEV/VLM-Qwen3.5-9B-T20

## Resumen

VLM-Qwen3.5-9B-T20 es una conversión y cuantización del modelo multimodal Qwen/Qwen3.5-9B, publicada por UGREENDEV para su despliegue en el chip NPU Rockchip RK1828. El repositorio no contiene los pesos originales en formato estándar (safetensors o GGUF), sino un paquete de configuración RKNN con pesos cuantizados a 4 bits (w4a16) para el modelo de lenguaje y fp16 para la torre de visión, junto con una caché KV cuantizada a int4.

El modelo resuelve la necesidad de ejecutar un VLM de 9.000 millones de parámetros en hardware de borde con NPU de bajo consumo, manteniendo una ventana de contexto de 57.344 tokens en dos segmentos de 56k. Su relevancia radica en que permite desplegar comprensión de imagen y generación de texto en placas RK1828 sin GPU dedicada, algo poco habitual en modelos de este tamaño.

La ficha se centra en el artefacto RKNN publicado; las características arquitectónicas y de entrenamiento del modelo base Qwen3.5-9B no están documentadas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (modelo base Qwen/Qwen3.5-9B; arquitectura interna no detallada en la información disponible) |
| Parámetros totales | 9.000 millones (según el nombre del modelo base Qwen3.5-9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 57.344 tokens (dos segmentos llm_seg0 y llm_seg1 de 56k cada uno) |
| Tipos de cuantización | Visión: fp16; LLM segmentos 0 y 1: w4a16; KVCache: int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), paquete de configuración con config.json y SHA256SUMS |
| Resolución de visión | 384x384 |
| Núcleos NPU | 8 por componente (visión, llm_seg0, llm_seg1) |
| Chip soportado | Rockchip RK1828 |
| Tamaño del repositorio | 8,0 GB |

## Arquitectura y entrenamiento

El artefacto publicado es una configuración de despliegue RKNN derivada del modelo base Qwen/Qwen3.5-9B, con relación de cuantización declarada en los metadatos. La configuración disponible es `Qwen3.5-9B-384x384-fp16-w4a16-8-57344-normal-kv-int4-2cards`, que combina una torre de visión en fp16 a resolución 384x384 con dos segmentos de lenguaje cuantizados a w4a16 (pesos de 4 bits con activaciones de 16 bits) y caché KV en int4. Cada componente se ejecuta sobre 8 núcleos NPU del RK1828.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas del modelo base. La cuantización w4a16 y la caché KV int4 son las principales técnicas aplicadas en esta conversión para reducir la huella de memoria y hacer viable el despliegue en NPU.

## Capacidades

- Comprensión de imagen y generación de texto (pipeline image-text-to-text).
- Diálogo multimodal conversacional, según la tarea declarada `multimodal-dialogue`.
- Generación de texto condicionada por imagen a resolución 384x384.
- Soporte de contexto largo: hasta 57.344 tokens repartidos en dos segmentos de 56k.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Tool calling, function calling, agentes, razonamiento multi-paso, matemáticas y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inspección visual en dispositivos de borde: el modelo permite clasificar y describir imágenes en placas RK1828 sin GPU, con la torre de visión en fp16 a 384x384, adecuado para cámaras industriales o domóticas con presupuesto de potencia reducido.
- Asistente conversacional multimodal embebido: con 57.344 tokens de contexto y caché KV int4, puede mantener diálogos largos con historial de imágenes en dispositivos con memoria limitada.
- Verificación de calidad en línea de producción: integrado en un pipeline de inspección, el modelo analiza capturas de 384x384 y genera informes textuales de defectos sobre el NPU.
- Accesibilidad en dispositivos de bajo coste: descripción de imágenes para usuarios con discapacidad visual en hardware de borde, aprovechando la cuantización w4a16 para reducir el consumo.
- Procesamiento de documentos escaneados: extracción de información de formularios o recibos en formato imagen-texto en un dispositivo local, sin enviar datos a la nube.
- Clasificación y etiquetado automático de imágenes en archivos locales: el modelo genera descripciones y etiquetas textuales para indexar grandes colecciones en un servidor con NPU RK1828.
- Prototipado de agentes multimodales en entornos sin GPU: la compatibilidad con endpoints permite exponer el modelo como servicio y conectarlo a orquestadores de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: Rockchip RK1828; el paquete RKNN no es ejecutable en GPU ni en CPU genérica.
- Runtime: RKNN Runtime v1.1.0 con el driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v`.
- Memoria: el repositorio ocupa 8,0 GB; la configuración usa visión fp16, LLM w4a16 y KVCache int4, lo que reduce la huella frente a un despliegue fp16 completo.
- Núcleos NPU: 8 por componente (visión, llm_seg0, llm_seg1), según la configuración publicada.
- GPU recomendadas: no aplica; el artefacto está orientado exclusivamente a NPU RK1828.
- Cabe en GPU de consumo: no, el formato RKNN no es compatible con CUDA.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VLM-Qwen3.5-9B-T20 | 9.000 M | 57.344 tokens | RKNN (w4a16, KV int4) | Apache 2.0 | NPU RK1828 |
| Qwen/Qwen3.5-9B (base) | 9.000 M | no disponible | safetensors (presumible) | Apache 2.0 | GPU/CPU |
| Otros VLM de borde en RKNN | no disponible | no disponible | RKNN | no disponible | RK1828 |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros VLM convertidos a RKNN para RK1828 en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona en el chip RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a GPU, CPU ni otros NPU.
- La cuantización w4a16 y la caché KV int4 pueden degradar la precisión respecto al modelo base en tareas de razonamiento o generación larga.
- La resolución de visión está fijada en 384x384, lo que limita la lectura de texto pequeño o detalles finos en imágenes.
- Los archivos de la configuración deben usarse conjuntamente; mezclar versiones o directorios puede provocar fallos.
- Se recomienda verificar la integridad con `sha256sum -c SHA256SUMS` antes del despliegue.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos en la información disponible.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el despliegue está condicionado por el soporte del runtime RKNN y del hardware RK1828.
- El número de descargas (276) y la ausencia de likes indican un artefacto poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/VLM-Qwen3.5-9B-T20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Configuración RKNN: https://huggingface.co/UGREENDEV/VLM-Qwen3.5-9B-T20/tree/main/Qwen3.5-9B-384x384-fp16-w4a16-8-57344-normal-kv-int4-2cards
