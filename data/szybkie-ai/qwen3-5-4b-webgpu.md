# szybkie-ai/Qwen3.5-4B-WebGPU

## Resumen

Qwen3.5-4B-WebGPU es un empaquetado del modelo Qwen/Qwen3.5-4B, desarrollado por el equipo de Qwen y redistribuido por szybkie-ai, preparado específicamente para ejecutarse en el navegador mediante el motor WebGPU de szybkie.ai. El repositorio contiene los pesos del modelo sin modificar en su semántica, pero reorganizados en un formato de 4 bits con una tabla de embeddings compartida (tied embedding table) y una capa de predicción multi-token destinada a decodificación especulativa. El tamaño total del repositorio es de 2,5 GB.

El objetivo del empaquetado es habilitar inferencia local en cliente (navegador) sin depender de servidores, lo que reduce latencia de red y permite escenarios de privacidad donde los datos no salen del dispositivo. El modelo se emplea como modelo de comparación en el chat público de szybkie.ai (Skroot-LM). Es relevante para desarrolladores que quieren evaluar modelos de ~4B parámetros ejecutables vía WebGPU en aplicaciones web, aunque la documentación publicada por el redistribuidor es mínima y no detalla hiperparámetros de cuantización, idiomas ni benchmarks.

La información disponible no incluye detalles sobre la arquitectura interna del modelo base, el número exacto de parámetros activos, la longitud de contexto ni los datos de entrenamiento. Todo lo que no aparece en la model card o en los metadatos de Hugging Face se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | ~4B (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (pesos empaquetados para el motor WebGPU de szybkie.ai); no se especifica el esquema exacto (GPTQ, AWQ, Q4_K, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio del motor WebGPU de szybkie.ai (no se indica si es safetensors, GGUF u otro); tabla de embeddings compartida y capa de predicción multi-token |

## Arquitectura y entrenamiento

La model card indica que se trata del modelo Qwen3.5-4B "sin cambios" en su semántica, empaquetado para el motor WebGPU de szybkie.ai. El empaquetado incluye tres elementos técnicos destacables: pesos en 4 bits, una única tabla de embeddings compartida (tied embedding table) y una capa de predicción multi-token (multi-token-prediction layer) que habilita decodificación especulativa durante la generación. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones arquitectónicas adicionales del modelo base.

El crédito del modelo se atribuye íntegramente al equipo de Qwen; szybkie-ai solo realiza la conversión y el empaquetado. No hay información pública en la ficha sobre el proceso de cuantización (método, calibración, pérdida de precisión) ni sobre el formato binario concreto de los pesos.

## Capacidades

- Generación de texto autoregresiva (capacidad heredada del modelo base Qwen3.5-4B; no se detallan capacidades específicas en la model card).
- Decodificación especulativa mediante capa de predicción multi-token, lo que acelera la generación en el motor WebGPU.
- Ejecución en navegador vía WebGPU, sin servidor backend.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Chat interactivo en navegador: el modelo se usa como referencia en el chat público de szybkie.ai (Skroot-LM) para comparar respuestas generadas localmente en el cliente mediante WebGPU, sin enviar datos a un servidor.
- Aplicaciones web con privacidad de datos: al ejecutarse íntegramente en el navegador, permite procesar texto del usuario (por ejemplo, borradores o notas) sin que salga del dispositivo, adecuado para herramientas de escritura o resumen en entornos sensibles.
- Asistentes embebidos en documentación técnica: integración en páginas web para responder preguntas sobre contenido local, aprovechando la decodificación especulativa para reducir la latencia percibida en el cliente.
- Prototipado de funcionalidades de IA en front-end: desarrolladores que quieran probar generación de texto en una SPA sin desplegar infraestructura de GPU en servidor.
- Evaluación comparativa de motores WebGPU: el repositorio sirve como modelo de comparación para medir rendimiento (tokens/s, latencia) de distintos motores de inferencia en navegador.
- Educación y demostraciones: mostrar inferencia de un LLM de ~4B en un navegador estándar con WebGPU, sin instalación de dependencias nativas.
- Fallback offline en aplicaciones web progresivas (PWA): una vez descargado el modelo (2,5 GB), la generación puede funcionar sin conexión si el motor lo soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado en 4 bits y ocupar 2,5 GB el repositorio, se estima un uso de memoria en torno a 3-4 GB durante la inferencia (pesos más buffers de contexto y KV cache); cifra no confirmada por el autor.
- GPU recomendadas: no disponible. Al ejecutarse vía WebGPU, requiere un navegador con soporte WebGPU (Chrome, Edge, Safari recientes) y una GPU compatible con esa API.
- GPU de consumo: por el tamaño (2,5 GB en 4 bits), es plausible que quepa en GPUs de consumo con al menos 4-6 GB de VRAM y soporte WebGPU, aunque no hay datos oficiales de compatibilidad.
- Opciones de despliegue: motor WebGPU de szybkie.ai (único formato soportado según la model card); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-WebGPU (este) | ~4B | no disponible | 4 bits (WebGPU) | Apache 2.0 | Hugging Face, motor WebGPU de szybkie.ai |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| Otros modelos ~4B para navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros empaquetados WebGPU comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La model card es mínima: no documenta idiomas, contexto, benchmarks ni esquema de cuantización, lo que dificulta evaluar la pérdida de calidad frente al modelo base.
- La cuantización a 4 bits introduce degradación de precisión respecto a los pesos originales; no se cuantifica el impacto.
- Riesgo de alucinación inherente a los LLM de ~4B; no hay evaluación publicada.
- Requiere un navegador y GPU con soporte WebGPU; no funciona en entornos sin esa API.
- El formato de pesos es específico del motor de szybkie.ai, lo que limita la portabilidad a otras herramientas de inferencia.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de la licencia; debe conservarse el aviso de copyright y el archivo LICENSE del modelo base.
- El modelo base pertenece al equipo de Qwen; cualquier uso debe respetar también las condiciones del repositorio original.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de validación del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/szybkie-ai/Qwen3.5-4B-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Demo / chat de comparación: https://www.szybkie.ai/en/skroot-lm/play/
- Papers, blogs o repos adicionales: no disponibles en la información proporcionada.
