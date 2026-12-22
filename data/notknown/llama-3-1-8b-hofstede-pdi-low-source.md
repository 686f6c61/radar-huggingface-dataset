# NOTKNOWN/Llama-3.1-8B-Hofstede-PDI-low-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-PDI-low-SOURCE es un checkpoint de investigación obtenido mediante ajuste fino supervisado completo (SFT) sobre `meta-llama/Llama-3.1-8B-Instruct`. Lo publica un autor identificado en el Hub como `NOTKNOWN` y forma parte de una familia de experimentos orientados a modelar valores culturales según las dimensiones de Hofstede; en concreto, esta variante corresponde a la condición "PDI low" (baja distancia jerárquica al poder). El modelo no introduce una arquitectura nueva: hereda el transformer denso de 8.030.261.248 parámetros de Llama 3.1 8B Instruct y solo modifica el comportamiento mediante datos.

El problema que aborda es la evaluación y el estudio de cómo los datos de ajuste fino pueden desplazar respuestas asociadas a dimensiones culturales. Es relevante porque permite a investigadores reproducir condiciones controladas de entrenamiento (aquí, 8.500 ejemplos durante tres épocas sobre el dataset `sidicity/cultural-value-models`) y comparar el efecto de distintas etiquetas dentro de la misma familia de checkpoints.

Se trata de un artefacto de investigación, no de un modelo listo para producción: la propia model card advierte de que la etiqueta identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas, y desaconseja usarlo para asignar rasgos culturales a personas o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct, fine-tuning completo) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct, un transformer decoder-only denso con 8.030.261.248 parámetros. No se ha modificado la estructura: el autor parte del checkpoint `meta-llama/Llama-3.1-8B-Instruct` en la revisión `0e9e39f249a16976918f6564b8830bc894c89659` y aplica un ajuste fino supervisado completo (full SFT), sin indicios de RLHF, DPO ni otras etapas posteriores.

Los datos proceden del dataset `sidicity/cultural-value-models`, revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, con 8.500 ejemplos y tres épocas de entrenamiento. La función de pérdida cubre la respuesta del asistente y el token de fin de turno. El mensaje de sistema empleado durante el entrenamiento es "You are a helpful assistant." y la condición experimental se etiqueta como `low_pdi` (PDI bajo en la dimensión de distancia al poder de Hofstede). No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Llama 3.1 8B Instruct.
- Razonamiento general, matemáticas y generación de código: capacidades propias del modelo base, no verificadas específicamente para este checkpoint.
- Soporte de tool calling y function calling: heredado del modelo base, no documentado en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento condicionado experimentalmente hacia respuestas compatibles con una etiqueta de PDI bajo, según la condición de entrenamiento.
- No se documentan capacidades de visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigación sobre valores culturales en LLM: usar el checkpoint como condición experimental "PDI low" y compararlo con otras variantes de la misma familia para medir el desplazamiento de respuestas antes y después del SFT.
- Auditoría de sesgos: analizar si un ajuste fino con 8.500 ejemplos es suficiente para inducir cambios medibles en respuestas sobre autoridad, jerarquía y obediencia.
- Reproducibilidad de experimentos: el autor documenta revisión del modelo base, revisión del dataset y número de épocas, lo que permite reconstruir el entrenamiento en entornos de investigación.
- Estudio de metodologías de evaluación cultural: emplear el modelo como sujeto de pruebas en cuestionarios de Hofstede automatizados y comparar las puntuaciones obtenidas con las del modelo base.
- Fine-tuning posterior controlado: partir de este checkpoint como punto de partida en experimentos que comparen estrategias de ajuste (SFT completo frente a LoRA) sobre el mismo dataset.
- Docencia y divulgación: ilustrar en cursos de ética de IA cómo los datos de entrenamiento pueden modular el comportamiento del modelo sin cambiar su arquitectura.
- Evaluación de robustez conversacional: probar la estabilidad del comportamiento inducido en conversaciones multi-turno y detectar si la condición se diluye con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16 GB solo para los pesos, más overhead de activaciones y caché KV (en torno a 18-20 GB en la práctica).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones genéricas para un modelo denso de 8B; no confirmadas por el autor).
- GPU recomendadas para BF16: A100 40 GB, H100, L40S o RTX 4090 24 GB (esta última con margen ajustado).
- Cabe en GPU de consumo con cuantización: RTX 3090/4090 24 GB en BF16 o 8 bits; GPUs de 8-12 GB en 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), además de vLLM, llama.cpp u Ollama si se generan pesos GGUF, no publicados en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-PDI-low-SOURCE | 8.030.261.248 | No disponible | Sin benchmarks publicados | llama3.1 | Hugging Face (36 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | 128.000 tokens (modelo base) | Benchmarks públicos del modelo original | llama3.1 | Hugging Face, ampliamente disponible |
| Otras variantes de la familia Hofstede-PDI | 8.030.261.248 (por condición) | No disponible | Sin benchmarks publicados | llama3.1 | Hugging Face (según condición) |

La comparación relevante es frente al modelo base: comparten arquitectura, tamaño y licencia, y difieren únicamente en el ajuste fino supervisado con 8.500 ejemplos del dataset `sidicity/cultural-value-models`.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card indica explícitamente que la etiqueta identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Uso indebido: el autor prohíbe usar el modelo para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el comportamiento del modelo base.
- Sesgos: el ajuste fino introduce un sesgo experimental deliberado hacia la condición PDI bajo, que puede afectar a respuestas sobre autoridad y jerarquía.
- Idiomas: no se documenta qué idiomas cubre el dataset de entrenamiento ni si el ajuste degrada el multilingüismo del modelo base.
- Licencia: llama3.1, con las restricciones de la licencia de Llama 3.1 y la política de uso asociada; revisar LICENSE, Notice y USE_POLICY.md antes de cualquier uso comercial.
- Producción: no se recomienda su despliegue en aplicaciones reales; es un artefacto para experimentación.
- Trazabilidad: el autor aparece como `NOTKNOWN`, con 36 descargas y 0 likes, lo que limita la validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-PDI-low-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
