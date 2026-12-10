# thongbuind/SAI-for-VinFast-Q8_0_375M

## Resumen

SAI-for-VinFast-Q8_0_375M es un checkpoint de generación de texto de 375.194.624 parámetros, publicado por el usuario thongbuind en Hugging Face, orientado a tareas de asistente virtual en vehículos VinFast. El modelo se distribuye únicamente en formato GGUF con cuantización de 8 bits Q8_0, con las normas (norm) preservadas en F32, y su tokenizador y configuración están embebidos en el propio archivo de pesos, por lo que no requiere descargas adicionales.

Técnicamente se trata de un transformer de 24 capas con dimensión de modelo d_model=1024, 16 cabezas de consulta (query) y 4 cabezas KV, lo que apunta a una arquitectura con atención de grupos de consulta (GQA) que reduce el coste de memoria de la caché KV. El contexto verificado en la model card llega hasta 1024 tokens, tanto en fase de prefill como en decodificación con caché KV.

La relevancia del modelo es acotada: es un checkpoint de nicho, con 19 descargas y 1 like en el momento de la consulta, licencia no especificada por el propietario y un único idioma declarado (vietnamita). Su interés principal es documental y de ingeniería: sirve como ejemplo de despliegue de un modelo pequeño con tokenizador personalizado que requiere un parche específico en llama.cpp para preservar el byte fallback.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de grupos de consulta (GQA): 24 capas, d_model=1024, 16 query heads, 4 KV heads |
| Parametros totales | 375.194.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens verificados en la model card (prefill y decode con KV cache) |
| Tipos de cuantizacion | Q8_0 (8 bits), normas en F32; no se documentan otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible (el propietario no la ha especificado) |
| Formato de pesos | GGUF (`SAI-for-VinFast-Q8_0_375M.gguf`), 380,55 MiB |

## Arquitectura y entrenamiento

La model card describe un transformer de 24 capas con d_model=1024, 16 cabezas de consulta y 4 cabezas KV, lo que implica una ratio de 4:1 típica de GQA. No se detalla la función de activación, el esquema de normalización ni el tipo de posición (RoPE u otro), aunque la presencia de normas en F32 en el GGUF sugiere que el proceso de cuantización excluyó explícitamente esas capas para preservar estabilidad numérica.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card solo indica que el checkpoint está destinado a tareas de asistente virtual en vehículos VinFast y que el contenido en vietnamita se procesa en minúsculas mediante la plantilla de chat incluida en el GGUF. La verificación técnica publicada el 10/10/2026 reporta que el tokenizador coincide en 13/13 casos, que los logits son finitos en 45 puntos de control (prefill y decode con caché KV hasta contexto 1024), con un RMSE relativo máximo de 0,032482 y un KL máximo de 0,006738, y que el top-1 coincide con FP32 en 45/45 puntos. Se trata de una validación de fidelidad numérica frente a FP32, no de una evaluación de calidad de respuestas sobre un conjunto held-out de VinFast.

Una innovación operativa destacable es la dependencia de un parche específico (`llama-ugm-byte-fallback.patch`) sobre la revisión `cb7934c52ca8710994b2ecc19775ebefcfdb8d01` de llama.cpp para mantener el byte fallback del tokenizador SAI; el autor advierte que llama.cpp stock y Ollama no han sido verificados.

## Capacidades

- Generación de texto conversacional en vietnamita, orientada a diálogo de asistente a bordo.
- Plantilla de chat incluida en el propio GGUF, con normalización a minúsculas del contenido vietnamita.
- Tokenizador con byte fallback, que permite representar caracteres fuera del vocabulario mediante bytes; requiere el parche de llama.cpp para funcionar correctamente.
- Soporte de decodificación con caché KV hasta 1024 tokens de contexto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del vietnamita.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente virtual embebido en el vehículo: el modelo está entrenado para el dominio de asistente a bordo de VinFast y su tamaño de 375M permite ejecución local en la unidad de infoentretenimiento, con contexto de 1024 tokens suficiente para turnos de diálogo breves.
- Consultas de control y estado del vehículo: con un prompt de sistema adecuado y la plantilla de chat del GGUF, puede gestionar preguntas sobre funciones del coche, siempre que el integrador aporte los datos de estado como contexto.
- Prototipado de interfaces de voz a texto en vietnamita: al ser un modelo pequeño con tokenizador específico, sirve para validar pipelines de ASR más LLM en entornos de recursos limitados.
- Evaluación de despliegue en llama.cpp: útil como caso de prueba para verificar la aplicación del parche de byte fallback y la revisión concreta del runtime antes de integrar modelos mayores con tokenizadores personalizados.
- Experimentación académica con cuantización Q8_0: el checkpoint incluye métricas de fidelidad frente a FP32 (RMSE, KL, coincidencia top-1), lo que permite reproducir y comparar metodologías de cuantización en modelos de menos de 500M de parámetros.
- Generación de respuestas de atención al cliente en vietnamita para dominios acotados: con 375M de parámetros y contexto de 1024 tokens, es adecuado para FAQ y respuestas guionizadas, no para conversaciones largas o abiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas de verificación numérica frente a FP32: tokenizador 13/13, logits finitos en 45 puntos, RMSE relativo máximo 0,032482, KL máximo 0,006738 y coincidencia top-1 de 45/45. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de calidad conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 380,55 MiB, por lo que la inferencia en Q8_0 cabe holgadamente en menos de 1 GB de memoria, incluyendo la caché KV para 1024 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no se requiere A100 ni H100. Funciona en GPUs de consumo integradas y dedicadas de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp en la revisión `cb7934c52ca8710994b2ecc19775ebefcfdb8d01` con el parche `llama-ugm-byte-fallback.patch` aplicado. Ollama y llama.cpp stock no están verificados según el autor. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo y la cuantización Q8_0, se espera latencia de decodificación muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (asistente automotriz en vietnamita) ni datos de rendimiento que permitan una comparación rigurosa con alternativas de tamaño similar.

## Limitaciones y advertencias

- Licencia no especificada: el propietario no ha definido los términos de uso, por lo que no se puede asumir permiso para uso comercial ni redistribución.
- Verificación limitada: la validación publicada es de fidelidad numérica frente a FP32, no de calidad de respuestas sobre un conjunto held-out de VinFast, tal como reconoce el propio autor.
- Contexto corto: 1024 tokens verificados limitan conversaciones multi-turno largas y el uso de documentos extensos como contexto.
- Monolingüe: solo se declara vietnamita; no hay evidencia de calidad en otros idiomas.
- Dependencia de un runtime parcheado: requiere una revisión concreta de llama.cpp y un parche para el byte fallback; Ollama y llama.cpp stock no están verificados, lo que complica el despliegue en producción.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgos; en un dominio automotriz, las respuestas incorrectas sobre el vehículo pueden tener consecuencias de seguridad.
- Sesgos conocidos: no disponibles.
- Baja adopción: 19 descargas y 1 like en el momento de la consulta, sin ecosistema de comunidad ni soporte documentado más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/thongbuind/SAI-for-VinFast-Q8_0_375M
- llama.cpp (revisión requerida): https://github.com/ggerganov/llama.cpp/commit/cb7934c52ca8710994b2ecc19775ebefcfdb8d01
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
