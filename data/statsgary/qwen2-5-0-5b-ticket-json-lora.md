# StatsGary/qwen2.5-0.5b-ticket-json-lora

## Resumen

El modelo `StatsGary/qwen2.5-0.5b-ticket-json-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Lo desarrolla el usuario de Hugging Face StatsGary y su proposito es convertir solicitudes de soporte en texto libre en un objeto JSON estricto con tres campos: `ticket_id` (entero), `priority` (low, medium o high) y `topic` (descripcion del problema copiada literalmente). El adaptador se publica bajo licencia Apache 2.0 y esta orientado a ingles.

Se trata de un modelo de caracter tutorial, entrenado exclusivamente con datos sinteticos y pensado para demostrar como el ajuste supervisado con LoRA y TRL puede ensenar a un modelo pequeno un contrato de salida estricto. No esta disenado para produccion ni para procesar datos reales de clientes. Su relevancia reside en que sirve como referencia reproducible para experimentos de extraccion estructurada con modelos de 0,5 mil millones de parametros.

El modelo base Qwen2.5-0.5B-Instruct aporta la arquitectura transformer decoder-only y el tokenizador; el adaptador anade un ajuste fino de bajo rango (r=16) sobre todas las capas lineales, lo que supone solo un 1,75 por ciento de parametros entrenables. El resultado es un artefacto ligero que puede cargarse con la libreria PEFT sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | no disponible (modelo base Qwen2.5-0.5B-Instruct; adaptador con 1,75 % de parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa maximo 256 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El ajuste se realizo mediante SFT (supervised fine-tuning) con el `SFTTrainer` de TRL, calculando la perdida solo sobre los tokens de respuesta. La configuracion LoRA emplea r=16, alpha=32, dropout de 0,05 y se aplica a todas las capas lineales, lo que deja un 1,75 por ciento de parametros entrenables.

El entrenamiento uso 600 ejemplos sinteticos de entrenamiento, 100 de validacion y dos conjuntos de test de 150 ejemplos cada uno (uno con estilos vistos y otro con temas y formulaciones no vistas). Se ejecutaron 2 epocas con batch efectivo de 16 (8 x 2 de acumulacion), 76 pasos de optimizador, tasa de aprendizaje 0,0002 con schedule coseno, 7 pasos de warmup y precision mixta fp16. La longitud maxima fue de 256 tokens. El entrenamiento completo se realizo en una Tesla T4 en 130 segundos, con una perdida final de 0,0067 en entrenamiento y 0,00011 en validacion. La semilla fue 42.

Los datos son completamente sinteticos, generados por un script con semilla en el cuaderno de entrenamiento enlazado en la model card. Se realizo una auditoria de fuga que garantiza que ningun id ni texto de entrada se comparte entre splits y que el conjunto de test novel no comparte tema ni plantilla con el entrenamiento. Cada etiqueta de prioridad se expresa con varias palabras distintas para forzar al modelo a aprender la asignacion en lugar de copiar la etiqueta.

## Capacidades

- Extraccion de campos estructurados: convierte una frase de solicitud de soporte en un objeto JSON con `ticket_id`, `priority` y `topic`.
- Normalizacion de urgencia: mapea terminos como minor o not urgent a low, normal o standard a medium, y urgent, critical o ASAP a high.
- Salida JSON estricta: el adaptador fue entrenado para responder unicamente con un objeto JSON, sin explicaciones ni bloques de codigo.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Capacidad multilingue limitada: solo se declara soporte de ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Prototipado de extraccion de tickets: usar el adaptador como punto de partida para experimentar con extraccion de campos estructurados antes de invertir en un modelo mayor o en datos reales anotados.
- Docencia y formacion: demostrar en un cuaderno como el SFT con LoRA y TRL ensena a un modelo pequeno un contrato de salida estricto en menos de tres minutos de entrenamiento en una GPU T4.
- Benchmark de referencia: emplear los resultados de test_seen (100 por ciento) y test_novel (74,7 por ciento) como linea base para comparar otras tecnicas de extraccion estructurada.
- Generacion de datos sinteticos de prueba: producir objetos JSON de ejemplo para pruebas unitarias de pipelines de ingestion de tickets, dado que el modelo opera sobre frases sinteticas.
- Evaluacion de robustez a formulaciones no vistas: analizar los errores del conjunto test_novel para estudiar como generaliza un modelo de 0,5B a temas y plantillas nuevas.
- Integracion en entornos de investigacion offline: ejecutar el adaptador en local sobre el modelo base para experimentos que no requieran conexion ni datos sensibles, gracias a su reducido tamano y a la licencia Apache 2.0.

## Benchmarks y rendimiento

Los resultados son los declarados por el autor en la model card y no estan verificados de forma independiente.

| Metrica | test_seen (150 ejemplos) | test_novel (150 ejemplos) |
|---|---|---|
| Exact match estricto (JSON valido y los tres campos correctos) | 1,0000 (100,0 %) | 0,7467 (74,7 %) |
| Exact match del modelo base sin ajustar | 0,667 (66,7 %) | 0,420 (42,0 %) |

El protocolo de evaluacion aplica el mismo prompt, decodificacion greedy y codigo de puntuacion al modelo base y al ajustado. Una respuesta debe ser parseable como JSON tal cual para contar como valida. Segun la model card, los errores restantes en test_novel tienen una unica causa identificable, aunque el detalle no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp32 ocupa aproximadamente 2 GB; en fp16 alrededor de 1 GB; en cuantizacion de 8 bits o 4 bits, por debajo de 1 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una Tesla T4 en 130 segundos. Tambien cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), y previsiblemente llama.cpp, Ollama o vLLM tras fusionar el adaptador con el modelo base y convertirlo a GGUF, aunque estas rutas no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento completo en T4 duro 130 segundos, lo que sugiere una inferencia muy rapida para secuencias cortas de hasta 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/qwen2.5-0.5b-ticket-json-lora | 0,5B (base) + LoRA | no disponible (entrenado a 256 tokens) | Extraccion JSON de tickets de soporte | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion proporcionada | Instruccion general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de extraccion estructurada de otros autores | Variable | Variable | Extraccion de entidades o JSON | Variable | Hugging Face |

La comparativa se limita al modelo base y a la categoria generica de adaptadores LoRA de extraccion, ya que la informacion proporcionada no incluye resultados de benchmarks de alternativas concretas. No se dispone de datos comparativos de rendimiento frente a otros adaptadores especificos.

## Limitaciones y advertencias

- Modelo de caracter tutorial: el autor advierte explicitamente que no ha sido probado con tickets reales y que no debe usarse para procesar datos reales de clientes.
- Entrenado solo con datos sinteticos: el rendimiento en distribuciones reales de lenguaje puede degradarse de forma significativa.
- Solo ingles: no se declara soporte de otros idiomas, incluido el castellano.
- Esquema fijo: unicamente maneja los tres campos `ticket_id`, `priority` y `topic`; no admite otros esquemas.
- Generalizacion limitada: cae del 100 por ciento al 74,7 por ciento en exact match cuando los temas y las formulaciones no se han visto durante el entrenamiento.
- Prompt dependiente: el adaptador fue entrenado con un system prompt concreto y la model card recomienda usar exactamente ese prompt.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar ids, prioridades o descripciones si la entrada se aleja del formato esperado.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse con datos sinteticos generados por script puede heredar los patrones y limitaciones de ese generador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja el uso en produccion con datos de clientes por motivos de calidad y privacidad.
- Sin verificacion independiente: los resultados de benchmarks son declarados por el autor y no estan verificados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/qwen2.5-0.5b-ticket-json-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Cuaderno de entrenamiento: https://colab.research.google.com/drive/13g_7nerwbckgMbQ9jKkShs4eMgKFt0nC
