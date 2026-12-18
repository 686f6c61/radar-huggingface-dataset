# zelusmeetai/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated-Q4_0-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated-Q4_0-GGUF es una cuantización en formato GGUF Q4_0 del modelo Austriani/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated, publicada por el usuario zelusmeetai. El modelo base es un destilado de la familia MiMo-V2.6 sobre arquitectura Qwen de 9B parámetros (8.953.803.264 pesos segun los metadatos del Hub), y esta variante concreta aplica una cuantización pura Q4_0 generada con `llama-quantize` de llama.cpp (release b13368).

La relevancia de esta ficha radica en que el autor justifica la cuantización pura Q4_0 porque el backend Qualcomm Hexagon (NPU) de llama.cpp y su autotest de GPU requieren bloques de pesos en Q4_0, mientras que los GGUF publicados previamente mezclaban otros tipos de cuantización. El resultado es un archivo único de 5.051.136.512 bytes (aproximadamente 5,1 GB) pensado para despliegue on-device y ejecución en llama.cpp.

El modelo se distribuye bajo licencia Apache-2.0 y se etiqueta como conversacional y compatible con endpoints. No se dispone de información sobre idiomas soportados, pipeline ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen de 9B; arquitectura exacta no documentada) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated-Q4_0.gguf`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base. El nombre indica que se trata de un destilado de MiMo-V2.6 sobre una base Qwen de 9B parámetros, con un sufijo "ARA-Abliterated" que sugiere un proceso de abliteración (eliminación de direcciones de rechazo) aplicado por el autor del modelo base, Austriani. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta ficha concreta es la cuantización pura Q4_0: el autor parte del archivo `MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated.i1-Q4_0.gguf` de mradermacher (commit `711e3695d531b808b729ba846ca2ef651ed740a5`) y ejecuta `llama-quantize --allow-requantize --pure` con el release b13368 de llama.cpp para forzar que todos los bloques cuantizables queden en Q4_0. Esto responde a la necesidad del backend Qualcomm Hexagon (NPU) y del autotest de GPU de llama.cpp, que requieren bloques Q4_0 homogéneos.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecución on-device mediante llama.cpp (etiqueta `on-device`).
- Cuantización con matriz de importancia (etiqueta `imatrix` en los tags del Hub).
- No se documentan capacidades específicas de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue en NPU Qualcomm Hexagon: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este archivo permite ejecutar el modelo en dispositivos con NPU Snapdragon sin conversiones adicionales.
- Inferencia on-device en equipos de consumo: con 5,1 GB de archivo, el modelo cabe en GPUs consumer con 6-8 GB de VRAM y en CPUs con suficiente RAM, lo que facilita asistentes locales sin conexión.
- Autotest de GPU en llama.cpp: el autor indica que su autotest de GPU necesita bloques Q4_0, de modo que este GGUF sirve como referencia para validar kernels y backends.
- Chat conversacional local: la etiqueta `conversational` y el sufijo "Abliterated" apuntan a un uso de asistente conversacional con menor tendencia al rechazo, adecuado para prototipos de atención al usuario en local.
- Integración en pipelines de llama.cpp: al ser un GGUF estándar generado con `llama-quantize`, se puede cargar directamente con `llama-cli`, `llama-server` o bindings de llama.cpp sin pasos intermedios.
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia Q4_0 puro frente a los GGUF mixtos publicados por mradermacher, útil para medir el impacto de la homogeneidad de cuantización en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,1 GB solo para los pesos en Q4_0; con overhead de contexto y KV cache, se recomienda un mínimo de 6-8 GB de VRAM o RAM.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, encaja en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en A100/H100 si se busca throughput, aunque el modelo está orientado a on-device.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), backend Qualcomm Hexagon NPU, y cualquier runtime compatible con GGUF (por ejemplo, Ollama o servidores basados en llama.cpp). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated-Q4_0-GGUF | 8.953.803.264 | no disponible | GGUF Q4_0 puro | Apache-2.0 | Cuantización pura Q4_0 para NPU Hexagon y autotest GPU |
| mradermacher/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated-i1-GGUF | no disponible | no disponible | GGUF (i1, mixto) | Apache-2.0 (segun fuente) | Origen de la cuantización; mezcla tipos de cuantización |
| Austriani/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated | ~9B | no disponible | safetensors (presumible) | Apache-2.0 (segun fuente) | Modelo base sin cuantizar |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El sufijo "Abliterated" indica que el modelo base ha sido sometido a un proceso de abliteración; esto puede reducir los rechazos de seguridad y aumentar la probabilidad de respuestas inapropiadas o dañinas en producción.
- Riesgo de alucinación: no se documenta ninguna evaluación de fidelidad factual; al ser un modelo destilado y cuantizado a 4 bits, la precisión puede degradarse respecto al modelo original.
- La cuantización Q4_0 es agresiva y puede provocar pérdida de calidad frente a Q5_K_M, Q6_K o Q8_0, especialmente en tareas de razonamiento y código.
- No se documentan idiomas soportados; no se puede asumir un buen rendimiento multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Austriani/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated y de los pesos originales de MiMo-V2.6 y Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-18); no hay evidencia de validación comunitaria.
- No se especifica la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- El modelo está pensado para on-device; no se documenta su comportamiento bajo cargas de servidor de alta concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated-Q4_0-GGUF
- Modelo base: https://huggingface.co/Austriani/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated
- Cuantización de origen (mradermacher): https://huggingface.co/mradermacher/MiMo-V2.6-Distill-Qwen-9B-ARA-Abliterated-i1-GGUF
- llama.cpp (herramienta de cuantización): https://github.com/ggml-org/llama.cpp
