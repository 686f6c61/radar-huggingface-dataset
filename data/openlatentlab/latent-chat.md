# OpenLatentLab/LATENT-Chat

## Resumen

LATENT-Chat (estilizado como LATΞNT Chat) es una edición conversacional de 2B parámetros publicada por OpenLatentLab (LATΞNT LABS) el 31 de diciembre de 2026, orientada a inferencia local en dispositivo (*on-device*) y a tareas de edición y redacción conversacional de mensajes. No introduce pesos nuevos: reempaqueta el GGUF Q4_K_M de `mradermacher/Qwen3.8-2B-Heretic-Max-GGUF`, derivado a su vez de `MihaiPopa-1/Qwen3.8-2B-Heretic-Max` y de `empero-ai/Qwen3.8-2B-Distill`, un derivado de Qwen3.5. Los ficheros de pesos conservan los bytes originales.

El valor añadido de la release no está en los pesos, sino en el paquete que los acompaña: una "Stack" importable para la aplicación LATΞNT (que combina perfiles "Plain English" y "Copy editor"), una receta de generación portable (`recipe.json`), un manifiesto de integridad (`manifest.json`) y sumas SHA-256. La configuración recomendada limita la respuesta a 1.024 tokens con temperatura 0,3 y penalización de repetición 1,08.

Es relevante ahora porque ejemplifica una tendencia de 2026: publicaciones de modelos que son capas de configuración y verificación sobre pesos comunitarios ya existentes, con foco en trazabilidad de procedencia y despliegue local reproducible. El repo ocupa 1,3 GB y el GGUF Q4_K_M pesa 1,27 GB, apto para equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles de capas y atención no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la receta limita la respuesta a 1.024 tokens, no el contexto de entrada) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en esta edicion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `LATENT-Chat-Q4_K_M.gguf`, 1,27 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de ~1,88B parámetros heredado de la familia Qwen3.5 a través de una cadena de derivaciones: `empero-ai/Qwen3.8-2B-Distill` (destilación) → `MihaiPopa-1/Qwen3.8-2B-Heretic-Max` (variante "Heretic Max") → `mradermacher/Qwen3.8-2B-Heretic-Max-GGUF` (conversión a GGUF) → esta edición de LATΞNT LABS. Los pesos no se han reentrenado ni modificado en bytes; la contribución del autor es la configuración de generación y el empaquetado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF, DPO o RL con verificación. Tampoco se detalla la innovación técnica de la arquitectura subyacente. La única configuración efectiva documentada es la receta: temperatura 0,3, límite de respuesta de 1.024 tokens y `repetition_penalty` de 1,08, pensada para turnos de edición donde el modelo reescribe un borrador previo.

## Capacidades

- Generación de texto conversacional en inglés, orientada a redacción y edición de mensajes.
- Edición iterativa de borradores: el caso de uso declarado es redactar un mensaje y refinarlo en varios turnos ("la versión más corta que siga sonando como tú").
- Perfiles de comportamiento preconfigurados mediante la Stack: "Plain English" (lenguaje llano) y "Copy editor" (corrección de estilo).
- Capacidad de conversión de notas estructuradas a texto con restricciones formales (el ejemplo de la model card pide preservar dos fechas concretas en dos frases).
- No se documenta soporte de *tool calling*, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión ni audio.
- Capacidades multilingües: no disponibles (la model card y los ejemplos están íntegramente en inglés).
- No se menciona ningún modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Edición iterativa de comunicaciones internas: el modelo está calibrado (temperatura 0,3, penalización 1,08, límite de 1.024 tokens) para reescribir un borrador en dos o tres turnos manteniendo el tono del autor, un patrón que encaja con correos de equipo, notas de release y actualizaciones de estado.
- Conversión de notas a texto con restricciones: a partir de apuntes con fechas, nombres o cifras, el modelo genera párrafos con formato y longitud fijados, útil para resúmenes de reuniones o partes de proyecto donde hay que conservar datos literales.
- Asistente de redacción en local sin conexión: al ser un GGUF Q4_K_M de 1,27 GB, puede ejecutarse en un portátil sin GPU y sin enviar texto a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad o sin conectividad.
- Corrección de estilo y simplificación de jerga: el perfil "Plain English" de la Stack permite pasar documentación técnica o mensajes densos a lenguaje llano, un caso frecuente en atención interna y documentación para usuarios no técnicos.
- Prototipado de pipelines de chat en CI: el manifiesto y los checksums SHA-256 permiten fijar una versión exacta de pesos y receta en un repositorio, de modo que las pruebas de integración de un chatbot se ejecuten contra bytes verificables.
- Evaluación comparativa de cuantizaciones: al conservar los bytes originales del GGUF y declarar su procedencia, el modelo sirve como punto de referencia reproducible en estudios de calidad de Q4_K_M frente a otros formatos sobre el mismo backbon Qwen3.5 2B.
- Generación de variantes de copy para pruebas A/B: con temperatura baja y penalización moderada, el modelo produce varias formulaciones de un mismo mensaje corto, útil para experimentos de copy en boletines o notificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica cuantitativa, ni comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,27 GB solo para los pesos en Q4_K_M, más la memoria de contexto y el *overhead* del runtime; la propia model card advierte de que hay que reservar memoria adicional al tamaño de descarga.
- GPU recomendadas: no se especifican en la documentación. Por tamaño, un modelo de ~1,88B en Q4_K_M encaja en cualquier GPU de consumo con 4 GB o más de VRAM.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en soluciones integradas tipo Apple Silicon con memoria unificada; también es viable en CPU.
- Opciones de despliegue: la ruta oficial es la aplicación LATΞNT (importación del GGUF con verificación de tamaño y SHA-256 e importación de la Stack desde JSON). La model card indica que también puede cargarse en cualquier runtime local que soporte la arquitectura, aplicando los parámetros de `recipe.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenLatentLab/LATENT-Chat | ~1,88B | no disponible | GGUF Q4_K_M | Apache 2.0 | Reempaquetado de Qwen3.8 2B con receta y manifiesto |
| mradermacher/Qwen3.8-2B-Heretic-Max-GGUF | ~1,88B | no disponible | GGUF | no disponible en la informacion proporcionada | Mismo archivo de pesos; solo cuantizacion |
| MihaiPopa-1/Qwen3.8-2B-Heretic-Max | ~1,88B | no disponible | no disponible | no disponible en la informacion proporcionada | Modelo fuente de los pesos |
| empero-ai/Qwen3.8-2B-Distill | ~2B | no disponible | no disponible | no disponible en la informacion proporcionada | Destilado base de la cadena Qwen3.5 |

No se dispone de datos de rendimiento que permitan comparar LATENT-Chat con alternativas de la misma categoría (otros modelos conversacionales de 2B para ejecución local como Gemma 2B, Llama 3.2 1B/3B o Qwen 2.5 1.5B/3B), porque la ficha del autor no publica evaluaciones.

## Limitaciones y advertencias

- Los propios autores advierten de que los pesos comunitarios pueden producir texto inexacto, sensible o inesperado, y recomiendan revisar la salida antes de confiar en ella.
- Riesgo de alucinación en nombres, citas y cifras: la model card pide explícitamente verificar nombres, citas y números contra el original, lo que sugiere que la receta de edición no garantiza fidelidad factual.
- Sin datos de idiomas: no hay declaración de cobertura multilingüe y los ejemplos son solo en inglés, por lo que el rendimiento en castellano es desconocido.
- Contexto de entrada no especificado: la ventana real no está documentada; el límite de 1.024 tokens aplica a la respuesta, no al prompt, pero el máximo de entrada queda sin confirmar.
- Dependencia de la aplicación LATΞNT: los perfiles "Plain English" y "Copy editor" y los "Mods" integrados requieren la app; fuera de ella solo se dispone del GGUF y de la receta, por lo que el comportamiento esperado no está garantizado.
- Licencia Apache 2.0 sobre los archivos de pesos y la configuración de LATΞNT LABS, pero la cadena de modelos fuente incluye pesos de terceros (empero-ai, MihaiPopa-1, mradermacher) cuyos términos no se detallan en la información disponible; conviene revisar `NOTICE.md` antes de un uso comercial.
- Publicación sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni discusión pública.
- Integridad dependiente de la verificación manual: la guía recomienda comparar cada fichero con `manifest.json` y usar `shasum -a 256` (en macOS) para validar la descarga.
- No apto para tareas que requieran razonamiento complejo, matemáticas o agentes: no hay documentación que respalde estas capacidades en un modelo de ~1,88B parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLatentLab/LATENT-Chat
- Perfil del autor: https://huggingface.co/OpenLatentLab
- Modelos open de Latent Labs: https://openlatent.net/app/#models
- Documentación: https://openlatent.net/docs
- Modelo fuente: https://huggingface.co/MihaiPopa-1/Qwen3.8-2B-Heretic-Max
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-2B-Heretic-Max-GGUF
- Ficheros de la release (referenciados en la model card): `./LATENT-Chat-Q4_K_M.gguf`, `./LATENT-Chat.json`, `./recipe.json`, `./manifest.json`, `./SHA256SUMS`, `./NOTICE.md`, `./LICENSE`
