# pranil00/ONIX-Qwen2.5-14B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-14B-Instruct-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo Qwen2.5-14B-Instruct, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo original de Alibaba Qwen a un formato optimizado para inferencia en CPU y GPU de consumo mediante llama.cpp y Ollama. El repositorio ocupa 9,0 GB y contiene pesos funcionales de 8,37 GB.

El modelo base, Qwen2.5-14B-Instruct, es un transformer denso de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones) desarrollado por el equipo Qwen de Alibaba. Está diseñado para generación de texto conversacional, razonamiento, código y matemáticas, con soporte multilingüe y una ventana de contexto de 32.768 tokens en su configuración original (extensible a 131.072 mediante YaRN). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 14B en hardware de consumo: la cuantización Q4_K_M reduce el peso a unos 8,4 GB, lo que permite cargarlo en GPUs con 12 GB de VRAM o incluso en CPU con suficiente RAM. Sin embargo, la model card es extremadamente escueta y no aporta datos de entrenamiento, benchmarks ni detalles sobre el proceso de cuantización más allá de indicar que se realizó en Apple Silicon con Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 14.770.033.664 (14,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativo (hasta 131.072 con YaRN, segun modelo base) |
| Tipos de cuantizacion | Q4_K_M (unica disponible en este repo) |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen2.5 soporta multilingue: ingles, chino, espanol, frances, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, arabe y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) |
| Tamano del repo | 9,0 GB |
| Tamano de pesos | 8,37 GB (Q4_K_M) |
| Modelo base | Qwen/Qwen2.5-14B-Instruct |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct: un transformer decoder-only denso con atención por ventanas deslizantes (sliding window attention) combinada con atención completa, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba Qwen con un corpus de aproximadamente 18 billones de tokens según la documentación oficial de Qwen2.5, seguido de un proceso de ajuste supervisado (SFT) y optimización por preferencias humanas (RLHF/DPO) para alineamiento conversacional. No se dispone de detalles adicionales sobre la composición exacta del dataset en la información proporcionada.

La contribución de este repositorio es exclusivamente la cuantización: el autor indica que los pesos GGUF fueron generados y verificados con llama.cpp en Apple Silicon con Metal, y que la conversión de tensores es "auténtica". No hay innovaciones técnicas propias del publicador (no hay decodificación especulativa, no hay variantes de atención modificadas, no hay fine-tuning adicional). Es una conversión estándar de safetensors a GGUF Q4_K_M. La model card no documenta el proceso de calibración ni la herramienta exacta empleada más allá de la mención a llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas del modelo base.
- Razonamiento y resolución de problemas de matemáticas (el modelo base Qwen2.5-14B-Instruct reporta buenos resultados en GSM8K y MATH, aunque no se incluyen cifras en esta ficha).
- Generación de código en múltiples lenguajes de programación (Python, JavaScript, Java, C++, etc.).
- Soporte de tool calling / function calling estructurado (heredado del modelo base Qwen2.5-Instruct).
- Capacidad de seguir instrucciones complejas y roles de sistema.
- Soporte de agentes y razonamiento multi-paso (el modelo base está optimizado para ello).
- Capacidades multilingües: el modelo base soporta más de 29 idiomas, incluyendo español, aunque la model card de esta cuantización no lo detalla.
- No dispone de visión, audio ni modo "thinking" explícito (Qwen2.5-14B-Instruct es un modelo de texto puro; el modo thinking llegó con Qwen3).

## Casos de uso

- Asistente conversacional local: ejecutar el modelo con Ollama (`ollama run pranil00/ONIX-Qwen2.5-14B-Instruct-GGUF`) para tener un chatbot privado en una workstation con 12-16 GB de VRAM o 16 GB de RAM, sin depender de APIs externas.
- Generación de código en entornos sin conexión: usar llama.cpp para autocompletar y generar funciones en un portátil con GPU de consumo, aprovechando la ventana de 32K tokens para incluir varios archivos de contexto.
- Procesamiento de documentos largos: resumir y extraer información de contratos o informes de hasta ~25.000 palabras (32K tokens) en una sola pasada, adecuado para pipelines de extracción de datos en CPU con suficiente RAM.
- Atención al cliente automatizada: desplegar el modelo en un servidor con una RTX 4090 o A100 para gestionar conversaciones multi-turno con contexto largo, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin royalties.
- Generación de código en producción con tool calling: integrar el modelo en un pipeline de CI/CD para revisar diffs, generar tests unitarios o sugerir correcciones, usando el soporte de function calling del modelo base.
- Traducción y localización multilingüe: aprovechar las capacidades multilingües del Qwen2.5 base para traducir documentación técnica entre español, inglés y chino en un entorno autoalojado.
- Prototipado rápido de agentes: usar el modelo como motor de razonamiento en un agente ReAct local, con llamadas a herramientas vía function calling, para pruebas de concepto sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta cuantización no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otras cuantizaciones. El modelo base Qwen2.5-14B-Instruct sí tiene benchmarks publicados por Alibaba (por ejemplo, MMLU ~79,7, HumanEval ~72,0, GSM8K ~85,0 según la documentación oficial de Qwen2.5), pero no se han verificado en esta ficha y no se dispone de datos específicos para la versión Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,4 GB para los pesos Q4_K_M, más ~1-2 GB de overhead para el contexto KV cache (dependiendo de la longitud de contexto). Total estimado: 10-12 GB para contextos de 8K-16K tokens.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100 (40/80 GB), H100 (80 GB). También funciona en GPUs con 12 GB (RTX 3060 12GB, RTX 4070) con contextos más cortos.
- ¿Cabe en consumer GPU? Sí: en RTX 4090, 4080, 4070 Ti Super y 3060 12GB con cuantización Q4_K_M y contexto moderado (8K-16K tokens). En GPUs de 8 GB no cabe completamente en VRAM; requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run pranil00/ONIX-Qwen2.5-14B-Instruct-GGUF`), LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server.
- Latencia y throughput estimados: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 14B en Q4_K_M en una RTX 4090 suele generar entre 40 y 70 tokens por segundo con llama.cpp, pero este dato no está verificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-14B-Instruct-GGUF (este) | 14,8B | 32K (131K con YaRN) | GGUF Q4_K_M | Apache 2.0 | Hugging Face (378 descargas) |
| Qwen/Qwen2.5-14B-Instruct (original) | 14,8B | 32K (131K con YaRN) | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen2.5-14B-Instruct-GGUF (oficial) | 14,8B | 32K (131K con YaRN) | GGUF (varias cuantizaciones) | Apache 2.0 | Hugging Face (oficial, multiples Q) |
| Meta Llama 3.1 8B Instruct | 8B | 128K | safetensors/GGUF | Llama 3.1 Community License | Hugging Face (oficial) |
| Mistral Nemo 12B Instruct | 12B | 128K | safetensors/GGUF | Apache 2.0 | Hugging Face (oficial) |

La comparativa relevante es con la cuantización oficial de Qwen: el repositorio oficial `Qwen/Qwen2.5-14B-Instruct-GGUF` ofrece múltiples niveles de cuantización (Q2_K a Q8_0) y está mantenido por el equipo original, mientras que esta versión ONIX solo ofrece Q4_K_M y tiene un historial de verificación limitado (0 likes, 378 descargas). Para producción, la versión oficial es preferible por trazabilidad y soporte.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta el proceso de cuantización, la herramienta exacta, la calibración ni los checksums de los pesos. No hay garantía de que la conversión sea reproducible.
- El publicador (pranil00 / "ONIX Community") no es el equipo oficial de Qwen; se trata de una cuantización de terceros. Para uso en producción se recomienda verificar la integridad de los pesos o usar la cuantización oficial.
- Riesgo de alucinación inherente al modelo base Qwen2.5-14B-Instruct, especialmente en tareas de razonamiento factual y matemáticas complejas.
- Sesgos conocidos del modelo base: sesgos de género, culturales y geográficos presentes en los datos de entrenamiento de Qwen2.5, no mitigados específicamente en esta cuantización.
- La cuantización Q4_K_M introduce una pérdida de precisión respecto a los pesos originales en fp16/bf16; puede degradar ligeramente el rendimiento en tareas sensibles a la precisión numérica (matemáticas, código).
- No se dispone de información sobre los idiomas exactos soportados en esta cuantización; se heredan del modelo base, pero no están verificados.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir también con las condiciones del modelo base Qwen2.5 (Apache 2.0, sin restricciones adicionales conocidas).
- El repositorio tiene 0 likes y solo 378 descargas, lo que sugiere poca validación por parte de la comunidad; no hay evidencia de pruebas extensivas.
- No se incluyen instrucciones de plantilla de chat (chat template) en la model card; el usuario debe aplicar la plantilla de Qwen2.5 manualmente o confiar en la que Ollama/llama.cpp detecten.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Cuantización oficial GGUF de Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-GGUF
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Blog oficial de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
