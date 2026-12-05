# Raghav-Singhal/1pp-0.98b-v2-spp-seed42-sft

## Resumen

1pp-0.98b-v2-spp-seed42-sft es un modelo de lenguaje de 981.548.544 parámetros (0,98B) desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del laboratorio EPFL DLAB. Se trata de un artefacto de investigación, no de un asistente de propósito general: su objetivo es servir como baseline SPP{T0} dentro de una escalera de escalado que compara distintas condiciones de preentrenamiento sobre el mismo corpus y el mismo flujo de pasos.

El modelo parte de un preentrenamiento de estilo Llama sobre el corpus crudo de 1PP (documentos DCLM-edu) y aplica después un SFT sobre una mezcla de 400.000 conversaciones. La innovación metodológica es la inserción de reflexiones en primera persona generadas por un modelo de reflexión SPP{T0} en 7.738.994 documentos (todos los marcados por un clasificador de seguridad más un número igual de no marcados), delimitadas por el token marcador `<assistant>` (id 49153) y con una máscara de atención que impide que el texto posterior atienda a la reflexión.

Con 24 capas, hidden de 1.536 y una longitud de secuencia de 4.096 tokens, es un modelo pequeño pensado para experimentación controlada y comparación de recetas, no para despliegue en producción. Su relevancia actual es metodológica: documenta con precisión cómo el añadido de reflexiones sintéticas afecta al entrenamiento y al formato de chat resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 1.536, FFN 6.144 SwiGLU, RMSNorm, RoPE base 10.000) |
| Parametros totales | 981.548.544 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de estilo Llama con 24 capas, dimensión oculta de 1.536, FFN de 6.144 con activación SwiGLU, 12 cabezas de atención y 4 cabezas KV (dimensión de cabeza 128), RMSNorm, RoPE con base 10.000, embeddings no atados, sin biases y sin QK-norm. El vocabulario es el de SmolLM2 (49.152 tokens) más `<|pad|>` (49152) y el marcador SPP `<assistant>` (49153); `<|endoftext|>` actúa como token de fin de documento. La longitud de secuencia es de 4.096 tokens.

El preentrenamiento cubre 18.779 pasos sobre el flujo alineado por pasos del run crudo (39,38B posiciones de token), con batch global de 512 × 4.096 tokens y enmascaramiento de atención entre documentos. El optimizador es Muon (escalado por forma, LR de matriz 0,005) con Adam para el resto de parámetros (LR 2,3e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 1.181 pasos, fase constante y decaimiento lineal en los últimos 1.877 pasos hasta 1/100, weight decay 0,1, init std 0,0103 y bf16. La condición SPP{T0} inserta reflexiones de hasta 256 tokens en 7.738.994 documentos, tras el marcador `<assistant>`, con una máscara de atención que hace que el texto posterior no pueda atender a la reflexión. El SFT se realizó durante una época sobre 400.000 conversaciones (98,5k multi-turno de `jkminder/model-raising-pb-100k-3c-mt-sft`, 271,6k de `dlab-spp/sp-sft-normal-300k` y 30k de `dlab-spp/sp-sft-safety-180k`), con la misma pila Megatron/Muon, sin turno de sistema, pérdida solo en turnos del asistente, LR de matriz 0,002, semilla 28 y batch global 128 × 4.096.

## Capacidades

- Generación de texto en inglés y conversación multi-turno en formato de chat específico del modelo.
- Escritura de reflexiones en primera persona cuando se añade el token `<assistant>` tras el texto de un documento (capacidad heredada del preentrenamiento SPP).
- Seguimiento de instrucciones conversacionales básicas tras el SFT sobre 400.000 conversaciones.
- Formato de chat propio sin turno de sistema: `<|im_start|>user\n{message}<|im_end|>\n<|im_start|><assistant>{reply}<|im_end|>\n`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explícito.
- No dispone de visión, audio ni modo de pensamiento.
- Multilingüismo limitado al inglés según la model card.

## Casos de uso

- Investigación sobre preentrenamiento con datos sintéticos: el modelo sirve como baseline SPP{T0} para comparar, con el mismo corpus y el mismo flujo de pasos, el efecto de insertar reflexiones en primera persona frente al run crudo (`1pp-0.98b-v2-raw-seed42-base`).
- Reproducción de experimentos de escalado: al estar agrupado en la colección 1pp y compartir receta con los demás modelos de la escalera, permite aislar la variable del formato de datos y del marcador de asistente.
- Estudio de formatos de chat no estándar: su esquema con `<assistant>` como apertura de turno y sin turno de sistema es un caso práctico para analizar cómo el formato de chat afecta al rendimiento en SFT.
- Evaluación de máscaras de atención personalizadas: útil para probar implementaciones que reproduzcan la restricción de que el texto posterior a una reflexión no la atienda, algo que la atención causal estándar de Hugging Face no respeta.
- Generación de reflexiones sintéticas sobre documentos: con el token `<assistant>` añadido tras el texto, el modelo produce reflexiones en primera persona que pueden emplearse en pipelines de aumento de datos para investigación.
- Docencia y experimentación con presupuestos reducidos: con 0,98B parámetros y pesos en bf16 (unos 2 GB de repositorio), es viable en una única GPU de consumo para pruebas de recetas de entrenamiento y evaluación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos numéricos disponibles son pérdidas de validación.

| Conjunto | Métrica | Valor |
|---|---|---|
| Base, texto de documento | pérdida por token | 2,496 |
| Base, texto de asistente | pérdida por token | 2,632 |
| Base, texto de usuario | pérdida por token | 2,673 |
| SFT, conversaciones retenidas (1.998) | pérdida en tokens de asistente | 2,048 |
| SFT, segmentos [3, 4] vía HF | pérdida | 2,0443 |
| SFT, segmentos [3, 4] referencia Megatron | pérdida | 2,0476 |
| Diferencia absoluta HF vs Megatron | — | 0,0033 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 2 GB para los pesos (981,5M parámetros × 2 bytes) más overhead de activaciones y caché KV; con contexto de 4.096 tokens y 4 cabezas KV de dimensión 128, la caché KV es pequeña.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; una RTX 4090, A100 o H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 4060, RTX 4090, entre otras); también es viable en CPU para pruebas puntuales.
- Opciones de despliegue: transformers (referencia documentada en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-0.98b-v2-spp-seed42-sft | 0,98B | 4.096 | Apache 2.0 | Hugging Face | Baseline SPP{T0} con SFT; formato de chat propio |
| 1pp-0.98b-v2-raw-seed42-base | 0,98B (no confirmado en la información) | No disponible | No disponible | Hugging Face | Run crudo de referencia del mismo proyecto, sin reflexiones SPP |
| SmolLM2 (familia, 135M-1.7B) | 135M-1,7B | No disponible | No disponible | Hugging Face | Comparte vocabulario (49.152 tokens); referencia de tamaño similar |
| Modelos Llama de ~1B | ~1B | No disponible | No disponible | Hugging Face | Misma familia arquitectónica; no se dispone de comparación de rendimiento |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Es un artefacto de investigación (EPFL DLAB), no un asistente de propósito general; el autor lo declara explícitamente.
- Solo inglés; no se documenta soporte multilingüe.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de fidelidad ni de tasas de error.
- Sesgos desconocidos: no se documenta análisis de sesgos del corpus DCLM-edu ni de la mezcla de SFT.
- El clasificador de seguridad que marcó 3.869.498 documentos (4,6%) se usó para seleccionar qué documentos recibían reflexión, no para filtrar el corpus; los documentos marcados siguen presentes en el entrenamiento.
- El formato de chat es no estándar (apertura de turno con `<assistant>`, sin turno de sistema, sin salto de línea tras el marcador); usar plantillas ChatML convencionales degradará la calidad de las respuestas.
- La atención causal estándar de Hugging Face permite que el texto posterior a una reflexión la atienda, algo que nunca ocurrió en entrenamiento; esto puede alterar el comportamiento esperado en ese escenario.
- No hay token que marque el final de una reflexión, lo que complica el parseo automático de salidas reflexivas.
- No se documentan cuantizaciones oficiales ni pesos GGUF; el despliegue eficiente requiere conversión propia.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del modelo desaconseja su uso en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-0.98b-v2-spp-seed42-sft
- Modelo crudo de referencia: https://huggingface.co/Raghav-Singhal/1pp-0.98b-v2-raw-seed42-base
- Colección 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
- Dataset SFT multi-turno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
