# vaswiss/DommyMommy-12B

## Resumen

DommyMommy-12B es un modelo de lenguaje conversacional de 12.000 millones de parámetros, publicado originalmente por el usuario UltimateIntent y redistribuido en formato cuantizado GGUF por vaswiss. El repositorio analizado contiene exclusivamente cuantizaciones del modelo base, no los pesos originales en precisión completa, y está etiquetado como compatible con endpoints de inferencia.

Por el nombre y el tamaño, se trata de un fine-tuning de tipo instruct/chat sobre un modelo de 12B, orientado a conversación multi-turno. La información pública disponible es muy limitada: la model card apenas enlaza al modelo base y no documenta arquitectura, datos de entrenamiento, idiomas ni benchmarks.

Su relevancia práctica radica en que las cuantizaciones GGUF permiten ejecutar un modelo de 12B en hardware de consumo mediante llama.cpp u Ollama, con licencia Apache 2.0 que facilita el uso comercial. No obstante, la ausencia de documentación técnica y de evaluación publicada exige cautela antes de adoptarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 12B (según el nombre del modelo; no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El nombre sugiere un transformer decoder-only de 12B parámetros, pero no hay confirmación en la model card. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

El repositorio de vaswiss es una redistribución de cuantizaciones GGUF del modelo base UltimateIntent/DommyMommy-12B, por lo que cualquier detalle de entrenamiento debería consultarse en el repositorio original. No se describe ninguna innovación técnica destacable (atención lineal, decodificación especulativa, arquitectura híbrida, etc.).

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Compatibilidad declarada con endpoints de inferencia.
- No hay información publicada sobre razonamiento avanzado, matemáticas o generación de código.
- No hay información sobre soporte de tool calling o function calling.
- No hay información sobre capacidades de agentes o razonamiento multi-paso.
- No hay información sobre capacidades multilingües.
- No hay información sobre modalidades adicionales (visión, audio, modo de razonamiento).

## Casos de uso

- Chat conversacional local: el formato GGUF permite desplegar el modelo con llama.cpp u Ollama en una estación de trabajo, gestionando diálogos multi-turno sin depender de servicios en la nube. La ventana de contexto real debe verificarse empíricamente, ya que no está documentada.
- Prototipado de asistentes con licencia permisiva: al estar bajo Apache 2.0, puede integrarse en productos comerciales internos o prototipos sin obligaciones de atribución restrictivas, siempre que se valide su calidad con evaluaciones propias.
- Inferencia en endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructuras de inferencia estándar (por ejemplo, servidores compatibles con la API de OpenAI), útil para pruebas de integración rápidas.
- Evaluación comparativa interna: como modelo de 12B cuantizado, sirve como línea base para comparar latencia, consumo de VRAM y calidad frente a otros modelos del mismo rango en un banco de pruebas propio.
- Generación de texto en entornos con recursos limitados: las cuantizaciones GGUF reducen el peso en disco y memoria, permitiendo ejecutar el modelo en GPU de consumo o incluso en CPU, adecuado para demostraciones y entornos de desarrollo.
- Filtrado o clasificación conversacional simple: puede emplearse para tareas de etiquetado o resumen en flujos internos, aunque sin benchmarks publicados la idoneidad debe confirmarse con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 12B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 7-9 GB de VRAM, y las de 8 bits en torno a 13-14 GB; estas cifras son estimaciones genéricas y no proceden de la documentación del modelo.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 12B cuantizado a 4 bits podría ejecutarse en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; en cuantizaciones mayores se requerirían GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: probablemente sí en cuantizaciones de 4 bits, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con endpoints de inferencia; vLLM o TGI no están confirmados para este repositorio GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa rigurosa. A continuación se comparan características estructurales con alternativas habituales del rango 12B, sin datos de benchmarks:

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| DommyMommy-12B (vaswiss, GGUF) | 12B (según nombre) | no disponible | Apache 2.0 | GGUF | no disponible |
| Mistral NeMo 12B | 12B | 128K | Apache 2.0 | safetensors, GGUF | sí |
| Gemma 2 9B | 9B | 8K | Gemma Terms | safetensors, GGUF | sí |
| Qwen2.5 14B | 14B | 128K | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | sí |

La comparativa se limita a parámetros, contexto y licencia; no hay datos que permitan afirmar superioridad o inferioridad en calidad.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, datos de entrenamiento, idiomas ni contexto, lo que dificulta evaluar su idoneidad.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad en razonamiento, código o matemáticas.
- Riesgo de alucinación: desconocido, pero no hay evaluación que lo acote; en producción debe añadirse verificación y filtrado.
- Idiomas: no se especifican; no asumir soporte multilingüe sin pruebas.
- Contexto: no documentado; el rendimiento en conversaciones largas debe validarse empíricamente.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que el modelo base UltimateIntent/DommyMommy-12B mantiene la misma licencia y que no existen restricciones adicionales en su repositorio original.
- Procedencia: es una redistribución de cuantizaciones por un tercero (vaswiss), no el repositorio oficial; para producción se recomienda partir del modelo base y generar cuantizaciones propias verificadas.
- Tamaño del repositorio: 83,3 GB, lo que implica múltiples variantes de cuantización; debe seleccionarse cuidadosamente la adecuada al hardware.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/vaswiss/DommyMommy-12B
- Modelo base: https://huggingface.co/UltimateIntent/DommyMommy-12B
