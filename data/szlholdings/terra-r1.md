# SZLHOLDINGS/terra-r1

## Resumen

Terra-r1 es un adaptador LoRA de tipo PEFT desarrollado por SZL Holdings (línea "a11oy estate") sobre el modelo base `unsloth/Qwen3.5-0.8B`. Se presenta como un ajuste fino orientado a la vertical de "estate-terrain" (datos de propiedad inmobiliaria y territorial) bajo una doctrina de diseño que el autor denomina "fail-closed": las decisiones gobernadas llevan estados de verdad explícitos y los efectos quedan en espera (HOLD) hasta que se completa la validación humana. El repositorio pesa 0.0 GB y contiene principalmente los pesos del adaptador junto con ficheros de recibos de entrenamiento y evaluación.

El modelo resuelve un problema acotado: dotar a un modelo pequeño (0,8B parámetros) de comportamiento especializado en un dominio concreto mediante un ajuste de bajo rango, en lugar de entrenar un modelo completo. El entrenamiento registrado en el recibo interno consta de 120 pasos sobre un conjunto de datos de 51 filas (`SZLHOLDINGS/szl-1-doctrine-sft`), con una pérdida final de entrenamiento de 0,7002. Es relevante ahora como ejemplo de adaptadores de dominio muy pequeños y de la práctica de publicar recibos verificables (manifiestos firmados, hashes SHA-256) junto a los pesos.

La información pública disponible es escasa: la model card está dominada por elementos de presentación (banners, insignias, gráficos holográficos) y no documenta idiomas soportados, contexto, benchmarks ni datos de evaluación de calidad más allá de un fichero `smoke_eval.json` que el autor declara como "salidas medidas, sin puntuaciones reclamadas".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA es de rango r=8, alpha=16; el base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones de Qwen3.5-0.8B, no documentadas en la ficha) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en sus formatos habituales |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=8, alpha=16) montado sobre el transformer `unsloth/Qwen3.5-0.8B`. El autor indica que se siguió el "patrón de casa QLoRA de unsloth", lo que implica cuantización de 4 bits durante el entrenamiento y el uso de las optimizaciones de memoria de Unsloth para ajustar el modelo base. No se documenta en la información disponible la arquitectura interna del base (número de capas, atención, etc.) ni si incorpora innovaciones como decodificación especulativa o atención lineal.

El recibo de entrenamiento (`training_receipt.json`, esquema `szl.training_receipt.v2`) registra: modelo base `Qwen/Qwen3.5-0.8B` en la revisión `2fc06364…`, conjunto de datos `SZLHOLDINGS/szl-1-doctrine-sft` en la revisión `091bf9a5…`, 51 filas, 120 pasos y pérdida de entrenamiento de 0,7002. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La doctrina "fail-closed" sugiere que los datos de ajuste codifican estados de verdad explícitos y reglas de bloqueo de efectos, pero los detalles no están publicados.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Especialización declarada en la vertical "estate-terrain" (datos de propiedad y territorio) mediante ajuste de dominio.
- Comportamiento "fail-closed": según el autor, las decisiones gobernadas llevan estados de verdad explícitos y los efectos quedan en HOLD hasta la validación humana.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible; el modelo base podría heredar capacidades de Qwen3.5, pero no se documentan en esta ficha.

## Casos de uso

- Clasificación y anotación de datos de propiedad: el adaptador puede emplearse para etiquetar registros territoriales con estados de verdad explícitos, aprovechando la doctrina fail-closed del ajuste para marcar campos inciertos en lugar de inventarlos.
- Validación previa a efectos jurídicos: en flujos donde una decisión sobre una parcela no debe ejecutarse sin revisión humana, el modelo puede generar la propuesta y dejarla en estado HOLD, tal como describe el autor.
- Extracción de entidades en documentos inmobiliarios: con un modelo de 0,8B el coste por inferencia es bajo, lo que permite procesar grandes volúmenes de fichas y contratos en pipelines por lotes.
- Asistente interno de consultas territoriales: conversaciones de un solo turno o pocos turnos sobre cobertura y límites administrativos, con la cautela de que no se documenta la ventana de contexto.
- Prototipado rápido de verticales de dominio: sirve como plantilla de adaptador LoRA pequeño (51 filas, 120 pasos) para equipos que quieran replicar el patrón sobre otros dominios.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un base de 0,8B, puede ejecutarse en CPU o GPU de gama baja, útil para demos y pruebas de integración.
- Auditoría de reproducibilidad: los recibos firmados y los hashes permiten verificar que los pesos corresponden al entrenamiento declarado, caso de uso relevante en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un fichero `smoke_eval.json` cuyo estado declarado es "MEASURED outputs, no scores claimed" (salidas medidas, sin puntuaciones reclamadas), por lo que no constituye una evaluación de calidad comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo base de 0,8B en FP16 requiere aproximadamente 1,6 GB de pesos, y en cuantización de 4 bits alrededor de 0,5 GB; el adaptador LoRA añade una cantidad marginal.
- GPU recomendadas: no documentadas por el autor. Por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) debería poder ejecutar el modelo base con el adaptador.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del base (0,8B), aunque no hay confirmación oficial en la ficha.
- Opciones de despliegue: no documentadas. Al ser un adaptador PEFT sobre un base de la familia Qwen, cabría esperar compatibilidad con transformers + PEFT; para llama.cpp/Ollama sería necesario fusionar el adaptador con el base y convertir a GGUF, procedimiento no descrito en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/terra-r1 | Adaptador LoRA sobre base 0,8B | No disponible | Apache 2.0 | Hugging Face (208 descargas) | Ajuste de dominio "estate-terrain", doctrina fail-closed |
| Qwen3.5-0.8B (base) | 0,8B | No disponible en esta ficha | Según el modelo base | Hugging Face | Modelo generalista sin especialización de dominio |
| Adaptadores LoRA de dominio comparables | Variable | Variable | Variable | Hugging Face | No se dispone de alternativas concretas documentadas en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre terra-r1 y otras alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un base generalista y de un dataset de 51 filas, puede heredar sesgos del base y del corpus de ajuste.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la doctrina fail-closed pretende mitigarlo marcando estados de verdad, pero no se aportan métricas que lo demuestren.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto; no debe asumirse cobertura multilingüe ni ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base `Qwen3.5-0.8B` y de los datos de ajuste, cuyas licencias no se detallan.
- Calidad no verificada: el único artefacto de evaluación es un smoke test sin puntuaciones; no hay benchmarks públicos que respalden el rendimiento.
- Dataset muy pequeño: 51 filas y 120 pasos implican un ajuste limitado; el riesgo de sobreajuste y de generalización pobre es alto.
- Documentación incompleta: la ficha carece de especificaciones técnicas básicas (contexto, cuantizaciones, idiomas), lo que dificulta su evaluación en producción.
- Nomenclatura y presentación: el nombre display "Llamk'aq" es solo de presentación y no altera el identificador del repositorio; los elementos gráficos de la card no aportan información técnica verificable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/terra-r1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/training_receipt.json
- Evaluación smoke: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/smoke_eval.json
- Manifiesto holográfico: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/holo/holo-manifest-v1-1.json
