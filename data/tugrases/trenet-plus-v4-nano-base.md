# Tugrases/trenet-plus-v4-nano-base

## Resumen

`trenet-plus-v4-nano-base` es un modelo de lenguaje de tipo base (preentrenado, no ajustado para instrucciones) desarrollado por Tugrases, entrenado desde cero para turco con 23,5 millones de parámetros. Es la versión base sobre la que se construyó el modelo de chat `trenet-plus-v4-nano`, y está pensado para investigación y para fine-tuning con datos propios.

El modelo emplea una arquitectura decoder-only Transformer denominada `trenet4`, con 12 capas, dimensión de modelo de 384 y FFN con activación ReLU². Usa un tokenizador BPE byte-level específico para turco de 8.192 tokens y una ventana de contexto de 2.048 tokens. Se preentrenó con aproximadamente 9.000 millones de tokens (unos 7.000 millones de texto general en turco y unos 2.000 millones de continuación centrada en matemáticas).

Su relevancia radica en ser un modelo pequeño y ligero (repo de 0,1 GB) con licencia MIT, ejecutable incluso en CPU, que sirve como base reproducible para experimentación en turco y para fine-tuning de bajo coste. No es un modelo de chat: no responde preguntas ni sigue instrucciones, solo continúa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`trenet4`), 12 capas, dimensión 384, FFN ReLU² |
| Parametros totales | 23.533.506 (23,5 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer solo decodificador (`trenet4`) con 12 capas, dimensión oculta de 384 y una capa feed-forward con activación ReLU². El tokenizador es un BPE byte-level de 8.192 tokens entrenado específicamente para turco, compartido con la versión de chat. La ventana de contexto es de 2.048 tokens.

El preentrenamiento utilizó aproximadamente 9.000 millones de tokens: alrededor de 7.000 millones de texto general en turco y unos 2.000 millones de una continuación de entrenamiento con mayor peso en matemáticas. No se han publicado detalles sobre la composición exacta del dataset ni sobre técnicas de alineación como RLHF o DPO (al ser un modelo base, no se aplican ajustes de instrucciones). La model card no documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto por continuación de secuencia en turco (modelo base, sin ajuste de instrucciones).
- Modelado de lenguaje y puntuación de secuencias mediante log-probabilidades.
- Capacidad básica de aritmética de un dígito: en la prueba `"3 + 5 ="` con decodificación greedy, acertó 74 de 77 preguntas.
- Buen punto de partida para fine-tuning supervisado con datos propios en turco.
- No soporta tool calling ni function calling de forma nativa.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión o audio.
- Soporte multilingüe limitado al turco.

## Casos de uso

- Fine-tuning para chat o asistentes en turco: al ser un modelo base con licencia MIT y solo 23,5 millones de parámetros, se puede ajustar con datasets propios de conversación usando el formato de plantilla documentado (`<|user|>`, `<|assistant|>`, `<|endoftext|>`).
- Investigación en modelos de lenguaje para turco: sirve como referencia reproducible de bajo coste para estudiar escalado, tokenización BPE específica y comportamiento en benchmarks turcos.
- Experimentación en entornos sin GPU: el modelo cabe en CPU y ocupa 0,1 GB, lo que permite prototipado rápido y pruebas de concepto en portátiles o contenedores ligeros.
- Generación de texto de dominio específico tras fine-tuning: por ejemplo, completar plantillas de documentación técnica o descripciones de producto en turco entrenando con corpus del sector.
- Evaluación de técnicas de preentrenamiento: su tamaño reducido permite ejecutar ablaciones completas (cambios de tokenizador, datos, hiperparámetros) en tiempos asequibles.
- Base para destilación o modelos educativos: útil como modelo de referencia para enseñar conceptos de arquitectura Transformer y flujo de entrenamiento en turco.
- Clasificación y puntuación de texto en turco: mediante log-probabilidades de continuación se pueden construir clasificadores zero-shot o few-shot (como los benchmarks XCOPA-TR o Belebele-TR reportados).

## Benchmarks y rendimiento

Resultados publicados en la model card (0-shot, log-probabilidad):

| Benchmark | Azar | `v4-nano-base` | `v4-nano` (chat) |
|---|---:|---:|---:|
| XCOPA-TR | 50,0 % | 54,6 % | 55,0 % |
| HellaSwag-TR | 25,0 % | 26,6 % | 25,4 % |
| WinoGrande-TR | 50,0 % | 49,6 % | 47,1 % |
| ARC-Challenge-TR | 25,0 % | 26,5 % | 24,9 % |
| Belebele-TR | 25,0 % | 31,7 % | 29,9 % |
| TurkishMMLU | 20,0 % | 19,8 % | 20,6 % |
| Media (6 primeros) | 32,5 % | 34,8 % | 33,8 % |
| ARC-Easy-TR | 25,0 % | 36,1 % | 33,4 % |
| PIQA-TR | 50,0 % | 58,0 % | 56,9 % |
| Media (8) | 33,8 % | 37,9 % | 36,7 % |

Media 5-shot sobre los 8 tests: `v4-nano-base` 37,7 %, `v4-nano` 36,8 %. En tareas de log-probabilidad el modelo base supera ligeramente al de chat, ya que el ajuste de conversación sacrifica algo de modelado de lenguaje general. El autor indica que a este tamaño todos los modelos quedan cerca del nivel de azar en estas pruebas.

Prueba de suma de un dígito en formato `"3 + 5 ="` con decodificación greedy: 74 aciertos de 77.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en FP32 (23,5 millones de parámetros × 4 bytes ≈ 94 MB de pesos más buffers), y aún menos con cuantización.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Funciona en GPUs consumer de gama baja (por ejemplo GTX 1650, RTX 3050) y también en CPU.
- Cabe sin problema en cualquier GPU consumer, incluso integradas.
- Opciones de despliegue: el repositorio incluye código propio (`trenet/`, `generate.py`) que se ejecuta con `torch`, `tokenizers` y `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo indica que funciona en CPU si no hay GPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de referencia en la información disponible. El único punto de comparación documentado es la versión de chat del mismo autor:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `trenet-plus-v4-nano-base` | 23,5 M | 2.048 | MIT | Hugging Face (Tugrases) |
| `trenet-plus-v4-nano` (chat) | 23,5 M | 2.048 | MIT | Hugging Face (Tugrases) |

## Limitaciones y advertencias

- No es un modelo de chat: no responde preguntas ni sigue instrucciones; solo continúa texto.
- Entrenado con texto web sin filtrar, por lo que puede generar contenido incorrecto o inapropiado; el autor desaconseja su uso en aplicaciones serias.
- Riesgo alto de alucinación y de afirmaciones erróneas, inherente a un modelo de 23,5 millones de parámetros.
- Solo soporta turco; no hay capacidades multilingües documentadas.
- Ventana de contexto limitada a 2.048 tokens.
- Rendimiento cercano al azar en la mayoría de benchmarks estándar, como reconoce el propio autor.
- No se han publicado detalles del dataset de entrenamiento, lo que dificulta auditar sesgos o procedencia de los datos.
- Licencia MIT: permite uso comercial, modificación y distribución, con la única condición de conservar el aviso de copyright.
- No se documentan cuantizaciones ni integración con frameworks de despliegue estándar (vLLM, llama.cpp, Ollama), lo que limita su uso en producción sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-nano-base
- Versión de chat: https://huggingface.co/Tugrases/trenet-plus-v4-nano
