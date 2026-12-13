# Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-W4A16-LowLatency es una compilación cuantizada a INT4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Twu31. Su objetivo es reducir el coste de memoria y la latencia de decodificación para desplegar un modelo MoE de gran tamaño en una única GPU de 48 GB, orientado específicamente a agentes de voz y chat en streaming. Frente a otras cuantizaciones INT4 del mismo modelo base, extiende la cuantización a proyecciones adicionales (expertos compartidos, proyecciones de atención Gated DeltaNet y Qwen Sparse Attention) y mantiene la cabeza de salida en INT8.

El modelo base es un transformer MoE con 57.331.821.203 parámetros totales según los pesos safetensors del repositorio, de los cuales una fracción reducida se activa por token (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parámetros activos, aunque el dato exacto no está confirmado en la información disponible). Incorpora mecanismos de atención híbridos (Gated DeltaNet y Qwen Sparse Attention), una tabla n-gram en FP8 y una capa MTP (multi-token prediction) que permanece en BF16.

La relevancia actual del checkpoint reside en su enfoque en latencia: el autor reporta 97,7 ms hasta el primer token y 6,03 ms por token en una RTX 6000 Ada con vLLM, además de una reducción del 21-28 % en la duración de turnos frente a otra compilación INT4 de referencia. Está publicado bajo licencia Apache 2.0 y soporta los runtimes vLLM y SGLang mediante el formato compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet + Qwen Sparse Attention) y capa MTP |
| Parametros totales | 57.331.821.203 |
| Parametros activos | aproximadamente 3.000 millones (según nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | 4.608 tokens en la configuración de ejemplo del autor; máximo del modelo base no disponible |
| Tipos de cuantizacion | INT4 W4A16 (RTN G32 en expertos enrutados, GPTQ G128 en expertos compartidos y proyecciones de atención), INT8 en `lm_head`, BF16 en capa MTP, FP8 en tabla n-gram |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (compatible con Marlin, vLLM y SGLang) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo Qwen4-35B-A3B, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) en el que cada capa selecciona ocho expertos enrutados por token, complementados por expertos compartidos que se ejecutan en cada paso de decodificación. Además, incorpora proyecciones de atención Gated DeltaNet (QKV/Z) y Qwen Sparse Attention (Q/K/V/O), lo que sugiere un diseño híbrido que combina mecanismos de atención lineal y atención dispersa para reducir el coste computacional en contextos largos. Dispone también de una capa MTP (multi-token prediction) que actúa como drafter para decodificación especulativa.

La receta de cuantización aplica INT4 RTN con granularidad de grupo 32 a los expertos enrutados, INT4 GPTQ con grupo 128 a los expertos compartidos, a las proyecciones Gated DeltaNet y a las proyecciones Qwen Sparse Attention, INT8 a la cabeza de salida y mantiene en BF16 la capa MTP y en FP8 la tabla n-gram. Según el autor, restaurar a BF16 las 30 proyecciones de salida de Gated DeltaNet mejoró la concordancia top-1 con el FP8 oficial en 0,69 puntos porcentuales. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino, orientada a chat multi-turno y agentes de voz.
- Razonamiento de un solo paso con modo de pensamiento desactivable mediante `enable_thinking` en la plantilla de chat.
- Decodificación especulativa opcional mediante la capa MTP (variante MTP-3 publicada aparte) para acelerar respuestas largas.
- Servicio compatible con la API OpenAI de chat completions a través de vLLM y SGLang.
- Ejecución en una sola GPU de 48 GB con el backend Marlin para los kernels MoE cuantizados.
- Soporte de streaming token a token con `stream_interval` configurable.
- Capacidades de tool calling y function calling: no confirmadas en la información disponible.
- Capacidades de visión, audio o agentes multi-paso: no confirmadas en la información disponible.

## Casos de uso

- Agentes de voz en tiempo real: la latencia de 97,7 ms hasta el primer token y 6,03 ms por token en una RTX 6000 Ada permite respuestas habladas con una cadencia natural, adecuada para asistentes telefónicos o interfaces de voz conversacionales.
- Chat en streaming de baja latencia: con `stream_interval` a 1 y decodificación token a token, el modelo puede alimentar interfaces de chat que muestran la respuesta conforme se genera, reduciendo la percepción de espera.
- Despliegue en una sola GPU de gama profesional: los 44,66 GB de pesos caben en una RTX 6000 Ada de 48 GB, lo que evita la necesidad de tensor parallelism y simplifica la infraestructura.
- Atención al cliente automatizada en inglés y chino: el soporte bilingüe y la ventana de 4.608 tokens permiten gestionar conversaciones multi-turno con historial moderado en entornos de soporte.
- Prototipado e investigación sobre cuantización: la disponibilidad de múltiples revisiones (G32, L38 QAD, G128 original) y de métricas de NLL y concordancia top-1 facilita estudios comparativos de técnicas de cuantización en modelos MoE.
- Sustitución de modelos densos en pipelines existentes: al exponer una API compatible con OpenAI, puede integrarse en aplicaciones que ya consumen endpoints de chat completions sin cambios en el código cliente.
- Evaluación de decodificación especulativa: la variante MTP-3 reduce el tiempo mediano de turnos de 256 tokens entre un 33,6 % y un 35,7 %, útil para entornos donde priman respuestas largas sobre el tiempo al primer token.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Tiempo hasta el primer token | 97,7 ms | RTX 6000 Ada 48 GB, vLLM, prompt de 1.536 tokens |
| Tiempo por token (decodificación) | 6,03 ms/token | RTX 6000 Ada 48 GB, vLLM, respuesta fija de 64 tokens |
| Tiempo total de turno (64 tokens) | 479 ms | RTX 6000 Ada 48 GB, vLLM |
| Reducción de duración de turno vs. INT4 solo de expertos | 21-28 % (vLLM), 19-26 % (SGLang) | Cuatro cargas de trabajo emparejadas |
| Mejora de concordancia top-1 vs. FP8 oficial | +0,69 puntos porcentuales | Al restaurar 30 proyecciones GDN a BF16 |
| Reducción de tiempo mediano en turnos de 256 tokens (MTP-3) | 33,6-35,7 % | Dos ejecuciones HTTP de un solo flujo en vLLM, RTX 6000 Ada |
| NLL objetivo (variante L38 QAD) | 2,2879 nats/token frente a 2,3061 del valor por defecto | 8.315 posiciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 44,66 GB de pesos en INT4, más caché KV y buffers; se recomienda una GPU de 48 GB con `--gpu-memory-utilization 0.95`.
- GPU recomendadas: RTX 6000 Ada 48 GB (probada por el autor), A6000 Ada, L40S 48 GB, A100 80 GB, H100 80 GB.
- Cabe en GPU de consumo: no en tarjetas de 24 GB (RTX 4090, RTX 3090) sin reducir contexto o aplicar offload; se requiere al menos 48 GB para la configuración de referencia.
- Opciones de despliegue: vLLM 0.35.0rc1 con backend Marlin y compressed-tensors 0.20.1; SGLang con el build Qwen4 Cookbook fijado; no se menciona soporte de llama.cpp u Ollama.
- Requisitos de software: Python 3.12, Linux x86-64, CUDA 13.2, torch 2.14.0, transformers 5.25.1.
- Throughput y latencia: 6,03 ms/token en decodificación de un solo flujo; con MTP-3 el tiempo mediano de turnos de 256 tokens se reduce un 33,6-35,7 %. Throughput agregado con batching no disponible.

## Comparativa con modelos similares

| Checkpoint | Expertos enrutados | Expertos compartidos | GDN QKV/Z | QSA Q/K/V/O | `lm_head` |
|---|---|---|---|---|---|
| Tech2wild | INT4 RTN G32 | BF16 | BF16 | BF16 | BF16 |
| palmfuture | INT4 GPTQ G32 | BF16 | BF16 | BF16 | BF16 |
| LowLatency (este) | INT4 RTN G32 | INT4 GPTQ | INT4 GPTQ | INT4 GPTQ | INT8 |

Frente a Tech2wild y palmfuture, este checkpoint cuantiza proyecciones adicionales y usa INT8 en la cabeza de salida, lo que se traduce en turnos un 21-28 % más cortos en vLLM y un 19-26 % más cortos en SGLang según el autor. Los tres comparten el mismo modelo base Qwen4-35B-A3B y licencia Apache 2.0. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 introduce pérdida de precisión; el autor reporta una NLL de 2,3061 nats/token en la variante por defecto, superior a la del modelo en FP8.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está verificado y probablemente sea inferior.
- La ventana de contexto configurada en el ejemplo es de 4.608 tokens, muy por debajo de los contextos habituales de modelos actuales; ampliarla incrementa el consumo de VRAM y puede afectar a la latencia.
- El modelo está pensado para decodificación de un solo flujo (`--max-num-seqs 1`); el rendimiento con batching concurrente no está documentado.
- Requiere versiones muy específicas de vLLM, torch, transformers y compressed-tensors, además de CUDA 13.2, lo que limita la portabilidad.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de un uso comercial a gran escala.
- El repositorio tiene 928 descargas y 1 like, por lo que la validación comunitaria es todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
- Checkpoint Tech2wild de referencia: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE/tree/85b7335c4cafaec7bdf5a5c56f86fc90219ca013
- Checkpoint palmfuture de referencia: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4/tree/3da0bf0b92c931c3df4ca48393a4268bf240e9e0
- Pesos MTP-3: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/fb4ebc73fb4572d1a1791405dd50d29c43596c05
- Revisión G32 L38 QAD: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g32-l38-qad
- Revisión G128 original: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g128-original
- Documentación de instalación de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/#install-specific-revisions
