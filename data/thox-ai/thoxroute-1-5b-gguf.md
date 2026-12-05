# Thox-ai/ThoxRoute-1.5B-GGUF

## Resumen

ThoxRoute-1.5B-GGUF es la versión cuantizada en formato GGUF del modelo ThoxRoute-1.5B, un enrutador de intenciones y preferencias desarrollado por THOX.ai. No se trata de un asistente conversacional general, sino de un clasificador especializado que decide a qué modelo, herramienta o ruta debe derivarse una petición dentro de la pila THOX (MeshStack, ThoxOS). El modelo base cuenta con 1.543.714.304 parámetros y esta build concreta se distribuye en cuantización Q4_K_M con un tamaño de fichero de 986.047.936 bytes (aproximadamente 0,92-0,99 GB).

La relevancia del modelo reside en su enfoque local-first y on-device: está pensado para ejecutarse en dispositivos de borde con un mínimo de 4 GB de RAM, incluyendo el hardware propio de THOX (ThoxAir, ThoxMini, ThoxClip, ThoxUltra, ThoxKey). Al ser un enrutador de 1.5B parámetros en GGUF, permite tomar decisiones de routing sin depender de la nube, lo que encaja en arquitecturas de agentes y sistemas multi-modelo donde la latencia y la privacidad son críticas.

El modelo se publica bajo licencia Apache-2.0, está etiquetado únicamente para inglés y su model card advierte explícitamente de que no está alineado para seguridad ni debe exponerse directamente al público sin las salvaguardas de THOX. La información técnica disponible sobre arquitectura interna, datos de entrenamiento y evaluación es muy limitada: la propia model card indica que no se publica ningún resultado de evaluación GATE49 para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ThoxRoute-1.5B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única build publicada en este repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero thoxroute-1.5b-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base ThoxRoute-1.5B (si es un transformer denso, híbrido u otra variante). Se describe como un fine-tune de THOX sobre el modelo Thox-ai/ThoxRoute-1.5B, orientado a routing de intenciones y preferencias, y esta build se ha fusionado y cuantizado a Q4_K_M para su ejecución con llama.cpp, Ollama y LM Studio. El repositorio declara explícitamente que no se reclama ningún entrenamiento adicional más allá de lo descrito en la tarjeta del modelo base.

En cuanto a datos de entrenamiento, la model card remite al repositorio principal para el corpus y el procedimiento, y no aporta cifras de tokens, composición del dataset ni si hubo RLHF o DPO. La única indicación relevante es que los datos son mayoritariamente en inglés, lo que explica el soporte lingüístico limitado. La innovación destacable no está en la arquitectura sino en el propósito: un modelo pequeño especializado en clasificación de rutas que puede ejecutarse en dispositivos de 4 GB de RAM, con plantilla de chat basada en tokens estilo ChatML (`<|im_start|>` / `<|im_end|>`).

## Capacidades

- Routing de intenciones y preferencias: selecciona la ruta, modelo o herramienta adecuada para una petición dentro de la pila THOX.
- Clasificación de texto orientada a decisiones de enrutamiento (etiqueta "classifier" en los tags del repo).
- Ejecución on-device y en el borde: diseñado para dispositivos con al menos 4 GB de RAM.
- Integración con llama.cpp, Ollama y LM Studio mediante formato GGUF.
- Compatibilidad con endpoints (tag "endpoints_compatible") y uso conversacional básico vía plantilla de chat.
- Soporte multilingüe limitado: solo inglés declarado; el rendimiento en otros idiomas es inferior según la propia model card.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Enrutamiento local en asistentes de borde: el modelo decide, dentro de un dispositivo THOX, si una consulta debe ir a un modelo mayor, a una herramienta local o a un servicio remoto, sin enviar la petición a la nube.
- Puerta de enlace en arquitecturas multi-modelo: actúa como clasificador previo en un router de LLM que distribuye peticiones entre distintos modelos según intención y preferencia del usuario.
- Selección de herramientas en pipelines de agentes: dado un prompt, determina qué función o skill debe invocarse antes de ejecutar la lógica de negocio.
- Filtrado y priorización de consultas en atención al cliente: clasifica la intención del usuario para dirigirla al flujo o al agente adecuado, con la ventaja de ejecutarse en local y con bajo coste.
- Despliegue en hardware de recursos limitados: al ocupar menos de 1 GB en Q4_K_M, cabe en dispositivos con 4 GB de RAM y permite routing sin GPU dedicada.
- Prototipado rápido con Ollama o llama.cpp: sirve para validar lógicas de enrutamiento en local antes de integrarlas en producción con las salvaguardas de THOX.
- Sistemas con requisitos de privacidad: al no requerir conexión externa para la decisión de routing, reduce la exposición de datos sensibles en la fase de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún resultado de evaluación GATE49 para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q4_K_M ocupa 986.047.936 bytes (aproximadamente 0,92 GB); la model card lo dimensiona para dispositivos con al menos 4 GB de RAM.
- GPU recomendadas: no se especifican GPU concretas; el modelo está orientado a ejecución on-device y CPU, no a aceleradores de datacenter.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB de pesos), aunque no se documentan requisitos de VRAM específicos.
- Encaje en hardware THOX (calculado por tamaño de fichero, no medido): ThoxAir 4 GB (presupuesto 2 GB) — cabe; ThoxMini 12 GB y ThoxClip 12 GB (presupuesto 7 GB) — cabe; ThoxUltra 16 GB (presupuesto 10 GB) — cabe; ThoxKey — host con 4 GB+ de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/Thox-ai/ThoxRoute-1.5B-GGUF:Q4_K_M`) y LM Studio; también disponible en la librería de Ollama como `thox-ai/thoxroute`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (enrutadores o clasificadores de intención de ~1.5B parámetros) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un enrutador, no un respondedor: selecciona rutas; la calidad de la respuesta final depende del modelo al que se derive.
- La cuantización a Q4_K_M puede alterar decisiones de routing en los casos límite.
- El comportamiento y los sesgos reflejan los datos de entrenamiento, mayoritariamente en inglés; la calidad en otros idiomas es inferior.
- No está alineado para seguridad ni para exposición pública directa; debe desplegarse detrás de las salvaguardas de THOX en cualquier ruta pública.
- Fuera de alcance: decisiones médicas, legales, financieras, de seguridad crítica u otras de alto riesgo sin revisión humana; control no supervisado de dispositivos físicos sin paso de confirmación.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el texto de la licencia para los términos aplicables a las adiciones de THOX.
- No se publican resultados de evaluación ni detalles de arquitectura, contexto o datos de entrenamiento, lo que limita la evaluación técnica previa a producción.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Thox-ai/ThoxRoute-1.5B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxRoute-1.5B
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos THOX: https://www.thox.ai/models
- Programa para desarrolladores ThoxDevs: https://www.thox.ai/developers
- Sitio de THOX: https://www.thox.ai
