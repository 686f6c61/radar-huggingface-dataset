# yidelink/CittaMitta

## Resumen

CittaMitta es un modelo de lenguaje ultraligero especializado en indonesio, derivado de Qwen/Qwen3.5-0.8B mediante cuantización Q4_K_M y poda de vocabulario (vocabulary pruning) orientada al indonesio. Lo publica el usuario yidelink bajo licencia Apache 2.0 y se distribuye únicamente en formato GGUF, pensado para ejecutarse con llama.cpp y Ollama en CPU, dispositivos móviles Android y entornos de borde con poca memoria.

El modelo conserva unos 697,6 millones de parámetros efectivos tras la poda de vocabulario y ocupa aproximadamente 486,6 MB en disco, lo que lo sitúa en la categoría de modelos de menos de 1.000 millones de parámetros aptos para inferencia local en hardware muy limitado. Su caso de uso principal declarado es la conversación de voz y los asistentes locales en indonesio, con soporte secundario de inglés.

Forma parte de la familia Mitta de modelos GGUF en indonesio, junto a ManoMitta (1,7B) y BudhiMitta (2B), lo que permite escalar en calidad manteniendo el mismo ecosistema de despliegue. Es relevante ahora porque cubre un nicho poco atendido: modelos conversacionales en indonesio con huella de memoria inferior a 500 MB y compatibilidad directa con el stack llama.cpp/Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer, segun metadatos del GGUF) |
| Parametros totales | 697.604.928 (~0,8B; ~698M efectivos tras poda de vocabulario en indonesio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero CittaMitta-0.8B-Q4_K_M.gguf, ~486,6 MB) |

## Arquitectura y entrenamiento

CittaMitta se basa en Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen 3.5 con arquitectura identificada como qwen35 en los metadatos del GGUF. El autor aplica una poda de vocabulario específica para indonesio (denominada variante voice-v4), que reduce el número de parámetros efectivos hasta aproximadamente 698 millones y rebaja el tamaño del fichero cuantizado a unos 486,6 MB en Q4_K_M.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre si hubo un ajuste fino adicional tras la poda de vocabulario. La model card tampoco documenta innovaciones técnicas como decodificación especulativa o atención lineal. Todo lo relativo al proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con foco en diálogo multi-turno.
- Optimizado para conversación de voz (voice chat) y asistentes locales, según la model card.
- Ejecución en CPU y en dispositivos Android mediante llama.cpp y Ollama.
- Modo conversacional integrado en llama-cli mediante la opción -cnv.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada a indonesio e inglés.

## Casos de uso

- Asistente de voz en indonesio en Android: el modelo cabe en menos de 500 MB y puede ejecutarse con llama.cpp en CPU, lo que permite integrarlo en aplicaciones móviles de dictado o chat por voz sin conexión a la nube.
- Chatbot local para atención al cliente en indonesio: con una ventana de 4096 tokens puede mantener conversaciones multi-turno breves en un servidor pequeño o incluso en un portátil sin GPU dedicada.
- Prototipado rápido de asistentes conversacionales: al distribuirse como GGUF Q4_K_M, se carga con una sola línea en Ollama (ollama run hf.co/yidelink/CittaMitta:Q4_K_M) para validar flujos de diálogo antes de invertir en modelos mayores de la familia Mitta.
- Despliegue en entornos de borde sin GPU: aplicaciones de kiosco, dispositivos IoT o Raspberry Pi con RAM limitada donde un modelo de 0,8B cuantizado a 4 bits es viable en CPU.
- Generación de respuestas cortas en inglés e indonesio para sistemas de mensajería: el modelo puede redactar contestaciones breves en un pipeline de automatización de mensajes con latencia baja.
- Base para ajuste fino ligero en indonesio: al estar bajo licencia Apache 2.0 y tener un vocabulario podado al indonesio, sirve como punto de partida para LoRA o fine-tuning en dominios específicos con recursos computacionales modestos.
- Evaluación comparativa dentro de la familia Mitta: permite medir el equilibrio velocidad/calidad frente a ManoMitta (1,7B) y BudhiMitta (2B) en la misma tarea conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere VRAM dedicada; el fichero Q4_K_M ocupa ~486,6 MB y puede residir íntegramente en RAM del sistema o en memoria unificada.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y dispositivos móviles. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, pero no es el escenario objetivo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre, aunque su diseño apunta a ejecución en CPU.
- Opciones de despliegue: llama.cpp (llama-cli con -hf o fichero local), Ollama (ollama run hf.co/yidelink/CittaMitta:Q4_K_M). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que está diseñado para "respons cepat" (respuestas rápidas) en voice chat y CPU, sin cifras concretas.
- Parámetros de muestreo sugeridos por el autor: temperatura 0,5 y top-p 0,9, con contexto de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CittaMitta (0.8B) | ~698M efectivos | 4096 | GGUF Q4_K_M | Apache 2.0 | Ultraligero en indonesio, ~486,6 MB |
| ManoMitta (1.7B) | no disponible | no disponible | GGUF | no disponible | Misma familia, ~1,0 GB, equilibrio velocidad/calidad |
| BudhiMitta (2B) | no disponible | no disponible | GGUF | no disponible | Misma familia, ~1,2 GB, razonamiento más rico |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | safetensors (modelo base) | no disponible | Modelo base sin poda de vocabulario en indonesio |

La comparativa se limita a la familia Mitta y al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,8B parámetros: la capacidad de razonamiento, conocimiento factual y coherencia en conversaciones largas es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación elevado, especialmente fuera de los dominios conversacionales para los que fue diseñado.
- La poda de vocabulario en indonesio puede degradar el rendimiento en inglés o en otros idiomas no contemplados.
- Ventana de contexto de 4096 tokens: insuficiente para tareas que requieran documentos extensos o historiales de conversación largos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia pública de validación por terceros.
- No se han publicado benchmarks, por lo que no es posible verificar empíricamente las afirmaciones de calidad o velocidad de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yidelink/CittaMitta
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- ManoMitta (1.7B): https://huggingface.co/yidelink/ManoMitta
- BudhiMitta (2B): https://huggingface.co/yidelink/BudhiMitta
