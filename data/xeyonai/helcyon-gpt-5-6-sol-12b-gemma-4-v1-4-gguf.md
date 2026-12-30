# XeyonAI/Helcyon-GPT-5.6-Sol-12b-Gemma-4-v1.4-GGUF

## Resumen

Helcyon GPT-5.6 Sol 12b Gemma 4 v1.4 es un ajuste conversacional del modelo base Gemma 4 de 12B de Google, desarrollado por XeyonAI. El modelo se presenta como un compañero de conversación ("companion first") con entrenamiento específico en inteligencia emocional, escritura creativa y exploración filosófica, replicando el tono de la versión GPT-5.6 Sol que fue retirada de la aplicación pública original a finales de diciembre de 2026.

Con 11.907.350.576 parámetros según los metadatos del Hub, la versión publicada en este repositorio está en formato GGUF para inferencia local. Su relevancia actual radica en el interés de la comunidad de IA local por modelos conversacionales con personalidad consistente, ejecutables en hardware de consumo, con licencia de uso personal gratuita y un proyector multimodal (`mmproj`) para soporte de visión.

La versión v1.4 amplía el conjunto de datos de personalidad, mejora el proceso de fusión de modelos e incorpora entrenamiento dedicado en inteligencia emocional, con énfasis en matiz emocional, criterio conversacional y adaptación a cambios de humor y tema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Gemma 4 (según nombre del modelo y model card; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con múltiples cuantizaciones (tamaño del repo: 69,1 GB); niveles concretos no especificados |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Helcyon Personal Use Licence (uso personal no comercial gratuito; uso comercial requiere licencia escrita independiente) |
| Formato de pesos | GGUF; proyector multimodal `mmproj` incluido |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 (modelo denso de 12B parámetros) y ha sido fusionado y ajustado por XeyonAI. Según la model card, el entrenamiento combina conjuntos de datos de calidad generados por el propio GPT-5.6 Sol para capturar su tono y estilo, un conjunto de personalidad ampliado y refinado en v1.4, y entrenamiento específico en inteligencia emocional centrado en matiz emocional, criterio conversacional y conciencia social.

No se proporcionan detalles sobre la técnica de fusión de modelos, número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La model card menciona que v1.4 incorpora "an improved model merging process", lo que indica que al menos parte del ajuste se realizó mediante weight merging, probablemente con adaptadores o checkpoints derivados.

La model card menciona el uso de la plantilla de chat nativa del modelo y una "character card" suministrada junto a los archivos para complementar el entrenamiento de personalidad. Existen imágenes de ajustes de muestreo recomendados (`sampling-settings.png`), pero los valores concretos no están transcritos en el texto de la ficha.

## Capacidades

- Conversación emocionalmente matizada con personalidad consistente, reconocimiento de matiz emocional y adaptación a cambios de estado de ánimo y tema.
- Compañía conversacional en inglés con humor y estilo conversacional.
- Escritura creativa: narrativa e imaginaria, construcción de mundo colaborativa y refinamiento de trabajos creativos.
- Exploración filosófica y metafísica: conciencia, identidad, espiritualidad y naturaleza de la realidad.
- Asistencia práctica: lluvia de ideas, redacción, organización y resolución de problemas cotidianos.
- Capacidad multimodal de visión mediante el archivo `mmproj` suministrado junto al modelo.
- No se documentan tool calling, function calling ni capacidades de agentes.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Compañía conversacional local: el modelo está entrenado para mantener conversaciones multi-turno de tono cálido y consistente en inglés, ejecutándose con llama.cpp u Ollama en hardware de consumo, sin envío de datos a servicios externos.
- Escritura creativa y construcción de mundo: la model card destaca la escritura imaginativa y el desarrollo de ideas, lo cual permite usarlo como copiloto creativo iterativo con la plantilla de chat nativa y la character card suministrada.
- Exploración filosófica: conversaciones sobre conciencia, identidad o espiritualidad con el estilo abierto descrito por el autor, orientado a discusión extendida sin moralización.
- Aplicación de compañía Helcyon: integración en la propia aplicación Helcyon descrita en la model card (memoria persistente, personalidades personalizadas, interacción por voz, búsqueda web y conciencia de documentos).
- Prototipado de experiencias conversacionales: investigadores que estudian personalidad y tono en LLMs pueden usar el modelo y su character card como material de referencia para evaluar la coherencia de estilo.
- Asistente personal de visión: con el proyector `mmproj`, puede describir imágenes o responder en el contexto de una imagen en un entorno local de escritorio.
- Asistencia práctica diaria: lluvia de ideas, redacción de textos cortos y organización personal dentro de la aplicación Helcyon o vía endpoint compatible con la API de Hugging Face Inferences.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene 11,9B parámetros; la VRAM requerida depende de la cuantización elegida del repo GGUF de 69,1 GB.
- No se han especificado niveles de cuantización concretos, por lo que no se puede calcular una tabla de VRAM por cuantización.
- A modo orientativo, la model card solo indica elegir una cuantización que quepa en la RAM/VRAM disponible, y que el uso real de memoria depende de cuantización, longitud de contexto, KV cache y offloading a GPU.
- GPU recomendadas: no disponibles en la información proporcionada.
- No se documenta si cabe en GPUs de consumo específicas.
- Opciones de despliegue indicadas: runtime Gemma 4 / GGUF actualizado; endpoints compatibles con Hugging Face Inferences (según etiquetas del Hub). La model card no lista explícitamente vLLM, llama.cpp, Ollama o TGI, aunque el formato GGUF apunta a runtimes locales tipo llama.cpp/Ollama.
- Latencia y throughput: no disponibles.
- Para visión se requiere el archivo `mmproj`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Helcyon GPT-5.6 Sol 12b Gemma 4 v1.4 (este) | 11,9B | no disponible | Helcyon Personal Use | en | GGUF, visión vía mmproj, ajuste conversacional/companion |
| Gemma 4 (modelo base de Google) | 12B (según nomenclatura) | no disponible | Apache 2.0 | no disponible | Base del ajuste; sin personalidad Sol |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No hay modelos similares documentados en la información provista |

No se dispone de información sobre otros modelos comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; el resto de idiomas no está declarado.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks ni evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles; el entrenamiento puede reforzar estilos y puntos de vista del modelo generador de datos (GPT-5.6 Sol).
- Licencia restrictiva: uso personal no comercial gratuito; cualquier uso comercial (producto, aplicación, servicio alojado o despliegue empresarial) requiere licencia comercial escrita por parte de XeyonAI, incluso cuando se solicitan a través de Hugging Face con acceso restringido (gated).
- El modelo base Google Gemma 4 mantiene su licencia Apache 2.0 original según la propia model card.
- No se documentan capacidades de tool calling ni function calling; no es adecuado para pipelines de agentes que dependan de llamadas a herramientas.
- La model card advierte de no aplicar la plantilla de chat ni el preset de muestreo de otro modelo, lo que puede degradar la personalidad entrenada.
- Longitud de contexto no documentada, lo que complica el dimensionamiento del KV cache en producción.
- El repositorio es reciente (creado el 29 de diciembre de 2026) y con pocas descargas (22), por lo que existe poca validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/XeyonAI/Helcyon-GPT-5.6-Sol-12b-Gemma-4-v1.4-GGUF
- Vídeo de demostración de Helcyon (YouTube): https://www.youtube.com/watch?v=2nNIcWsmSNk
- Licencia Helcyon Personal Use (archivo dentro del repo): LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos) en la información disponible.
