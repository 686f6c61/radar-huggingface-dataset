# noahdeangelis/Pluto-2-Chat-0.3B-GGUF

## Resumen

Pluto 2.0 es un modelo de lenguaje causal de aproximadamente 303 millones de parámetros desarrollado por Opellect (Noah De Angelis). Se presenta como la primera gran iteración de la serie Pluto y está diseñado específicamente para inferencia en el borde (edge inference), es decir, su despliegue en equipos de escritorio, portátiles y dispositivos con recursos computacionales limitados. Frente a Pluto 1, esta versión incorpora capacidades de seguimiento de instrucciones y conversación.

El modelo se entrenó desde cero sobre unos 12.000 millones de tokens con una mezcla orientada a texto educativo en inglés, código Python y matemáticas. Su ventana de contexto es de 2.048 tokens, lo que lo sitúa en la gama baja de longitud de contexto y lo hace adecuado para interacciones breves más que para sesiones extensas de programación o conversaciones de contexto largo.

La ficha corresponde a la variante cuantizada en formato GGUF publicada en el Hub bajo licencia Apache 2.0, lo que facilita su integración en entornos locales y su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (no se detalla configuración interna) |
| Parametros totales | 303.350.784 (aproximadamente 0,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF (niveles de cuantización específicos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también disponible en transformers según metadatos) |

## Arquitectura y entrenamiento

Pluto 2.0 es un modelo de lenguaje causal basado en arquitectura transformer, entrenado desde cero (pretraining) sobre aproximadamente 12.000 millones de tokens. La composición del corpus de entrenamiento se distribuye de la siguiente forma: FineWeb-Edu con 9.000 millones de tokens (75 %), StarCoder Python con 2.400 millones de tokens (20 %) y FineMath 4+ con 600 millones de tokens (5 %). Esta mezcla explica su orientación hacia texto educativo en inglés, generación de código Python y tareas matemáticas.

Tras el pretraining, el modelo recibió un ajuste supervisado (supervised fine tuning, SFT) para desarrollar capacidades conversacionales y de seguimiento de instrucciones. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con estilo conversacional tras el ajuste supervisado.
- Seguimiento de instrucciones y mantenimiento de conversaciones multi-turno (limitado por la ventana de 2.048 tokens).
- Generación de código Python, favorecida por el 20 % de tokens de StarCoder Python en el entrenamiento.
- Resolución de tareas matemáticas básicas, apoyada por el corpus FineMath 4+.
- Explicación de conceptos y respuesta a preguntas en lenguaje natural.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Asistente local en equipos de sobremesa: el modelo cabe en memoria de forma holgada gracias a sus 303 millones de parámetros en GGUF, por lo que puede ejecutarse como asistente conversacional en un portátil sin GPU dedicada.
- Generación y autocompletado de fragmentos de código Python: su entrenamiento con 2.400 millones de tokens de StarCoder Python lo hace útil para sugerencias cortas de código en editores o scripts, siempre que la tarea no requiera contexto extenso.
- Tutor de matemáticas básicas: puede explicar conceptos y resolver problemas sencillos en inglés, aprovechando el corpus FineMath 4+, en aplicaciones educativas con interacciones breves.
- Chatbot de soporte para consultas cortas: con 2.048 tokens de contexto puede gestionar intercambios de pocos turnos en inglés, adecuado para FAQs o atención básica en dispositivos con recursos limitados.
- Prototipado rápido de pipelines de generación de texto: al estar en formato GGUF y ser compatible con transformers, sirve para validar flujos de inferencia local antes de escalar a modelos mayores.
- Aplicaciones embebidas o de borde con presupuesto de memoria reducido: su tamaño permite integrarlo en dispositivos con poca RAM o en entornos sin acelerador gráfico, donde modelos de 7B o superiores no caben.
- Filtrado o resumen de textos educativos en inglés: puede resumir o reformular pasajes cortos, aunque la ventana de 2.048 tokens limita la longitud de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,3B en GGUF, la huella en memoria es muy reducida; con cuantizaciones de 4 bits se sitúa en torno a unos cientos de megabytes, aunque no se especifican tamaños exactos por archivo en la información disponible.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente, aunque no hay recomendaciones oficiales publicadas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y derivados (Ollama, entre otros); también se indica compatibilidad con la librería transformers y con endpoints compatibles según los metadatos del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pluto 2.0 Chat 0.3B GGUF | 303M | 2.048 tokens | Apache 2.0 | Enfoque en inglés, Python y matemáticas; edge inference |
| Qwen2.5-0.5B | 0,5B | 32.768 tokens | Apache 2.0 | Mayor contexto y multilingüe; referencia habitual en la gama sub-1B |
| SmolLM2-360M | 360M | 8.192 tokens | Apache 2.0 | Modelo compacto de Hugging Face con contexto superior |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens | Apache 2.0 | Más parámetros, contexto equivalente |

Los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada; se incluyen como referencia orientativa de la categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse principalmente con FineWeb-Edu en inglés hereda los sesgos típicos de ese corpus.
- Riesgo de alucinación: elevado en un modelo de 0,3B entrenado con 12.000 millones de tokens; no debe usarse en tareas que exijan precisión factual sin verificación.
- Limitaciones de contexto: la ventana de 2.048 tokens restringe sesiones de programación extensas y conversaciones largas, tal como advierte la propia model card.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se respeten las condiciones de atribución de la licencia.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad; conviene evaluarlo internamente antes de desplegarlo. No se documentan técnicas de alineación más allá del SFT, por lo que el control de respuestas dañinas es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/noahdeangelis/Pluto-2-Chat-0.3B-GGUF
- Página del proyecto en Opellect: https://opellect.com/ai/pluto
