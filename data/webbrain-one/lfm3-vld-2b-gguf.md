# webbrain-one/lfm3-vld-2b-gguf

## Resumen

LFM3-VLD-2B GGUF es la exportación en formato GGUF del modelo webbrain-one/lfm3-vld-2b, un modelo multimodal de tipo image-text-to-text de aproximadamente 2.000 millones de parámetros construido sobre la arquitectura LFM3-VL de Liquid AI y adaptado por WebBrain para su producto de agente navegador de código abierto. El modelo combina una torre de visión con un backbone de decisión (d1-2B) y una cabeza generativa de lenguaje, y se distribuye con pesos separados para embeddings y head de salida (untied embeddings) en 288 tensores.

Su relevancia práctica radica en que puede ejecutarse en llama.cpp tanto como modelo conversacional multimodal (endpoint /v1/chat/completions) como en un modo de decisión multipasada (endpoint /v1/systemone), lo que lo orienta a tareas de automatización de navegador, comprensión de páginas y PDFs, y razonamiento de "sistema 1" rápido. Los pesos están cuantizados en BF16, Q8_0 y Q4_K_M, con un proyector de visión separado en F16, lo que permite desplegarlo en hardware de consumo.

La licencia es LFM1.0 (licencia propia de Liquid AI, marcada como "other" en Hugging Face), por lo que el uso comercial está sujeto a los términos de dicha licencia y no es equiparable a Apache 2.0 o MIT. El repositorio acumula 658 descargas y 7,7 GB de tamaño total, con última actualización en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (transformer multimodal con torre de visión y backbone de decisión d1-2B); exportación GGUF para llama.cpp |
| Parametros totales | 1.990.945.600 (~2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de llama-server con `-c 16384`); máximo oficial no disponible |
| Tipos de cuantizacion | BF16 (3,8 GB), Q8_0 (2,0 GB), Q4_K_M (1,2 GB); proyector de visión en F16 (362 MB) |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); 288 tensores con embeddings y head de salida separados (untied) |

## Arquitectura y entrenamiento

El modelo parte de la familia LFM3-VL de Liquid AI, una arquitectura multimodal que empareja un codificador de visión con un transformer de lenguaje. La variante VLD (VLDR) de WebBrain añade un backbone de decisión denominado d1-2B, sobre el que se restaura la cabeza generativa original de LFM3-VL-2B mediante embeddings no atados: `token_embd.weight` y `output.weight` se exportan por separado, lo que da lugar a 288 tensores en el GGUF. Esta separación es relevante porque el modelo base de decisión y la cabeza generativa no comparten matriz de embeddings.

La exportación incluye un proyector multimodal independiente (`mmproj-...-F16.gguf`) que traduce las características visuales al espacio del modelo de lenguaje, lo que permite alimentar imágenes junto con texto en llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en la información proporcionada. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de lo que implica la arquitectura LFM3 subyacente.

## Capacidades

- Generación de texto conversacional multimodal (image-text-to-text): acepta imágenes y texto como entrada y produce respuestas en lenguaje natural.
- Comprensión de imágenes: lectura de capturas de pantalla, páginas web renderizadas y documentos PDF con contenido visual, gracias al proyector de visión F16.
- Modo de decisión multipasada ("system-one"): endpoint específico `/v1/systemone` orientado a tomar decisiones secuenciales en tareas de agente.
- Automatización de navegador: pensado para el agente WebBrain, que interactúa con páginas y ejecuta tareas.
- Conversación multi-turno con contexto de hasta 16.384 tokens en la configuración de ejemplo.
- Ejecución local en llama.cpp, incluyendo hardware de consumo con cuantización Q4_K_M.
- Compatibilidad con endpoints tipo OpenAI (`/v1/chat/completions`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo "thinking" explícito: no disponible.

## Casos de uso

- Automatización de navegador web: el modelo actúa como cerebro de decisión del agente WebBrain, interpretando capturas de pantalla de la página y decidiendo la siguiente acción (clic, scroll, rellenado de formularios) en el endpoint `/v1/systemone`.
- Chat con páginas y PDFs: dado un documento renderizado o una captura, el modelo responde preguntas sobre su contenido combinando la torre de visión con el contexto textual de hasta 16K tokens.
- Asistente local de escritorio: al ejecutarse en llama.cpp con Q4_K_M (1,2 GB), puede integrarse en aplicaciones de escritorio o portátiles sin GPU dedicada de gama alta, manteniendo los datos en local.
- Extracción de información de documentos visuales: procesamiento de facturas, tickets o formularios escaneados para extraer campos estructurados mediante prompting multimodal.
- Agente de soporte en tareas repetitivas de oficina: lectura de pantallas de aplicaciones internas y generación de resúmenes o respuestas guiadas, aprovechando el bajo coste de inferencia de un modelo de 2B.
- Prototipado de pipelines multimodales: al ser GGUF y compatible con endpoints OpenAI, sirve para validar arquitecturas de agentes visión-lenguaje antes de escalar a modelos mayores.
- Despliegue en entornos con requisitos de privacidad: inferencia 100% local con llama-server, sin llamadas a APIs externas, adecuado para datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5-2,5 GB con Q4_K_M (1,2 GB de pesos más overhead de contexto y proyector), ~2,5-3,5 GB con Q8_0 (2,0 GB), y ~4,5-5,5 GB con BF16 (3,8 GB). El proyector de visión F16 añade ~362 MB en todos los casos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060); 6-8 GB para Q8_0 (RTX 3060, RTX 4060 Ti); 8 GB o más para BF16 (RTX 3070/4070, A10). Para despliegues en servidor, A100 o H100 no son necesarias por el tamaño del modelo, pero permiten mayor paralelismo y contexto.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, siendo Q4_K_M la opción más ligera para portátiles y equipos de gama baja.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`), y por extensión cualquier frontend compatible con GGUF (LM Studio, Ollama si soporta el proyector multimodal, interfaces tipo OpenAI). vLLM y TGI no se mencionan como soportados en la información disponible.
- Latencia y throughput estimados: no disponibles. El tamaño de 2B y la cuantización Q4_K_M sugieren decenas de tokens por segundo en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VLD-2B GGUF (este) | ~2B | 16K (config. ejemplo) | Imagen + texto | LFM1.0 | GGUF |
| LFM3-VL-2B (base Liquid AI) | ~2B | no disponible | Imagen + texto | LFM1.0 | safetensors |
| Qwen2-VL-2B | ~2B | 32K (oficial) | Imagen + texto | Apache 2.0 | safetensors, GGUF |
| SmolVLM-2B | ~2B | no disponible | Imagen + texto | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a datos de familia y licencia; no se dispone de resultados de benchmarks del modelo VLD que permitan comparar rendimiento real frente a Qwen2-VL-2B o SmolVLM-2B. La principal diferencia práctica es la licencia LFM1.0 frente a las licencias Apache 2.0 de las alternativas, lo que condiciona el uso comercial.

## Limitaciones y advertencias

- Licencia LFM1.0: no es una licencia permisiva estándar; el uso comercial requiere revisar los términos de Liquid AI y puede estar sujeto a restricciones (por ejemplo, umbrales de facturación o atribución).
- Modelo de 2B parámetros: capacidad de razonamiento y conocimiento limitadas frente a modelos de 7B o superiores; riesgo elevado de alucinación en preguntas factuales abiertas.
- Contexto efectivo de 16K tokens en la configuración documentada; textos o imágenes de alta resolución pueden consumir muchos tokens y reducir el espacio disponible.
- Idiomas soportados no documentados: no se garantiza un rendimiento uniforme en castellano u otras lenguas distintas del inglés.
- Orientado a decisión y automatización de navegador: su comportamiento fuera del pipeline WebBrain puede diferir del esperado en chat general.
- El modo "system-one" es específico de la implementación de WebBrain; su integración con otros servidores requiere adaptar el endpoint `/v1/systemone`.
- No se documentan sesgos, pero al ser un modelo derivado de LFM3 puede heredar sesgos de los datos de entrenamiento originales.
- La cuantización Q4_K_M introduce pérdida de precisión; para tareas de visión fina (OCR de baja calidad, detalles pequeños) se recomienda Q8_0 o BF16.
- No hay información sobre tool calling ni function calling, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webbrain-one/lfm3-vld-2b-gguf
- Modelo base (safetensors): https://huggingface.co/webbrain-one/lfm3-vld-2b
- Modelo base de decisión: https://huggingface.co/webbrain-one/lfm3-vl-2b-vldr
- WebBrain (agente de navegador): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
- llama.cpp: https://github.com/ggml-org/llama.cpp
