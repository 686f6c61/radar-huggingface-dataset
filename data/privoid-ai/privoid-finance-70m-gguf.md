# Privoid-ai/Privoid-Finance-70M-GGUF

## Resumen

Privoid Finance 70M es un modelo de lenguaje de 70 millones de parámetros (69.975.680 exactamente) desarrollado desde cero por Privoid-ai, entrenado específicamente sobre texto de informes 10-K presentados ante la SEC (Securities and Exchange Commission). A diferencia de los modelos generalistas, emplea su propio tokenizador y su propio código de modelo, partiendo de pesos aleatorios en lugar de un modelo preentrenado. Esta ficha documenta la versión GGUF, publicada para su uso con llama.cpp.

El modelo resuelve un problema muy concreto: la generación de texto financiero especializado en el dominio de los informes anuales estadounidenses, con un coste computacional mínimo. Con apenas 70 MB en cuantización Q8_0, puede ejecutarse en cualquier CPU o GPU de consumo, lo que lo hace atractivo para tareas de autocompletado, generación de borradores de secciones de informes o experimentación educativa sobre modelos de dominio específico.

La relevancia de esta publicación radica en su carácter de modelo pequeño entrenado desde cero para un dominio estrecho, una tendencia que contrasta con los grandes modelos generalistas. La versión GGUF incluye dos cuantizaciones (F16 y Q8_0) verificadas por el autor en llama.cpp. El modelo base está disponible por separado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (código propio, no especificado en detalle); modelo base entrenado desde cero |
| Parametros totales | 69.975.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base usa safetensors |
| Tokenizador | Propio, entrenado por el autor (no disponible el detalle) |
| Tamaño del repo | 0,2 GB |
| Fecha de publicación | 30 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un transformer de 70 millones de parámetros construido íntegramente por Privoid-ai: tokenizador propio, código de modelo propio y entrenamiento desde pesos aleatorios, sin partir de un modelo preentrenado. Está especializado en texto de informes 10-K de la SEC, lo que implica un vocabulario y una distribución de frases muy sesgados hacia el lenguaje corporativo y financiero estadounidense (descripciones de negocio, factores de riesgo, discusiones de la dirección, etc.).

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas más allá de la elección de un modelo pequeño de dominio específico. La información sobre el proceso de entrenamiento remite a la página del modelo base.

## Capacidades

- Generación de texto especializado en el dominio de informes 10-K de la SEC, con estilo y vocabulario financiero corporativo.
- Autocompletado de frases y párrafos a partir de un prefijo (por ejemplo, "Our business is subject to").
- Generación condicionada por temperatura y penalización de repetición (parámetros estándar de llama.cpp).
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades de agente ni de razonamiento explícito.

## Casos de uso

- Autocompletado de borradores de secciones de informes 10-K: dado un encabezado o una frase inicial ("Our business is subject to"), el modelo continúa con texto plausible del dominio, útil para generar borradores que un analista revisa y edita.
- Generación de texto sintético financiero para pruebas: permite crear corpus de ejemplo con estructura y vocabulario de informes anuales para validar pipelines de extracción, resumen o clasificación sin usar documentos reales.
- Experimentación educativa sobre modelos de dominio: su tamaño (70 MB en Q8_0) permite entrenar, cuantizar y desplegar en un portátil, lo que lo convierte en un caso de estudio práctico de modelos desde cero.
- Prototipado rápido en llama.cpp: la invocación con `llama-cli -hf` permite probar el modelo en segundos sin infraestructura, adecuado para demos y pruebas de concepto.
- Generación de texto en entornos con recursos mínimos: al caber en CPU y en GPUs de gama baja, puede integrarse en aplicaciones locales o embebidas donde no es viable un modelo grande.
- Filtrado y clasificación por perplejidad: puede usarse como modelo de lenguaje de referencia para puntuar la verosimilitud de fragmentos de informes 10-K en tareas de detección de anomalías o de selección de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que cada archivo GGUF fue cargado en llama.cpp y generó texto con sentido antes de la subida, sin métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todos los formatos (F16: 140,4 MB; Q8_0: 74,8 MB de pesos), más el overhead del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; también funciona íntegramente en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; no requiere A100 ni H100.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier frontend compatible con GGUF (por ejemplo, Ollama si se importa el archivo). No se documenta soporte para vLLM o TGI.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera una generación muy rápida en CPU y prácticamente instantánea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Privoid Finance 70M | 70M | no disponible | 10-K / finanzas | Apache 2.0 | GGUF, safetensors |
| Modelos generalistas de ~70-100M (p. ej. variantes TinyLlama/SmolLM de gama baja) | ~70-135M | variable, habitualmente 2K-8K | generalista | variable (a menudo Apache 2.0) | GGUF, safetensors |
| Modelos financieros grandes (p. ej. FinGPT, BloombergGPT) | miles de millones | variable | finanzas | variable / propietaria | variable |

No se dispone de datos de rendimiento comparativo publicados para este modelo, por lo que la comparación se limita a parámetros, licencia y disponibilidad. Los modelos generalistas de tamaño similar no están especializados en 10-K, y los modelos financieros grandes requieren infraestructura muy superior.

## Limitaciones y advertencias

- Modelo de 70M de parámetros: la coherencia a largo plazo y la fidelidad factual son muy limitadas; el texto generado puede ser plausible pero incorrecto.
- Riesgo alto de alucinación: no debe usarse para extraer datos financieros reales ni para tomar decisiones de inversión sin verificación humana.
- Entrenado únicamente en inglés y en el dominio de informes 10-K; el rendimiento fuera de ese dominio será deficiente.
- No se documentan sesgos específicos, pero al entrenarse sobre informes corporativos estadounidenses puede reproducir sesgos de ese corpus (perspectiva corporativa, jerga legal, etc.).
- La longitud de contexto no está documentada, lo que impide planificar tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad o idoneidad del modelo.
- El modelo base y el GGUF se publicaron el mismo día (30 de noviembre de 2026); el ecosistema de validación externa es prácticamente inexistente (0 likes, 163 descargas en el momento de la consulta).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Privoid-ai/Privoid-Finance-70M-GGUF
- Modelo base: https://huggingface.co/Privoid-ai/Privoid-Finance-70M
- llama.cpp: https://github.com/ggerganov/llama.cpp
