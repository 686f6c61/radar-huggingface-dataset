# syui/ai-origin

## Resumen

Ai Origin es un modelo de lenguaje de 15,7 millones de parámetros entrenado desde cero por el desarrollador syui, sin reutilizar pesos ni tokenizador de terceros. Se trata de un transformer de arquitectura Llama (8 capas, 384 dimensiones, 6 cabezas de atención, feed-forward de 1024 y contexto de 256 tokens) con tokenizador SentencePiece BPE de 4096 tokens entrenado sobre el mismo corpus. Su objetivo no es la conversación ni el razonamiento general, sino la continuación de historias cortas en inglés.

El modelo se entrenó exclusivamente con el dataset TinyStories V2 (generado con GPT-4), un corpus sintético diseñado para estudiar cómo modelos muy pequeños adquieren coherencia narrativa y gramatical básica. Es relevante como pieza educativa y de investigación: permite reproducir de principio a fin el pipeline de entrenamiento (tokenizador, arquitectura, datos, empaquetado en GGUF) en un tamaño que cabe en cualquier portátil.

Se distribuye como un único archivo GGUF de 30 MiB en precisión F16, listo para ejecutarse con llama.cpp mediante el comando `llama completion`. La licencia es MIT, lo que facilita su reutilización y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 8 capas, 384 dimensiones, 6 cabezas, feed-forward 1024 |
| Parametros totales | 15.735.168 (15,7 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 en el repo; compatible con las cuantizaciones que soporta llama.cpp (Q4, Q5, Q8, etc.) al convertir el GGUF |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (`ai-origin.gguf`, 30 MiB, F16) |

## Arquitectura y entrenamiento

Transformer decoder-only de estilo Llama con 8 capas, dimensión de modelo 384, 6 cabezas de atención y capa feed-forward de 1024. La ventana de contexto es de 256 tokens, suficiente para historias cortas pero muy limitada para cualquier tarea que requiera memoria extendida. El tokenizador es un SentencePiece BPE de 4096 tokens entrenado sobre el mismo corpus que el modelo, lo que reduce el vocabulario y el tamaño del embedding.

El entrenamiento se realizó desde cero (sin inicialización desde pesos preentrenados) sobre TinyStories V2, un dataset de historias infantiles sintéticas generadas con GPT-4. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se mencionan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en inglés: continuación de historias cortas a partir de un prompt.
- Coherencia narrativa básica y gramática simple, propias de un modelo entrenado con TinyStories.
- No soporta conversación multi-turno ni formato de chat.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (idioma declarado en la model card).
- Sin capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: permite reproducir el pipeline completo (tokenizador, arquitectura, datos, empaquetado GGUF) en un tamaño manejable para estudiar cómo emergen habilidades narrativas con muy pocos parámetros.
- Generación de cuentos cortos para prototipos: con prompts del tipo "Once upon a time", el modelo produce continuaciones de 100-150 tokens útiles para demos de generación de texto en aplicaciones infantiles o de ejemplo.
- Benchmark de infraestructura de inferencia: al ser un GGUF de 30 MiB, sirve para validar instalaciones de llama.cpp, medir latencia en CPU/GPU y probar pipelines de despliegue antes de pasar a modelos mayores.
- Pruebas de cuantización: permite comparar el impacto de distintas cuantizaciones (Q4, Q5, Q8) sobre la calidad narrativa en un modelo donde el efecto es medible rápidamente.
- Generación de datos sintéticos simples: puede usarse para producir pequeñas historias de relleno o ejemplos de texto en inglés en pipelines de prueba.
- Docencia y talleres de IA: su tamaño reducido y su entrenamiento documentado desde cero lo hacen adecuado para explicar tokenización BPE, arquitectura Llama y formato GGUF en cursos prácticos.
- Validación de herramientas de compatibilidad GGUF: útil para comprobar que un parser, un servidor o un cliente compatible con GGUF lee correctamente metadatos y tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (30 MiB de pesos más overhead de contexto y KV cache); en cuantizaciones Q4/Q8 ocupa menos de 20 MiB.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere GPU dedicada, funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, integradas) y en Raspberry Pi o portátiles sin GPU.
- Opciones de despliegue: llama.cpp (comando `llama completion`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño (15,7 M de parámetros) se espera generación en tiempo real incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ai Origin (syui) | 15,7 M | 256 | TinyStories V2, desde cero | MIT | GGUF en Hugging Face |
| TinyStories-1M (Ronen Eldan et al.) | ~1 M | no disponible en esta ficha | TinyStories | no disponible | Hugging Face |
| TinyStories-33M (Ronen Eldan et al.) | ~33 M | no disponible en esta ficha | TinyStories | no disponible | Hugging Face |
| SmolLM-135M (Hugging Face) | 135 M | 2048 | corpus web y código | Apache 2.0 | Hugging Face |

La comparación se ofrece a título orientativo: Ai Origin se sitúa en la misma familia de modelos pequeños entrenados con TinyStories, con la particularidad de usar arquitectura Llama, tokenizador propio y empaquetado GGUF listo para llama.cpp. Los datos de los modelos comparables no provienen de la información proporcionada en esta búsqueda y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo extremadamente pequeño (15,7 M de parámetros): no razona, no responde preguntas ni mantiene conversaciones; solo continúa historias cortas en inglés.
- Ventana de contexto de 256 tokens: insuficiente para documentos, diálogos largos o tareas que requieran memoria extendida.
- Entrenado únicamente con TinyStories V2: el dominio está restringido a historias infantiles sintéticas; el rendimiento fuera de ese dominio será pobre.
- Riesgo de alucinación y de incoherencias gramaticales en prompts fuera de distribución.
- Sesgos: no se documentan sesgos específicos, pero el corpus sintético generado con GPT-4 puede heredar sesgos del modelo generador.
- Licencia MIT: permite uso comercial y modificación sin restricciones, siempre que se conserve el aviso de copyright.
- No apto para producción en tareas de atención al cliente, código, matemáticas o cualquier aplicación que requiera fiabilidad factual.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en la comunidad ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/syui/ai-origin
- Dataset TinyStories V2: https://huggingface.co/datasets/roneneldan/TinyStories
