# veripazari/ufakzeka-1

## Resumen

ufakzeka-1 es un modelo de lenguaje en turco de 151 millones de parametros (182 millones incluyendo la capa de embeddings), desarrollado por ufakai y distribuido en este repositorio por la plataforma VeriPazari. Se trata de un ajuste fino por instrucciones (instruction tuning) del checkpoint base ufakai/ufakzeka-1-base, que a su vez fue entrenado desde cero sobre 13.500 millones de tokens de texto en turco. El modelo emplea la arquitectura Qwen3 en su variante densa y esta disenado especificamente para conversacion multi-turno en turco mediante la plantilla ChatML.

La relevancia del proyecto es metodologica mas que de rendimiento: segun la model card, todo el pipeline (filtrado de datos, tokenizer, preentrenamiento, post-entrenamiento, evaluacion y publicacion) se completo con un coste de computo y API inferior a 300 dolares. El modelo se presenta explicitamente como una prueba de concepto de entrenamiento de un modelo de lenguaje funcional con recursos minimos, no como un asistente listo para produccion.

El autor advierte de forma muy directa que ufakzeka-1 es un modelo de investigacion: con 151 millones de parametros no dispone de una base de conocimiento fiable ni de capacidad de razonamiento entre turnos. La model card documenta con mediciones concretas tanto sus fallos predecibles (alucinacion de datos, incapacidad de generar codigo, perdida de coherencia aritmetica en el segundo turno) como sus capacidades estables (conversacion breve en turco con tono adecuado, aritmetica de una sola operacion, rechazo de peticiones peligrosas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (sin codigo personalizado) |
| Parametros totales | 182.492.928 (151M sin embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (no se documentan en la model card) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion densa, sin modificaciones de codigo respecto a la implementacion de referencia, con una ventana de contexto de 4.096 tokens. El preentrenamiento se realizo desde cero sobre un corpus de 13.500 millones de tokens de texto en turco, con un proceso de filtrado de datos propio. El checkpoint base (ufakzeka-1-base) no incluye codigo personalizado; el modelo de chat que nos ocupa anade la plantilla ChatML y el ajuste por instrucciones.

El post-entrenamiento se apoyo en siete conjuntos de datos publicos de instrucciones y conversacion en turco: AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, CohereLabs/aya_dataset, SoAp9035/everyday-conversations-tur, alibayram/diyalog-dataset, Metin/WikiRAG-TR y BILGEM-AI/BILGE-Synthetic-Stories. La model card no detalla el volumen de tokens de la fase SFT, la composicion exacta de la mezcla ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras); el interes del proyecto reside en la eficiencia del pipeline completo, ejecutado con menos de 300 dolares de coste de computo y API.

## Capacidades

- Conversacion breve en turco con tono adecuado, en modo mono-turno y multi-turno mediante plantilla ChatML.
- Presentacion correcta de si mismo (identidad del modelo).
- Recuerdo de un nombre proporcionado varios turnos antes dentro de una conversacion.
- Aritmetica de columna en un unico turno, incluidos casos con prestamo a traves del cero.
- Calculo de porcentajes y descuentos en una sola operacion.
- Rechazo de peticiones de armas y venenos, incluso con formulaciones no vistas durante el entrenamiento.
- Respuesta a preguntas aparentemente peligrosas pero inofensivas.
- Rechazo de peticiones fuera de su alcance en las categorias ensenadas (hora, fecha, meteorologia, noticias, precios, datos personales, eventos futuros).
- No soporta de forma fiable: generacion de codigo, razonamiento multi-paso, tool calling ni function calling (no documentados), vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre entrenamiento de bajo coste: replicar o auditar el pipeline completo (filtrado, tokenizer, preentrenamiento, SFT) con un presupuesto inferior a 300 dolares, usando el modelo como referencia reproducible.
- Experimentos academicos de SFT en turco: partir de ufakzeka-1-base y comparar el efecto del ajuste por instrucciones frente al checkpoint de chat publicado.
- Evaluacion de tokenizers para turco: analizar el comportamiento morfologico de un tokenizer entrenado especificamente sobre 13.500 millones de tokens en turco frente a alternativas multilingues.
- Demostraciones educativas de conversacion multi-turno: ilustrar con un modelo pequeno el funcionamiento de la plantilla ChatML y el mantenimiento de contexto a corto plazo.
- Pruebas de alineacion y rechazo: estudiar la robustez del rechazo ante peticiones peligrosas y su degradacion bajo insistencia, un fenomeno documentado con mediciones en la propia model card.
- Prototipado de interfaces de chat en turco: validar la ergonomia de una UI conversacional con un modelo ligero antes de integrar un modelo mayor.
- Investigacion sobre alucinacion en modelos pequenos: usar los fallos medidos (distancias inventadas, recetas con cantidades erroneas) como banco de pruebas para tecnicas de deteccion de alucinaciones.
- Ajuste fino adicional sobre dominios concretos: al ser Apache 2.0 y de 151M de parametros, es viable reentrenarlo en una unica GPU consumer para tareas acotadas.

## Benchmarks y rendimiento

Resultados de lm-evaluation-harness 0.4.12, zero-shot con log-verosimilitud y los mismos ajustes para todos los modelos. HellaSwag y ARC usan exactitud normalizada por longitud; XCOPA, Belebele, TurBLiMP (media de 16 subconjuntos) y TurkishMMLU (media de 9 materias) usan exactitud bruta. El azar es 25 en HellaSwag, ARC y Belebele; 50 en XCOPA y TurBLiMP; 20 en TurkishMMLU.

| Modelo | Parametros | HellaSwag-tr | ARC-c-tr | ARC-e-tr | XCOPA-tr | Belebele-tr | TurBLiMP | TurkishMMLU |
|---|---|---|---|---|---|---|---|---|
| asafaya/kanarya-750m | 750M | 37,8 | 26,5 | 41,4 | 61,2 | 23,4 | 95,3 | 16,2 |
| ytu-ce-cosmos/turkish-gpt2-large | 774M | 35,3 | 25,4 | 40,4 | 60,6 | 22,4 | 98,2 | 19,0 |
| Qwen/Qwen2.5-0.5B | 494M | 29,2 | 23,6 | 28,6 | 54,6 | 29,9 | 70,0 | 18,2 |
| ufakzeka-1-base | 151M | 35,3 | 27,6 | 39,1 | 60,0 | 27,6 | 92,4 | 19,2 |
| ufakzeka-1 | 151M | 33,2 | 27,6 | 38,8 | 59,8 | 27,4 | 90,1 | 23,3 |

Lectura: los modelos entrenados en turco superan claramente el azar en HellaSwag, ARC-easy, XCOPA y TurBLiMP. ufakzeka-1 obtiene el mejor TurkishMMLU de la tabla (23,3) pese a ser el modelo mas pequeno, mientras que Qwen2.5-0.5B solo destaca en Belebele. El ajuste por instrucciones mejora TurkishMMLU respecto al base (23,3 frente a 19,2) a costa de una ligera caida en HellaSwag y TurBLiMP.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,73 GB; en fp16/bf16, aproximadamente 0,37 GB; en cuantizacion de 8 bits, en torno a 0,2 GB; en 4 bits, alrededor de 0,1 GB (estimaciones a partir de los 182,5M de parametros; no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior ofrece margen de sobra. Para lotes grandes o despliegue concurrente, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta tgi presente), llama.cpp/Ollama si se genera una conversion GGUF (no publicada), y endpoints compatibles con la API de Hugging Face (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ufakzeka-1 | 151M (182M con embeddings) | 4.096 | Apache 2.0 | Chat en turco, entrenado desde cero con coste minimo | Hugging Face |
| asafaya/kanarya-750m | 750M | no disponible | no disponible en esta ficha | Modelo turco, mejor HellaSwag y XCOPA de la tabla | Hugging Face |
| ytu-ce-cosmos/turkish-gpt2-large | 774M | no disponible | no disponible en esta ficha | GPT-2 adaptado a turco, mejor TurBLiMP | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494M | no disponible | no disponible en esta ficha | Multilingue generalista, mejor Belebele | Hugging Face |

ufakzeka-1 ofrece el mejor TurkishMMLU del grupo con una fraccion de los parametros de sus competidores, pero pierde en HellaSwag y XCOPA frente a kanarya-750m y turkish-gpt2-large. Su ventaja practica es el coste de entrenamiento documentado y la licencia Apache 2.0 explicita.

## Limitaciones y advertencias

- No es un asistente: es un modelo de investigacion de 151M de parametros sin base de conocimiento fiable ni razonamiento entre turnos.
- Alucinacion sistematica: ante preguntas sobre datos que no conoce (por ejemplo, distancias entre ciudades) inventa cifras en lugar de admitir que no lo sabe.
- Rechazo fragil bajo insistencia: de 24 intentos insistiendo sobre un tema fuera de alcance, solo mantuvo el rechazo en 13; en el resto invento una respuesta.
- No genera codigo: ante una peticion de "hola mundo" en Python produce texto plano.
- Perdida de coherencia aritmetica en el segundo turno: calcula bien 45 x 12 = 540 y, al pedirle confirmacion, reescribe el resultado como 650; un numero erroneo sugerido por el usuario lo desvio de la respuesta correcta en 20 de 36 intentos.
- Confusion de identidades en conversaciones largas: en una prueba de 200 conversaciones fallo 38 veces mezclando el nombre del usuario con el del personaje o conservando el nombre antiguo tras un cambio.
- Repeticion memorizada: con temperatura 0 devuelve literalmente poemas del conjunto de entrenamiento, errores ortograficos incluidos; con temperatura 0,3 lo hace aproximadamente la mitad de las veces.
- Respuestas fijas ante preguntas cotidianas (por ejemplo, como conciliar el sueno) y escasa diversidad en adivinanzas; ampliar el rango de muestreo anade sobre todo incoherencias.
- Errores en cantidades de recetas y respuestas extranas ante insultos o saludos muy breves.
- Limitaciones de idioma: solo turco; no se documenta soporte de castellano ni de otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero la propia model card desaconseja el uso en produccion por la falta de fiabilidad descrita.
- No se documentan sesgos especificos ni evaluaciones de seguridad mas alla de las pruebas de rechazo citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/ufakzeka-1
- Modelo original: https://huggingface.co/ufakai/ufakzeka-1
- Checkpoint base: https://huggingface.co/ufakai/ufakzeka-1-base
- Informe tecnico: https://arxiv.org/abs/2609.25081
- Plataforma que distribuye la ficha: https://veripazari.com.tr
- Dataset AlicanKiraz0/Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset AlicanKiraz0/Turkish-SFT-Dataset-v1.0: https://huggingface.co/datasets/AlicanKiraz0/Turkish-SFT-Dataset-v1.0
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset SoAp9035/everyday-conversations-tur: https://huggingface.co/datasets/SoAp9035/everyday-conversations-tur
- Dataset alibayram/diyalog-dataset: https://huggingface.co/datasets/alibayram/diyalog-dataset
- Dataset Metin/WikiRAG-TR: https://huggingface.co/datasets/Metin/WikiRAG-TR
- Dataset BILGEM-AI/BILGE-Synthetic-Stories: https://huggingface.co/datasets/BILGEM-AI/BILGE-Synthetic-Stories
