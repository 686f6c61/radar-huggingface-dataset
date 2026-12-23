# yidelink/ManoMitta

## Resumen

ManoMitta es un modelo de lenguaje en indonesio de 1,7 mil millones de parámetros, desarrollado por el usuario yidelink a partir de LiquidAI/LFM3-1.7B. Se trata de un derivado cuantizado en formato GGUF Q4_K_M, con poda de vocabulario orientada a indonesio, inglés y mandarín, y ajuste fino posterior para conversación en bahasa indonesia. El modelo está pensado para ejecutarse localmente en CPU, portátiles y dispositivos edge o Android mediante llama.cpp u Ollama.

Su relevancia radica en el enfoque de modelo ligero y de bajo coste computacional para un idioma con menos recursos que el inglés: el archivo GGUF ocupa aproximadamente 1,0 GB, lo que permite inferencia en hardware muy modesto. La arquitectura declarada es `lfm3` (la familia Liquid Foundation Model de LiquidAI), con 1.660.906.304 parámetros en los metadatos del Hub y una ventana de contexto operativa de 4096 tokens según el ejemplo de ejecución de la model card.

La ficha se basa únicamente en la información pública disponible en el Hub y en la model card; no se han publicado benchmarks ni detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm3` (familia LiquidAI LFM3) |
| Parametros totales | 1.660.906.304 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (según ejemplo de ejecución de la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | id (indonesio), en (inglés), zh (mandarín) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Tamano del archivo | ~1,0 GB |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tecnica de cuantizacion | imatrix (etiqueta del Hub) |
| Poda de vocabulario | sí (ID + EN + ZH) |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM3-1.7B, de la familia LFM3 de LiquidAI. La model card declara la arquitectura como `lfm3`, pero no detalla si se trata de un transformer puro, una arquitectura híbrida con capas de estado recurrente o alguna variante específica de Liquid Foundation Models. El proceso aplicado por el autor incluye una poda de vocabulario para reducir el tamaño del embedding a indonesio, inglés y mandarín, seguida de un ajuste fino en bahasa indonesia y una cuantización a GGUF Q4_K_M con imatrix.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas más allá de la poda de vocabulario y la cuantización. El resultado es un modelo conversacional de 1,7B parámetros con un archivo de ~1,0 GB optimizado para despliegue en CPU y dispositivos con RAM limitada.

## Capacidades

- Generación de texto conversacional en indonesio, inglés y mandarín.
- Ajuste fino específico para conversación en bahasa indonesia.
- Ejecución local en CPU, portátiles y dispositivos edge o Android mediante llama.cpp y Ollama.
- Modo conversacional interactivo (`-cnv` en llama.cpp).
- Ventana de contexto de 4096 tokens, adecuada para diálogos multi-turno de longitud moderada.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional en indonesio para dispositivos móviles: el modelo cabe en ~1,0 GB y puede ejecutarse en Android con llama.cpp u Ollama, gestionando diálogos multi-turno dentro de la ventana de 4096 tokens.
- Chatbot de atención al cliente en bahasa indonesia para pymes: el ajuste fino conversacional y el tamaño reducido permiten desplegarlo en servidores modestos o incluso en local sin GPU dedicada.
- Integración en aplicaciones de escritorio con Ollama: mediante `ollama run hf.co/yidelink/ManoMitta:Q4_K_M` se puede añadir un asistente en indonesio a herramientas de productividad sin depender de la nube.
- Traducción y asistencia bilingüe indonesio-inglés: el soporte de `id`, `en` y `zh` permite tareas básicas de traducción y generación en los tres idiomas, aunque sin benchmarks publicados que garanticen calidad.
- Prototipado rápido de aplicaciones de PLN en indonesio: investigadores y desarrolladores pueden evaluar el modelo en local con llama.cpp antes de escalar a modelos mayores.
- Educación y aprendizaje de bahasa indonesia: el modelo puede servir como tutor conversacional en entornos con recursos limitados, con la advertencia de posibles alucinaciones.
- Despliegue en entornos sin conexión: al ser un GGUF de ~1,0 GB, es viable en escenarios air-gapped o con conectividad intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,0 GB para el archivo Q4_K_M, más overhead de contexto; se recomienda al menos 2 GB de RAM libre para ejecución en CPU.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y dispositivos edge. Cualquier GPU con al menos 2 GB de VRAM podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM, aunque el caso de uso principal es CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf yidelink/ManoMitta:Q4_K_M -cnv -c 4096 --temp 0.5 --top-p 0.9`) y Ollama (`ollama run hf.co/yidelink/ManoMitta:Q4_K_M`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano aprox. | Disponibilidad |
|---|---|---|---|---|---|---|
| ManoMitta (1.7B) | 1,7B | 4096 | id, en, zh | Apache 2.0 | ~1,0 GB (Q4_K_M) | Hugging Face (GGUF) |
| CittaMitta (0.8B) | 0,8B | no disponible | id (según serie) | no disponible | ~486 MB | Hugging Face |
| BudhiMitta (2B) | 2B | no disponible | id (según serie) | no disponible | ~1,2 GB | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | múltiples | no disponible | no disponible | Hugging Face |

La serie Mitta del mismo autor ofrece alternativas de 0,8B y 2B para distintos compromisos entre velocidad y calidad. El modelo base LiquidAI/LFM3-1.7B es la referencia directa, aunque no se han publicado comparativas de rendimiento entre ellos.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 1,7B parámetros, especialmente en tareas de conocimiento factual.
- No se han publicado benchmarks que permitan evaluar la calidad real del ajuste fino en indonesio.
- La poda de vocabulario a id, en y zh puede degradar el rendimiento en otros idiomas no incluidos.
- La ventana de contexto de 4096 tokens limita conversaciones o documentos largos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, lo que restringe su uso en pipelines complejos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base LiquidAI/LFM3-1.7B antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/yidelink/ManoMitta
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- CittaMitta (0.8B): https://huggingface.co/yidelink/CittaMitta
- BudhiMitta (2B): https://huggingface.co/yidelink/BudhiMitta
