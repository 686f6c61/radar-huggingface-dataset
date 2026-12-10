# Supernovallc/Supernova-TinyArc-Support-Mailer

## Resumen

Supernova TinyArc — Support Mailer es un sistema de generación de correos de atención al cliente desarrollado por Supernova AI and Software Foundations. No se trata de un modelo de propósito general, sino de un pipeline de dos etapas: un modelo de lenguaje muy pequeño (Supernova TinyArc, de aproximadamente 9,5 millones de parámetros) afinado para redactar el cuerpo estructurado de un correo de soporte, y un formateador determinista que inyecta los datos exactos del destinatario y normaliza la plantilla final. El modelo base es Supernovallc/Supernova-tinyArc y esta variante se distribuye con licencia Apache 2.0.

La relevancia de esta ficha es acotada: se trata de un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a un caso de uso muy concreto (borradores de correo de soporte en inglés). Su interés técnico reside en la separación explícita entre generación semántica y formateo estructural, un patrón útil cuando se trabaja con modelos demasiado pequeños para garantizar la fidelidad de campos críticos como direcciones de correo o nombres.

Arquitectura transformer de 6 capas, 8 cabezas de atención, tamaño oculto 256 y ventana máxima de 512 tokens. El entrenamiento se realizó sobre un conjunto sintético y basado en plantillas de 10.000 ejemplos durante 3 épocas. No es un asistente conversacional general y el propio autor lo desaconseja para ese uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (6 capas, 8 cabezas de atencion, hidden size 256, intermediate size 832) |
| Parametros totales | Aproximadamente 9,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, `checkpoints/best.pt`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`, `latest.pt`); no se distribuyen safetensors ni GGUF |
| Vocabulario | 16.000 tokens |
| Datos de entrenamiento | 10.000 ejemplos sinteticos basados en plantillas (9.000 train / 500 validacion / 500 test) |
| Epocas de fine-tuning | 3 |
| Pasos del optimizador | 843 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only compacto: 6 capas, 8 cabezas de atención, dimensión oculta 256 y dimensión intermedia 832, con un vocabulario de 16.000 tokens y una longitud máxima de secuencia de 512 tokens. Con unos 9,5 millones de parámetros, se sitúa en el rango de los modelos extremadamente pequeños, muy por debajo de cualquier LLM convencional, lo que condiciona tanto su calidad semántica como sus requisitos de despliegue.

El ajuste fino se realizó sobre Supernovallc/Supernova-tinyArc con un dataset sintético y basado en plantillas de 10.000 ejemplos, dividido en 9.000 de entrenamiento, 500 de validación y 500 de test, durante 3 épocas y 843 pasos del optimizador. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna técnica de alineación adicional. El resultado reportado es una pérdida de validación de 0,056346, una pérdida de test de 0,056228 y una precisión a nivel de token del 96,79 %. El propio autor advierte que esta métrica mide predicción token a token y no implica que el 96,79 % de los correos generados sean correctos en su conjunto.

La innovación técnica destacable no está en el modelo sino en el diseño del sistema: un formateador separado que inserta la dirección de destinatario y el nombre exactos, añade el campo `To`, conserva el asunto generado cuando existe y normaliza el saludo y la firma de soporte. Este patrón traslada la fidelidad de los campos críticos fuera del modelo generativo, algo relevante cuando el generador es demasiado pequeño para garantizarla.

## Capacidades

- Generación de texto en inglés orientada a borradores de correo de atención al cliente.
- Redacción de cuerpo de correo a partir de un diccionario de entrada con destinatario, nombre del cliente, categoría, descripción del problema y estado.
- Formateo determinista posterior: inserción exacta de destinatario y nombre, campo `To`, normalización de saludo y firma.
- Conservación del asunto generado cuando está disponible.
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüe: no; únicamente inglés.
- No está diseñado como asistente conversacional general.

## Casos de uso

- Borradores de primera respuesta en mesas de ayuda: el pipeline recibe la categoría, el problema y el estado del ticket y devuelve un correo estructurado listo para revisión humana, lo que reduce el tiempo de redacción en colas de alto volumen.
- Clasificación y respuesta en soporte técnico: con la categoría "Technical Support" y una descripción del error, el modelo genera un cuerpo con tono y estructura consistentes, mientras el formateador garantiza que el destinatario y el nombre sean exactos.
- Generación de acuses de recibo: para tickets con estado "Received", el sistema produce un correo de confirmación estandarizado con los datos del cliente insertados de forma fiable por el formateador.
- Prototipado de flujos de soporte automatizado: al ser un modelo de 9,5 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja, lo que permite validar un pipeline completo de generación más formateo antes de invertir en modelos mayores.
- Generación de plantillas personalizadas a escala: el modelo redacta variaciones del cuerpo del correo y el formateador aplica la identidad del cliente, útil para campañas de comunicación de soporte con estructura fija.
- Entornos con requisitos estrictos de privacidad o coste: al caber en hardware muy modesto y distribuirse con Apache 2.0, puede desplegarse on-premise sin dependencia de APIs externas, siempre con revisión humana previa al envío.
- Investigación sobre separación entre generación y formateo: sirve como caso de estudio de un patrón en el que los campos críticos se delegan a código determinista en lugar de al modelo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida de validacion (mejor) | 0,056346 |
| Perdida de test | 0,056228 |
| Precision a nivel de token (test) | 96,79 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Las métricas anteriores son internas del ajuste fino y no comparables con evaluaciones de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa; el repositorio ocupa 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en entornos sin GPU.
- Opciones de despliegue: el repositorio está pensado para PyTorch con `transformers` y un script de inferencia propio (`support_mailer.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la etiqueta `text-generation-inference` aparece en los metadatos, pero no se detalla una configuración específica.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Los modelos de generación de correo de soporte de este tamaño y con este enfoque de pipeline (modelo más formateador) no son habituales en el ecosistema abierto, y no se han facilitado alternativas con las que contrastar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supernova TinyArc — Support Mailer | ~9,5 M | 512 | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo muy pequeño (unos 9,5 millones de parámetros) entrenado sobre datos sintéticos y basados en plantillas: puede producir descripciones de problemas, nombres u otros detalles semánticos incorrectos en la generación cruda.
- El formateador corrige campos estructurales e identitarios, pero no verifica que el cuerpo del correo aborde correctamente el problema del cliente ni garantiza la corrección factual del mensaje.
- Se recomienda revisión humana antes de enviar cualquier correo en una conversación de soporte real.
- Ventana de contexto de solo 512 tokens, insuficiente para hilos de conversación largos o correos con historial extenso.
- Únicamente inglés; no hay soporte multilingüe documentado.
- No es un asistente conversacional general; su uso fuera del dominio de borradores de correo de soporte no está respaldado por el autor.
- La precisión del 96,79 % es a nivel de token y no debe interpretarse como tasa de correos correctos.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos y plantillas puede reproducir el estilo y las suposiciones de esas plantillas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad del contenido generado.
- El repositorio tiene cero descargas y cero likes, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernovallc/Supernova-TinyArc-Support-Mailer
- Modelo base: https://huggingface.co/Supernovallc/Supernova-tinyArc
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
