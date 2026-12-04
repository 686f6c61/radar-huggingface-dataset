# Recallic/recallic-update-classifier

## Resumen

recallic-update-classifier es un modelo de clasificación de texto desarrollado por Recallic, una empresa de memoria a largo plazo autoalojada para agentes de IA. Se trata de un ajuste fino del cross-encoder `cross-encoder/nli-deberta-v3-base`, un transformer encoder basado en DeBERTa-v2 con 184 millones de parámetros. Su función es muy concreta: dado un par de mensajes enviados por el mismo usuario en momentos distintos (uno anterior y otro posterior) junto con la pregunta que se está respondiendo, el modelo estima la probabilidad de que el mensaje posterior invalide el anterior como respuesta vigente.

El problema que resuelve es el de las actualizaciones implícitas de hechos en sistemas de memoria conversacional. Muchos cambios de información no llevan palabras de cambio explícitas ("ahora", "ya no", "en vez de"): un usuario puede decir "voy al trabajo en autobús cada mañana" y semanas después "últimamente voy al trabajo en metro". Un sistema de recuperación de memoria ingenuo mantendría ambos hechos como válidos y podría responder con el obsoleto. Este clasificador detecta ese tipo de reemplazo semántico sin depender de marcadores léxicos.

Es relevante para desarrolladores que construyen agentes con memoria persistente, porque permite un modo de recuperación "cauteloso" que descarta hechos superados antes de pasarlos al generador. El modelo es pequeño (0,7 GB en el repositorio), está licenciado bajo Apache-2.0 y se ejecuta en CPU o en GPU de consumo, lo que lo hace viable como componente de un pipeline de agentes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2), cross-encoder con clasificación de 2 etiquetas |
| Parametros totales | 184.423.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base DeBERTa-v3 acepta hasta 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un encoder pequeño es cuantificable a int8/fp16 con herramientas estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `cross-encoder/nli-deberta-v3-base`, un cross-encoder de inferencia de lenguaje natural construido sobre DeBERTa-v2. La elección de un cross-encoder es deliberada: a diferencia de un bi-encoder, que codifica cada texto por separado, el cross-encoder procesa la pregunta y ambos mensajes conjuntamente, lo que permite modelar la interacción entre el hecho anterior, el hecho posterior y la pregunta que se quiere responder. La salida es una clasificación binaria: 0 = "se mantiene" (ambos pueden ser ciertos, es un hecho de otra persona o nada ha cambiado todavía) y 1 = "reemplaza".

El ajuste fino se realizó durante 3 épocas con learning rate 2e-5, batch de 16 y precisión fp32, sobre 4.864 pares generados por modelos de pesos abiertos (`openai/gpt-oss-120b` y `qwen/qwen3.8-27b`). Cada etiqueta se fijó según cómo se solicitó el par (reemplaza, aún no cambiado, ambos ciertos, hecho de otra persona), y se añadió una copia invertida de cada par "reemplaza" etiquetada como 0 para evitar que el modelo aprendiera atajos posicionales. Los pares de actualización implícita y de apariencia similar fueron verificados por el otro modelo y solo se conservaron cuando este coincidía con la etiqueta. El 10 % de las personas (personas sintéticas de usuario) se reservó para validación. El código de entrenamiento está publicado en el repositorio de GitHub de Recallic.

## Capacidades

- Clasificación binaria de reemplazo de hechos: dada una pregunta y dos mensajes del mismo usuario, devuelve la probabilidad de que el mensaje posterior invalide el anterior.
- Detección de actualizaciones implícitas sin palabras de cambio, como el paso de "autobús" a "metro" en el ejemplo de la model card.
- Distinción entre reemplazo real y coexistencia de hechos: maneja el caso de "ambos pueden ser ciertos", el de "hecho de otra persona" y el de "aún no ha cambiado nada".
- Umbral operativo definido por el autor: una puntuación de 0,8 o superior se interpreta como "reemplaza".
- Integración en pipelines de memoria de agentes: pensado para el modo de recuperación cauteloso de Recallic.
- No soporta tool calling, generación de texto, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un clasificador.
- Capacidad multilingüe: no, únicamente inglés.

## Casos de uso

- Memoria a largo plazo en agentes conversacionales: el clasificador se intercala en la fase de recuperación para descartar hechos que un mensaje posterior ha dejado obsoletos, de modo que el generador reciba solo la información vigente. Es su caso de uso nativo y el que motivó su entrenamiento.
- Asistentes personales con preferencias cambiantes: si un usuario indica que ha cambiado de ciudad, de trabajo o de rutina, el modelo detecta el reemplazo aunque no use palabras de cambio y evita que el asistente responda con datos antiguos.
- Sistemas de atención al cliente con historial: permite mantener actualizado el perfil del cliente (dirección, plan contratado, canal de contacto preferido) sin que el agente recupere versiones anteriores del dato.
- Deduplicación semántica de hechos en bases de conocimiento personales: al ingerir notas o mensajes nuevos, el clasificador señala qué entradas previas deben marcarse como superadas, reduciendo el ruido en la recuperación.
- Moderación de coherencia en chatbots de larga duración: detecta contradicciones entre turnos y permite que el sistema pida confirmación al usuario antes de fijar un hecho nuevo.
- Evaluación de pipelines de memoria: sirve como componente de referencia para medir si un sistema de memoria basado en recuperación simple está sirviendo hechos obsoletos; el autor reporta una reducción de respuestas erróneas de 26 a 11 en 240 escenarios con el clasificador activado.
- Filtrado previo en sistemas RAG sobre conversaciones: antes de construir el contexto, se aplica el clasificador a los pares de hechos candidatos para eliminar los superados, reduciendo el número de tokens de contexto y las contradicciones.

## Benchmarks y rendimiento

El autor publica una evaluación cualitativa sobre 240 escenarios de actualización escritos de forma independiente por otra familia de modelos (Gemini), nunca usados en entrenamiento, dentro del modo cauteloso de recuperación de Recallic:

| Metrica | Sin clasificador | Con clasificador |
|---|---|---|
| Respuestas incorrectas | 26 | 11 |
| Respuestas correctas | 162 | 165 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El protocolo completo por lotes está en el repositorio de evaluación del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,74 GB de pesos; en fp16, unos 0,37 GB; en int8, unos 0,18 GB. Con overhead de activaciones y batch pequeño, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque el modelo es lo bastante pequeño como para que la GPU no sea determinante.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (TEI) de Hugging Face para servir clasificadores, ONNX Runtime, y conversión a GGUF para llama.cpp si se desea ejecución en CPU. No es un modelo generativo, por lo que vLLM y TGI no son la vía natural.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de un encoder de 184 M de parámetros con entradas cortas, se espera una latencia de milisegundos por par en GPU y de decenas de milisegundos en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| recallic-update-classifier | 184 M | no disponible (base 512 tokens) | Clasificación de reemplazo de hechos | Apache-2.0 | Hugging Face |
| cross-encoder/nli-deberta-v3-base | 184 M | 512 tokens | NLI de 3 clases (entailment, neutral, contradiction) | Apache-2.0 | Hugging Face |
| cross-encoder/nli-deberta-v3-small | ~70 M | 512 tokens | NLI de 3 clases | Apache-2.0 | Hugging Face |

La alternativa más directa es el propio modelo base: un NLI genérico de DeBERTa-v3 puede detectar contradicciones entre dos frases, pero no está especializado en el formato pregunta-mensaje anterior-mensaje posterior ni en distinguir "aún no ha cambiado" de "reemplaza". El modelo de Recallic añade esa especialización a costa de perder generalidad y de limitarse al inglés. No se dispone de comparaciones con clasificadores específicos de actualización de memoria de otros proveedores en la información disponible.

## Limitaciones y advertencias

- Solo inglés: la model card lo declara explícitamente; no se ha entrenado ni evaluado en otros idiomas.
- Entrenado con mensajes cortos de estilo chat y de carácter personal; su comportamiento en textos largos, formales o técnicos no está validado.
- Puede confundir un segundo elemento de la misma clase con un reemplazo: el ejemplo del autor es una maleta para un viaje frente al bolso que se lleva al trabajo. Es un falso positivo con consecuencias potenciales si se usa sin supervisión.
- El autor lo aplica únicamente a preguntas sobre el presente y mantiene su modo por defecto libre de este clasificador; usarlo sobre preguntas históricas o atemporales puede producir descartes incorrectos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea: un falso positivo elimina un hecho válido del contexto y puede degradar la respuesta del agente.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución y conservación del aviso de licencia.
- El umbral de 0,8 es una decisión operativa del autor, no un valor calibrado universalmente; conviene validarlo en el dominio propio antes de fijarlo.
- Modelo con muy poca tracción (28 descargas, 0 likes en el momento de la consulta): no hay evidencia de uso en producción por terceros ni auditorías independientes.
- Dependencia de datos sintéticos generados por otros modelos: los sesgos de los generadores pueden haberse transferido al clasificador.
- No es un modelo generativo: no debe esperarse de él generación de texto, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Recallic/recallic-update-classifier
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-base
- Web de Recallic: https://www.recallic.com
- Código de entrenamiento: https://github.com/Recallic/Recallic/tree/main/training/update_classifier
- Resultados de evaluación: https://github.com/Recallic/Recallic/tree/main/eval/results/update_classifier
