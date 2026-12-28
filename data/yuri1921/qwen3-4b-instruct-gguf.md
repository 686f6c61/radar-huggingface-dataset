# yuri1921/Qwen3-4B-Instruct-GGUF

## Resumen

Qwen3-4B-Instruct-GGUF es un espejo sin modificaciones del archivo cuantizado Q4_K_M publicado por Qwen dentro del repositorio Qwen/Qwen3-4B-GGUF. El modelo subyacente es Qwen3-4B-Instruct, un transformer denso de 4.022.468.096 parámetros desarrollado por el equipo Qwen de Alibaba, orientado a generación de texto, razonamiento, código y tareas conversacionales en entornos con recursos limitados.

El repositorio, gestionado por el usuario yuri1921, empaqueta el archivo `Qwen3-4B-Q4_K_M.gguf` (2.497.280.256 bytes, unos 2,5 GB) como un único fichero para catálogos de modelos on-device tipo Nexus Architect. La cuantización Q4_K_M reduce el peso en memoria de los pesos BF16 originales a aproximadamente un cuarto, lo que permite ejecutar el modelo en GPUs de consumo, portátiles y dispositivos con 3-4 GB de VRAM.

Su relevancia actual reside en que ofrece una vía práctica de despliegue local de un modelo de 4B con licencia Apache-2.0 y pesos en formato GGUF compatible con llama.cpp, Ollama y servidores compatibles con el estándar OpenAI (la etiqueta del repo incluye `endpoints_compatible`). Al ser un mirror exacto, el comportamiento coincide con el original de Qwen y el autor aporta un hash SHA-256 verificable para trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), no disponible el detalle de capas/dimensiones en la informacion proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (archivo unico incluido en el repo); el catalogo base Qwen3-4B-GGUF ofrece otras variantes GGUF, aunque su listado no se detalla aqui |
| Idiomas soportados | No disponible en la informacion proporcionada (Qwen3 soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | GGUF (archivo `Qwen3-4B-Q4_K_M.gguf`, 2.497.280.256 bytes, SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct, un transformer denso de la familia Qwen3 de Alibaba con 4.022.468.096 parámetros totales. Esta ficha se centra en el artefacto GGUF derivado: una copia idéntica de `Qwen3-4B-Q4_K_M.gguf` publicada por Qwen en el repositorio oficial Qwen/Qwen3-4B-GGUF y replicada sin cambios por yuri1921. La cuantización Q4_K_M aplica esquemas de cuantización por bloques (superbloques con escalas de tipo k-quant) que reducen los pesos a 4 bits en promedio, con algunas capas a mayor precisión, lo que rebaja el tamaño en disco de decenas de GB originales a unos 2,5 GB.

No se incluyen en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de ajuste (SFT, RLHF o DPO) ni innovaciones técnicas específicas de la versión Instruct. Tampoco se detalla si el modelo emplea mecanismos de decodificación especulativa o atención lineal. Cualquier afirmación sobre estos puntos excedería la información verificable del repositorio.

## Capacidades

- Generación de texto en modo conversacional (etiqueta `conversational` en el repositorio).
- Razonamiento y resolución de problemas de distintos dominios, en línea con la familia Qwen3-Instruct (detalle concreto no disponible).
- Generación y explicación de código (capacidad estándar de la familia, sin benchmark en esta ficha).
- Ejecución local en dispositivos con recursos limitados gracias al formato GGUF y cuantización Q4_K_M.
- Compatibilidad con servidores de inferencia que exponen la API compatible con OpenAI (la etiqueta `endpoints_compatible` sugiere integración con endpoints tipo chat completions).
- Capacidad multilingüe no documentada explícitamente en el repositorio, aunque el modelo base Qwen3 soporta múltiples idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional embebido en aplicaciones de escritorio: el GGUF Q4_K_M de 2,5 GB puede cargarse en portátiles con 4-6 GB de VRAM o incluso en CPU con llama.cpp, ofreciendo respuestas de chat sin depender de la nube.
- Generación de código en IDE local: el modelo puede integrarse vía servidor compatible con la API de OpenAI (gracias a la etiqueta `endpoints_compatible`) para autocompletado o explicación de fragmentos sin exfiltrar código fuera de la máquina.
- Prototipado de pipelines RAG en local: usar el modelo como generador en un sistema de recuperación para pruebas de desarrollo antes de escalar a modelos mayores, aprovechando la cuantización para correr en una sola GPU de consumo.
- Procesamiento por lotes de textos en entornos sin conexión: entornos con requisitos de privacidad (sanitarios, jurídicos, industrial) pueden desplegar el modelo en CPU con Ollama y ejecutar resúmenes o clasificaciones sin enviar datos a terceros.
- Chat en aplicaciones móviles o de borde: al empaquetar un único fichero GGUF de 2,5 GB, es factible su uso en dispositivos con memoria unificada (Apple Silicon con 8 GB o más) para asistentes offline.
- Evaluación comparativa de cuantizaciones: el hash SHA-256 publicado permite verificar la integridad del artefacto en pruebas A/B frente a otras cuantizaciones (Q5_K_M, Q8_0) del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M pesa 2.497.280.256 bytes; en inferencia se requiere margen para KV-cache y buffers. Con 4 GB de VRAM suele ser suficiente para contextos moderados; con 6-8 GB se dispone de holgura para contextos largos.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). En GPUs de gama alta el modelo queda sobredimensionado y actúa como carga trivial.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060/4070/4080/4090, Apple Silicon con 8 GB o más de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`), y bindings de llama.cpp en Python (llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que se recomienda cargar el modelo original en safetensors con esos motores.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-Instruct-GGUF (este repo) | 4,02 B | no disponible | Apache-2.0 | GGUF Q4_K_M en un único fichero |
| Qwen/Qwen3-4B-GGUF (original) | 4,02 B | no disponible | Apache-2.0 | múltiples cuantizaciones GGUF (listado no detallado aquí) |
| Qwen/Qwen3-4B (pesos completos) | 4,02 B | no disponible | Apache-2.0 | safetensors BF16 |
| Llama 3.2 3B Instruct | 3,21 B | 128 K | Llama 3.2 Community License | safetensors, GGUF, múltiples motores |
| Gemma 2 2B Instruct | 2,61 B | 8 K | Gemma Terms of Use | safetensors, GGUF |

Nota: los datos de contexto y parámetros de alternativas son orientativos; la información proporcionada no contiene comparativas explícitas ni benchmarks. Qwen3-4B se alinea con la categoría de modelos 3-4 B para despliegue local.

## Limitaciones y advertencias

- El repositorio es un espejo de terceros: el autor declarado es yuri1921, no Qwen. Aunque la model card afirma que es una copia sin modificaciones y publica el SHA-256, conviene verificar el hash antes de desplegar en producción.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene mantener la atribución y los avisos de la licencia original de Qwen/Qwen3-4B.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al tratarse de un LLM de 4 B se esperan los sesgos típicos heredados de sus datos de entrenamiento.
- Riesgo de alucinación: inherente a un modelo de 4B parámetros; no se recomienda para tareas críticas sin verificación humana.
- Cuantización Q4_K_M: introduce degradación de precisión observable en tareas numéricas o de razonamiento largo frente a BF16.
- Contexto máximo e idiomas soportados no están documentados en el repositorio; revisar la model card de Qwen/Qwen3-4B para obtener esos datos antes de decidir el despliegue.
- Etiqueta `endpoints_compatible`: no implica que el artefacto se pueda servir directamente con vLLM o TGI; usar llama.cpp o servidores GGUF compatibles.

## Enlaces

- Repositorio Hugging Face (este mirror): https://huggingface.co/yuri1921/Qwen3-4B-Instruct-GGUF
- Repositorio base oficial GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Modelo Qwen3-4B-Instruct original: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio Qwen3 en GitHub (referencia oficial): https://github.com/QwenLM/Qwen3
- llama.cpp (motor de inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (gestor de modelos GGUF): https://ollama.com
