# pankajpandey-dev/qwen3.5-2b-hinglish-tools-GGUF

## Resumen

qwen3.5-2b-hinglish-tools-GGUF es un ajuste fino (fine-tune) del modelo multimodal Qwen 3.5 de 2B parámetros, especializado en conversaciones en hinglish (mezcla de hindi e inglés) y en el uso de herramientas (tool calling). Lo publica el usuario pankajpandey-dev en Hugging Face, y el autor indica que el entrenamiento y la conversión a GGUF se han realizado con Unsloth, un framework de ajuste fino eficiente en memoria.

El modelo se distribuye empaquetado en formato GGUF con cuantizaciones Q8_0, Q4_K_M y un fichero mmproj F16 para la torre de visión. Está pensado para ejecutarse en llama.cpp y llama-cpp, con compatibilidad con endpoints, y su principal propósito es ofrecer un asistente bilingüe ligero capable de invocar funciones en flujo de conversación.

Por su tamaño (1.942.653.248 parámetros según metadatos del Hub) y su empaquetado ligero, resulta relevante para desarrolladores que necesitan desplegar un agente conversacional multimodal en entornos con recursos limitados, especialmente en el contexto lingüístico hindi-inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (arquitectura base Qwen3.5; detalles del paper no disponibles en la información proporcionada) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | No es MoE según la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M y F16 (mmproj para visión) |
| Idiomas soportados | No disponible (la card menciona hinglish y el nombre indica especialización en hinglish, pero no se detalla la lista completa) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.5 2B, un modelo multimodal de la familia Qwen de Alibaba, con capacidad de visión demostrada por los tags "vision-language-model" y la presencia del fichero `Qwen3.5-2B.F16-mmproj.gguf`, que contiene el proyector de la torre visual. El ajuste fino se ha realizado con Unsloth, que el autor describe como "2x faster" en el proceso de entrenamiento, y posteriormente se ha convertido a GGUF.

Los datos concretos del entrenamiento (número de tokens, composición del dataset, si hubo RLHF, DPO, SFT u otras técnicas) no están disponibles en la información proporcionada. La card menciona el ajuste fino en "hinglish" y orientado a herramientas, lo que sugiere un dataset de conversaciones con tool calling en ese idioma mixto, pero no se documenta.

## Capacidades

- Generación de texto y conversación multi-turno (tag "conversational").
- Capacidad de visión: el modelo incluye un proyector multimodal (`mmproj`) y puede procesarse con `llama-mtmd-cli`.
- Tool calling / function calling: el nombre y la especialización apuntan a uso de herramientas, aunque la card no detalla el formato soportado.
- Capacidad multilingüe centrada en hinglish.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que permite exponerlo como servicio HTTP.
- Compatible con llama.cpp y llama-cpp, además de Unsloth.
- No se mencionan capacidades de razonamiento extendido, "thinking mode", audio ni otras características adicionales.

## Casos de uso

- Asistente conversacional en hinglish: para aplicaciones de chat dirigidas a usuarios que mezclan hindi e inglés, en sectores como soporte, reservas o consultas rápidas.
- Atención al cliente automatizada: el modelo puede gestionar diálogos multi-turno y, gracias al soporte de tool calling, ejecutar consultas a APIs de pedidos o estado de cuentas.
- Automatización con herramientas: integración en pipelines para que el modelo seleccione y llame a funciones (buscar, consultar bases de datos, enviar notificaciones) a partir de la intención del usuario.
- Procesamiento de imagen + pregunta: con el mmproj multimodal, se pueden hacer preguntas sobre capturas, recibos o documentos escaneados y obtener respuestas en hinglish.
- Despliegue en dispositivos con recursos limitados: al ser un GGUF cuantizado (Q4_K_M y Q8_0), puede ejecutarse en portátiles con GPU consumer o incluso en entornos CPU mediante llama.cpp.
- Prototipado de agentes con Unsloth: útil para validar rápidamente un asistente de funciones antes de invertir en un modelo mayor.
- Investigación sobre ajuste fino multilingüe: referencia para estudiar cómo Unsloth permite adaptar modelos de 2B a dominios herramienta+hinglish.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para Q4_K_M (aproximadamente 4 GB en disco por el tamaño del repo de 4.1 GB) se estima inferencia en torno a 3-5 GB de VRAM incluyendo overhead del runner; para Q8_0, del orden de 2-4 GB adicionales según implementación. No se proporcionan cifras oficiales del autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores son suficientes para Q4_K_M y Q8_0; en servidores, A10, A100 o H100 ofrecen margen amplio. No se detallan métricas oficiales.
- Consumer GPU: el modelo cabe cómodamente en cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones ofrecidas; en Q4_K_M podría caber incluso en tarjetas de 4 GB en CPU-offload parcial.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), llama-cpp, y Ollama (con matiz importante: Ollama no soporta ficheros mmproj separados, por lo que requiere crear un modelo unificado bf16 a partir del Modelfile, según indica la card).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3.5-2b-hinglish-tools-GGUF | 1.942.653.248 | No disponible | No disponible | GGUF | Fine-tune multimodal con tool calling en hinglish |
| Qwen 3.5 2B (base) | ~2B | No disponible en esta ficha | No disponible en esta ficha | Múltiples (incluye safetensors/GGUF por la comunidad) | Modelo base sin ajuste a hinglish ni foco en herramientas |
| Modelos de 2B tipo Llama 3.2 / Gemma 2B | ~2B | No disponible en esta ficha | Sujeta a la licencia de cada familia | GGUF, safetensors | Alternativas de tamaño similar; no especializadas en hinglish |

No hay datos de benchmarks que permitan comparar rendimiento numérico entre el fine-tune y sus alternativas.

## Limitaciones y advertencias

- Licencia: no disponible en la información proporcionada; antes de uso comercial, el desarrollador debe verificar la licencia del modelo base Qwen 3.5 y las condiciones del fine-tune.
- Riesgo de alucinación: casos típicos de modelos de 2B en tool calling; valida las llamadas a funciones antes de ejecutarlas en producción.
- Cobertura lingüística: la card no detalla la lista de idiomas; si se usa fuera de hinglish, conviene evaluar la degradación de calidad.
- Longitud de contexto: no disponible; no asumas ventanas largas sin verificarlo empíricamente.
- Multimodalidad en Ollama: la card advierte explícitamente que Ollama no soporta mmproj separados; hay que crear un modelo unificado bf16, lo que incrementa los requisitos de disco y VRAM.
- Repositorio muy reciente (creado el 2026-12-27) con 0 descargas y 1 like: aún no hay validación comunitaria ni evidencia pública de calidad.
- El pipeline no está declarado en el Hub y faltan datos de contexto, licencia y benchmarks; trátese como un experimento o prototipo.

## Enlaces

- Hugging Face: https://huggingface.co/pankajpandey-dev/qwen3.5-2b-hinglish-tools-GGUF
- Repositorio de Unsloth (mencionado en la card): https://github.com/unslothai/unsloth
- Repositorio de llama.cpp (referencia para llama-cli y llama-mtmd-cli): no disponible en la información proporcionada (tag "llama.cpp" en el Hub apunta a este ecosistema)
