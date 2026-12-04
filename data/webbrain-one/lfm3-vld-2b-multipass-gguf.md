# webbrain-one/lfm3-vld-2b-multipass-gguf

## Resumen

LFM3-VLD-2B-Multipass GGUF es la exportación en formato GGUF del modelo multimodal `webbrain-one/lfm3-vld-2b`, un derivado de la familia Liquid Foundation Models (LFM3) de Liquid AI adaptado por WebBrain para funcionar como modelo de decisión "system-one" dentro de su agente de navegador open source. El modelo procesa entradas de imagen y texto y puede utilizarse tanto como chat multimodal convencional (`/v1/chat/completions`) como en modo multipass de decisión (`/v1/systemone`), un modo propietario del ecosistema WebBrain que emite decisiones estructuradas paso a paso.

Con 1.728.801.600 parámetros reales (etiquetado comercialmente como "2B"), el modelo está pensado para ejecutarse en local con `llama.cpp` y ofrece cuantizaciones BF16, Q8_0 y Q4_K_M, además de un proyector visual separado en F16. Su tamaño reducido y su formato GGUF lo hacen adecuado para despliegues en hardware de consumo, integrado en flujos de automatización de navegador y lectura de páginas o PDF.

La relevancia actual radica en la combinación de tres factores: la arquitectura LFM3 de Liquid AI, la capacidad multimodal imagen-texto y un modo de decisión multipass orientado a agentes. La licencia es `lfm1.0` (etiquetada como "other" en Hugging Face), lo que condiciona el uso comercial y conviene revisar antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid Foundation Model, familia de Liquid AI); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de `llama-server` usa `-c 16384` |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (y proyector visual F16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `webbrain-one/lfm3-vld-2b`, un derivado de la familia LFM3 de Liquid AI, según indican las etiquetas del repositorio (`liquid`, `lfm3`). La model card no detalla la arquitectura interna más allá de la pertenencia a dicha familia; no se especifica si emplea atención lineal, SSM híbrido u otra variante característica de LFM. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación destacable es el modo "multipass" o "system-one": el modelo puede invocarse a través de un endpoint específico (`/v1/systemone`) con el tipo de decisión `webbrain-vld`, orientado a producir decisiones estructuradas dentro de un agente de navegador. La parte multimodal se resuelve con un proyector visual separado (`mmproj-LFM3-VLD-2B-F16.gguf`, 362 MB), lo que permite cargar el modelo de lenguaje y el adaptador visual de forma independiente en `llama.cpp`.

## Capacidades

- Generación de texto conversacional en formato chat (`/v1/chat/completions`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), útil para leer páginas, capturas y PDF.
- Modo de decisión multipass (`/v1/systemone`) para agentes paso a paso.
- Integración con `llama.cpp` y `llama-server` (endpoints compatibles con OpenAI).
- Capacidad de ejecución local en hardware de consumo gracias a las cuantizaciones Q8_0 y Q4_K_M.
- Soporte multilingüe: no disponible (no documentado).
- Tool calling / function calling: no disponible (no documentado explícitamente).
- Capacidades de audio o thinking mode: no disponibles.

## Casos de uso

- Automatización de navegador: el modelo puede recibir capturas de pantalla o el DOM renderizado como imagen y emitir la siguiente acción del agente (clic, scroll, extracción), aprovechando el modo multipass de decisión.
- Lectura y resumen de páginas y PDF: con su pipeline imagen-texto, puede procesar documentos escaneados o capturas y devolver resúmenes o respuestas extractivas.
- Asistente de escritorio local: al caber en Q4_K_M en torno a 1,1 GB, se puede desplegar en un portátil con GPU modesta para tareas de chat y visión sin conexión.
- Clasificación y enrutado de decisiones en pipelines: el modo `systemone` permite usar el modelo como "cabeza de decisión" que elige la siguiente herramienta o paso en un flujo automatizado.
- Extracción de datos de interfaces: dado un screenshot de un formulario o panel, el modelo puede identificar campos y valores para rellenar o validar.
- Prototipado rápido de agentes multimodales: gracias a la compatibilidad con la API de `llama-server`, se puede integrar en frameworks que esperan endpoints tipo OpenAI sin reescribir el cliente.
- Verificación visual en CI: comparar capturas de UI tras un despliegue y describir diferencias en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en Q4_K_M (pesos de 1,1 GB más overhead), en torno a 2 GB en Q8_0 (1,8 GB de pesos) y unos 3,8-4,5 GB en BF16 (3,3 GB de pesos). Hay que sumar el proyector visual F16 (362 MB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando Q4_K_M o Q8_0.
- Opciones de despliegue: `llama.cpp` (`llama-server`), y por extensión cualquier frontend compatible con la API de llama.cpp (Ollama, LM Studio, etc.). vLLM y TGI no están documentados para este GGUF.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `-ngl 99 -c 16384`, es decir, descarga completa en GPU con contexto de 16k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VLD-2B-Multipass (este) | ~1,73 B | no disponible (ejemplo 16k) | Sí (imagen-texto) | lfm1.0 | GGUF |
| Qwen2-VL-2B | ~2 B | 32k (documentado por el autor) | Sí | Apache 2.0 (según versión) | safetensors, GGUF |
| SmolVLM-2B | ~2 B | no disponible | Sí | Apache 2.0 | safetensors, GGUF |
| Moondream2 | ~1,9 B | no disponible | Sí | Apache 2.0 | safetensors, GGUF |

Nota: los datos de los modelos comparables provienen de conocimiento general y pueden variar según la versión; conviene verificarlos en sus respectivas model cards. La comparativa se ofrece como orientación de categoría (modelos multimodales pequeños ejecutables en local).

## Limitaciones y advertencias

- Licencia `lfm1.0` (etiquetada como "other"): es necesario revisar los términos exactos antes de uso comercial; no se garantiza permiso de explotación comercial sin consulta.
- El modo multipass (`/v1/systemone`) es específico del ecosistema WebBrain y requiere configuración adicional (`lfm3.decision.type = "webbrain-vld"`); no es un endpoint estándar de llama.cpp.
- No se documentan idiomas soportados; el rendimiento fuera del inglés es incierto.
- No se documentan datos de entrenamiento, sesgos ni evaluaciones de alucinación; se debe asumir riesgo de alucinación típico de modelos de este tamaño.
- El contexto máximo real no está especificado; el ejemplo usa 16k, pero podría no ser el límite del modelo.
- El nombre comercial "2B" no coincide con el recuento real de parámetros (1,73 B), lo que puede confundir en estimaciones de VRAM y rendimiento.
- No hay benchmarks publicados que permitan validar calidad frente a alternativas.
- El repositorio tiene pocas descargas (913) y likes (4), lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/lfm3-vld-2b-multipass-gguf
- Modelo base: https://huggingface.co/webbrain-one/lfm3-vld-2b
- WebBrain (sitio del proyecto): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
- Liquid AI (familia LFM): https://www.liquid.ai/
