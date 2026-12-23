# wakamex/redreed-distilroberta-gguf

## Resumen

`wakamex/redreed-distilroberta-gguf` es una cuantización en formato GGUF de DistilRoBERTa (modelo base `distilbert/distilroberta-base`, 82,17 millones de parámetros) publicada por el usuario wakamex como componente auxiliar de su proyecto `redreed`. El modelo no está entrenado específicamente para ninguna tarea nueva: se trata del DistilRoBERTa original con los pesos redondeados a 4 bits (formato Q4_0 de ggml) y sin la tabla de segmentos (que estaba a ceros), pensado para ser consumido únicamente por la herramienta `redreed`.

El problema que aborda es la desambiguación de homógrafos en inglés, en concreto la palabra "read", que puede pronunciarse "red" (pasado) o "reed" (presente). `redreed` aplica reglas gramaticales para la mayoría de los casos y recurre a este modelo de lenguaje enmascarado (pipeline `fill-mask`) para resolver los restantes. Según la model card, sobre 400 frases extraídas de respuestas de agentes de programación, el sistema acierta 376 veces con el modelo frente a 360 sin él.

Es relevante ahora como ejemplo de cuantización extrema (4 bits) de un modelo pequeño de NLP para integrarlo en una herramienta de texto-a-voz ligera, aunque su alcance es muy limitado: solo se ha probado con `redreed` y no tiene uso general documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, destilación de RoBERTa) |
| Parametros totales | 82.169.433 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base DistilRoBERTa usa 512 tokens, pero no se indica en la ficha) |
| Tipos de cuantizacion | Q4_0 (pesos redondeados a 4 bits; resto de tensores en 32 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo, 48.184.000 bytes) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `distilbert/distilroberta-base` (revision `fb53ab8`), un transformer encoder de tipo RoBERTa destilado por DistilBERT. No se ha realizado ningún entrenamiento adicional para la tarea de desambiguación de "read": la model card indica explícitamente que "no tiene entrenamiento para esta palabra". Las únicas modificaciones respecto al original son el redondeo de los pesos a 4 bits en el formato Q4_0 de ggml y la eliminación de la tabla de segmentos (que era todo ceros).

La conversión se realiza con el script `tools/convert.py` del repositorio `redreed`, que es determinista: ejecutarlo de nuevo produce exactamente los mismos bytes. No se documentan datos de entrenamiento propios, técnicas de RLHF/DPO ni innovaciones técnicas más allá de la propia cuantización.

## Capacidades

- Relleno de máscaras (fill-mask) en inglés, heredado de DistilRoBERTa.
- Desambiguación de homógrafos en el contexto específico de la palabra "read" ("red" frente a "reed"), como componente de `redreed`.
- Generación de texto: no disponible (es un modelo encoder, no causal).
- Razonamiento, código y matemáticas: no disponible como capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Desambiguación de "read" en pipelines de texto-a-voz: integrado en `redreed`, el modelo recibe una frase con "read" y ayuda a decidir si debe pronunciarse "red" o "reed", complementando las reglas gramaticales de la herramienta.
- Preprocesado de texto para síntesis de voz en inglés: como paso previo a un TTS, se usa para marcar la pronunciación correcta de homógrafos antes de generar el audio.
- Evaluación de cuantización extrema: sirve como caso práctico para medir el impacto de redondear pesos a 4 bits en un modelo pequeño de fill-mask, comparando el rendimiento con el DistilRoBERTa original.
- Procesamiento local de bajo coste: al ocupar 48 MB en GGUF, puede ejecutarse en entornos con recursos muy limitados (CPU, dispositivos embebidos) donde no cabe el modelo en fp32.
- Integración en herramientas de accesibilidad: ayuda a generar lecturas por voz más naturales de textos en inglés que contienen "read" en contextos ambiguos.
- Referencia para reproducibilidad de cuantizaciones: el script de conversión determinista permite replicar el archivo byte a byte, útil para auditar pipelines de cuantización GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta una métrica específica de la tarea:

| Metrica | Valor |
|---|---|
| Aciertos en 400 frases de respuestas de agentes de programación (con modelo) | 376 / 400 |
| Aciertos en las mismas 400 frases (solo reglas, sin modelo) | 360 / 400 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un archivo GGUF de 48.184.000 bytes (~46 MB), cabe holgadamente en cualquier GPU consumer; también puede ejecutarse en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU con soporte ggml/llama.cpp es suficiente. No se requieren A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en hardware embebido.
- Opciones de despliegue: el autor solo lo ha probado con `redreed`; no se documenta compatibilidad con vLLM, Ollama, TGI ni llama.cpp genérico (aunque el formato GGUF es el de ggml).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wakamex/redreed-distilroberta-gguf | 82,17 M | No disponible | 376/400 en tarea "read" (con reglas) | Apache 2.0 | Hugging Face (GGUF) |
| distilbert/distilroberta-base | 82,17 M | 512 tokens (modelo base) | No disponible en la ficha | Apache 2.0 | Hugging Face (safetensors) |
| Modelos fill-mask comparables (p. ej. roberta-base) | ~125 M | 512 tokens | No disponible | MIT | Hugging Face |

La comparativa se limita a señalar que este modelo es una versión cuantizada del propio DistilRoBERTa base; no se dispone de datos de rendimiento de alternativas en la misma tarea específica.

## Limitaciones y advertencias

- El modelo no ha sido entrenado para la tarea de desambiguación de "read"; su utilidad depende de las capacidades generales de fill-mask de DistilRoBERTa.
- Solo se ha probado con la herramienta `redreed`; no hay garantías de comportamiento correcto en otros contextos o pipelines.
- Solo soporta inglés.
- Riesgo de alucinación y sesgos: los propios de DistilRoBERTa, no evaluados en esta ficha.
- La cuantización a 4 bits puede degradar ligeramente la calidad respecto al modelo original en fp32.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (también Apache 2.0).
- No se documentan limitaciones de contexto más allá de las del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wakamex/redreed-distilroberta-gguf
- Repositorio del proyecto redreed: https://github.com/wakamex/redreed
- Script de conversión: https://github.com/wakamex/redreed/blob/main/tools/convert.py
- Modelo base DistilRoBERTa: https://huggingface.co/distilbert/distilroberta-base
- Especificación GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
