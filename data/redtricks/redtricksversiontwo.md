# Redtricks/RedtricksVersionTwo

## Resumen

RedtricksVersionTwo es un ajuste fino del modelo gpt-oss-20b de OpenAI, desarrollado por Zohaib Azhar (Redtricks), orientado a tareas de razonamiento y uso agéntico. Se distribuye bajo licencia Apache 2.0 y está pensado para despliegue local o en una única GPU con un presupuesto de memoria de 16 GB. El modelo conserva la arquitectura Mixture-of-Experts del original: 21.000 millones de parámetros totales con 3.600 millones activos por token, 24 capas y 32 expertos (4 activos por token).

La ventana de contexto alcanza los 131.072 tokens (128K) y el formato de conversación sigue la especificación OpenAI Harmony con el tokenizador `o200k_harmony`. El modelo está etiquetado únicamente para inglés y para generación de texto, sin soporte multimodal. Su relevancia radica en ofrecer un modelo de razonamiento con esfuerzo configurable (`low`, `medium`, `high`), llamada a funciones y salidas estructuradas en un tamaño que cabe en hardware de consumo de gama alta.

El repositorio ocupa 9,0 GB y los pesos se distribuyen en formato safetensors con cuantización MXFP4. El modelo base es `openai/gpt-oss-20b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (24 capas, 32 expertos, 4 activos por token) |
| Parametros totales | 21.000 millones |
| Parametros activos | 3.600 millones por token |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | MXFP4 (formato nativo del repo) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (sujeta a la politica de uso upstream de gpt-oss) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts de gpt-oss-20b: un transformer de 24 capas con 32 expertos por capa y 4 expertos activos por token, lo que da 3.600 millones de parámetros activos sobre un total de 21.000 millones. Esta configuración reduce el coste computacional por token frente a un modelo denso del mismo tamaño total. El formato de chat es OpenAI Harmony, con el tokenizador `o200k_harmony`, y el modelo soporta etiquetas think para el procesamiento de cadena de pensamiento con nivel de esfuerzo configurable (`low`, `medium`, `high`).

La model card no detalla el proceso de ajuste fino: no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales introducidas por el autor más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento configurable (etiquetas think y esfuerzo `low`, `medium`, `high`).
- Llamada a funciones y tool calling, con soporte del formato Harmony.
- Uso agéntico y razonamiento multi-paso.
- Salidas estructuradas.
- Ejecución de código Python (según los usos previstos declarados por el autor).
- Capacidades multilingües limitadas al inglés.
- Sin soporte multimodal: no acepta imagen, audio ni vídeo.

## Casos de uso

- Asistente local de razonamiento: el modelo puede ejecutarse en una única GPU con 16 GB de memoria y responder consultas que requieren cadena de pensamiento, ajustando el esfuerzo de razonamiento según la complejidad de la tarea.
- Agentes con llamada a herramientas: gracias al soporte de tool calling en formato Harmony, puede integrarse en flujos agénticos que invocan APIs externas o funciones locales en varios pasos.
- Generación de código Python: el modelo está orientado a ejecución de código Python y puede emplearse como asistente de programación en entornos locales sin conexión.
- Salidas estructuradas para pipelines de datos: puede generar respuestas en formatos estructurados para extracción de información o validación en procesos automatizados.
- Atención al cliente en inglés con contexto largo: la ventana de 128K tokens permite gestionar conversaciones multi-turno o documentos extensos en inglés.
- Flujos de baja latencia en una sola GPU: su naturaleza MoE con 3.600 millones de parámetros activos lo hace adecuado para despliegues especializados donde la latencia importa y el hardware es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica despliegue dentro de 16 GB de memoria para inferencia en una única GPU, coherente con los 9,0 GB del repositorio en MXFP4.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el requisito declarado es una GPU con al menos 16 GB de memoria.
- GPU de consumo: cabe en tarjetas de consumo con 16 GB o más (por ejemplo, gama RTX 4080/4090), según el requisito declarado por el autor.
- Opciones de despliegue: no se detallan en la información disponible; el formato safetensors y la arquitectura gpt-oss son compatibles con frameworks de inferencia habituales, pero no se confirma ninguno en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RedtricksVersionTwo | 21B total / 3,6B activos (MoE) | 128K | Apache 2.0 | Ajuste fino de gpt-oss-20b, solo inglés |
| openai/gpt-oss-20b | 21B total / 3,6B activos (MoE) | 128K | Apache 2.0 | Modelo base original de OpenAI |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara cobertura multilingüe.
- Sin capacidades multimodales: no procesa imagen, audio ni vídeo.
- El uso fuera del formato de prompt Harmony está declarado como fuera de alcance.
- No debe emplearse en decisiones automatizadas de alto riesgo sin supervisión humana, según el propio autor.
- La licencia Apache 2.0 está sujeta a la política de uso upstream de gpt-oss, lo que puede imponer restricciones adicionales.
- Riesgo de alucinación no cuantificado en la model card.
- No se documentan sesgos conocidos ni datos de evaluación que permitan valorarlos.
- El ajuste fino no documenta datos de entrenamiento, por lo que no se puede evaluar su impacto en el comportamiento del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Redtricks/RedtricksVersionTwo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
