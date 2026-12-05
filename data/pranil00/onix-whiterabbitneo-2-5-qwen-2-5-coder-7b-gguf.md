# pranil00/ONIX-WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B-GGUF

## Resumen

ONIX-WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B, publicada por el usuario pranil00 bajo la etiqueta de la comunidad ONIX. El modelo base es un fine-tuning de Qwen 2.5 Coder 7B orientado a ciberseguridad ofensiva y defensiva, desarrollado por WhiteRabbitNeo. Esta versión cuantizada busca facilitar el despliegue local del modelo en hardware de consumo mediante llama.cpp y Ollama.

El paquete ocupa 4,36 GB en disco en su variante Q4_K_M, lo que permite ejecutarlo en GPUs de consumo con 8 GB de VRAM o incluso en CPU con suficiente RAM. La licencia declarada es Apache 2.0, heredada del modelo base. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026.

La relevancia de esta ficha radica en que ofrece una vía práctica para probar localmente un modelo especializado en seguridad sin necesidad de infraestructura de datacenter, aunque con las limitaciones propias de una cuantización de 4 bits y de un modelo de 7B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen 2.5 Coder 7B) |
| Parametros totales | 7B (aproximado, heredado del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B es un fine-tuning de Qwen 2.5 Coder 7B, un transformer decoder-only con atención completa estándar. Qwen 2.5 Coder 7B fue entrenado originalmente por Alibaba con un corpus mixto de código y texto, e incluye mejoras en razonamiento de código y soporte de tool calling. WhiteRabbitNeo aplicó un fine-tuning adicional orientado a dominios de ciberseguridad (explotación, análisis de vulnerabilidades, scripting ofensivo y defensivo).

La información disponible no detalla el número de tokens de entrenamiento del fine-tuning, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica si el modelo base incorpora decodificación especulativa u otras optimizaciones de inferencia. La cuantización Q4_K_M fue realizada con llama.cpp y verificada como conversión auténtica de tensores según la model card, aunque no se aportan métricas de perplejidad ni de degradación respecto al modelo en precisión completa.

## Capacidades

- Generación de texto y código, con especialización declarada en tareas de ciberseguridad (análisis de vulnerabilidades, scripting de exploits, auditoría).
- Razonamiento sobre código en múltiples lenguajes, heredado de Qwen 2.5 Coder.
- Soporte de tool calling y function calling (heredado del modelo base Qwen 2.5 Coder, aunque no verificado en esta cuantización).
- Capacidad de razonamiento multi-paso y uso en agentes, sujeta a la ventana de contexto del modelo base (no confirmada aquí).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo thinking explícito en la model card de esta cuantización.

## Casos de uso

- Auditoría de código local: el modelo puede revisar repositorios en busca de patrones inseguros y sugerir correcciones, ejecutándose en una estación de trabajo con GPU de consumo gracias a los 4,36 GB del GGUF.
- Pruebas de penetración asistidas: generación de scripts de reconocimiento y explotación en entornos de laboratorio controlados, con la ventaja de que el modelo corre en local y no envía datos a la nube.
- Formación en ciberseguridad: uso como asistente para explicar vulnerabilidades y construir ejercicios prácticos en entornos aislados, sin coste de API.
- Análisis de logs y tráfico: el modelo puede resumir y clasificar eventos de seguridad en pipelines locales, integrándose vía llama.cpp u Ollama en scripts de automatización.
- Desarrollo de herramientas de seguridad: generación de código auxiliar (parsers, wrappers, scripts de automatización) en un entorno de desarrollo con Ollama como backend.
- Prototipado offline en entornos air-gapped: al ser un GGUF local, permite desplegar un asistente de código y seguridad en máquinas sin conexión a internet, algo crítico en entornos clasificados.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de Q4_K_M frente al modelo base en tareas de código y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (pesos de 4,36 GB más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ámbito profesional, A100 o H100 para mayor throughput, aunque el modelo es pequeño para estas GPUs.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060, etc.). También puede ejecutarse en CPU con 8-16 GB de RAM.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp (llama-cli), y potencialmente otros runners compatibles con GGUF como llama-cpp-python o LM Studio. No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B-GGUF | 7B | No disponible | Apache 2.0 | GGUF Q4_K_M | Cuantizacion de comunidad, 0 descargas |
| WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B (base) | 7B | No disponible | Apache 2.0 | Safetensors | Modelo original sin cuantizar, mayor precision |
| Qwen 2.5 Coder 7B (original) | 7B | 128K (segun documentacion publica de Qwen) | Apache 2.0 | Safetensors, GGUF | Modelo generalista de codigo, sin especializacion en seguridad |
| Otras cuantizaciones GGUF de WhiteRabbitNeo | 7B | No disponible | Apache 2.0 | GGUF Q4_K_M, Q5_K_M, etc. | Alternativas de otros publicadores; no verificadas en esta busqueda |

## Limitaciones y advertencias

- Es una cuantización de 4 bits: puede degradar la calidad en tareas de razonamiento complejo o generación de código largo respecto al modelo en precisión completa.
- El modelo base está especializado en ciberseguridad ofensiva; su uso para actividades no autorizadas puede ser ilegal. Requiere supervisión y marcos éticos claros.
- Riesgo de alucinación inherente a modelos de 7B, especialmente en explicaciones técnicas detalladas o referencias a CVEs concretos.
- La model card no documenta sesgos conocidos, idiomas soportados ni evaluación de seguridad.
- El repositorio tiene cero descargas y cero likes, y fue creado recientemente; no hay evidencia de validación por parte de la comunidad.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones del fine-tuning original de WhiteRabbitNeo para uso comercial.
- No se garantiza soporte de tool calling en esta cuantización concreta; debe validarse empíricamente.
- La ventana de contexto efectiva no está confirmada en esta ficha; el modelo base Qwen 2.5 Coder soporta contextos largos, pero la cuantización y el runner pueden limitarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B-GGUF
- Modelo base: https://huggingface.co/WhiteRabbitNeo/WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B
- Qwen 2.5 Coder (modelo original): https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
