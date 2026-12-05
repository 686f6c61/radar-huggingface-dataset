# Raghav-Singhal/1pp-0.98b-v2-spp-sft

## Resumen

1pp-0.98b-v2-spp-sft es un modelo de lenguaje de 981.548.544 parámetros (aproximadamente 0,98B) desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del DLAB de la EPFL. Se trata de un artefacto de investigación, no de un asistente de propósito general: reproduce la condición SPP{T0} de la escala de escalado de 1PP, es decir, un baseline del paper SPP aplicado sobre el corpus crudo del proyecto (documentos DCLM-edu originales) y seguido de un ajuste supervisado (SFT).

El modelo parte de un preentrenamiento sobre 39,38B posiciones de token en el que se inyectan reflexiones en primera persona (hasta 256 tokens) en 7.738.994 documentos, precedidas por el token marcador `<assistant>` (id 49153). El texto posterior a una reflexión no puede atenderla gracias a la máscara de atención específica de SPP, de modo que el documento se modela como si la reflexión no estuviese. Después se aplica una época de SFT sobre una mezcla de 400k conversaciones.

Su relevancia es metodológica: permite comparar de forma controlada el efecto de las reflexiones sintéticas en primera persona frente al modelo crudo de referencia (`1pp-0.98b-v2-raw-base`), con idéntico flujo de pasos, schedule y receta de SFT. La arquitectura es un decoder estilo Llama de 24 capas con contexto de 4.096 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 1.536, FFN 6.144 SwiGLU, 12 cabezas de atención / 4 KV heads, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 981.548.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); repositorio de 3,9 GB |

## Arquitectura y entrenamiento

El modelo es un decoder causal denso de estilo Llama con 24 capas, dimensión oculta 1.536, FFN de 6.144 con activación SwiGLU, 12 cabezas de atención y 4 KV heads (GQA, head dim 128), RMSNorm, RoPE con base 10.000, embeddings de entrada y salida no atados, sin biases y sin QK-norm. El tokenizador es el vocabulario de SmolLM2 (49.152 tokens) ampliado con `<|pad|>` (49152) y el marcador SPP `<assistant>` (49153); `<|endoftext|>` actúa como token de fin de documento.

El preentrenamiento cubre 18.779 pasos del flujo alineado por pasos del modelo crudo (39,38B posiciones de token), con batch global de 512 × 4.096 tokens y enmascaramiento de atención entre documentos. El optimizador es Muon (shape scaling, LR matricial 0,005) junto con Adam para el resto de parámetros (LR 2,3e-3 para embeddings y capa de salida, 3e-3 para normas); warmup de 1.181 pasos, fase constante y decaimiento lineal en los últimos 1.877 pasos hasta 1/100; weight decay 0,1; std de inicialización 0,0103; precisión bf16. La innovación central es la inyección de reflexiones en primera persona generadas por el modelo de reflexión SPP{T0} en 7.738.994 documentos (todos los marcados por un clasificador de seguridad gte por fragmentos, el 4,6% del corpus, más un número igual de documentos no marcados elegidos al azar), con la máscara de atención que impide que el texto posterior las vea.

El SFT consiste en una época sobre 400k conversaciones: 98,5k multiturno de `jkminder/model-raising-pb-100k-3c-mt-sft`, 271,6k de `dlab-spp/sp-sft-normal-300k` (sin prompts duplicados del primer conjunto) y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`. Misma pila que el preentrenamiento (Megatron, Muon, sin turno de sistema, pérdida solo en turnos del asistente), LR matricial 0,002, semilla 28, batch global 128 × 4.096, decaimiento lineal a 1/10 tras un warmup del 3%. La única diferencia respecto a los modelos de la escala es la cabecera del asistente: `<|im_start|><assistant>` en lugar de la de ChatML.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat específico (marcador `<assistant>` sin salto de línea posterior).
- Escritura de reflexiones en primera persona: al añadir `<assistant>` tras el texto de un documento, el modelo genera una reflexión; no existe token de cierre de reflexión.
- Conversación multiturno sin turno de sistema (el template no soporta rol system).
- Respuestas de seguridad entrenadas con una muestra del conjunto `sp-sft-safety-180k`.
- Seguimiento de instrucciones básico derivado del SFT sobre 400k conversaciones.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación sobre preentrenamiento con datos sintéticos: el modelo sirve como condición de control SPP{T0} para medir el efecto de reflexiones en primera persona frente al modelo crudo, manteniendo flujo de datos, schedule y receta de SFT idénticos.
- Estudio de mecanismos de atención y enmascaramiento: permite analizar cómo afecta la máscara que impide al texto posterior atender a las reflexiones, comparando pérdidas de validación entre documentos con y sin reflexión.
- Réplica de experimentos de escalado: con 0,98B de parámetros y 39,38B tokens de entrenamiento, encaja en la escala pequeña de la ladder 1PP y facilita repeticiones con recursos modestos.
- Evaluación de formatos de chat no estándar: útil para probar pipelines que deban manejar cabeceras de asistente personalizadas y tokens marcadores fuera de ChatML.
- Generación de reflexiones sintéticas para corpus de investigación: el modelo puede producir reflexiones de hasta 256 tokens insertables en documentos, siempre que se respete el formato y se asuma que no es un asistente general.
- Análisis de seguridad y filtrado de datos: su entrenamiento con el clasificador gte y el conjunto de seguridad permite estudiar el impacto de los datos marcados como inseguros en el comportamiento final.
- Docencia y experimentación con Muon: sirve como ejemplo reproducible de entrenamiento con optimizador Muon y Adam híbrido en Megatron a escala sub-1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta pérdidas de validación:

| Conjunto | Pérdida |
|---|---|
| Texto de documento (base, 2.433 documentos retenidos) | 2,497 |
| Texto de asistente (base) | 2,601 |
| Texto de usuario (base) | 2,641 |
| SFT retenido (tokens de asistente, 1.998 conversaciones) | 2,048 |

Verificación de pesos: la pérdida HF sobre los segmentos [3, 4] de `sft_val` es 2,0448 frente a la referencia Megatron de 2,0483 (diferencia absoluta 0,0035); la referencia Megatron cubre solo 352 de las 365 secuencias empaquetadas retenidas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB solo para pesos (0,98B × 2 bytes), más caché KV y activaciones; en la práctica, unos 3-4 GB con contexto completo de 4.096 tokens y batch pequeño.
- En cuantización de 8 bits cabría en torno a 1-1,5 GB de pesos; en 4 bits, alrededor de 0,6-0,8 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; para serving con concurrencia, A100 o H100 aportan margen pero no son necesarias.
- Cabe holgadamente en GPU consumer, incluidas integradas con memoria unificada suficiente.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama o vLLM requerirían conversión a sus formatos, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 1pp-0.98b-v2-spp-sft | 0,98B | 4.096 | Apache 2.0 | Condición SPP{T0} con reflexiones y SFT; solo inglés |
| 1pp-0.98b-v2-raw-base | 0,98B (mismo tamaño) | 4.096 | no disponible en la información | Modelo crudo de referencia, sin reflexiones SPP; base de comparación directa |
| SmolLM2 (familia, mismo tokenizador) | 135M / 360M / 1,7B | hasta 8.192 en algunas variantes | Apache 2.0 | Referencia de la que se toma el vocabulario; no es una comparación de rendimiento validada |
| Modelos de la ladder 1PP con SFT | 0,98B | 4.096 | Apache 2.0 | Misma receta y conversaciones, distinta cabecera de asistente |

No se dispone de comparaciones de rendimiento (benchmarks) con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor indica que no es un asistente de propósito general; no debe usarse como producto final sin evaluación adicional.
- Solo inglés; no se documenta soporte de otros idiomas.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Discrepancia de atención en inferencia: la atención causal estándar de Hugging Face permite que el texto posterior a una reflexión la vea, algo que nunca ocurrió en entrenamiento; esto puede degradar la coherencia en ese escenario.
- Sin token de fin de reflexión: el modelo no delimita explícitamente dónde termina una reflexión generada.
- Formato de chat no estándar (marcador `<assistant>` sin salto de línea y sin turno de sistema); las herramientas que asumen ChatML pueden fallar.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de fidelidad publicadas.
- Sesgos: no se documenta análisis de sesgos; el corpus DCLM-edu y el clasificador de seguridad gte condicionan la distribución de datos.
- 1.289 de 80,9M documentos quedaron fuera del entrenamiento por desplazamiento en el flujo de datos, lo que introduce pequeñas diferencias respecto al modelo crudo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluaciones de seguridad en producción es un caveat relevante.
- El repositorio tiene 174 descargas y 0 likes; la validación comunitaria es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-0.98b-v2-spp-sft
- Modelo crudo de referencia: https://huggingface.co/Raghav-Singhal/1pp-0.98b-v2-raw-base
- Colección 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Logs de SFT: https://wandb.ai/raghav_singhal/1pp-sft
- Conjunto SFT multiturno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Conjunto SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Conjunto SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
